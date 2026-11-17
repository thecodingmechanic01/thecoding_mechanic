"""Content checks using the instagram-agent-skill tools (.claude/skills/ig-*), run before rendering.

  python pipeline/lint_content.py 15        # one episode
  python pipeline/lint_content.py           # all episodes

Per episode:
  hook     ig-reel/hookscore.py on the first spoken line    (fail if < 50)
  caption  ig-caption/caption.py: feed preview, length, max 5 hashtags, one ask
  script   ig-human/detect.py on the full voiceover          (flags AI-sounding wording)
Writes output/ep<id>/content_report.txt. Exit 1 if a hard rule fails.
"""
import json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SK = os.path.join(ROOT, ".claude", "skills")
PY = sys.executable


def tool(rel, *args, text=None):
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write(text or ""); p = f.name
    try:
        env = dict(os.environ, PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
        r = subprocess.run([PY, os.path.join(SK, rel), p, *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", env=env)
        return (r.stdout or "") + (r.stderr or "")
    finally:
        os.remove(p)


def lint(ep):
    hook = ep["scenes"][0]["vo"]
    script = "\n".join(s["vo"] + (" " + s["vo_answer"] if "vo_answer" in s else "") for s in ep["scenes"])
    hs = tool("ig-reel/hookscore.py", "--json", text=hook)
    try:
        j = json.loads(hs); score = (j[0] if isinstance(j, list) else j)["score"]
    except Exception:
        m = re.search(r"(\d+\.\d)", hs); score = float(m.group(1)) if m else 0
    cap = tool("ig-caption/caption.py", "--keywords", ",".join(ep.get("keywords", [])), text=ep["caption"])
    hum = tool("ig-human/detect.py", text=script)
    tags = len(re.findall(r"#\w+", ep["caption"]))
    problems = []
    if score < 50: problems.append(f"hook score {score} < 50")
    if tags > 5: problems.append(f"{tags} hashtags (Instagram cap is 5)")
    if "FAIL" in cap: problems.append("caption has FAIL lines")
    report = f"EP {ep['id']}: hook score {score}\n\n--- CAPTION ---\n{cap}\n--- SCRIPT (humanizer) ---\n{hum}"
    d = os.path.join(ROOT, "output", f"ep{ep['id']}"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "content_report.txt"), "w", encoding="utf-8").write(report)
    print(f"EP {ep['id']:>3}  hook {score:5.1f}  tags {tags}  " + ("OK" if not problems else "PROBLEMS: " + "; ".join(problems)))
    return not problems


if __name__ == "__main__":
    eps = json.load(open(os.path.join(ROOT, "content", "topics.json"), encoding="utf-8"))
    if len(sys.argv) > 1: eps = [e for e in eps if e["id"] == int(sys.argv[1])]
    sys.exit(0 if all([lint(e) for e in eps]) else 1)
