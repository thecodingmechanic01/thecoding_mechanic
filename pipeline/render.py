"""The Coding Mechanic: reel renderer ("Mechanic's Blueprint" style).

  python pipeline/render.py            # render next episode that has no output/ep<id>/ep<id>.mp4
  python pipeline/render.py --id 15    # (re)render a specific episode
Outputs: output/ep<id>/ep<id>.mp4 and output/ep<id>/caption.txt

Signature episode format (see docs/WORKFLOW.md):
  hook -> analogy (real life, drawn) -> code (traced) -> statement (the rule)
  -> quiz ("Your turn, mechanic": predict, 3-2-1, reveal) -> outro (sign-off)
"""
import json, math, os, re, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "output")
TOPICS = os.path.join(ROOT, "content", "topics.json")
W, H, FPS = 1080, 1920, 30
FONTS = "C:/Windows/Fonts/"
# Linux stand-ins when the Windows fonts are not installed (cloud renders)
FONT_FALLBACK = {
    "ariblk.ttf": ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    "arialbd.ttf": ["/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
                    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"],
    # no ligature fonts: beginners must see >= and == exactly as they type them
    "consolab.ttf": ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
                     "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf"],
}
NAVY, NAVY2 = (8, 17, 36), (14, 30, 58)
CYAN, ORANGE, WHITE, MUTED = (46, 197, 255), (255, 138, 31), (240, 246, 255), (130, 152, 185)
GREEN, RED, YELLOW = (60, 220, 120), (255, 80, 80), (255, 205, 60)
COL = {"c": CYAN, "o": ORANGE, "w": WHITE}

# account-specific values (brand, handle, voice): config/account.json, see SETUP.md
ACCOUNT = json.load(open(os.path.join(ROOT, "config", "account.json"), encoding="utf-8"))

# pacing: calm, never rushed
VOICE, SPEED = ACCOUNT.get("voice", "af_heart"), float(ACCOUNT.get("voice_speed", 0.9))
SENTENCE_PAUSE, CLAUSE_PAUSE = .45, .15   # seconds of silence after . ? ! and after , ; (kokoro-onnx)
LEAD, TAIL = .6, 1.3          # silence before / after each spoken line
APPEAR = .7                   # seconds for one element to settle in
STAGGER = .5                  # gap between consecutive elements
TYPE_CPS = 20                 # code typing speed (chars/s)
TR = .8                       # camera move between scenes
COUNTDOWN = 5.0               # thinking time before a reveal (21 Nov: the user asked for 5 s)


def font_path(name):
    for p in [FONTS + name] + FONT_FALLBACK.get(name, []):
        if os.path.exists(p): return p
    raise FileNotFoundError(f"no font for {name}: install it or add a fallback in FONT_FALLBACK")


_FONT_CACHE = {}
def font(name, size):
    k = (name, size)
    if k not in _FONT_CACHE: _FONT_CACHE[k] = ImageFont.truetype(font_path(name), size)
    return _FONT_CACHE[k]
F_HEAD = lambda s: font("ariblk.ttf", s)
F_BODY = lambda s: font("arialbd.ttf", s)
F_CODE = lambda s: font("consolab.ttf", s)


def ease_out(t): t = max(0.0, min(1.0, t)); return 1 - (1 - t) ** 3
def ease_io(t): t = max(0.0, min(1.0, t)); return 4 * t ** 3 if t < .5 else 1 - (-2 * t + 2) ** 3 / 2
def back_out(t):
    t = max(0.0, min(1.0, t)); c = 1.4; return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2


def parse(markup, base=WHITE):
    segs, pos = [], 0
    for m in re.finditer(r"\{(c|o|w):([^}]*)\}", markup):
        if m.start() > pos: segs.append((markup[pos:m.start()], base))
        segs.append((m.group(2), COL[m.group(1)])); pos = m.end()
    if pos < len(markup): segs.append((markup[pos:], base))
    return segs


def rich_width(d, segs, f): return sum(d.textlength(t, font=f) for t, _ in segs)


def fit_size(d, lines, mk, start, maxw):
    s = start
    while s > 30 and max(rich_width(d, parse(l), mk(s)) for l in lines) > maxw: s -= 4
    return s


# ---------- static world ----------
BG_EXTRA = 450


def make_bg():
    h = H + BG_EXTRA
    yy, xx = np.mgrid[0:h, 0:W]
    r = np.sqrt((xx - W / 2) ** 2 + ((yy - h * .42) * .8) ** 2) / (W * .9)
    glow = np.clip(1 - r, 0, 1)[..., None] ** 2
    arr = np.full((h, W, 3), NAVY, float) + glow * (np.array(NAVY2) - np.array(NAVY) + 18)
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img, "RGBA")
    for x in range(0, W, 45): d.line([(x, 0), (x, h)], fill=(46, 197, 255, 14 if x % 225 else 30))
    for y in range(0, h, 45): d.line([(0, y), (W, y)], fill=(46, 197, 255, 14 if y % 225 else 30))
    return img


def make_tape():
    tape = Image.new("RGBA", (W, 26), (0, 0, 0, 0)); td = ImageDraw.Draw(tape)
    for x in range(-40, W + 40, 40):
        td.polygon([(x, 26), (x + 20, 26), (x + 46, 0), (x + 26, 0)], fill=CYAN + (170,))   # header/footer stripes: blue
    return tape


def make_gear(R=260, teeth=12):
    S = R * 2 + 20; g = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    c = S / 2; pts = []
    for i in range(teeth * 4):
        a = i / (teeth * 4) * 2 * math.pi; rr = R if (i % 4) in (1, 2) else R * .82
        pts.append((c + rr * math.cos(a), c + rr * math.sin(a)))
    d.polygon(pts, outline=CYAN + (55,), width=4)
    d.ellipse([c - R * .45, c - R * .45, c + R * .45, c + R * .45], outline=CYAN + (55,), width=4)
    d.ellipse([c - R * .15, c - R * .15, c + R * .15, c + R * .15], outline=ORANGE + (90,), width=4)
    return g


BG, GEAR, TAPE = None, None, None


