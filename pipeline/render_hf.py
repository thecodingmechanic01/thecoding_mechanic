"""The Coding Mechanic: reel renderer on HyperFrames (HTML + GSAP -> MP4), from 30 Nov 2026.

  python3 pipeline/render_hf.py --id 34        # render one episode
  python3 pipeline/render_hf.py --spec file.json   # render a spec that isn't in topics.json (tests)

Same voice, timing, review sheet and checks as pipeline/render.py (it reuses make_vo / make_audio);
only the pictures change: each scene is a web page with a real camera (zoom, pan) and one yellow
highlight at a time. Output: output/ep<id>/ep<id>.mp4, review_sheet.md, caption.txt; the HTML
project is kept in output/ep<id>/hf/ so a frame can be checked or tweaked.

Scene types (fields beyond vo / beats / vo_answer, which work as in render.py):
  stage      free picture for real life: html, css, anim [{at, sel, to|set|text, dur, ease}],
             kicker. "at" is seconds into the scene, or "b2" / "b2+0.4" (beat 2's start).
             beats[i].note shows a caption under the picture.
  statement  title [lines], sub
  code       label, lines, first {lines, text}, beats [{lines, text, vo}]
  run        label, lines, active, output, out_gap, run_after_vo, note, vo_answer
  compare    kicker, left / right {head, body, color c|o}, sub
Colour words with {c:cyan} {o:orange} {y:yellow highlight}.
"""
import html, json, os, re, shutil, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render as R

HF_VERSION = "0.10.2"
GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"
KEYWORDS = ("def", "return", "if", "elif", "else", "for", "in", "while", "break", "continue", "and", "or", "not")


def rich(s):
    """{c:..} {o:..} {y:..} markup to spans."""
    s = html.escape(s)
    return re.sub(r"\{([coy]):([^}]*)\}", lambda m: f'<span class="{m.group(1)}">{m.group(2)}</span>', s)


def code_line(line):
    """One code line, coloured the way render.py colours it (keywords never inside strings)."""
    out = []
    for k, part in enumerate(re.split(r'("[^"]*"?)', line)):
        if k % 2: out.append(f'<span class="str">{html.escape(part)}</span>'); continue
        for tok in re.split(r"(\b(?:" + "|".join(KEYWORDS) + r")\b|==|\(\))", part):
            if not tok: continue
            if tok in KEYWORDS or tok == "==": out.append(f'<span class="kw">{html.escape(tok)}</span>')
            elif tok == "()": out.append(f'<span class="br">()</span>')
            else: out.append(html.escape(tok))
    return "".join(out) or "&nbsp;"


