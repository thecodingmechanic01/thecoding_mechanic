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
SPOKEN_FAIL += [(r"\b(Python|JavaScript|Java|TypeScript|C\+\+|C#|Ruby|Rust|Golang|Kotlin|Swift)\b", "names a programming language (we teach fundamentals: say 'code' or 'the computer')")]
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
        lines = [(k, sc[k]) for k in ("vo", "vo_answer") if sc.get(k)]
        lines += [(f"beat {j + 1}", b["vo"]) for j, b in enumerate(sc.get("beats", []))]
        for key, text in lines:
            said = speakable(text.replace("[pause]", " "), ep.get("say"))   # [pause] = a deliberate beat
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


# ---------- production standard (docs/PRODUCTION_STANDARD.md), from EP22 ----------
STANDARD_FROM = 22
ARCHETYPES = {"prediction", "code-trap", "challenge", "surprise", "mistake", "comparison", "real-world",
              "mystery", "myth-busting", "visual-transformation"}
ENDINGS = {"takeaway", "contrast", "challenge", "application", "series", "cta"}
CRITERIA_OLD = ("stop", "curiosity", "clarity", "visual", "relevance")
# from EP28 (14-day experiment, docs/EXPERIMENT_14DAY.md): scored out of 25 on these
CRITERIA_NEW = ("movement", "relatability", "curiosity", "clarity", "relevance")
CRITERIA = CRITERIA_OLD
GAP_QUESTIONS = ("curiosity_gap", "viewer_wants", "answered_in_video", "works_standalone", "silent_first_frame")
BANNED_OPENERS = [r"^today\b", r"^in python\b", r"^in programming\b", r"^let'?s (understand|learn|talk)",
                  r"^have you ever wondered", r"^welcome\b", r"^hi\b", r"^hello\b", r"^hey\b",
                  r"^(a|an) \w+ is (a|an|the)\b"]
MAX_SCREEN_WORDS = 12          # one on-screen text line: no paragraphs


def total(c): return sum(int(v) for v in c["scores"].values())