def base_frame(t, ep, progress, cam):
    off = int(cam) % BG_EXTRA
    img = BG.crop((0, off, W, off + H))
    gr = GEAR.rotate(-t * 8 - cam * .06, resample=Image.BICUBIC)
    img.paste(gr, (W - gr.width // 2 - 40, H - gr.height // 2 - 260), gr)
    # (no header/footer stripes)
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle([60, 110, 520, 170], 30, fill=(46, 197, 255, 28), outline=CYAN + (120,), width=2)
    d.text((88, 124), ACCOUNT["brand_name"].upper(), font=F_BODY(28), fill=CYAN)
    d.text((W - 60, 124), f"EP {ep:02d}", font=F_CODE(32), fill=ORANGE, anchor="ra")
    d.rounded_rectangle([60, H - 330, W - 60, H - 322], 4, fill=(255, 255, 255, 25))
    d.rounded_rectangle([60, H - 330, 60 + (W - 120) * progress, H - 322], 4, fill=CYAN)
    return img


# ---------- helpers ----------
def draw_rich_center(layer, y, markup, f, alpha=1.0, dy=0, cx=W / 2):
    d = ImageDraw.Draw(layer)
    segs = parse(markup)
    maxw = W - 120 if cx == W / 2 else 420
    while rich_width(d, segs, f) > maxw and f.size > 24:   # never let text leave the frame
        f = ImageFont.truetype(f.path, f.size - 2)
    x = cx - rich_width(d, segs, f) / 2
    for t, c in segs:
        d.text((x, y + dy), t, font=f, fill=c + (int(255 * alpha),)); x += d.textlength(t, font=f)


def reveal(local, start, dur=APPEAR):
    p = ease_out((local - start) / dur); return p, (1 - p) * 50


def underline(d, y, local, start, color=CYAN, width=360):
    p = ease_io((local - start) / APPEAR)
    if p > 0: d.rounded_rectangle([W / 2 - width / 2 * p, y, W / 2 + width / 2 * p, y + 6], 3, fill=color)


# ---------- icons (simple line drawings, 1 unit = icon radius) ----------
def icon(d, kind, cx, cy, r, a):
    A = int(255 * a); lw = max(4, int(r * .09))
    def C(c): return c + (A,)
    if kind == "umbrella":
        d.pieslice([cx - r, cy - r * .8, cx + r, cy + r * .8], 180, 360, fill=C(CYAN))
        for k in range(-1, 2): d.ellipse([cx + k * r * .66 - r * .34, cy - r * .12, cx + k * r * .66 + r * .34, cy + r * .12], fill=(8, 17, 36, A))
        d.line([cx, cy, cx, cy + r * .9], fill=C(WHITE), width=lw)
        d.arc([cx - r * .3, cy + r * .7, cx + r * .02, cy + r * 1.05], 0, 180, fill=C(WHITE), width=lw)
        for k in range(3): d.line([cx - r * .9 + k * r * .9, cy - r * 1.3, cx - r * 1.0 + k * r * .9, cy - r * 1.05], fill=C(CYAN), width=lw)
    elif kind == "sun":
        d.ellipse([cx - r * .45, cy - r * .45, cx + r * .45, cy + r * .45], fill=C(ORANGE))
        for k in range(8):
            ang = k * math.pi / 4
            d.line([cx + math.cos(ang) * r * .65, cy + math.sin(ang) * r * .65, cx + math.cos(ang) * r * .95, cy + math.sin(ang) * r * .95], fill=C(ORANGE), width=lw)
    elif kind == "question":
        d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=C(ORANGE), width=lw)
        d.text((cx, cy), "?", font=F_HEAD(int(r * 1.3)), fill=C(ORANGE), anchor="mm")
    elif kind == "box":
        d.polygon([(cx - r, cy - r * .3), (cx, cy - r * .7), (cx + r, cy - r * .3), (cx, cy + r * .1)], outline=C(CYAN), width=lw)
        d.line([cx - r, cy - r * .3, cx - r, cy + r * .6, cx, cy + r, cx + r, cy + r * .6, cx + r, cy - r * .3], fill=C(CYAN), width=lw)
        d.line([cx, cy + r * .1, cx, cy + r], fill=C(CYAN), width=lw)
    elif kind == "scale":
        d.line([cx, cy - r, cx, cy + r * .8], fill=C(WHITE), width=lw); d.line([cx - r * .5, cy + r * .8, cx + r * .5, cy + r * .8], fill=C(WHITE), width=lw)
        d.line([cx - r, cy - r * .7, cx + r, cy - r * .7], fill=C(WHITE), width=lw)
        for sx in (-1, 1):
            d.line([cx + sx * r, cy - r * .7, cx + sx * r * .7, cy, cx + sx * r * 1.3, cy, cx + sx * r, cy - r * .7], fill=C(ORANGE), width=lw)
    elif kind.startswith("light_"):
        on = {"light_red": 0, "light_yellow": 1, "light_green": 2}[kind]
        d.rounded_rectangle([cx - r * .45, cy - r * 1.1, cx + r * .45, cy + r * 1.1], int(r * .25), outline=C(WHITE), width=lw)
        for k, c in enumerate((RED, YELLOW, GREEN)):
            yy = cy - r * .7 + k * r * .7
            d.ellipse([cx - r * .28, yy - r * .28, cx + r * .28, yy + r * .28], fill=(c + (A,)) if k == on else (60, 70, 90, A))
    elif kind == "cup":
        d.polygon([(cx - r * .6, cy - r * .4), (cx + r * .6, cy - r * .4), (cx + r * .45, cy + r * .6), (cx - r * .45, cy + r * .6)], fill=C(WHITE))
        d.arc([cx + r * .35, cy - r * .25, cx + r * .9, cy + r * .3], -90, 90, fill=C(WHITE), width=lw)
        for k in (-1, 0, 1): d.arc([cx + k * r * .3 - r * .12, cy - r * 1.05, cx + k * r * .3 + r * .12, cy - r * .55], 100, 260, fill=C(MUTED), width=max(3, lw // 2))
    elif kind == "check":
        d.line([cx - r * .6, cy, cx - r * .15, cy + r * .45, cx + r * .7, cy - r * .5], fill=C(GREEN), width=lw * 2)
    elif kind == "cross":
        d.line([cx - r * .5, cy - r * .5, cx + r * .5, cy + r * .5], fill=C(RED), width=lw * 2); d.line([cx - r * .5, cy + r * .5, cx + r * .5, cy - r * .5], fill=C(RED), width=lw * 2)


# ---------- scenes (each receives its local time t and the scene dict) ----------
def scene_hook(L, s, t):
    d = ImageDraw.Draw(L)
    sz = fit_size(d, s["title"], F_HEAD, 110, W - 140)
    for i, line in enumerate(s["title"]):
        # line 1 is fully visible on frame 0 (analytics: viewers leave in ~2 s, so the first frame must already say something)
        a, dy = (1.0, 0) if i == 0 else reveal(t, .25 + i * .35)
        draw_rich_center(L, 680 + i * (sz + 22), line, F_HEAD(sz), a, dy)
    y = 680 + len(s["title"]) * (sz + 22) + 34
    underline(d, y, t, .3 + len(s["title"]) * STAGGER)
    a, dy = reveal(t, .6 + len(s["title"]) * STAGGER); draw_rich_center(L, y + 54, s["sub"], F_BODY(46), a, dy)


def scene_analogy(L, s, t):
    """Real-life picture: a road that splits into N choices, each ending in an icon + label."""
    d = ImageDraw.Draw(L, "RGBA")
    a, dy = reveal(t, .2); draw_rich_center(L, 270, "{o:REAL LIFE}", F_BODY(40), a, dy)
    sz = fit_size(d, [s["title"]], F_HEAD, 76, W - 160)
    a, dy = reveal(t, .5); draw_rich_center(L, 330, s["title"], F_HEAD(sz), a, dy)
    # trunk of the road
    root, fork = (W / 2, 1480), (W / 2, 1060)
    p = ease_io((t - 1.0) / 1.0)
    if p > 0:
        d.line([root, (W / 2, root[1] - (root[1] - fork[1]) * p)], fill=(255, 255, 255, 60), width=54)
        d.line([root, (W / 2, root[1] - (root[1] - fork[1]) * p)], fill=WHITE + (160,), width=4)
    if p >= 1: icon(d, s.get("fork_icon", "question"), fork[0], fork[1] + 40, 52, ease_out((t - 2.0) / APPEAR))
    n = len(s["items"]); margin = 270 if n == 2 else 200
    xs = [W / 2] if n == 1 else [margin + k * (W - 2 * margin) / (n - 1) for k in range(n)]
    for k, (it, x) in enumerate(zip(s["items"], xs)):
        st = 2.2 + k * float(s.get("item_gap", 1.6))
        q = ease_io((t - st) / .8)
        if q <= 0: continue
        end = (x, 790)   # road tip sits under the icon; label goes above the icon
        mid = (fork[0] + (end[0] - fork[0]) * q, fork[1] + (end[1] - fork[1]) * q)
        d.line([fork, mid], fill=(255, 255, 255, 60), width=46); d.line([fork, mid], fill=WHITE + (160,), width=4)
        ia = ease_out((t - st - .6) / APPEAR); sc = back_out((t - st - .6) / APPEAR)
        if ia > 0:
            d.ellipse([x - 95, 590, x + 95, 780], fill=(8, 17, 36, int(230 * ia)), outline=WHITE + (int(60 * ia),), width=2)
            icon(d, it["icon"], x, 690, 62 * max(.01, sc), ia)
            f = F_BODY(38 if n < 3 else 32); lines = it["label"].split("\n")
            for j, ln in enumerate(lines):
                draw_rich_center(L, 560 - (len(lines) - j) * 46, ln, f, ia, 0, cx=x)


def draw_code_card(L, s, t, a, dy, typed, active, run_p, y0=480):
    d = ImageDraw.Draw(L, "RGBA")
    x0, x1 = 80, W - 80; y0 += dy
    fc = F_CODE(50); lh = 78
    y1 = y0 + 110 + lh * len(s["lines"]) + 30
    d.rounded_rectangle([x0, y0, x1, y1], 28, fill=(4, 10, 22, int(235 * a)), outline=CYAN + (int(110 * a),), width=3)
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        d.ellipse([x0 + 34 + i * 40, y0 + 34, x0 + 58 + i * 40, y0 + 58], fill=c + (int(255 * a),))
    d.text((x1 - 34, y0 + 30), s.get("label", "main.py"), font=F_CODE(30), fill=MUTED + (int(255 * a),), anchor="ra")
    total = sum(len(l) for l in s["lines"]); count = 0
    for i, line in enumerate(s["lines"]):
        ly = y0 + 110 + i * lh
        show = line if typed is None else line[:max(0, min(len(line), typed - count))]
        is_act = i in active; dim = 1.0
        if run_p > 0:
            dim = 1.0 if is_act else 1 - .65 * run_p
            if is_act and line.strip():
                d.rounded_rectangle([x0 + 14, ly - 10, x1 - 14, ly + lh - 18], 12, fill=CYAN + (int(40 * run_p),))
                d.polygon([(x0 + 26, ly + 10), (x0 + 26, ly + 46), (x0 + 54, ly + 28)], fill=ORANGE + (int(255 * run_p),))
        x = x0 + 70
        # keywords are coloured only in code: never inside "strings" or after a # comment
        code_part, hsh, comment = show.partition("#")
        toks = []
        for k, part in enumerate(re.split(r'("[^"]*"?)', code_part)):
            toks += [(part, True)] if k % 2 else [(x, False) for x in re.split(r"(\bdef\b|\breturn\b|\bif\b|\belif\b|\belse\b|\bfor\b|\bin\b|\bwhile\b|\bbreak\b|\bcontinue\b|\band\b|\bor\b|\bnot\b|\bTrue\b|\bFalse\b|==|\(\))", part)]
        if hsh: toks.append((hsh + comment, True))
        for tok, plain in toks:
            if not tok: continue
            c = WHITE if plain else ORANGE if tok in ("def", "return", "if", "elif", "else", "for", "in", "while", "break", "continue", "and", "or", "not", "==") else CYAN if tok in ("True", "False", "()") else WHITE
            d.text((x, ly), tok, font=fc, fill=c + (int(255 * a * dim),)); x += d.textlength(tok, font=fc)
        if typed is not None and typed < total and count <= typed <= count + len(line) and int(t * 2.5) % 2 == 0:
            d.rectangle([x + 4, ly + 4, x + 30, ly + 54], fill=CYAN + (200,))
        count += len(line)
    return y1


def beat(s, t):
    """Index of the narration beat playing at time t (-1 before the first); see "beats" in make_vo."""
    return sum(1 for b in s.get("_beat_at", []) if t >= b) - 1


def scene_code(L, s, t):
    if s.get("beats"):
        # explained line by line: each beat lights its lines and shows its caption under the card
        a, dy = reveal(t, 0); k = beat(s, t)
        b = s["beats"][k] if k >= 0 else s.get("first", {})      # "first": what shows during the scene's own vo
        run_p = ease_out((t - (s["_beat_at"][k] if k >= 0 else .3)) / .4) if b.get("lines") else 0
        y1 = draw_code_card(L, s, t, a, dy, None, b.get("lines", []), run_p)
        if b.get("text"):
            aa, ddy = reveal(t, s["_beat_at"][k] if k >= 0 else .3, .4); draw_rich_center(L, y1 + 80, b["text"], F_HEAD(54), aa, ddy)
        elif s.get("note"): draw_rich_center(L, y1 + 80, s["note"], F_BODY(46), a, dy)
        return
    a, dy = reveal(t, 0)
    total = sum(len(l) for l in s["lines"])
    # "instant": the viewer has already seen this code, so don't type it out again
    typed = None if s.get("instant") else int(max(0, t - .6) * TYPE_CPS)
    run_start = s.get("_run_at", .6 + total / TYPE_CPS + .6)
    run_p = ease_out((t - run_start) / APPEAR)
    y1 = draw_code_card(L, s, t, a, dy, typed, s["active"], run_p)
    aa, ddy = reveal(t, run_start + .8); draw_rich_center(L, y1 + 70, s["note"], F_BODY(46), aa, ddy)


def scene_eval(L, s, t):
    """Steps shown one by one under a pill label (\"kicker\", default UNDER THE HOOD)."""
    d = ImageDraw.Draw(L, "RGBA")
    a, dy = reveal(t, .1)
    bw = 520; d.rounded_rectangle([W / 2 - bw / 2, 330 + dy, W / 2 + bw / 2, 410 + dy], 40, outline=CYAN + (int(255 * a),), width=3, fill=(46, 197, 255, int(30 * a)))
    d.text((W / 2, 370 + dy), s.get("kicker", "UNDER THE HOOD"), font=F_HEAD(40), fill=CYAN + (int(255 * a),), anchor="mm")
    n = len(s["steps"]); gap = float(s.get("step_gap", 1.8)); y = 520
    fc = F_CODE(fit_size(d, s["steps"], F_CODE, 60, W - 200))
    for i, st in enumerate(s["steps"]):
        t0 = .8 + i * gap; p, ddy = reveal(t, t0)
        if p <= 0: break
        last = i == n - 1
        box = [100, y - 20 + ddy, W - 100, y + 90 + ddy]
        d.rounded_rectangle(box, 20, fill=(4, 10, 22, int(230 * p)), outline=(ORANGE if last else CYAN) + (int((230 if last else 90) * p),), width=4 if last else 2)
        x = W / 2 - d.textlength(st, font=fc) / 2
        for tok in re.split(r"(\bif\b|\belif\b|\belse\b|\band\b|\bor\b|\bnot\b|\bTrue\b|\bFalse\b|==|bool)", st):
            if not tok: continue
            c = ORANGE if tok in ("if", "elif", "else", "and", "or", "not", "==") else CYAN if tok in ("True", "False", "bool") else WHITE
            d.text((x, y + ddy), tok, font=fc, fill=c + (int(255 * p),)); x += d.textlength(tok, font=fc)
        if not last:
            q = ease_out((t - t0 - gap * .6) / .5)
            if q > 0: d.text((W / 2, y + 140), "↓", font=F_BODY(64), fill=MUTED + (int(255 * q),), anchor="mm")
        y += 200
    aa, ddy = reveal(t, .8 + n * gap); draw_rich_center(L, y + 10, s["note"], F_BODY(46), aa, ddy)


def scene_statement(L, s, t):
    d = ImageDraw.Draw(L)
    sz = fit_size(d, s["title"], F_HEAD, 120, W - 140)
    y0 = 640
    for i, line in enumerate(s["title"]):
        st = .2 + i * STAGGER; a, dy = reveal(t, st)
        pop = 1 + .06 * max(0, 1 - (t - st) / .5) if (t > st and i == 0) else 1
        draw_rich_center(L, y0 + i * (sz + 26), line, F_HEAD(int(sz * pop)), a, dy)
    y = y0 + len(s["title"]) * (sz + 26) + 30
    underline(d, y, t, .3 + len(s["title"]) * STAGGER, ORANGE)
    a, dy = reveal(t, .7 + len(s["title"]) * STAGGER); draw_rich_center(L, y + 54, s["sub"], F_BODY(48), a, dy)


def scene_compare(L, s, t):
    d = ImageDraw.Draw(L, "RGBA")
    opening = s.get("open", False)     # an opening comparison is fully visible on frame 0
    if s.get("kicker"):
        a, dy = (1.0, 0) if opening else reveal(t, .1)
        draw_rich_center(L, 470, "{o:" + s["kicker"] + "}", F_HEAD(44), a, dy)
    for k, (side, x0) in enumerate([(s["left"], 80), (s["right"], 560)]):
        p = 1.0 if opening else ease_out((t - .2 - k * 1.2) / APPEAR)
        if p <= 0: continue
        c = COL[side["color"]]; y0 = 640 + (1 - p) * 60
        d.rounded_rectangle([x0, y0, x0 + 440, y0 + 420], 30, fill=c + (int(30 * p),), outline=c + (int(220 * p),), width=4)
        hs = fit_size(d, [side["head"]], F_HEAD, 84, 400)       # long words (CONTINUE) shrink to fit the card
        d.text((x0 + 220, y0 + 110), side["head"], font=F_HEAD(hs), fill=c + (int(255 * p),), anchor="mm")
        d.text((x0 + 220, y0 + 215), "↓", font=F_BODY(70), fill=WHITE + (int(200 * p),), anchor="mm")
        d.text((x0 + 220, y0 + 320), side["body"], font=F_BODY(40), fill=WHITE + (int(255 * p),), anchor="mm")
    a, dy = (1.0, 0) if opening else reveal(t, 2.8)
    draw_rich_center(L, 1140, s["sub"], F_HEAD(56), a, dy)


def scene_quiz(L, s, t):
    """Signature segment: 'YOUR TURN, MECHANIC'. Show code, count down, reveal what runs."""
    d = ImageDraw.Draw(L, "RGBA")
    # "open": the reel starts on this puzzle, so the code is fully visible on frame 0 (no fade-in)
    opening = s.get("open", False)
    a, dy = (1.0, 0) if opening else reveal(t, 0)
    # badge (an opening puzzle names the concept here, e.g. "AND: WHAT PRINTS?")
    badge = s.get("badge", "YOUR TURN, MECHANIC")
    bw = max(560, d.textlength(badge, font=F_HEAD(40)) + 90); d.rounded_rectangle([W / 2 - bw / 2, 330 + dy, W / 2 + bw / 2, 410 + dy], 40, fill=ORANGE + (int(255 * a),))
    d.text((W / 2, 370 + dy), badge, font=F_HEAD(40), fill=NAVY + (int(255 * a),), anchor="mm")
    rev = s["_reveal_at"]
    run_p = ease_out((t - rev) / APPEAR)
    y1 = draw_code_card(L, s, t, a, dy, None, s["active"], run_p)
    cd_start = rev - COUNTDOWN
    if cd_start <= t < rev:
        k = t - cd_start; num = int(COUNTDOWN) - int(k); frac = k - int(k)
        sc = 1.25 - .25 * ease_out(frac / .4)
        ring = ease_io(frac)
        cy = y1 + 170
        d.ellipse([W / 2 - 90, cy - 90, W / 2 + 90, cy + 90], outline=(255, 255, 255, 40), width=10)
        d.arc([W / 2 - 90, cy - 90, W / 2 + 90, cy + 90], -90, -90 + 360 * ring, fill=ORANGE, width=10)
        d.text((W / 2, cy), str(num), font=F_HEAD(int(110 * sc)), fill=WHITE, anchor="mm")
    elif t < cd_start:
        aa, ddy = (1.0, 0) if opening else reveal(t, .8)
        draw_rich_center(L, y1 + 70, s["question"], F_BODY(48), aa, ddy)
    else:
        aa, ddy = reveal(t, rev + .5); draw_rich_center(L, y1 + 70, s["answer"], F_BODY(48), aa, ddy)
        icon(d, "check", W / 2, y1 + 220, 60 * back_out((t - rev - .3) / APPEAR), ease_out((t - rev - .3) / APPEAR))


def scene_outro(L, s, t):
    d = ImageDraw.Draw(L, "RGBA")
    a, dy = reveal(t, .2); draw_rich_center(L, 560, "THAT'S THE {c:WHY}.", F_HEAD(96), a, dy)
    sub = s.get("rule")
    if sub: a, dy = reveal(t, .8); draw_rich_center(L, 690, sub, F_BODY(46), a, dy)
    p = ease_out((t - 1.5) / APPEAR)
    if p > 0:
        sc = .85 + .15 * back_out((t - 1.5) / APPEAR) + .02 * math.sin(max(0, t - 2.2) * 3)
        bw, bh = 640 * sc, 120 * sc
        d.rounded_rectangle([W / 2 - bw / 2, 900 - bh / 2, W / 2 + bw / 2, 900 + bh / 2], 60, fill=ORANGE + (int(255 * p),))
        d.text((W / 2, 900), "FOLLOW  +", font=F_HEAD(int(56 * sc)), fill=NAVY + (int(255 * p),), anchor="mm")
    a, dy = reveal(t, 2.0); draw_rich_center(L, 1020, ACCOUNT["handle"], F_BODY(46), a, dy)
    a, dy = reveal(t, 2.6); draw_rich_center(L, 1130, s["next"], F_BODY(40), a * .85, dy)


def scene_chars(L, s, t):
    """Characters as beads threaded on a string, appearing one by one; optional index numbers below.
    fields: kicker (small label above), title, chars (string), index (bool), item_gap, note"""
    d = ImageDraw.Draw(L, "RGBA")
    if s.get("kicker"): a, dy = reveal(t, .2); draw_rich_center(L, 270, s["kicker"], F_BODY(40), a, dy)
    sz = fit_size(d, [s["title"]], F_HEAD, 76, W - 160)
    a, dy = reveal(t, .4); draw_rich_center(L, 330, s["title"], F_HEAD(sz), a, dy)
    chars = list(s["chars"]); n = len(chars); gap = float(s.get("item_gap", .5))
    r = min(80, (W - 200) / (2.3 * n)); step = 2.3 * r; x0 = W / 2 - step * (n - 1) / 2; cy = 820
    # the string: draws from left to right first
    p = ease_io((t - .8) / 1.0)
    if p > 0:
        xa, xb = x0 - r * 1.6, x0 + step * (n - 1) + r * 1.6
        d.line([(xa, cy), (xa + (xb - xa) * p, cy)], fill=MUTED + (200,), width=6)
    for i, ch in enumerate(chars):
        st = 1.6 + i * gap; q = ease_out((t - st) / APPEAR)
        if q <= 0: continue
        x = x0 + i * step; y = cy - (1 - back_out((t - st) / APPEAR)) * 120
        d.ellipse([x - r, y - r, x + r, y + r], fill=(10, 40, 70, int(255 * q)), outline=CYAN + (int(255 * q),), width=5)
        d.text((x, y), ch, font=F_HEAD(int(r * 1.05)), fill=WHITE + (int(255 * q),), anchor="mm")
        if s.get("index"):
            ia = ease_out((t - st - .3) / APPEAR)
            d.text((x, cy + r + 60), str(i), font=F_CODE(int(r * .8)), fill=ORANGE + (int(255 * ia),), anchor="mm")
    if s.get("index"):
        ia = ease_out((t - 1.6 - n * gap - .3) / APPEAR)
        d.text((x0 - r * 1.2, cy + r + 60), "index", font=F_CODE(30), fill=MUTED + (int(255 * ia),), anchor="rm")
    if s.get("note"):
        a, dy = reveal(t, 1.6 + n * gap + .4); draw_rich_center(L, 1120, s["note"], F_BODY(46), a, dy)


def scene_ask(L, s, t):
    """Opening question anyone can answer (real life, same numbers as the code that follows).
    Frame 0 already shows the concept label, the question and both choices; then a 3-2-1 countdown
    with "Comment A or B", then the reveal. fields: kicker, question [lines], options [A, B],
    correct (0 or 1), answer, vo, vo_answer."""
    d = ImageDraw.Draw(L, "RGBA")
    rev = s["_reveal_at"]; cd_start = rev - COUNTDOWN
    draw_rich_center(L, 300, s["kicker"], F_HEAD(64))
    sz = fit_size(d, s["question"], F_HEAD, 80, W - 160)
    y = 450
    for line in s["question"]:
        draw_rich_center(L, y, line, F_HEAD(sz)); y += sz + 20
    y += 50
    done = ease_out((t - rev) / APPEAR)
    for i, opt in enumerate(s["options"]):
        top = y + i * 170; ok = i == s["correct"]
        dim = 1 - .6 * done if not ok else 1.0
        edge = (GREEN if ok else MUTED) if done > 0 else CYAN
        d.rounded_rectangle([110, top, W - 110, top + 135], 30, fill=(4, 10, 22, 230),
                            outline=edge + (int(255 * dim),), width=5 if (ok and done > 0) else 3)
        d.ellipse([140, top + 22, 230, top + 112], fill=(ORANGE if i == 0 else CYAN) + (int(255 * dim),))
        d.text((185, top + 67), "AB"[i], font=F_HEAD(54), fill=NAVY + (int(255 * dim),), anchor="mm")
        d.text((270, top + 67), opt, font=F_BODY(54), fill=WHITE + (int(255 * dim),), anchor="lm")
        if ok and done > 0: icon(d, "check", W - 190, top + 67, 40 * back_out((t - rev) / APPEAR), done)
    yb = y + 2 * 170 + 60
    if cd_start <= t < rev:
        k = t - cd_start; num = int(COUNTDOWN) - int(k); frac = k - int(k)
        sc = 1.25 - .25 * ease_out(frac / .4); cy = yb + 90
        d.ellipse([W / 2 - 80, cy - 80, W / 2 + 80, cy + 80], outline=(255, 255, 255, 40), width=10)
        d.arc([W / 2 - 80, cy - 80, W / 2 + 80, cy + 80], -90, -90 + 360 * ease_io(frac), fill=ORANGE, width=10)
        d.text((W / 2, cy), str(num), font=F_HEAD(int(100 * sc)), fill=WHITE, anchor="mm")
        draw_rich_center(L, cy + 150, "Comment {o:A} or {c:B}", F_BODY(48))
    elif t < cd_start:
        draw_rich_center(L, yb + 40, "Comment {o:A} or {c:B}", F_BODY(48))
    else:
        a, dy = reveal(t, rev + .3); draw_rich_center(L, yb + 40, s["answer"], F_BODY(50), a, dy)


def scene_run(L, s, t):
    """Code that runs on screen: the code card, then an OUTPUT panel where lines appear as the code
    produces them. Optional: kicker (label above), question + countdown before it runs, meter (a bar
    whose value follows the number in each output line), forever (output keeps coming and scrolls),
    stamp (big label once output stops), note (line under everything at the end).
    "open": fully visible on frame 0."""
    d = ImageDraw.Draw(L, "RGBA")
    opening = s.get("open", False)
    a, dy = (1.0, 0) if opening else reveal(t, 0)
    if s.get("kicker"): draw_rich_center(L, 300 + dy, s["kicker"], F_HEAD(60), a)
    run_at = s["_run_at"]; gap = float(s.get("out_gap", .7)); outs = s["output"]
    run_p = ease_out((t - run_at) / APPEAR)
    y1 = draw_code_card(L, s, t, a, dy, None, s.get("active", []), run_p, y0=390)
    # countdown / question before the code runs
    if s.get("countdown") and run_at - COUNTDOWN <= t < run_at:
        k = t - (run_at - COUNTDOWN); num = int(COUNTDOWN) - int(k); frac = k - int(k); cy = y1 + 150
        d.ellipse([W / 2 - 80, cy - 80, W / 2 + 80, cy + 80], outline=(255, 255, 255, 40), width=10)
        d.arc([W / 2 - 80, cy - 80, W / 2 + 80, cy + 80], -90, -90 + 360 * ease_io(frac), fill=ORANGE, width=10)
        d.text((W / 2, cy), str(num), font=F_HEAD(int(100 * (1.25 - .25 * ease_out(frac / .4)))), fill=WHITE, anchor="mm")
        return
    if t < run_at:
        if s.get("question"): draw_rich_center(L, y1 + 80, s["question"], F_BODY(52), a, dy)
        return
    # how many output lines have appeared
    k = int((t - run_at) / gap) + 1
    n = k if s.get("forever") else min(len(outs), k)
    shown = [outs[i % len(outs)] for i in range(n)]
    rows = int(s.get("rows", 4)); vis = shown[-rows:]
    ty = y1 + 40; th = 80 + rows * 64
    d.rounded_rectangle([80, ty, W - 80, ty + th], 24, fill=(2, 6, 14, 240), outline=(60, 220, 120, 120), width=3)
    d.text((110, ty + 22), "OUTPUT", font=F_CODE(28), fill=MUTED + (255,))
    for i, line in enumerate(vis):
        fresh = i == len(vis) - 1 and (t - run_at) % gap < .25
        d.text((110, ty + 70 + i * 64), line, font=F_CODE(46), fill=(GREEN if fresh else WHITE) + (255,))
    yb = ty + th + 40
    m = s.get("meter")
    if m:
        nums = [int(x) for x in re.findall(r"-?\d+", shown[-1])] if shown else []
        val = nums[-1] if nums else m.get("start", 0)
        frac = max(0, min(1, (val - m.get("min", 0)) / (m["max"] - m.get("min", 0))))
        d.rounded_rectangle([120, yb, W - 220, yb + 90], 22, outline=WHITE + (200,), width=5)
        d.rectangle([W - 220, yb + 28, W - 196, yb + 62], fill=WHITE + (200,))
        col = GREEN if frac >= 1 else ORANGE if frac < .3 else CYAN
        if frac > 0: d.rounded_rectangle([132, yb + 12, 132 + (W - 364) * frac, yb + 78], 14, fill=col + (230,))
        d.text((W / 2 - 50, yb + 45), f"{val}{m.get('unit', '')}", font=F_HEAD(52), fill=NAVY + (255,) if frac > .55 else WHITE + (255,), anchor="mm")
        yb += 130
    done_at = run_at + gap * len(outs)
    if s.get("stamp") and (s.get("forever") and t > run_at + gap * (len(outs) + 1) or not s.get("forever") and t > done_at):
        st0 = run_at + gap * ((len(outs) + 1) if s.get("forever") else len(outs))
        pa = ease_out((t - st0) / .35); sc = 1.3 - .3 * back_out((t - st0) / .5)
        draw_rich_center(L, yb + 30, s["stamp"], F_HEAD(int(64 * sc)), pa)
        yb += 110
    if s.get("note") and t > done_at + .6:
        aa, ddy = reveal(t, done_at + .6); draw_rich_center(L, yb + 20, s["note"], F_BODY(46), aa, ddy)


def scene_card(L, s, t):
    """REAL LIFE: a written card (a recipe), copied many times or used many times. State comes from
    the scene fields, then each narration beat in "beats" can change it: copies (cards shown),
    wrong (mark the line s["wrong"] as a mistake), fix (replace it with s["fix_to"]), uses (cups
    under a single card), note (line at the bottom). "open": the first card is there on frame 0."""
    d = ImageDraw.Draw(L, "RGBA")
    keys = ("copies", "wrong_on", "fixed", "uses", "note", "fill", "labels")
    st = {"copies": s.get("copies", 1), "wrong_on": s.get("wrong_on", False), "fixed": False, "uses": s.get("uses", 0), "note": s.get("note0", ""),
          "fill": s.get("fill", ""), "labels": s.get("labels", [])}
    since = {k: 0.0 for k in keys}; prev = dict(st)
    starts = [0.0] + list(s.get("_beat_at", []))
    hist = [(0.0, dict(st))]
    for b0, b in zip(starts[1:], s.get("beats", [])):
        nst = dict(hist[-1][1])
        for k in keys:
            if k in b: nst[k] = b[k]
        hist.append((b0, nst))
    cur_t, cur = max((h for h in hist if h[0] <= t), key=lambda h: h[0])
    def first_time(pred):            # when a condition first became true (for animations)
        for h0, h in hist:
            if pred(h): return h0
        return None
    opening = s.get("open", False)
    if s.get("kicker"):
        a, dy = (1.0, 0) if opening else reveal(t, .1)
        draw_rich_center(L, 290, s["kicker"], F_HEAD(58), a, dy)
    lines = s["lines"]; wi = s.get("wrong")
    PAPER = (250, 244, 228)
    def tint(c, k):                  # paper mixed with a colour (drawing with alpha would cut through the card)
        return tuple(int(PAPER[j] * (1 - k) + c[j] * k) for j in range(3))
    def card(x0, y0, w, h, sc, alpha):
        if alpha <= 0: return
        A = lambda v: int(v * alpha)
        d.rounded_rectangle([x0, y0, x0 + w, y0 + h], int(26 * sc), fill=PAPER + (A(255),), outline=ORANGE + (A(255),), width=max(3, int(5 * sc)))
        d.text((x0 + 30 * sc, y0 + 24 * sc), s["title"], font=F_HEAD(int(54 * sc)), fill=(170, 80, 10, A(255)))
        fl = F_BODY(int(48 * sc)); lh = 66 * sc
        for i, ln in enumerate(lines):
            ly = y0 + 100 * sc + i * lh; col = (30, 40, 60)
            if i == wi and cur["fixed"]:
                ft = first_time(lambda h: h["fixed"]); q = ease_out((t - ft) / .5)
                ln = s["fix_to"]; col = (20, 140, 70)
                d.rounded_rectangle([x0 + 16 * sc, ly - 6 * sc, x0 + w - 16 * sc, ly + lh - 8 * sc], int(10 * sc), fill=tint(GREEN, .35 * q) + (A(255),))
            elif i == wi and cur["wrong_on"]:
                ft = first_time(lambda h: h["wrong_on"]); q = ease_out((t - ft) / .4)
                col = (200, 30, 30)
                d.rounded_rectangle([x0 + 16 * sc, ly - 6 * sc, x0 + w - 16 * sc, ly + lh - 8 * sc], int(10 * sc), fill=tint(RED, .3 * q) + (A(255),))
                icon(d, "cross", x0 + w - 50 * sc, ly + 26 * sc, 34 * sc * max(.01, back_out((t - ft) / .4)), alpha * q)
            d.text((x0 + 34 * sc, ly), ln, font=fl, fill=col + (A(255),))
        if s.get("field"):
            # a form box: "Size: [ Large ]"; empty, filled, or marked wrong when left empty
            fy = y0 + 100 * sc + len(lines) * lh + 10 * sc
            d.text((x0 + 34 * sc, fy + 8 * sc), s["field"], font=fl, fill=(30, 40, 60, A(255)))
            bx = x0 + 34 * sc + d.textlength(s["field"], font=fl) + 20 * sc
            bad = cur["wrong_on"] and not cur["fill"]
            edge = RED if bad else CYAN
            d.rounded_rectangle([bx, fy - 4 * sc, x0 + w - 40 * sc, fy + 76 * sc], int(12 * sc), fill=(tint(RED, .2) if bad else (255, 255, 255)) + (A(255),), outline=edge + (A(255),), width=max(3, int(5 * sc)))
            if cur["fill"]:
                ft = first_time(lambda h: h["fill"] == cur["fill"]); q = ease_out((t - ft) / .4)
                d.text((bx + 24 * sc, fy + 4 * sc), cur["fill"], font=F_HEAD(int(52 * sc)), fill=(20, 110, 170, A(255 * q)))
            elif bad:
                icon(d, "cross", x0 + w - 90 * sc, fy + 36 * sc, 30 * sc, alpha)
    n = cur["copies"]
    if n > 1:
        # a grid of small copies: 2 per row, the odd one centred
        w, h, sc = 450, 310, .74
        for i in range(n):
            t_in = first_time(lambda hh: hh["copies"] > i) or 0.0
            appear = t_in + max(0, i - 1) * .35 if t_in > 0 else 0
            q = 1.0 if (opening and i == 0) else ease_out((t - appear) / .45)
            row, col = divmod(i, 2)
            x0 = (W - w) / 2 if (i == n - 1 and n % 2 == 1) else (70 if col == 0 else W - 70 - w)
            card(x0, 400 + row * 335 + (1 - q) * 40, w, h, sc, q)
    else:
        # the card is as tall as what's written on it (a form with one box stays short)
        w, sc = 700, 1.0
        h = 100 + len(lines) * 66 + (100 if s.get("field") else 0) + 50
        q = 1.0 if opening else ease_out((t - .2) / APPEAR)
        pr = s.get("press")       # {"at": s, "button": "COLA", "after": [lines once pressed]}: a hand presses a button
        if s.get("bulb"):
            # picture only (no text card): a big bulb that lights when the hand presses the switch
            on = t >= pr["at"]; cx, cy = W / 2, 760
            if on:
                g = ease_out((t - pr["at"]) / .5)
                for r, a in ((330, 30), (260, 50), (200, 70)):
                    d.ellipse([cx - r * g, cy - r * g, cx + r * g, cy + r * g], fill=YELLOW + (a,))
            col = YELLOW if on else (70, 80, 100)
            d.ellipse([cx - 150, cy - 170, cx + 150, cy + 130], fill=col + (255,), outline=WHITE + (200,), width=6)
            d.rounded_rectangle([cx - 70, cy + 110, cx + 70, cy + 210], 14, fill=(170, 180, 195, 255))
            for k in range(3): d.line([cx - 70, cy + 135 + k * 25, cx + 70, cy + 135 + k * 25], fill=(110, 120, 135, 255), width=5)
            if not on: d.text((cx, cy - 20), "OFF", font=F_HEAD(60), fill=(150, 160, 180, 255), anchor="mm")
            bx0, by0, bx1, by1 = cx - 110, 1080, cx + 110, 1180
            d.rounded_rectangle([bx0 - 30, by0 - 30, bx1 + 30, by1 + 30], 30, fill=(235, 235, 240, 255), outline=MUTED + (255,), width=4)
            d.rounded_rectangle([bx0, by0, bx1, by1], 22, fill=(ORANGE if on else (200, 110, 40)) + (255,), outline=(120, 50, 0, 255), width=4)
            d.text((cx, (by0 + by1) / 2), pr["button"], font=F_HEAD(48), fill=WHITE + (255,), anchor="mm")
            tx, ty = cx, (by0 + by1) / 2 + 10; sxh, syh = cx + 380, 1500
            if t < pr["at"]:
                k = ease_io(min(1, (t + .3) / (pr["at"] + .3))); hx, hy = sxh + (tx - sxh) * k, syh + (ty - syh) * k
            else:                     # after the press the hand leaves the frame completely
                k = ease_io((t - pr["at"] - .5) / 1.0); hx, hy = tx + (W + 250 - tx) * k, ty + (1900 - ty) * k
            dip = 10 if pr["at"] <= t < pr["at"] + .35 else 0
            skin, edge = (245, 205, 170, 255), (150, 100, 70, 255)
            d.rounded_rectangle([hx - 22, hy + dip, hx + 22, hy + 120 + dip], 20, fill=skin, outline=edge, width=3)
            d.rounded_rectangle([hx - 30, hy + 90 + dip, hx + 110, hy + 230 + dip], 40, fill=skin, outline=edge, width=3)
            d.rounded_rectangle([hx - 10, hy + 220 + dip, hx + 100, hy + 330 + dip], 20, fill=(46, 120, 200, 255))
            if cur["note"]:
                nt = first_time(lambda hh: hh["note"] == cur["note"]); a, dy = reveal(t, nt, .5)
                draw_rich_center(L, 1300, cur["note"], F_HEAD(54), a, dy)
            return
        if pr and t >= pr["at"]: lines = pr.get("after", lines)
        # "shake": the machine rattles after the press (or from frame one) for a few seconds
        t0s = pr["at"] if pr else 0
        sx = 12 * math.sin(t * 38) * max(0, 1 - (t - t0s) / float(s["shake"])) if s.get("shake") and t >= t0s else 0
        x0c = (W - w) / 2 + sx
        card(x0c, 420 + (1 - q) * 40, w, h, sc, q)
        card_bottom = 420 + h
        wp = s.get("wipe")       # {"at": s, "dur": s, "after": [lines]}: an eraser sweeps the card clean
        if wp:
            dur = float(wp.get("dur", 1.2)); p = (t - wp["at"]) / dur
            ytop = 420 + 95; ybot = card_bottom - 18
            if p >= 1:
                d.rectangle([x0c + 16, ytop, x0c + w - 16, ybot], fill=PAPER + (255,))
                for i, ln in enumerate(wp["after"]):
                    d.text((x0c + 34, 420 + 100 + i * 66), ln, font=F_BODY(48), fill=(130, 130, 140, 255))
            elif p > 0:
                ex = x0c + 10 + (w - 20) * ease_io(p)
                if ex > x0c + 16: d.rectangle([x0c + 16, ytop, ex, ybot], fill=PAPER + (255,))
                ey = (ytop + ybot) / 2 + 18 * math.sin(p * 18)       # scrubbing up and down
                d.rounded_rectangle([ex - 60, ey - 55, ex + 60, ey + 55], 16, fill=(40, 70, 130, 255))
                d.rounded_rectangle([ex - 60, ey + 25, ex + 60, ey + 55], 10, fill=(220, 220, 225, 255))
        if pr:
            bx0, by0, bx1, by1 = x0c + w - 220, 508, x0c + w - 30, 590
            lit = t >= pr["at"]
            d.rounded_rectangle([bx0, by0, bx1, by1], 22, fill=(ORANGE if lit else (230, 120, 40)) + (255,), outline=(120, 50, 0, 255), width=4)
            d.text(((bx0 + bx1) / 2, (by0 + by1) / 2), pr["button"], font=F_HEAD(40), fill=WHITE + (255,), anchor="mm")
            # the hand: comes in from the bottom right, presses, then pulls back a little
            tx, ty = (bx0 + bx1) / 2, (by0 + by1) / 2 + 10
            sxh, syh = W + 120, 1250
            if t < pr["at"]: k = ease_io(t / pr["at"])
            else: k = 1 - ease_io((t - pr["at"] - .25) / .5)     # then leaves the frame quickly
            hx, hy = sxh + (tx - sxh) * k, syh + (ty - syh) * k
            dip = 10 if pr["at"] <= t < pr["at"] + .35 else 0
            skin, edge = (245, 205, 170, 255), (150, 100, 70, 255)
            d.rounded_rectangle([hx - 22, hy + dip, hx + 22, hy + 120 + dip], 20, fill=skin, outline=edge, width=3)       # finger
            d.rounded_rectangle([hx - 30, hy + 90 + dip, hx + 110, hy + 230 + dip], 40, fill=skin, outline=edge, width=3)  # palm
            d.rounded_rectangle([hx - 10, hy + 220 + dip, hx + 100, hy + 330 + dip], 20, fill=(46, 120, 200, 255))        # sleeve
            if lit and t < pr["at"] + .6:
                r = 40 + 120 * (t - pr["at"]); a = int(200 * (1 - (t - pr["at"]) / .6))
                d.ellipse([tx - r, ty - 10 - r, tx + r, ty - 10 + r], outline=WHITE + (a,), width=5)
        u = cur["uses"]
        if u:
            t_u = first_time(lambda hh: hh["uses"] > 0)
            xs = [W / 2 + (k - (u - 1) / 2) * 180 for k in range(u)]
            for k, x in enumerate(xs):
                st0 = t_u + k * .35; p = ease_out((t - st0) / .45)
                if p <= 0: continue
                d.line([(W / 2, card_bottom + 20), (x, card_bottom + 20 + 140 * p)], fill=WHITE + (int(70 * p),), width=4)
                labs = cur["labels"]; size = {"Small": .75, "Large": 1.2}.get(labs[k], 1.0) if k < len(labs) else 1.0
                cy_cup = card_bottom + 260
                icon(d, "cup", x, cy_cup, 80 * size * max(.01, back_out((t - st0) / .45)), p)
                if k < len(labs):
                    d.text((x, cy_cup + 130), labs[k], font=F_BODY(40), fill=WHITE + (int(255 * p),), anchor="mm")
                elif cur["fixed"]: icon(d, "check", x, cy_cup + 130, 34, ease_out((t - first_time(lambda hh: hh["fixed"]) - .3 - k * .15) / .4))
                elif cur["wrong_on"] and s.get("wrong") is not None: icon(d, "cross", x, cy_cup + 130, 30, ease_out((t - first_time(lambda hh: hh["wrong_on"]) - k * .15) / .4))
    if cur["note"]:
        nt = first_time(lambda hh: hh["note"] == cur["note"]); a, dy = reveal(t, nt, .5)
        ny = 1400 if n > 1 else (card_bottom + 500 if cur["uses"] else card_bottom + 90)
        draw_rich_center(L, ny, cur["note"], F_HEAD(54), a, dy)


def scene_board(L, s, t):
    """REAL LIFE: a meeting-room whiteboard with marker writing and doodles; an eraser wipes it clean
    at s["wipe_at"] over s["wipe_dur"] seconds. fields: kicker, text (marker line), boxes (doodles),
    beats (note), open, wipe_at, wipe_dur."""
    d = ImageDraw.Draw(L, "RGBA")
    if s.get("kicker"): draw_rich_center(L, 290, s["kicker"], F_HEAD(58))
    x0, y0, x1, y1 = 90, 420, W - 90, 1060
    d.rounded_rectangle([x0 - 18, y0 - 18, x1 + 18, y1 + 18], 18, fill=(175, 182, 192, 255))      # aluminium frame
    d.rectangle([x0, y0, x1, y1], fill=(250, 252, 255, 255))
    d.rounded_rectangle([x0 + 40, y1 + 18, x1 - 40, y1 + 48], 8, fill=(150, 158, 170, 255))           # tray
    d.rounded_rectangle([x1 - 260, y1 + 4, x1 - 90, y1 + 26], 10, fill=(40, 90, 200, 255))           # marker
    ink = (30, 80, 190, 255)
    d.text((x0 + 60, y0 + 60), s.get("heading", "MEETING"), font=F_HEAD(52), fill=(200, 60, 40, 255))
    d.line([x0 + 60, y0 + 130, x0 + 420, y0 + 130], fill=(200, 60, 40, 255), width=5)
    # the plan is written as the narrator says it: letters appear one by one, then the boxes are drawn
    wr = float(s.get("write_dur", 2.6)); txt = s["text"]
    n = len(txt) if t >= wr else int(len(txt) * max(0, t - .2) / (wr - .9))
    shown = txt[:max(0, min(len(txt), n))]
    d.text((x0 + 60, y0 + 190), shown, font=F_HEAD(74), fill=ink)
    if shown and len(shown) < len(txt):          # the marker tip follows the writing
        mx = x0 + 60 + d.textlength(shown, font=F_HEAD(74)); my = y0 + 250
        d.polygon([(mx, my), (mx + 30, my - 40), (mx + 150, my - 140), (mx + 125, my - 165), (mx + 10, my - 60)], fill=(40, 90, 200, 255))
    for k in range(int(s.get("boxes", 3))):                                                          # hand-drawn boxes
        q = max(0, min(1, (t - (wr - .7) - k * .35) / .35))
        if q <= 0: continue
        bx = x0 + 80 + k * 260; by = y0 + 360
        pts = [(bx, by), (bx + 190, by + 6), (bx + 186, by + 170), (bx - 4, by + 164), (bx, by)]
        segs = q * 4; out = [pts[0]]
        for i in range(4):
            f = max(0, min(1, segs - i))
            if f <= 0: break
            a0, a1 = pts[i], pts[i + 1]; out.append((a0[0] + (a1[0] - a0[0]) * f, a0[1] + (a1[1] - a0[1]) * f))
        d.line(out, fill=ink, width=7)
    wa, wd = float(s["wipe_at"]), float(s.get("wipe_dur", 2.4))
    p = (t - wa) / wd
    if p > 0:
        # three sweeps left-right-left, each covering a band, leaving faint streaks
        bands = 3; bh = (y1 - y0) / bands
        for b in range(bands):
            q = max(0, min(1, p * bands - b))
            if q <= 0: continue
            ltr = b % 2 == 0; by0, by1 = y0 + b * bh, y0 + (b + 1) * bh
            ex = x0 + (x1 - x0) * ease_io(q) if ltr else x1 - (x1 - x0) * ease_io(q)
            d.rectangle([min(x0, ex) if ltr else ex, by0, ex if ltr else x1, by1], fill=(250, 252, 255, 255))
            yy = (by0 + by1) / 2                       # one faint streak where the eraser passed
            d.line([x0 + 10 if ltr else ex, yy, ex if ltr else x1 - 10, yy + 3], fill=(232, 238, 246, 255), width=2)
            if q < 1:
                ey = (by0 + by1) / 2
                d.rounded_rectangle([ex - 140, ey - 85, ex + 140, ey + 30], 24, fill=(60, 60, 70, 255))      # handle
                d.rounded_rectangle([ex - 150, ey + 20, ex + 150, ey + 85], 12, fill=(225, 225, 230, 255))  # felt
    k = beat(s, t)
    if k >= 0 and s["beats"][k].get("note"):
        a, dy = reveal(t, s["_beat_at"][k], .5); draw_rich_center(L, 1180, s["beats"][k]["note"], F_HEAD(56), a, dy)


def scene_notice(L, s, t):
    """REAL LIFE: an office notice board. A paper note slides in and is pinned (from frame one); then
    people in different rooms appear around it with lines to the note. fields: kicker, text, pin_at,
    readers [labels], beats (readers: n to show, note)."""
    d = ImageDraw.Draw(L, "RGBA")
    if s.get("kicker"): draw_rich_center(L, 290, s["kicker"], F_HEAD(58))
    x0, y0, x1, y1 = 110, 400, W - 110, 900
    d.rounded_rectangle([x0 - 16, y0 - 16, x1 + 16, y1 + 16], 14, fill=(120, 80, 45, 255))             # wooden frame
    d.rectangle([x0, y0, x1, y1], fill=(196, 150, 100, 255))                                         # cork
    for k in range(60):                                                                              # cork speckles
        sx = x0 + (k * 137) % (x1 - x0); sy = y0 + (k * 89) % (y1 - y0)
        d.ellipse([sx, sy, sx + 6, sy + 6], fill=(170, 125, 80, 255))
    pin = float(s.get("pin_at", .8))
    q = ease_out(min(1, (t + .2) / pin))
    nx, ny = W / 2, y0 + 70 + (1 - q) * -160                                                          # slides down onto the board
    note = Image.new("RGBA", (560, 300), (0, 0, 0, 0)); nd = ImageDraw.Draw(note)
    nd.rectangle([0, 0, 559, 299], fill=(255, 245, 160, 255), outline=(200, 180, 90, 255), width=3)
    nd.text((280, 70), "NOTICE", font=F_HEAD(44), fill=(170, 60, 40, 255), anchor="mm")
    nd.text((280, 175), s["text"], font=F_HEAD(64), fill=(30, 40, 70, 255), anchor="mm")
    note = note.rotate(-3 + 3 * q, resample=Image.BICUBIC, expand=True)
    if q < 1: note.putalpha(note.getchannel("A").point(lambda v: int(v * min(1, .35 + q))))
    L.alpha_composite(note, (int(nx - note.width / 2), int(ny)))
    if t >= pin:                                                                                     # the pin drops in
        sc = back_out((t - pin) / .3)
        d.ellipse([W / 2 - 22 * sc, ny + 10 - 22 * sc, W / 2 + 22 * sc, ny + 10 + 22 * sc], fill=(220, 40, 40, 255), outline=(120, 10, 10, 255), width=3)
    k = beat(s, t); shown = 0; note_txt = ""
    for j in range(k + 1):
        b = s["beats"][j]; shown = b.get("readers", shown); note_txt = b.get("note", note_txt)
    labels = s.get("readers", []); n = len(labels)
    for i in range(min(shown, n)):
        st0 = s["_beat_at"][[j for j in range(k + 1) if s["beats"][j].get("readers")][0]] + i * .35
        p = ease_out((t - st0) / .45)
        if p <= 0: continue
        px = 200 + i * (W - 400) / max(1, n - 1); py = 1130
        d.line([(px, py - 80), (W / 2 + (px - W / 2) * .25, y0 + 385)], fill=WHITE + (int(90 * p),), width=4)
        d.ellipse([px - 38, py - 120, px + 38, py - 44], fill=CYAN + (int(255 * p),))                    # head
        d.rounded_rectangle([px - 60, py - 36, px + 60, py + 60], 30, fill=CYAN + (int(255 * p),))      # body
        d.text((px, py + 100), labels[i], font=F_BODY(40), fill=WHITE + (int(255 * p),), anchor="mm")
    if note_txt:
        j = max(j for j in range(k + 1) if s["beats"][j].get("note")); a, dy = reveal(t, s["_beat_at"][j], .5)
        draw_rich_center(L, 1290, note_txt, F_HEAD(56), a, dy)


SCENES = {"hook": scene_hook, "analogy": scene_analogy, "eval": scene_eval, "statement": scene_statement, "code": scene_code,
          "compare": scene_compare, "quiz": scene_quiz, "outro": scene_outro, "chars": scene_chars, "ask": scene_ask, "run": scene_run, "card": scene_card, "form": scene_card, "board": scene_board, "notice": scene_notice}


# ---------- voiceover (Kokoro, female) ----------
# Two ways to run the same Kokoro voice, both 24 kHz:
#   kokoro-onnx: model files from GitHub releases (used in the cloud, where Hugging Face is blocked);
#                looked up in $KOKORO_DIR, then ~/.cache/kokoro (scripts/setup_cloud.sh downloads them)
#   kokoro:      the PyTorch package, downloads its model from Hugging Face (scripts/setup.ps1 on the PC)
ONNX_FILES = ("kokoro-v1.0.onnx", "voices-v1.0.bin")


# Gemini TTS (voice Autonoe): used when TTS_ENGINE=gemini. The API key is attached by the cloud
# environment's network secret (x-goog-api-key for generativelanguage.googleapis.com), or read from
# $GEMINI_API_KEY on a PC. Clips are cached in ~/.cache/gemini_tts so re-renders cost no quota.
GEMINI_MODEL = os.environ.get("GEMINI_TTS_MODEL", "gemini-3.8-flash-tts")
GEMINI_VOICE = os.environ.get("GEMINI_VOICE", "Autonoe")
# Only the script itself is sent: the TTS model speaks every word of the prompt, so a delivery note
# placed in front of the line ("Read this aloud like...") gets read out on every line.
GEMINI_STYLE = os.environ.get("GEMINI_STYLE", "")


def gemini_engine():
    import base64, hashlib, json, urllib.request
    cache = os.path.expanduser("~/.cache/gemini_tts"); os.makedirs(cache, exist_ok=True)
    print("voice: gemini", GEMINI_MODEL, GEMINI_VOICE)
    def say(text):
        f = os.path.join(cache, hashlib.sha1(f"{GEMINI_MODEL}|{GEMINI_VOICE}|{GEMINI_STYLE}|{text}".encode()).hexdigest() + ".npy")
        if os.path.exists(f): return tidy(np.load(f))
        body = {"contents": [{"parts": [{"text": GEMINI_STYLE + text}]}],
                "generationConfig": {"responseModalities": ["AUDIO"], "speechConfig": {
                    "voiceConfig": {"prebuiltVoiceConfig": {"voiceName": GEMINI_VOICE}}}}}
        headers = {"Content-Type": "application/json"}
        if os.environ.get("GEMINI_API_KEY"): headers["x-goog-api-key"] = os.environ["GEMINI_API_KEY"]
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{GEMINI_MODEL}:generateContent"
        r = json.load(urllib.request.urlopen(urllib.request.Request(url, json.dumps(body).encode(), headers), timeout=120))
        raw = base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])
        if raw[:4] == b"RIFF": raw = raw[44:]                       # plain PCM header
        a = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768
        np.save(f, a); return tidy(a)
    return say


def tidy(a, max_gap=.35, sr=24000):
    """Gemini clips come back at full scale with long pauses: shorten every pause to max_gap and
    trim the ends, then bring the peak down to -3 dBFS like the Kokoro clips."""
    win = sr // 100                                                    # 10 ms windows
    n = len(a) // win
    rms = np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(1))
    quiet = rms < .012
    keep, run, limit = [], 0, int(max_gap * 100)
    for i in range(n):
        run = run + 1 if quiet[i] else 0
        if run <= limit: keep.append(i)
    loud = np.nonzero(~quiet)[0]
    if len(loud): keep = [i for i in keep if loud[0] - 5 <= i <= loud[-1] + 15]
    out = a[:n * win].reshape(n, win)[keep].ravel() if keep else a
    return (out / max(1e-6, np.abs(out).max()) * .7).astype(np.float32)