CSS = """
:root{--navy:#081124;--navy2:#0E1E3A;--cyan:#2EC5FF;--orange:#FF8A1F;--yellow:#FFD23C;--white:#F0F6FF;--muted:#8298B9;--green:#3CDC78}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--navy);font-family:"DejaVu Sans","Liberation Sans",sans-serif;color:var(--white)}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;
 background:radial-gradient(ellipse at 50% 40%,var(--navy2) 0%,var(--navy) 70%)}
#grid{position:absolute;inset:0;background-image:linear-gradient(rgba(46,197,255,.07) 2px,transparent 2px),linear-gradient(90deg,rgba(46,197,255,.07) 2px,transparent 2px);background-size:60px 60px}
#badge{position:absolute;left:60px;top:110px;padding:12px 26px;border:2px solid rgba(46,197,255,.5);border-radius:30px;background:rgba(46,197,255,.1);color:var(--cyan);font-weight:800;font-size:28px;letter-spacing:1px}
#epnum{position:absolute;right:60px;top:120px;font-family:"DejaVu Sans Mono",monospace;font-weight:800;font-size:32px;color:var(--orange)}
#bar{position:absolute;left:60px;right:60px;top:1590px;height:8px;border-radius:4px;background:rgba(255,255,255,.1)}
#barfill{height:100%;width:0;border-radius:4px;background:var(--cyan)}
.scene{position:absolute;inset:0}
.cam{position:absolute;inset:0;transform-origin:540px 800px}
.c{color:var(--cyan)} .o{color:var(--orange)} .y{background:var(--yellow);color:#14203a;padding:0 10px;border-radius:8px}
.kicker{position:absolute;top:250px;left:40px;right:40px;text-align:center;font-weight:800;font-size:58px}
.note{position:absolute;top:1400px;left:50px;right:50px;text-align:center;font-weight:800;font-size:58px;opacity:0}
.title{position:absolute;top:620px;left:60px;right:60px;text-align:center}
.title div{font-weight:800;font-size:92px;line-height:1.15;opacity:0}
.title .sub{font-size:48px;font-weight:600;color:var(--white);margin-top:40px}
.title .rule{height:8px;width:0;margin:34px auto 0;border-radius:4px;background:var(--orange);opacity:1}
.card{position:absolute;left:70px;right:70px;top:440px;background:rgba(4,10,22,.94);border:3px solid rgba(46,197,255,.45);border-radius:30px;padding:34px 0 30px;box-shadow:0 20px 60px rgba(0,0,0,.45)}
.card .dots{position:absolute;left:34px;top:30px} .card .dots i{display:inline-block;width:24px;height:24px;border-radius:50%;margin-right:14px}
.card .label{position:absolute;right:34px;top:26px;font-family:"DejaVu Sans Mono",monospace;font-size:28px;color:var(--muted)}
.card .lines{margin-top:70px}
.ln{position:relative;font-family:"DejaVu Sans Mono",monospace;font-weight:700;font-size:50px;line-height:80px;padding-left:76px;white-space:pre;color:var(--white)}
.ln .hl{position:absolute;left:16px;right:16px;top:4px;bottom:4px;border-radius:12px;background:rgba(255,210,60,.22);border:3px solid var(--yellow);opacity:0}
.ln .arrow{position:absolute;left:26px;top:22px;width:0;height:0;border-top:18px solid transparent;border-bottom:18px solid transparent;border-left:28px solid var(--yellow);opacity:0}
.ln span{position:relative}
.kw{color:var(--orange)} .br{color:var(--cyan)} .str{color:#9fe39a}
.ccap{position:absolute;left:50px;right:50px;text-align:center;font-weight:800;font-size:56px;opacity:0}
.out{position:absolute;left:70px;right:70px;background:rgba(2,6,14,.96);border:3px solid rgba(60,220,120,.5);border-radius:24px;padding:20px 34px 26px}
.out .t{font-family:"DejaVu Sans Mono",monospace;font-size:28px;color:var(--muted)}
.out .o2{font-family:"DejaVu Sans Mono",monospace;font-weight:700;font-size:48px;line-height:68px;opacity:0;color:var(--green)}
.cmp{position:absolute;top:640px;width:440px;height:430px;border-radius:32px;border:5px solid;text-align:center;opacity:0}
.cmp .h{font-weight:900;font-size:80px;margin-top:70px} .cmp .a{font-size:70px;margin-top:10px} .cmp .b{font-size:42px;font-weight:600;margin-top:20px}
.cmp.c{left:70px;border-color:var(--cyan);background:rgba(46,197,255,.12)} .cmp.c .h{color:var(--cyan)}
.cmp.o{right:70px;border-color:var(--orange);background:rgba(255,138,31,.12)} .cmp.o .h{color:var(--orange)}
.cmpk{position:absolute;top:480px;width:100%;text-align:center;font-weight:800;font-size:48px;color:var(--orange);opacity:0}
.sp{position:absolute;width:200px;height:160px;border:4px solid rgba(46,197,255,.6);border-radius:18px;background:rgba(46,197,255,.08);text-align:center;opacity:0}
.sp .spn{font-family:"DejaVu Sans Mono",monospace;font-weight:900;font-size:44px;color:var(--cyan);margin-top:12px}
.sp .spv{font-weight:800;font-size:40px;margin-top:14px}
.ptr{position:absolute;width:0;height:0;border-left:30px solid transparent;border-right:30px solid transparent;border-top:44px solid var(--yellow);opacity:0}
.fly{position:absolute;width:200px;text-align:center;font-family:"DejaVu Sans Mono",monospace;font-weight:800;font-size:44px;color:var(--yellow);opacity:0}
.cmps{position:absolute;top:1160px;left:40px;right:40px;text-align:center;font-weight:800;font-size:56px;opacity:0}
"""


