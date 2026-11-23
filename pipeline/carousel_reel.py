"""Turn a carousel's slides into a 9:16 reel with music (the evening post, from 23 Nov 2026).

  python3 pipeline/carousel_reel.py output/carousels/how-code-decides

Reads slideNN.png (1080x1350) from the folder, places each on a 1080x1920 blueprint background,
holds it long enough to read (from its word count, in content/carousels/<name>.html if present,
else a default), cross-fades between slides, and lays the channel's generated lo-fi tune under it
(no licence needed). Writes <folder>/<name>_reel.mp4 (H.264 + AAC, 30 fps, about -14 LUFS).
"""
import glob, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render  # noqa: E402  (make_tune, colours, fonts)

W, H, FPS = 1080, 1920, 30
FADE = 0.5                       # cross-fade between slides, seconds
MUSIC_LEVEL = 0.55               # the carousel reel has no voice, so the tune carries it


def hold_times(folder, n):
    """Seconds per slide: 2 s plus a reading allowance per word, 3.5 to 6.5 s (the recap gets 8 s)."""
    name = os.path.basename(os.path.normpath(folder))
    src = os.path.join(render.ROOT, "content", "carousels", name + ".html")
    words = [20] * n
    if os.path.exists(src):
        html = open(src, encoding="utf-8").read()
        secs = re.findall(r'<section class="slide".*?</section>', html, re.S)
        if len(secs) == n:
            words = [len(re.sub(r"<[^>]+>|&\w+;", " ", s).split()) for s in secs]
    # the badge, slide number and handle add about 6 words to every slide that nobody reads
    holds = [min(6.5, max(3.5, 2.0 + 0.15 * max(0, w - 6))) for w in words]
    if n >= 3: holds[-2] = 8.0          # the recap (second to last) is the one people pause on
    return holds


def background():
    """Navy blueprint canvas matching the slides, so the slide sits inside the reel naturally."""
    bg = Image.new("RGB", (W, H), render.NAVY)
    d = ImageDraw.Draw(bg)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill=(16, 32, 58), width=2)
    for y in range(0, H, 60): d.line([(0, y), (W, y)], fill=(16, 32, 58), width=2)
    return bg


def frames(slides, holds):
    bg = background(); top = (H - 1350) // 2
    canv = []
    for s in slides:
        c = bg.copy(); c.paste(s, (0, top)); canv.append(np.asarray(c, dtype=np.float32))
    starts = np.cumsum([0] + holds[:-1]); total = sum(holds)
    for f in range(int(total * FPS)):
        t = f / FPS
        i = int(np.searchsorted(starts, t, side="right") - 1)
        local = t - starts[i]
        if i < len(slides) - 1 and local > holds[i] - FADE:          # fade into the next slide
            a = (local - (holds[i] - FADE)) / FADE
            img = canv[i] * (1 - a) + canv[i + 1] * a
        else:
            img = canv[i]
        if t < .4: img = img * (t / .4)                                # fade in from black
        if t > total - .6: img = img * max(0, (total - t) / .6)        # and out
        yield img.astype(np.uint8).tobytes()


def music(total, path):
    sr = 44100
    y = render.make_tune(sr, total) * MUSIC_LEVEL
    tt = np.arange(len(y)) / sr
    y *= np.minimum(1, np.minimum(tt / 1.0, (total - tt) / 2.0))
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((np.clip(y, -1, 1) * 32000).astype(np.int16).tobytes())


def main(folder):
    files = sorted(glob.glob(os.path.join(folder, "slide*.png")))
    if not files: sys.exit(f"no slideNN.png in {folder}")
    slides = [Image.open(f).convert("RGB").resize((1080, 1350)) for f in files]
    holds = hold_times(folder, len(slides)); total = sum(holds)
    name = os.path.basename(os.path.normpath(folder))
    wav = os.path.join(folder, "_music.wav"); mp4 = os.path.join(folder, f"{name}_reel.mp4")
    music(total, wav)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
                           "-preset", "medium", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k",
                           "-ar", "44100", "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for fr in frames(slides, holds): ff.stdin.write(fr)
    ff.stdin.close(); ff.wait(); os.remove(wav)
    print(mp4, f"{total:.1f} s", "holds:", [round(h, 1) for h in holds])


if __name__ == "__main__":
    main(sys.argv[1])