def voice_engine():
    """Returns a function text -> float32 numpy array at 24 kHz."""
    if os.environ.get("TTS_ENGINE", "").lower() == "gemini":
        return gemini_engine()
    for d in [os.environ.get("KOKORO_DIR", ""), os.path.expanduser("~/.cache/kokoro")]:
        if d and all(os.path.exists(os.path.join(d, f)) for f in ONNX_FILES):
            from kokoro_onnx import Kokoro
            k = Kokoro(*(os.path.join(d, f) for f in ONNX_FILES))
            print("voice: kokoro-onnx", d)
            def say(text):
                a, sr = k.create(text, voice=VOICE, speed=SPEED, lang="en-us",
                                 sentence_pause=SENTENCE_PAUSE, clause_pause=CLAUSE_PAUSE)
                return np.asarray(a, dtype=np.float32) if sr == 24000 else resample(a, sr, 24000).astype(np.float32)
            return say
    from kokoro import KPipeline
    pipe = KPipeline(lang_code="a", repo_id="hexgrad/Kokoro-82M")
    print("voice: kokoro (PyTorch)")
    def say(text):
        parts = [np.asarray(a, dtype=np.float32) for _, _, a in pipe(text, voice=VOICE, speed=SPEED)]
        return np.concatenate(parts) if parts else np.zeros(1, np.float32)
    return say