class Anim:
    def __init__(self): self.js = []
    def add(self, line): self.js.append(line)
    def to(self, sel, t, props, dur=.5, ease="power2.out"):
        self.add(f'tl.to({json.dumps(sel)},{json.dumps(dict(props, duration=dur, ease=ease))},{t:.3f});')
    def fromto(self, sel, t, a, b, dur=.5, ease="power2.out"):
        self.add(f'tl.fromTo({json.dumps(sel)},{json.dumps(a)},{json.dumps(dict(b, duration=dur, ease=ease))},{t:.3f});')
    def set(self, sel, t, props): self.add(f'tl.set({json.dumps(sel)},{json.dumps(props)},{t:.3f});')
    def text(self, sel, t, txt): self.add(f'tl.call(()=>{{document.querySelector({json.dumps(sel)}).innerHTML={json.dumps(txt)}}},null,{t:.3f});')


def at_time(s, at):
    """'b2+0.4' -> beat 2's start + 0.4 s (scene-local); numbers pass through."""
    if isinstance(at, (int, float)): return float(at)
    m = re.fullmatch(r"b(\d+)([+-][\d.]+)?", str(at))
    return s["_beat_at"][int(m.group(1))] + float(m.group(2) or 0)


def build_scene(i, s, t0, A):
    """HTML for one scene; animations go into A with absolute times (scene starts at t0)."""
    sid = f"s{i}"; h = []
    typ = s["type"]
    A.fromto(f"#{sid} .cam", t0, {"opacity": 0}, {"opacity": 1}, .35) if i else None
    beats = s.get("beats", [])
    if typ == "stage":
        h.append(f'<style>{s.get("css", "")}</style>')
        if s.get("kicker"): h.append(f'<div class="kicker">{rich(s["kicker"])}</div>')
        h.append(f'<div class="cam" id="{sid}cam">{s["html"]}</div>')
        for a in s.get("anim", []):
            t = t0 + at_time(s, a["at"]); sel = a["sel"].replace("CAM", f"#{sid}cam")
            if "text" in a: A.text(sel, t, a["text"])
            elif "set" in a: A.set(sel, t, a["set"])
            else: A.to(sel, t, a["to"], a.get("dur", .6), a.get("ease", "power2.inOut"))
    elif typ == "statement":
        h.append('<div class="cam"><div class="title">' + "".join(f'<div class="tl">{rich(x)}</div>' for x in s["title"]) +
                 f'<div class="rule"></div><div class="sub" style="opacity:0">{rich(s.get("sub", ""))}</div></div></div>')
        for k in range(len(s["title"])):
            A.fromto(f"#{sid} .tl:nth-child({k + 1})", t0 + .2 + k * .45, {"opacity": 0, "y": 40}, {"opacity": 1, "y": 0}, .5)
        n = len(s["title"])
        A.to(f"#{sid} .rule", t0 + .3 + n * .45, {"width": 360}, .5)
        A.fromto(f"#{sid} .sub", t0 + .6 + n * .45, {"opacity": 0}, {"opacity": 1}, .5)
    elif typ in ("code", "run"):
        lines = s["lines"]
        rows = "".join(f'<div class="ln" id="{sid}l{k}"><div class="hl"></div><div class="arrow"></div><span>{code_line(x)}</span></div>' for k, x in enumerate(lines))
        top = 400 if typ == "run" else 440
        h.append(f'<div class="cam"><div class="card" style="top:{top}px"><div class="dots"><i style="background:#ff5f56"></i><i style="background:#ffbd2e"></i><i style="background:#27c93f"></i></div>'
                 f'<div class="label">{html.escape(s.get("label", "main.py"))}</div><div class="lines">{rows}</div></div>')
        card_h = 134 + 80 * len(lines) + 30; y_after = top + card_h + 60
        if typ == "code" and not s.get("instant"):
            for k in range(len(lines)):
                A.fromto(f"#{sid}l{k}", t0 + .15 + k * .18, {"opacity": 0, "x": -24}, {"opacity": 1, "x": 0}, .3)
        if typ == "code":
            steps = ([(0.3, s["first"])] if s.get("first") else []) + [(s["_beat_at"][k], b) for k, b in enumerate(beats)]
            for j, (bt, b) in enumerate(steps):
                cid = f"{sid}cap{j}"; h.append(f'<div class="ccap" id="{cid}" style="top:{y_after}px">{rich(b.get("text", ""))}</div>')
                end = steps[j + 1][0] if j + 1 < len(steps) else s["dur"] - .3
                A.fromto(f"#{cid}", t0 + bt, {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, .35)
                A.to(f"#{cid}", t0 + end - .25, {"opacity": 0}, .2)
                for ln in b.get("lines", []):
                    A.to(f"#{sid}l{ln} .hl", t0 + bt, {"opacity": 1}, .3); A.to(f"#{sid}l{ln} .arrow", t0 + bt, {"opacity": 1}, .3)
                    A.to(f"#{sid}l{ln} .hl", t0 + end - .25, {"opacity": 0}, .2); A.to(f"#{sid}l{ln} .arrow", t0 + end - .25, {"opacity": 0}, .2)
            # the camera leans in a little while the code is explained
            A.fromto(f"#{sid} .cam", t0 + .2, {"scale": 1}, {"scale": 1.04}, s["dur"] - .4, "none")
        else:
            run = s["_run_at"]; gap = float(s.get("out_gap", .7))
            for ln in s.get("active", []):
                A.to(f"#{sid}l{ln} .hl", t0 + run, {"opacity": 1}, .3); A.to(f"#{sid}l{ln} .arrow", t0 + run, {"opacity": 1}, .3)
            st = s.get("strip")
            if st:
                n = len(st["items"]); bw = 200; gap2 = 30; x0 = (1080 - (n * bw + (n - 1) * gap2)) / 2; sy = y_after - 10
                boxes = "".join(f'<div class="sp" id="{sid}sp{k}" style="left:{x0 + k * (bw + gap2):.0f}px;top:{sy}px">'
                                f'<div class="spn">{k}</div><div class="spv">{html.escape(it)}</div></div>' for k, it in enumerate(st["items"]))
                h.append(boxes + f'<div class="ptr" id="{sid}ptr" style="left:{x0 + bw / 2 - 30:.0f}px;top:{sy - 70}px"></div>'
                         f'<div class="fly" id="{sid}fly" style="left:{x0 + st["pick"] * (bw + gap2):.0f}px;top:{sy + 80}px">{html.escape(st["items"][st["pick"]])}</div>')
                for k in range(n): A.fromto(f"#{sid}sp{k}", t0 + .2 + k * .12, {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, .3)
                A.fromto(f"#{sid}ptr", t0 + .5, {"opacity": 0}, {"opacity": 1}, .3)
                walk = run - .9
                A.to(f"#{sid}ptr", t0 + walk, {"x": st["pick"] * (bw + gap2)}, .8, "power2.inOut")
                A.to(f"#{sid}sp{st['pick']}", t0 + run - .1, {"borderColor": "#FFD23C", "backgroundColor": "rgba(255,210,60,.25)", "scale": 1.08}, .3)
                A.fromto(f"#{sid}fly", t0 + run, {"opacity": 1, "y": 0}, {"opacity": 0, "y": 170}, .6, "power2.in")
                y_after += 250
            outs = "".join(f'<div class="o2" id="{sid}o{k}">{html.escape(x)}</div>' for k, x in enumerate(s["output"]))
            h.append(f'<div class="out" id="{sid}out" style="top:{y_after - 20}px;opacity:0"><div class="t">OUTPUT</div>{outs}</div>')
            A.to(f"#{sid}out", t0 + run - .2, {"opacity": 1}, .3)
            lag = .5 if st else 0
            for k in range(len(s["output"])):
                A.fromto(f"#{sid}o{k}", t0 + run + lag + k * gap, {"opacity": 0, "x": -20}, {"opacity": 1, "x": 0}, .3)
            if s.get("note"):
                ny = y_after + 120 + 68 * len(s["output"])
                h.append(f'<div class="ccap" id="{sid}note" style="top:{ny}px">{rich(s["note"])}</div>')
                A.fromto(f"#{sid}note", t0 + run + gap * len(s["output"]) + .6, {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, .4)
        h.append('</div>')
    elif typ == "compare":
        L, Rt = s["left"], s["right"]
        h.append(f'<div class="cam"><div class="cmpk">{rich(s.get("kicker", ""))}</div>'
                 f'<div class="cmp {L["color"]}"><div class="h">{rich(L["head"])}</div><div class="a">↓</div><div class="b">{rich(L["body"])}</div></div>'
                 f'<div class="cmp {Rt["color"]}"><div class="h">{rich(Rt["head"])}</div><div class="a">↓</div><div class="b">{rich(Rt["body"])}</div></div>'
                 f'<div class="cmps">{rich(s.get("sub", ""))}</div></div>')
        A.to(f"#{sid} .cmpk", t0 + .1, {"opacity": 1}, .4)
        A.fromto(f"#{sid} .cmp.{L['color']}", t0 + .3, {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, .5)
        A.fromto(f"#{sid} .cmp.{Rt['color']}", t0 + 1.4, {"opacity": 0, "y": 60}, {"opacity": 1, "y": 0}, .5)
        A.fromto(f"#{sid} .cmps", t0 + 2.6, {"opacity": 0}, {"opacity": 1}, .5)
    else:
        sys.exit(f"render_hf: scene type {typ} isn't built yet")
    # beat notes (a caption under the picture), for stage scenes
    if typ == "stage":
        for k, b in enumerate(beats):
            if b.get("note"):
                h.append(f'<div class="note" id="{sid}n{k}">{rich(b["note"])}</div>')
                A.fromto(f"#{sid}n{k}", t0 + s["_beat_at"][k], {"opacity": 0, "y": 30}, {"opacity": 1, "y": 0}, .4)
                nxt = next((s["_beat_at"][j] for j in range(k + 1, len(beats)) if beats[j].get("note")), None)
                if nxt: A.to(f"#{sid}n{k}", t0 + nxt - .3, {"opacity": 0}, .25)
    return h


def build_html(ep):
    total = sum(s["dur"] for s in ep["scenes"]); A = Anim(); parts = []; t0 = 0.0
    for i, s in enumerate(ep["scenes"]):
        body = "".join(build_scene(i, s, t0, A))
        parts.append(f'<div class="scene clip" id="s{i}" data-start="{t0:.3f}" data-duration="{s["dur"]:.3f}" data-track-index="{i + 2}">{body}</div>')
        t0 += s["dur"]
    A.to("#barfill", 0, {"width": "100%"}, total, "none")
    # the ending never freezes: the last scene drifts slowly, then everything fades out in the last 0.8 s
    last = len(ep["scenes"]) - 1; t_last = total - ep["scenes"][-1]["dur"]
    A.add(f'tl.to("#s{last} .cam",{{scale:"+=0.05",duration:{ep["scenes"][-1]["dur"]:.3f},ease:"none"}},{t_last:.3f});')
    A.to("#root", total - .8, {"opacity": 0}, .8, "power1.in")
    return f"""<!doctype html>
<html lang="en" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920">
<script src="{GSAP}"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{total:.3f}" data-width="1080" data-height="1920">
<div id="grid" class="clip" data-start="0" data-duration="{total:.3f}" data-track-index="0"></div>
<div class="clip" data-start="0" data-duration="{total:.3f}" data-track-index="1"><div id="badge">{html.escape(R.ACCOUNT["brand_name"].upper())}</div><div id="epnum">EP {ep["id"]:02d}</div><div id="bar"><div id="barfill"></div></div></div>
{chr(10).join(parts)}
</div>
<script>
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(A.js)}
window.__timelines["main"] = tl; tl.seek(0);
</script></body></html>"""


def render(ep):
    d = R.ep_dir(ep["id"]); hf = os.path.join(d, "hf"); os.makedirs(hf, exist_ok=True)
    plan = R.make_vo(ep)
    for i, (s, cues) in enumerate(zip(ep["scenes"], plan)):        # same narration checks as render.py
        spans = sorted((st, st + len(c) / 24000) for st, c in cues)
        for (a0, a1), (b0, _) in zip(spans, spans[1:]):
            if b0 - a1 < .8: sys.exit(f"EP{ep['id']} scene {i + 1}: only {b0 - a1:.2f} s between two lines (need 0.8 s)")
        if spans[-1][1] > s["dur"]: sys.exit(f"EP{ep['id']} scene {i + 1}: narration runs past the scene")
    wav = os.path.join(d, "voice_mix.wav"); R.make_audio(ep, wav, plan)
    open(os.path.join(hf, "index.html"), "w", encoding="utf-8").write(build_html(ep))
    json.dump({"$schema": "https://hyperframes.heygen.com/schema/hyperframes.json", "paths": {"assets": "assets"}}, open(os.path.join(hf, "hyperframes.json"), "w"))
    json.dump({"id": f"ep{ep['id']}", "name": f"ep{ep['id']}"}, open(os.path.join(hf, "meta.json"), "w"))
    silent = os.path.join(hf, "silent.mp4")
    r = subprocess.run(["npx", "-y", f"hyperframes@{HF_VERSION}", "render", "--output", silent], cwd=hf, capture_output=True, text=True)
    if r.returncode or not os.path.exists(silent): sys.exit("hyperframes render failed:\n" + r.stdout[-2000:] + r.stderr[-2000:])
    mp4 = os.path.join(d, f"ep{ep['id']}.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "18", "-r", str(R.FPS), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
                    "-shortest", "-movflags", "+faststart", mp4], check=True)
    os.remove(wav)
    rows, t0 = [], 0.0
    for i, (s, cues) in enumerate(zip(ep["scenes"], plan)):
        texts = [s["vo"]] + [b["vo"] for b in s.get("beats", [])] + ([s["vo_answer"]] if s.get("vo_answer") else [])
        for (st, c), txt in zip(cues, texts):
            rows.append(f"| {t0 + st:5.1f} s | {t0 + st + len(c) / 24000:5.1f} s | {i + 1} {s['type']} | {txt.replace('[pause]', '(pause)')} |")
        t0 += s["dur"]
    open(os.path.join(d, "review_sheet.md"), "w", encoding="utf-8").write(
        f"# EP{ep['id']} review sheet: {ep['title']}\n\nLength {t0:.1f} s (HyperFrames). Every narration line and when it is spoken.\n\n"
        "| Starts | Ends | Scene | Line |\n|---|---|---|---|\n" + "\n".join(rows) + "\n")
    open(os.path.join(d, "caption.txt"), "w", encoding="utf-8").write(ep.get("caption", ""))
    print(mp4); return mp4


if __name__ == "__main__":
    if "--spec" in sys.argv: ep = json.load(open(sys.argv[sys.argv.index("--spec") + 1], encoding="utf-8"))
    else:
        i = int(sys.argv[sys.argv.index("--id") + 1]); ep = next(e for e in R.load_topics() if e["id"] == i)
    render(ep)