def standard(ep, eps):
    """Problems with an episode's brief against the production standard; [] if it passes."""
    if ep["id"] < STANDARD_FROM: return []
    b = ep.get("brief"); p = []
    CRITERIA = CRITERIA_NEW if ep["id"] >= 28 else CRITERIA_OLD
    if not b: return ["no brief (docs/PRODUCTION_STANDARD.md section 10)"]
    for k in ("objective", "payoff", "archetype", "ending"):
        if not b.get(k): p.append(f"brief.{k} missing")
    for k in GAP_QUESTIONS:
        if not b.get(k): p.append(f"brief.{k} missing (hook readiness question)")
    c = b.get("hooks", [])
    if len(c) < 3: p.append("fewer than 3 hook candidates")
    arch = [h.get("archetype") for h in c]
    if len(set(arch)) < len(arch): p.append("hook candidates must use different archetypes")
    for h in c:
        if h.get("archetype") not in ARCHETYPES: p.append(f"unknown archetype {h.get('archetype')}")
        if set(h.get("scores", {})) != set(CRITERIA) or not all(1 <= int(v) <= 5 for v in h["scores"].values()):
            p.append(f"hook '{h.get('line', '')[:30]}' needs scores 1-5 for {', '.join(CRITERIA)}")
    if c and not p:
        best = max(c, key=lambda h: (total(h), h["scores"]["clarity"]))
        chosen = [h for h in c if h.get("chosen")]
        if len(chosen) != 1: p.append("mark exactly one hook candidate as chosen")
        elif total(chosen[0]) < total(best) and not b.get("override_reason"):
            p.append("chosen hook isn't the highest score (add brief.override_reason)")
        elif chosen[0]["archetype"] != b.get("archetype"): p.append("brief.archetype must match the chosen hook")
    if b.get("ending") not in ENDINGS: p.append(f"brief.ending must be one of {sorted(ENDINGS)}")
    # rotation: no archetype from the two previous episodes, no same opening scene as the previous one
    prev = [e for e in eps if e["id"] < ep["id"]]; prev.sort(key=lambda e: e["id"])
    for e in prev[-2:]:
        if e.get("brief", {}).get("archetype") == b.get("archetype"):
            p.append(f"archetype {b.get('archetype')} repeats EP{e['id']} (rotate hooks)")
    if prev and prev[-1]["id"] >= STANDARD_FROM and prev[-1]["scenes"][0]["type"] == ep["scenes"][0]["type"] \
            and not b.get("user_override"):     # the user can ask for a repeat; record why in brief.user_override
        p.append(f"opens with the same scene type as EP{prev[-1]['id']} ({ep['scenes'][0]['type']})")
    if prev and prev[-1].get("brief", {}).get("ending") == b.get("ending"):
        p.append(f"ending {b.get('ending')} repeats EP{prev[-1]['id']}")
    # every episode needs a real-world analogy, early (section 1: we're teaching foundations)
    # about a minute of real value: where they'll use it, plus a mistake or a second layer (section 1)
    for k in ("application", "extra_layer"):
        if not b.get(k): p.append(f"brief.{k} missing (about 60 s of real teaching: application + mistake/second layer)")
    if re.search(r"^(\d+|one|two|three|four|five|ten) seconds\b", ep["scenes"][0]["vo"].strip().lower()):
        p.append("the hook announces the countdown ('3 seconds...'): give a reason to care first (section 2)")
    for k in ("analogy", "analogy_maps"):
        if not b.get(k): p.append(f"brief.{k} missing (every episode needs a real-world analogy)")
    # a countdown means "guess": only fair if a beginner can work it out without the new concept
    s0 = ep["scenes"][0]
    if (s0["type"] in ("quiz", "ask") or s0.get("countdown")) and not b.get("guessable_because"):
        p.append("the opening asks for a guess with a countdown: add brief.guessable_because (how a "
                 "beginner works it out without the new concept), or show the result first and ask how")
    real = [i for i, s in enumerate(ep["scenes"]) if s["type"] in ("analogy", "chars", "ask", "card", "form", "board", "notice") or s.get("real_life")]
    if not real: p.append("no real-world analogy scene (analogy, chars, ask, or real_life: true)")
    elif real[0] > 2: p.append("the real-world analogy must come within the first three scenes")
    # not too much code (22 Nov): at most 2 scenes that show code; the rest is pictures and plain words
    if ep["id"] >= 25:
        n_code = sum(1 for s in ep["scenes"] if s["type"] in ("code", "run", "quiz"))
        if n_code > 2: p.append(f"{n_code} code scenes: at most 2 (show uses and mistakes as pictures, not more code)")
    # 14-day experiment (26 Nov): something moves from frame one, so no static title card opening
    if ep["id"] >= 28 and ep["scenes"][0]["type"] in ("hook", "statement"):
        p.append("opens on a static title card: open on something happening (docs/EXPERIMENT_14DAY.md)")
    first = ep["scenes"][0]["vo"].strip().lower()
    for pat in BANNED_OPENERS:
        if re.search(pat, first): p.append(f"opener matches a banned pattern ({pat}): hook before explanation")
    for s in ep["scenes"]:
        for k in ("sub", "note", "question", "answer", "stamp"):
            v = s.get(k)
            if isinstance(v, str) and len(re.sub(r"\{[co]:|\}", "", v).split()) > MAX_SCREEN_WORDS:
                p.append(f"{s['type']}.{k} is over {MAX_SCREEN_WORDS} words on screen")
        for b in s.get("beats", []):
            for k in ("text", "note"):
                v = b.get(k)
                if isinstance(v, str) and len(re.sub(r"\{[co]:|\}", "", v).split()) > MAX_SCREEN_WORDS:
                    p.append(f"{s['type']} beat {k} is over {MAX_SCREEN_WORDS} words on screen")
        if s["type"] == "statement" and "follow" in s["vo"].lower():
            p.append("no 'follow' asks in the ending (section 7)")
    return p