# Pronunciation: code words are rewritten into speakable spellings just before the voice reads them
# (the on-screen text is unchanged). Add episode-specific fixes with an episode-level "say" map in
# topics.json, e.g. "say": {"len": "length"}. Check a word with:
#   python3 -c "from kokoro_onnx import Kokoro as K; ..." -> k.tokenizer.phonemize("elif", "en-us")
SAY = [
    (r"\b(\w+)\(\)", r"\1"),                 # bool() -> bool, print() -> print
    (r"\bElif\b", "Ellif"), (r"\belif\b", "ellif"),   # Kokoro says "ih-LIF"; we want "ELL-if"
    (r"==", " double equals "), (r"!=", " not equal to "),
    (r">=", " greater than or equal to "), (r"<=", " less than or equal to "),
    (r"\[\]", " an empty list "), (r'""', " an empty string "),
    (r"(?<=\w)_(?=\w)", " "),                   # leave_house -> leave house
    (r"\bstr\b", "string"), (r"\bint\b", "integer"), (r"\bdef\b", "deff"),
    (r"  +", " "),
]


PRONOUNCE = json.load(open(os.path.join(ROOT, "content", "pronunciations.json"), encoding="utf-8"))


def speakable(text, extra=None):
    for word, rep in PRONOUNCE["respell"].items():        # content/pronunciations.json
        text = re.sub(r"\b" + re.escape(word) + r"\b", lambda m, r=rep: r[0].upper() + r[1:] if m.group()[0].isupper() and word.islower() else r, text, flags=re.I if word.islower() else 0)
    for pat, rep in SAY: text = re.sub(pat, rep, text)
    for word, rep in (extra or {}).items(): text = re.sub(r"\b" + re.escape(word) + r"\b", rep, text)
    return text.strip()


