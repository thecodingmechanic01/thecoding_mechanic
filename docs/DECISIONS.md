# Decisions: the single source of truth

**Read this first.** It says which rules are current and which earlier ones were replaced, so no
session has to piece it together from older notes. When a new decision is made: add a row to the
history, mark what it replaces as superseded, and update the "Current rules" list. Don't append
amendments to other docs.

Last cleaned up: 3 Dec 2026.

---

## Current rules (as of 3 Dec 2026)

| Topic | Rule | Defined in |
|---|---|---|
| Language neutral | **Permanent (from EP33): we teach programming fundamentals, not Python.** Narration never names Python, JavaScript, Java, C or any language; explain what the computer does, not how a language does it. Code may use Python-style notation, but no language-specific keywords (e.g. `global`) and no syntax lessons; use pseudocode or a label "example code" where needed. | `content/voice.md` "Scope" |
| Script | **The owner writes each day's script (from EP33, 2 Dec).** Claude doesn't rewrite the narration. Claude checks it (facts, answer letters, numbers matching the screen), says what it changed and why, and adds only on-screen notes that explain new code words (teach from zero). | `docs/WORKFLOW.md` "Daily reel" |
| Voice | **ElevenLabs through the owner's ElevenLabs MCP (not Composio):** voice Bella (`hpp4J3VqNfWAUOO0d1Us`), model `eleven_v4`, one take for the whole script (`generations_count` 1, never re-run to retry). Free plan: 10,000 credits a month, about 600 to 900 per reel. Kokoro only if ElevenLabs is unavailable, and say so. | `docs/WORKFLOW.md` "Daily reel" |
| Format (story reels) | From EP33: a story with stakes, escalating to the reveal of how the code works, then a challenge with silent thinking time before any answer. HyperFrames renderer, built by hand per episode in `output/ep<id>_story/hf/`. About 60 s. | `docs/WORKFLOW.md` "Daily reel" |
| Understandable | A beginner understands every line the first time they hear it. Simple, everyday words. | `CLAUDE.md` Rule 1 |
| Scope | Teach coding concepts, not the Python language. Python-style code only because it's easiest to read. No #python hashtags. | `content/voice.md` "Scope" |
| Teach from zero | **Assume viewers have never written a line of code.** Teach coding from zero, not coding words. Every new coding word is explained in plain words the moment it appears. | `PRODUCTION_STANDARD.md` §1 |
| Format | Everyday life + the problem (the hook) → real-world analogy → introduce the concept → a very small code example → explain every new word → a second layer or common mistake → simple visual recap. A guess with a 5-second countdown only on everyday logic. | `docs/PRODUCTION_STANDARD.md` §1 |
| Length | **About a minute of real teaching: 55 to 90 s** (QA enforces from EP22). Length comes from value, never padding. | `PRODUCTION_STANDARD.md` §1 |
| Hooks | Open on an everyday situation and its problem (from EP27); challenge, surprise or prediction only in everyday terms. Never start with an explanation, a definition, "In programming…", "Today…", or by announcing the countdown ("3 seconds…"). The spoken hook gives a reason to care. Three scored candidates of different archetypes per episode. | `PRODUCTION_STANDARD.md` §2–3 |
| Clarity of hooks | A beginner understands the hook in 2 seconds, and someone who has never heard of the concept can have a go at it. Guess questions (with a countdown) only from everyday logic or earlier episodes; for a new concept, show the surprising result first and ask how. | `PRODUCTION_STANDARD.md` §2 |
| Analogy | **Every episode has a real-world analogy**, right after the reveal, mapping one-to-one onto the code. | `PRODUCTION_STANDARD.md` §1 |
| Variety | Rotate hook archetypes (no repeat within 2 episodes), opening scene type and ending type (no repeat from the previous episode). Consistent brand, varied scenes. | `PRODUCTION_STANDARD.md` §2, §4 |
| Endings | Part of the lesson (takeaway, contrast, challenge, application, series). No "follow for more", no forced call to action. | `PRODUCTION_STANDARD.md` §7 |
| Audio | **Teaching reels: voice only, no music.** Evening carousel posts: a music track, added by the user in the Instagram app. | `docs/STYLE.md` |
| Carousels | One every evening at 7:30 pm IST: a normal **carousel post with music** (10 slides, 1080×1350). The API can't add music, so Claude prepares the slides, caption and a music mood and sends them; the user posts from the Instagram app and picks the track. | `docs/CAROUSEL_STANDARD.md` |
| Code on screen | **At most two code scenes per reel** (from EP25); uses and mistakes are shown as pictures and plain words. Keywords are always "the word break", explained in plain words the moment they appear. | `PRODUCTION_STANDARD.md` §1, `content/voice.md` |
| Review | **Nothing posts until the user has watched the final video.** Render a day ahead and send the video with its review sheet (`output/ep<id>/review_sheet.md`: every line and when it starts). Never reuse an earlier episode's example. | this file, `content/voice.md` |
| Approval and scheduled posting | **From 3 Dec:** when the owner approves a finished video, Claude uploads that exact file to Composio storage and records `approved` (date, video, sha256, s3key, length) in `topics.json`. The scheduled daily run posts **only** approved episodes; it never writes, voices or renders one. The old `topics.json` scenes pipeline (Kokoro, `run_daily.py`) is legacy: old episodes and regression checks only. | `docs/SCHEDULE_PROMPTS.md`, `docs/WORKFLOW.md` "Daily reel" |
| Narration | Written for the ear (if it feels rushed, say less; never slow the voice or stretch the gaps): no symbols, "the word and" (never "and and or"), short sentences, every word the voice can say. | `content/voice.md` |
| Brief | Each episode from EP22 has a `brief` in `topics.json`; `pipeline/lint_content.py` fails it if anything is missing. | `PRODUCTION_STANDARD.md` §10 |
| Comments | Reply to every comment, warmly: praise the attempt, give the answer and the reason, and find what was right about a wrong answer. Never just "wrong". | `content/voice.md` "Replying to comments" |
| Posting | **Every day: one reel at 07:17 UTC (12:47 pm IST) and one carousel at 14:00 UTC (7:30 pm IST).** Never two reels within 24 h. Render once, publish once. **Never delete and repost** to fix reach. Instagram + YouTube Shorts via Composio. | `docs/SCHEDULE_PROMPTS.md`, `docs/WORKFLOW.md` |
| Series order | The user decides it. Queue and analogies: `docs/PLAN_NEXT_10.md`. If a topic is inserted, renumber the unposted episodes after it and re-render them. | `CLAUDE.md`, `PLAN_NEXT_10.md` |
| 14-day experiment | **26 Nov to 9 Dec:** something moves from frame one (no static title card); analogy by about 3 to 8 s; reels about 60 s; hooks scored /25 on movement, relatability, curiosity, clarity, relevance; metrics at 24 h and 72 h; a daily carousel; post at 12:47 exactly. Reviewed 9 Dec; nothing becomes permanent before the owner decides. | `docs/EXPERIMENT_14DAY.md` |
| Long-form | Weekly stickman video: **on hold**, don't build or schedule it until the user says so. | `docs/LONGFORM.md` |