def lint(ep, eps=None):
    hook = ep["scenes"][0]["vo"].replace("[pause]", " ")
    script = "\n".join(" ".join([s["vo"]] + [b["vo"] for b in s.get("beats", [])] + ([s["vo_answer"]] if "vo_answer" in s else []))
                       for s in ep["scenes"]).replace("[pause]", " ")
    hs = tool("ig-reel/hookscore.py", "--json", text=hook)
    try:
        j = json.loads(hs); score = (j[0] if isinstance(j, list) else j)["score"]
    except Exception:
        m = re.search(r"(\d+\.\d)", hs); score = float(m.group(1)) if m else 0
    cap = tool("ig-caption/caption.py", "--keywords", ",".join(ep.get("keywords", [])), text=ep["caption"])
    hum = tool("ig-human/detect.py", text=script)
    tags = len(re.findall(r"#\w+", ep["caption"]))
    problems = []
    # The ig-reel hook score is advisory only. From EP22 the production standard decides what a hook
    # must be (see standard() above and docs/PRODUCTION_STANDARD.md section 2).
    if tags > 5: problems.append(f"{tags} hashtags (Instagram cap is 5)")
    if "FAIL" in cap: problems.append("caption has FAIL lines")
    sp_fail, sp_warn = spoken(ep)
    if re.search(r"#(learn)?python\b", ep["caption"], re.I): problems.append("caption has a Python hashtag (concepts, not a language)")
    if sp_fail: problems.append(f"{len(sp_fail)} narration line(s) Kokoro would misread")
    if eps is None: eps = json.load(open(os.path.join(ROOT, "content", "topics.json"), encoding="utf-8"))
    problems += standard(ep, eps)
    report = (f"EP {ep['id']}: hook score {score}\n\n--- CAPTION ---\n{cap}\n--- SCRIPT (humanizer) ---\n{hum}"
              f"\n--- SPOKEN CLARITY (Kokoro) ---\n" + ("\n".join(["FAIL " + x for x in sp_fail] + ["WARN " + x for x in sp_warn]) or "OK"))
    d = os.path.join(ROOT, "output", f"ep{ep['id']}"); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "content_report.txt"), "w", encoding="utf-8").write(report)
    print(f"EP {ep['id']:>3}  hook {score:5.1f}  tags {tags}  " + ("OK" if not problems else "PROBLEMS: " + "; ".join(problems)))
    return not problems


if __name__ == "__main__":
    every = json.load(open(os.path.join(ROOT, "content", "topics.json"), encoding="utf-8"))
    if len(sys.argv) > 1: eps = [e for e in every if e["id"] == int(sys.argv[1])]
    else: eps = [e for e in every if "posted" not in e]      # posted reels can't change any more
    # Story reels (from EP33) have no scenes: the six-point script review in docs/WORKFLOW.md checks
    # them. Only their caption rules are checked here.
    ok = True
    for e in eps:
        if "scenes" in e: ok = lint(e, every) and ok; continue
        tags = len(re.findall(r"#\w+", e.get("caption", "")))
        bad = [m for m, c in [(f"{tags} hashtags (want 5)", tags != 5),
                              ("first hashtag isn't #LearnToCode", not re.search(r"#\w+", e.get("caption", "")) or re.search(r"#\w+", e["caption"]).group() != "#LearnToCode"),
                              ("caption has a language hashtag", re.search(r"#(learn)?python\b", e.get("caption", ""), re.I))] if c]
        print(f"EP {e['id']:>3}  story reel  tags {tags}  " + ("OK" if not bad else "PROBLEMS: " + "; ".join(bad)))
        ok = ok and not bad
    sys.exit(0 if ok else 1)