PAUSE_MARK, PAUSE_S = "[pause]", .9     # "[pause]" in a narration line = a deliberate 0.9 s beat


def tts(say, text, extra=None):
    """Narration audio for one line. "[pause]" splits it into parts with a 0.9 s silence between
    (for a countdown or a dramatic beat), since the voice only pauses 0.45 s after a full stop."""
    parts = [x.strip() for x in text.split(PAUSE_MARK) if x.strip()]
    if len(parts) <= 1: return say(speakable(text.replace(PAUSE_MARK, " "), extra))
    gap = np.zeros(int(24000 * PAUSE_S), np.float32)
    clips = []
    for i, x in enumerate(parts):
        clips.append(say(speakable(x, extra)))
        if i < len(parts) - 1: clips.append(gap)
    return np.concatenate(clips)


def make_vo(ep):
    """Returns [(start_time_in_scene, clip), ...] per scene and sets each scene's duration."""
    pipe = voice_engine()
    if os.environ.get("TTS_ENGINE", "").lower() == "gemini":   # any Gemini failure -> whole reel in Kokoro
        try:
            for s in ep["scenes"]:
                for k in ("vo", "vo_answer"):
                    if s.get(k): tts(pipe, s[k], ep.get("say"))
        except Exception as e:
            print("gemini failed, falling back to kokoro:", e)
            os.environ["TTS_ENGINE"] = "kokoro"; pipe = voice_engine()
    plan = []
    for s in ep["scenes"]:
        a = tts(pipe, s["vo"], ep.get("say")); spoken = len(a) / 24000; cues = [(LEAD, a)]
        dur = LEAD + spoken + TAIL
        if s.get("beats"):
            # narration in beats: each beat's line starts 0.9 s after the previous one ends, and
            # the picture changes when its line starts (scene_card, scene_code with beats)
            bg = float(ep.get("beat_gap", .9))
            at, s["_beat_at"] = LEAD + spoken + bg, []
            for b in s["beats"]:
                c = tts(pipe, b["vo"], ep.get("say")); s["_beat_at"].append(at); cues.append((at, c))
                at += len(c) / 24000 + bg
            dur = at - bg + TAIL + float(s.get("hold", 0))
        if s["type"] == "code":
            type_end = 0 if s.get("instant") else .6 + sum(len(l) for l in s["lines"]) / TYPE_CPS
            s["_run_at"] = max(type_end + .6, LEAD + spoken * .55)
            dur = max(dur, s["_run_at"] + 3.0)
        if s["type"] == "eval":
            dur = max(dur, .8 + len(s["steps"]) * float(s.get("step_gap", 1.8)) + 2.5)
        if s["type"] == "chars":
            dur = max(dur, 1.6 + len(s["chars"]) * float(s.get("item_gap", .5)) + 2.5)
        if s["type"] == "statement":
            dur = max(dur, 4.0)
        if s["type"] == "analogy":
            dur = max(dur, 2.2 + len(s["items"]) * float(s.get("item_gap", 1.6)) + 2.0)
        if s["type"] == "run":
            n_out = len(s["output"]) + (2 if s.get("forever") else 0)
            gap = float(s.get("out_gap", .7))
            if s.get("countdown"):
                s["_run_at"] = LEAD + spoken + .4 + COUNTDOWN
            elif s.get("run_after_vo"):        # explain first, then run
                s["_run_at"] = LEAD + spoken + .5
            else:
                s["_run_at"] = float(s.get("run_at", .8))
            end = s["_run_at"] + n_out * gap
            if s.get("vo_answer"):
                # the answer waits for the output AND for the first line to finish (EP26: they overlapped)
                start = max(end, LEAD + spoken + 1.0) + .3     # at least a full second's breath
                b = tts(pipe, s["vo_answer"], ep.get("say")); cues.append((start, b))
                end = start + len(b) / 24000
            dur = max(dur, end + TAIL + (1.0 if s.get("note") else 0))
        if s["type"] in ("quiz", "ask"):
            s["_reveal_at"] = LEAD + spoken + .4 + COUNTDOWN
            b = tts(pipe, s["vo_answer"], ep.get("say")); cues.append((s["_reveal_at"] + .3, b))
            dur = s["_reveal_at"] + .3 + len(b) / 24000 + TAIL
        s["dur"] = max(3.0, dur)
        plan.append(cues)
    return plan


