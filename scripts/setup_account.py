"""Set this project up for an account: fills config/account.json and checks the machine is ready.

  python3 scripts/setup_account.py                 # asks for each value (Enter keeps the current one)
  python3 scripts/setup_account.py --check         # only check tools and config
  python3 scripts/setup_account.py --brand "My Brand" --handle @mybrand \
      --instagram-user-id 1784... --youtube-channel-id UC... --timezone Asia/Kolkata

Full guide: SETUP.md
"""
import argparse, json, os, shutil, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = os.path.join(ROOT, "config", "account.json")
FIELDS = [  # key, question, cast
    ("brand_name", "Brand name (shown on every reel)", str),
    ("handle", "Instagram handle, with @ (shown on the closing card)", str),
    ("instagram_user_id", "Instagram user ID (numeric; see SETUP.md step 4)", str),
    ("youtube_channel_id", "YouTube channel ID (starts with UC; leave empty to skip YouTube)", str),
    ("timezone", "Your timezone (IANA name, e.g. Asia/Kolkata, Europe/London)", str),
    ("voice", "Kokoro voice", str),
    ("voice_speed", "Voice speed (0.9 is calm and clear)", float),
]


def load():
    with open(CFG, encoding="utf-8") as f: return json.load(f)


def save(cfg):
    with open(CFG, "w", encoding="utf-8") as f: f.write(json.dumps(cfg, indent=2, ensure_ascii=False) + "\n")


def check(cfg):
    ok = True
    def line(good, text):
        nonlocal ok; ok &= good; print(("  OK    " if good else "  TODO  ") + text)
    print("Tools")
    line(sys.version_info >= (3, 9), f"Python {sys.version.split()[0]}")
    line(bool(shutil.which("ffmpeg")), "ffmpeg (renders the video)")
    for mod in ("kokoro_onnx", "soundfile", "numpy", "PIL", "cmudict"):
        try: __import__(mod); line(True, f"python package {mod}")
        except ImportError: line(False, f"python package {mod}: run bash scripts/setup_cloud.sh")
    kd = os.environ.get("KOKORO_DIR") or os.path.expanduser("~/.cache/kokoro")
    have = all(os.path.exists(os.path.join(kd, f)) for f in ("kokoro-v1.0.onnx", "voices-v1.0.bin"))
    line(have, f"Kokoro voice files in {kd}" + ("" if have else ": run bash scripts/setup_cloud.sh"))
    import subprocess
    nv = subprocess.run(["node", "-p", "process.versions.node"], capture_output=True, text=True).stdout.strip() if shutil.which("node") else ""
    line(nv.split(".")[0].isdigit() and int(nv.split(".")[0]) >= 22, f"Node {nv or 'missing'} (22+ for HyperFrames story reels)")
    print("Account (config/account.json)")
    line(bool(cfg.get("brand_name")), f"brand_name: {cfg.get('brand_name')!r}")
    line(str(cfg.get("handle", "")).startswith("@"), f"handle: {cfg.get('handle')!r}")
    line(str(cfg.get("instagram_user_id", "")).isdigit(), f"instagram_user_id: {cfg.get('instagram_user_id')!r}")
    yt = cfg.get("youtube_channel_id", "")
    print(f"  {'OK  ' if yt.startswith('UC') else 'SKIP'}  youtube_channel_id: {yt!r}" + ("" if yt else " (YouTube posting off)"))
    line(bool(cfg.get("elevenlabs_voice_id")), f"ElevenLabs voice: {cfg.get('elevenlabs_voice_name')} {cfg.get('elevenlabs_voice_id')!r}, model {cfg.get('elevenlabs_model')!r}")
    print("Posting connections (Instagram, YouTube) are made in Composio, and the voice in the ElevenLabs")
    print("connector, not here: SETUP.md steps 3 and 3b.")
    return ok


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true")
    for key, _, _ in FIELDS: ap.add_argument("--" + key.replace("_", "-"))
    args = ap.parse_args()
    cfg = load()
    given = {k: getattr(args, k) for k, _, _ in FIELDS if getattr(args, k) is not None}
    if not args.check:
        for key, question, cast in FIELDS:
            if key in given: val = given[key]
            elif sys.stdin.isatty(): val = input(f"{question} [{cfg.get(key, '')}]: ").strip() or cfg.get(key, "")
            else: continue
            cfg[key] = cast(val) if val != "" else val
        save(cfg); print(f"Saved {os.path.relpath(CFG, ROOT)}\n")
    sys.exit(0 if check(cfg) else 1)


if __name__ == "__main__":
    main()
