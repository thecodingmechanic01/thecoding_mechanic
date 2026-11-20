"""Content checks using the instagram-agent-skill tools (.claude/skills/ig-*), run before rendering.

  python pipeline/lint_content.py 15        # one episode
  python pipeline/lint_content.py           # all episodes

Per episode:
  hook     ig-reel/hookscore.py on the first spoken line    (advisory only: clarity comes first)
  caption  ig-caption/caption.py: feed preview, length, max 5 hashtags, one ask
  script   ig-human/detect.py on the full voiceover          (flags AI-sounding wording)
  spoken   every vo line as Kokoro will read it (after render.speakable): fail on symbols,
           brackets or abbreviations it would mispronounce; warn on em dashes and long sentences
           (rules: content/voice.md, "Writing for the ear")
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


SPOKEN_FAIL = [(r"[=<>*%\[\]{}`#_|\\^~]", "code symbol"), (r"\w/\w", "slash"), (r"[()]", "brackets"),
               (r"\b(e\.g|i\.e|etc)\b\.?", "abbreviation"), (r"\bvs\.?\b", "'vs' (say 'versus')")]
SPOKEN_FAIL += [(r"\bPython\b", "names Python (we teach concepts, not a language: say 'code' or 'the computer')")]
SPOKEN_WARN = [(r"—|--", "em dash (use a comma or a full stop)"),
               (r"\b(an|the) (if|else|elif)\b(?! (statement|check|block|chain|line|part|keyword|if))",
                "bare keyword (say 'an if statement', 'the else block')")]
MAX_WORDS = 25


HETERONYMS = {"read", "live", "lead", "close", "record", "object", "present", "content", "minute", "wind",
              "tear", "row", "bass", "wound", "produce", "refuse", "desert", "invalid", "project", "subject"}
_DICT = None


def unknown_words(said):
    """Words Kokoro would have to guess at: not in the CMU pronouncing dictionary, not respelled,
    not approved in content/pronunciations.json."""
    global _DICT
    if _DICT is None:
        import cmudict
        from render import PRONOUNCE
        _DICT = set(cmudict.words()) | {w.lower() for w in PRONOUNCE["approved"]}
    out = []
    def known(p):                       # the word itself, or a plain -s/-es/-ed/-ing form of a known word
        return p in _DICT or any(p.endswith(x) and p[:-len(x)] in _DICT for x in ("s", "es", "ed", "d", "ing"))
    for w in re.findall(r"[A-Za-z][A-Za-z'-]*[A-Za-z]|[A-Za-z]", said):
        lw = w.lower()
        if lw in _DICT: continue
        parts = [p for p in re.split(r"[-']", lw) if p and p != "s"]
        if not all(known(p) for p in parts): out.append(w)
    return out


def spoken(ep):
    """Checks narration the way the listener hears it. Returns (fails, warnings)."""
    sys.path.insert(0, os.path.join(ROOT, "pipeline"))
    from render import speakable
    fails, warns = [], []
    for i, sc in enumerate(ep["scenes"]):
        for key in ("vo", "vo_answer"):
            if not sc.get(key): continue
            said = speakable(sc[key], ep.get("say"))
            where = f"scene {i + 1} {key}"
            for pat, what in SPOKEN_FAIL:
                if re.search(pat, said): fails.append(f"{where}: {what}: {said!r}")
            for pat, what in SPOKEN_WARN:
                if re.search(pat, said): warns.append(f"{where}: {what}")
            for w in unknown_words(said):
                fails.append(f"{where}: '{w}' is not a dictionary word; respell it or add it to "
                             "content/pronunciations.json after checking it with pipeline/say_check.py")
            for w in set(re.findall(r"[a-z]+", said.lower())) & HETERONYMS:
                warns.append(f"{where}: '{w}' has two pronunciations; listen to this line")
            for sent in re.split(r"[.!?]+", said):
                if len(sent.split()) > MAX_WORDS: warns.append(f"{where}: {len(sent.split())}-word sentence, split it")
    return fails, warns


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
    # Hook score is advisory: it rewards curiosity-bait openers, and on 19 Nov the user found those
    # confusing. A clear opener that says what the concept is and why it matters comes first.
    if tags > 5: problems.append(f"{tags} hashtags (Instagram cap is 5)")
    if "FAIL" in cap: problems.append("caption has FAIL lines")
    sp_fail, sp_warn = spoken(ep)
    if re.search(r"#(learn)?python\b", ep["caption"], re.I): problems.append("caption has a Python hashtag (concepts, not a language)")
    if sp_fail: problems.append(f"{len(sp_fail)} narration line(s) Kokoro would misread")
    report = (f"EP {ep['id']}: hook score {score}\n\n--- CAPTION ---\n{cap}\n--- SCRIPT (humanizer) ---\n{hum}"
              f"\n--- SPOKEN CLARITY (Kokoro) ---\n" + ("\n".join(["FAIL " + x for x in sp_fail] + ["WARN " + x for x in sp_warn]) or "OK"))
    d = os.path.join(ROOT, "output", f"ep{ep['id']}"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "content_report.txt"), "w", encoding="utf-8").write(report)
    print(f"EP {ep['id']:>3}  hook {score:5.1f}  tags {tags}  " + ("OK" if not problems else "PROBLEMS: " + "; ".join(problems)))
    return not problems


if __name__ == "__main__":
    eps = json.load(open(os.path.join(ROOT, "content", "topics.json"), encoding="utf-8"))
    if len(sys.argv) > 1: eps = [e for e in eps if e["id"] == int(sys.argv[1])]
    else: eps = [e for e in eps if "posted" not in e]        # posted reels can't change any more
    sys.exit(0 if all([lint(e) for e in eps]) else 1)