def resample(a, sr_in, sr_out):
    x = np.linspace(0, len(a) - 1, int(len(a) * sr_out / sr_in)); return np.interp(x, np.arange(len(a)), a)


# ---------- audio: voice on top of the channel tune; no whooshes ----------
# The channel tune: a soft lo-fi loop (Am - F - C - G, 92 BPM) with a plucked pentatonic melody,
# bass, light kick and hat, low-passed. Generated here, so no licensing. MUSIC_LEVEL sets how loud
# it sits under the voice (the voice peaks at 0.85); it is also ducked while she speaks.
MUSIC_LEVEL = 0.0   # 22 Nov: no music, voice only (docs/DECISIONS.md). The tune code stays for later.
TUNE_BPM = 92
TUNE_PROG = [(57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62)]
TUNE_SCALE = [57, 60, 62, 64, 67, 69, 72, 74, 76]
TUNE_MELODY = [[4, None, 5, 4, 2, None, 3, None], [2, None, 3, 2, 1, None, 0, None],
               [1, None, 2, 3, 4, None, 3, None], [5, None, 4, 3, 2, None, None, None]]


def _hz(m): return 440 * 2 ** ((m - 69) / 12)


def _pluck(sr, f, dur, amp):
    t = np.arange(int(sr * dur)) / sr
    tone = np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)
    return tone * np.exp(-t * 5.5) * np.minimum(1, t / .005) * amp