## Targets and the next review

Judged at 24 h and 72 h (from 26 Nov; earlier reviews used 48 h), posted in a normal slot, against our own baseline (median of the
last 10 reels), not generic benchmarks.

| Metric | Baseline (EP15 to EP21) | Target |
|---|---|---|
| Average watch, % of length | 6 to 22% | 35% or more |
| Median views (Instagram) | 30 (EP16 to EP20) | 200 or more |
| Comments | 0 on Instagram | at least 1 on half the reels |
| Saves + shares per reel | 0 to 1 | 2 or more |
| Follows per 1,000 views | about 5 | 10 or more (the main goal) |

**Next review: 9 Dec 2026** (the end of the 14-day experiment, `docs/EXPERIMENT_14DAY.md`). Raw numbers:
`content/research/metrics.csv`, which from 3 Dec also records skip rate, hook type, renderer, the actual
posting time and the reel's age at the pull. Earlier rows leave those blank.

## Where things are recorded

| What | Where |
|---|---|
| Rules for Claude (short) | `CLAUDE.md` |
| How a reel is built (structure, hooks, pacing, endings, review) | `docs/PRODUCTION_STANDARD.md` |
| What is said and how it sounds | `content/voice.md` |
| Look and sound of the video | `docs/STYLE.md` |
| Pipeline steps, commands, posting | `docs/WORKFLOW.md`, `docs/SCHEDULE_PROMPTS.md` |
| The next 10 episodes | `docs/PLAN_NEXT_10.md` |
| Stabilization plan for the story workflow (proposal) | `docs/PLAN_STABILIZE.md` |
| Every episode (scripts, briefs, what's posted) | `content/topics.json` (`posted` field = live) |
| Numbers per reel | `content/research/metrics.csv` (current); `analytics/posts.csv` (17 Nov snapshot of the older text reels) |
| Analyses behind decisions (data only) | `content/research/analytics-2026-11-19.md`, `channel-research.md`, `attention-ideas-2026-11-20.md`, `posting-time-test.md` |

---

## Decision history (newest first)

Status: **current**, **superseded** (replaced; don't follow), or **done** (one-off, finished).

| Date | Decision | Status | Why |
|---|---|---|---|
| 3 Dec | The scheduled daily run posts only owner-approved episodes (an `approved` record in `topics.json`); it no longer renders with Kokoro or writes new episodes. The `topics.json` scenes pipeline becomes legacy. metrics.csv gains skip rate, follows, hook type, renderer, posting time and age | **current** | The owner approved the stabilization plan's first steps. The old prompt still said "authorized … without asking" and wrote its own Kokoro episodes when the queue ran low, against the owner-script, ElevenLabs and watch-first rules. Metrics had stopped after EP31 |
| 2 Dec | Language neutrality made permanent; EP38 to EP40 renamed to general ideas (text as a list of characters; text to a list and back; values you can't change); a six-point review of every script before release | **current** | The owner: "I want the audience to learn how programming works, not accidentally think they are taking a Python course." EP33 and the story test named Python and used `global` |
| 2 Dec | The owner provides the script every day; Claude checks it, makes the voice with ElevenLabs (Bella, `eleven_v4`) through the owner's MCP and builds a story reel in HyperFrames | **current** | The owner liked the story-format test and EP33: "from now on I will provide the script every day". The owner asked for ElevenLabs instead of Kokoro, and not through Composio |
| 1 Dec | Earn the surprise: set up the expectation before the unexpected result. Voice emphasis comes from the script (key word last, a pause before every reveal) | **current** | The owner's review of the EP34 draft: "you get the pen, not the bag" came before the viewer knew they wanted the bag |
| 26 Nov | Pacing: a rushed reel gets fewer words, never a slower voice or longer silences | **current** | EP28: the user found a slower voice and longer gaps both unnatural |
| 26 Nov | 14-day growth experiment (owner's master brief): timings, hook scoring /25, 24 h and 72 h tracking, daily carousel, posting at 12:47 | **current** (until 9 Dec review) | Skip rates of 74 to 78% and 4 to 10 s watch on most reels; follows under 1 per 1,000 views |
| 25 Nov | Teach from zero: assume viewers have never coded; every reel goes everyday life → the problem → the concept → a tiny code example → every new word explained → a simple visual recap | **current** | The user: "Our goal is to teach coding from zero, not to impress people with coding terminology." EP27 is the first made this way |
| 23 Nov | Quality first: nothing posts without the user watching the final video (rendered a day ahead, with a review sheet of every narration line and its time); at least 0.8 s between narration lines (renderer enforces); set the scene before the twist; `[pause]` for deliberate beats; no reused examples | **current** | EP26 was written and posted in 20 minutes: colliding narration, a rushed opening, the battery example reused from EP24. The user called the drop in quality a failure |
| 23 Nov | The evening carousel is a carousel post with music: Claude prepares it, the user posts it from the Instagram app with a track | **current** | The user wants music on the carousel itself; Instagram's API can't attach music, only the app can |
| 23 Nov | The evening carousel posted as a slideshow reel with music (`carousel_reel.py`) | superseded (same day) | A misunderstanding: the user meant a carousel post with music, not a reel |
| 22 Nov | A carousel every evening at 14:00 UTC (7:30 pm IST); the reel stays at 07:17 UTC (12:47 pm IST) | **current** | The user's plan after the first carousel; the reel slot is where EP22 and EP24 broke out |
| 22 Nov | At most two code scenes per reel; keywords named as "the word X" and explained in plain words straight away | **current** | EP25's draft had four code scenes and slipped break and continue into sentences without saying clearly what they do |
| 22 Nov | No music: voice only (the lo-fi tune is switched off) | **current** | The user's call: the narration teaches, music adds nothing |
| 22 Nov | One reel a day at 07:17 UTC (12:47 pm IST); the two-slot posting-time test is closed | **current** | EP22 broke out while it had the feed to itself (1,117 views); EP23, posted 5 h later, got 109. A second daily reel competes with the first while it's being pushed |
| 21 Nov | Reply to every comment, warmly; a wrong answer gets praise for trying, the answer and reason, and what was right about it | **current** | First Instagram comment ("Yes?" on EP22) was a wrong answer; we want commenters to feel good and come back |
| 21 Nov | Ask viewers to guess only what they can work out without the new concept (everyday logic, earlier episodes). For a new concept, show the result first and ask how or why, with no countdown. `brief.guessable_because` required when the opening has a countdown | **current** | EP23 asked beginners to predict a for loop's output before teaching what a for loop is |
| 21 Nov | About a minute of real teaching (55 to 90 s); every reel adds where you'd use it and a common mistake or second layer; 5-second countdown; spoken hook gives a reason to care, never announces the countdown | **current** | Reels had shrunk to 42 to 46 s and felt thin; "3 seconds, yes or no?" wasn't attractive |
| 21 Nov | Every episode has a real-world analogy, right after the reveal | **current** | We're building foundations; it has to be easy |
| 21 Nov | Hook preference: challenge, code trap, surprise, prediction. Teach only after the viewer predicts. EP22 opens on a code challenge | superseded (25 Nov) by teach from zero | The real-life ticket question read like a classroom question, no tension |
| 21 Nov | Permanent production standard + rolling 10-episode plan; three scored hooks per episode; rotation; lint enforces the brief | **current** | Stop deciding hook, pacing and ending from scratch each episode |
| 20 Nov | Open on a real-life A/B question with a countdown; A/B question at the end of every reel; 30 to 45 s | superseded (21 Nov) | No tension; forced CTA; too short |
| 20 Nov | Narration says "the word and" / "the word or"; never "and and or" | **current** | "and and or" sounded like a stumble |
| 20 Nov | Concept-first opener: "In programming, X does Y…" with the name on screen | superseded (21 Nov) | Explanation-first hooks are now banned; the hook challenges, the analogy explains |
| 20 Nov | Code-challenge opener, 20 to 30 s, no analogy (first version) | superseded (20 Nov) | The user found it didn't say what the reel was teaching and didn't feel like a foundations channel |
| 20 Nov | At least 5 h between posts; no same-day delete-and-repost | **current** (one reel a day now gives 24 h) | Close posts and reposts got almost no reach |
| 20 Nov | Switch inserted as EP20; = vs == became EP21; and/or EP22, for loop EP23, while loop EP24 | done | The user's order |
| 19 Nov | Clear five-beat format (hook, analogy, breakdown, example, recap), 45 to 60 s (EP20 and EP21 were made this way) | superseded (21 Nov) by the production standard | |
| 19 Nov | Rule 1: every line understandable, in simple words | **current** | The puzzle-first reels were "impossible to follow" |
| 19 Nov | Teach concepts, not Python | **current** | |
| 19 Nov | Short puzzle-first reels, 30 to 45 s, comment ask in the first 5 s (EP18, EP19 first version) | superseded (19 Nov evening) | Confusing: opened on code not yet explained |
| 18 Nov | Posting-time test: two slots a day, 18 Nov to 1 Dec, compare 24 h views | superseded (22 Nov) by one reel a day | `content/research/posting-time-test.md` |
| 17 Nov | Voiced reels (Kokoro af_heart), blueprint visual style, one idea per reel | **current** | |
| 17 Nov | A generated lo-fi tune under the voice (later mixed very low, 0.04) | superseded (22 Nov) by voice only | |
| 17 Nov | 7-scene formula ending on a FOLLOW outro card, 70 to 120 s; quiz scene "Your turn, mechanic"; a compare scene in every episode | superseded | Replaced by the production standard; FOLLOW outro dropped (no "follow for more") |
| 17 Nov | Posting by Claude in Chrome or Windsor.ai | superseded (18 Nov) | Composio posts to Instagram and YouTube without a public file link |
