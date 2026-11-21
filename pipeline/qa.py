"""Quality gate for a rendered reel. Exit code 0 = pass, 1 = fail.

  python pipeline/qa.py 15
Checks: 1080x1920, 30fps, H.264 + AAC, EP22 onward 55-90 s, earlier 15-65 s (docs/PRODUCTION_STANDARD.md section 1), loudness about -14 LUFS, true peak <= -1 dBTP.
Writes output/ep<id>/contact_sheet.png (6 frames) for a visual check.
"""
import json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", path],
                         capture_output=True, text=True, check=True).stdout
    return json.loads(out)


def loudness(path):
    err = subprocess.run(["ffmpeg", "-i", path, "-af", "loudnorm=print_format=json", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    j = json.loads(err[err.rindex("{"):err.rindex("}") + 1])
    return float(j["input_i"]), float(j["input_tp"])


def contact_sheet(path, dur, dest):
    times = [dur * k / 7 for k in range(1, 7)]
    inputs = []
    for t in times: inputs += ["-ss", f"{t:.2f}", "-i", path]
    filt = ";".join(f"[{i}:v]scale=270:-1,trim=end_frame=1[v{i}]" for i in range(6)) + ";" + "".join(f"[v{i}]" for i in range(6)) + "hstack=6"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", filt, "-frames:v", "1", dest], check=True)


def MAX_LEN(ep_id): return 90 if int(ep_id) >= 22 else 65


def MIN_LEN(ep_id): return 55 if int(ep_id) >= 22 else 15


def run(ep_id):
    d = os.path.join(ROOT, "output", f"ep{ep_id}"); mp4 = os.path.join(d, f"ep{ep_id}.mp4")
    if not os.path.exists(mp4): print("FAIL missing", mp4); return False
    info = probe(mp4); v = next(s for s in info["streams"] if s["codec_type"] == "video")
    a = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)
    dur = float(info["format"]["duration"]); fps = eval(v["r_frame_rate"])
    i, tp = loudness(mp4)
    checks = [
        ("resolution 1080x1920", (v["width"], v["height"]) == (1080, 1920)),
        ("30 fps", abs(fps - 30) < .01),
        ("h264 video", v["codec_name"] == "h264"),
        ("aac audio present", a is not None and a["codec_name"] == "aac"),
        # from EP22: about a minute of real teaching, 55-90 s (docs/PRODUCTION_STANDARD.md section 1)
        (f"duration {MIN_LEN(ep_id)}-{MAX_LEN(ep_id)}s ({dur:.1f}s)", MIN_LEN(ep_id) <= dur <= MAX_LEN(ep_id)),
        (f"loudness about -14 LUFS ({i:.1f})", -16.5 <= i <= -11.5),
        (f"true peak <= -1 dBTP ({tp:.1f})", tp <= -0.5),
        ("caption.txt present", os.path.exists(os.path.join(d, "caption.txt"))),
    ]
    contact_sheet(mp4, dur, os.path.join(d, "contact_sheet.png"))
    ok = all(c for _, c in checks)
    for name, c in checks: print(("PASS " if c else "FAIL ") + name)
    print("QA", "PASSED" if ok else "FAILED", "->", os.path.join(d, "contact_sheet.png"))
    return ok


if __name__ == "__main__":
    sys.exit(0 if run(int(sys.argv[1])) else 1)