def _pad(sr, notes, dur, amp):
    t = np.arange(int(sr * dur)) / sr
    env = np.minimum(1, np.minimum(t / .4, (dur - t) / .6 + .2))
    return sum(np.sin(2 * np.pi * _hz(m) * t) + .2 * np.sin(2 * np.pi * _hz(m) * 2.003 * t) for m in notes) * env * amp


def _lowpass(x, a=.25):
    # one-pole low-pass, vectorised on short blocks (no scipy needed; short blocks keep (1-a)^k in range)
    B = 128; y = np.empty_like(x); acc = 0.0; decay = (1 - a) ** np.arange(1, B + 1)
    for i in range(0, len(x), B):
        blk = x[i:i + B]; d = decay[:len(blk)]
        y[i:i + len(blk)] = d * acc + a * d * np.cumsum(blk / d)
        acc = y[i + len(blk) - 1]
    return y


def make_tune(sr, total):
    n = int(sr * total); out = np.zeros(n + 2 * sr)
    beat = 60 / TUNE_BPM; bar = 4 * beat; e = beat / 2
    k_t = np.arange(int(sr * .18)) / sr
    kick = np.sin(2 * np.pi * (55 + 40 * np.exp(-k_t * 30)) * k_t) * np.exp(-k_t * 16) * .5
    hat = np.random.default_rng(1).standard_normal(int(sr * .03)) * np.exp(-np.arange(int(sr * .03)) / sr * 120) * .04

    def add(t, clip):
        i = int(t * sr); m = max(0, min(len(clip), len(out) - i)); out[i:i + m] += clip[:m]
    t0, i = 0.0, 0
    while t0 < total:
        ch = TUNE_PROG[i % 4]
        add(t0, _pad(sr, ch, bar, .05)); add(t0, _pluck(sr, _hz(ch[0] - 12), bar, .10))
        for j, note in enumerate(TUNE_MELODY[i % 4]):
            if note is not None: add(t0 + j * e, _pluck(sr, _hz(TUNE_SCALE[note] + 12), .9, .09))
        for j in range(4):
            if j in (0, 2): add(t0 + j * beat, kick)
            add(t0 + j * beat + e, hat)
        t0 += bar; i += 1
    y = _lowpass(out[:n])
    return y / (np.abs(y).max() + 1e-9)


def make_audio(ep, path, plan):
    sr = 44100; total = sum(s["dur"] for s in ep["scenes"]); n = int(sr * total)
    tt = np.arange(n) / sr
    music = make_tune(sr, total) * MUSIC_LEVEL if MUSIC_LEVEL > 0 else np.zeros(n)
    vo = np.zeros(n); cur = 0
    for s, cues in zip(ep["scenes"], plan):
        for st, clip in cues:
            c = resample(clip, 24000, sr); i = int((cur + st) * sr); m = max(0, min(len(c), n - i))
            vo[i:i + m] += c[:m]
        cur += s["dur"]
    vo = vo / (np.abs(vo).max() + 1e-9) * .85
    env = np.convolve(np.abs(vo) > .02, np.ones(int(sr * .4)) / (sr * .4), "same")
    duck = 1 - .7 * np.clip(env * 3, 0, 1)
    mix = music * duck + vo
    fade = np.minimum(1, np.minimum(tt / .8, (total - tt) / 1.5))
    mix = np.clip(mix * fade, -1, 1)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((mix * 32000).astype(np.int16).tobytes())


# ---------- main ----------
def ep_dir(i): return os.path.join(OUT, f"ep{i}")
def load_topics(): return json.load(open(TOPICS, encoding="utf-8"))
def next_episode(eps):
    return next((e for e in eps if not os.path.exists(os.path.join(ep_dir(e["id"]), f"ep{e['id']}.mp4"))), None)


def render(ep):
    global BG, GEAR, TAPE, SPEED
    SPEED = float(ep.get("voice_speed", SPEED))     # an episode can be read slower (EP28: "feels rushing")
    BG, GEAR, TAPE = make_bg(), make_gear(), make_tape()
    d = ep_dir(ep["id"]); os.makedirs(d, exist_ok=True)
    wav = os.path.join(d, "voice_mix.wav"); mp4 = os.path.join(d, f"ep{ep['id']}.mp4")
    plan = make_vo(ep)
    # never let two narration lines overlap, or a line run past its scene (EP26, 23 Nov)
    for i, (s, cues) in enumerate(zip(ep["scenes"], plan)):
        spans = sorted((st, st + len(c) / 24000) for st, c in cues)
        for (a0, a1), (b0, _) in zip(spans, spans[1:]):
            if b0 - a1 < .8: sys.exit(f"EP{ep['id']} scene {i + 1} ({s['type']}): only {b0 - a1:.2f} s between two lines (need 0.8 s)")
        if spans[-1][1] > s["dur"]: sys.exit(f"EP{ep['id']} scene {i + 1} ({s['type']}): narration runs past the scene")
    make_audio(ep, wav, plan)
    # review sheet: every narration line with the second it starts (the user reviews this with the video)
    rows, t0 = [], 0.0
    for i, (s, cues) in enumerate(zip(ep["scenes"], plan)):
        texts = [s["vo"]] + [b["vo"] for b in s.get("beats", [])] + ([s["vo_answer"]] if s.get("vo_answer") else [])
        for (st, c), txt in zip(cues, texts):
            rows.append(f"| {t0 + st:5.1f} s | {t0 + st + len(c) / 24000:5.1f} s | {i + 1} {s['type']} | {txt.replace('[pause]', '(pause)')} |")
        t0 += s["dur"]
    with open(os.path.join(d, "review_sheet.md"), "w", encoding="utf-8") as fh:
        fh.write(f"# EP{ep['id']} review sheet: {ep['title']}\n\nLength {t0:.1f} s. Every narration line and when it is spoken.\n\n"
                 "| Starts | Ends | Scene | Line |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
    total = sum(s["dur"] for s in ep["scenes"]); nf = int(total * FPS)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-i", wav, "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "medium",
                           "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
                           "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    starts = np.cumsum([0] + [s["dur"] for s in ep["scenes"]])
    last = len(ep["scenes"]) - 1
    for f in range(nf):
        t = f / FPS
        si = min(int(np.searchsorted(starts, t, side="right") - 1), last)
        s = ep["scenes"][si]; local = t - starts[si]
        out_p = ease_io((local - (s["dur"] - TR)) / TR) if si < last else 0
        cam = (si + out_p) * 900 + t * 5
        frame = base_frame(t, ep["id"], t / total, cam)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        SCENES[s["type"]](layer, s, local)
        if out_p > 0:
            layer = layer.transform(layer.size, Image.AFFINE, (1, 0, 0, 0, 1, out_p * 900))
            layer.putalpha(layer.getchannel("A").point(lambda v: int(v * (1 - .6 * out_p))))
        frame.paste(layer, (0, 0), layer)
        ff.stdin.write(frame.tobytes())
    ff.stdin.close(); ff.wait(); os.remove(wav)
    with open(os.path.join(d, "caption.txt"), "w", encoding="utf-8") as fh: fh.write(ep["caption"])
    print(mp4)
    return mp4


if __name__ == "__main__":
    eps = load_topics()
    if "--id" in sys.argv:
        ep = next(e for e in eps if e["id"] == int(sys.argv[sys.argv.index("--id") + 1]))
    else:
        ep = next_episode(eps)
        if not ep: sys.exit("No unrendered episodes left in content/topics.json")
    render(ep)
