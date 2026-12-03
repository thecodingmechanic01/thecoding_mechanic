# Stabilization plan for the story-reel workflow (3 Dec 2026)

**Status (3 Dec):** the owner approved WP1, WP6 and the WP5 backfill. **Done:** WP1 (the approval
is an `approved` record in `topics.json` for now; it moves into `state.json` with WP3), WP6, and the
Instagram part of the WP5 backfill. **Still to do:** the YouTube part of the backfill (daily quota),
WP2 to WP4, `hook_report.py`, WP7. The rest is still a proposal. Once a work package is
approved and done, record it in `docs/DECISIONS.md` and the file that defines the rule.

**Scope:** make today's workflow (the owner's script, ElevenLabs voice, HyperFrames story reel)
reliable and repeatable. The creative direction, the owner's ownership of the script and the rule
"nothing posts until the owner has watched it" do not change.

Source: an outside architecture review (pasted by the owner on 3 Dec), checked against the repo
here. Each finding is marked **confirmed**, **partly confirmed** or **new** (found while checking).

---

## 1. How things work now

```
owner's script ─► six-point check ─► ElevenLabs voice (MCP, 1 take) ─► silence cuts by hand (ffmpeg)
   ─► index.html + GSAP by hand ─► npx hyperframes render ─► ffmpeg mux ─► contact sheet by eye
   ─► owner watches ─► "post" ─► Composio (Instagram, YouTube) ─► posted record in topics.json
   ─► metrics by hand in content/research/metrics.csv
```

- Steps 2 to 6 exist only as prose in `docs/WORKFLOW.md` "Daily reel". No script runs them.
- The older pipeline (`topics.json` scenes → `pipeline/render.py` or `render_hf.py` → Kokoro →
  `run_daily.py` → `qa.py`) still works and still made EP32 and EP34.
- `output/` is in `.gitignore`, so every voice take, timing file and render disappears when the
  cloud container is reclaimed. Only the page survives (`content/drafts/stories/ep<id>_index.html`).
- No scheduled tasks are set up right now (checked 3 Dec), so the automated posting prompt is not
  running. The risk is in the text, waiting to be pasted.

## 2. Problems and the evidence for each

| # | Problem | Verdict | Evidence in the repo |
|---|---|---|---|
| P1 | The automated posting prompt describes the old system | **confirmed, worse than reported** | `docs/SCHEDULE_PROMPTS.md` "Daily post": it renders with `run_daily.py` (Kokoro), says the owner "has authorized rendering and posting … without asking", and in step 3 tells Claude to **write new episodes itself** when fewer than 4 are unposted. Today 0 are unposted (EP22 to EP35 all posted), so a run would write a Kokoro episode and post it the next day. That breaks three current rules: the owner writes the script, ElevenLabs is the voice, and nothing posts before the owner watches it. `SETUP.md` step 7 points to the same prompt. |
| P2 | The story workflow can't be run, only followed | **confirmed** | `WORKFLOW.md` step 4 says "copy `hyperframes.json`/`meta.json` from `output/ep33_story/hf/`". That folder isn't in git (`output/` is ignored), so a fresh container can't do step 4. Cutting at the quietest point, the fades, the mux command and the length are all typed by hand each time; EP35 needed a fix because a cut split a word. |
| P3 | No record of how far an episode has got | **confirmed** | EP33 and EP35 have only `page`, `video`, `voice` and `posted` in `topics.json`. If a container is reclaimed after the voice is made, the take is lost and costs another 600 to 900 of the 10,000 monthly ElevenLabs credits. Nothing says "voiced, not yet rendered". |
| P4 | Metrics are collected but don't feed decisions | **confirmed, and the data has stopped** | `content/research/metrics.csv` has no rows after EP31 (30 Nov). EP32 to EP35, **including all three story-format reels**, are missing. It also lacks the columns `docs/EXPERIMENT_14DAY.md` requires: skip rate, follows, hook type, analogy, actual posting time. The 9 Dec review can't judge the story format without them. |
| P5 | Docs out of date | **confirmed** | `CLAUDE.md` says "Next … from 11.1 onward" while `PLAN_NEXT_10.md` is at 13.3 (EP36). `DECISIONS.md` says "Next review: 26 Nov 2026". `PLAN_NEXT_10.md` still opens with the EP22 to EP31 table written 21 Nov. `WORKFLOW.md` shows the old 8-step diagram above the story steps. |
| P6 | Git and commit/push inconsistency | **not confirmed** | History is session branches merged into the main branch; nothing is lost. The real gap is P3: the important files never reach git at all. |

**Agreed with the review's strategy:** the bottleneck is the first seconds and retention, not render
quality (`content/research/performance-research-2026-11-30.md`, `content-strategy-2026-11-26.md`).
So this plan stops at "reliable and measurable". It adds no new renderer, agent or engine.

## 3. Target workflow

One path, one command per step, and the state saved in git after each step:

```
content/episodes/ep<id>/
  script.md          the owner's script, as sent (never edited by Claude)
  check.md           the six-point review and the owner's answers
  vo_elevenlabs.mp3  the one ElevenLabs take (about 1 MB a minute: kept in git, so it is never paid for twice)
  timings.json       measured gaps, inserted silences, the start time of every line
  index.html         the HyperFrames page (replaces content/drafts/stories/ep<id>_index.html)
  review_sheet.md    every narration line and its start time (sent with the video)
  qa.json            results of the automatic checks
  state.json         which stage the episode is at, with timestamps and file hashes
output/ep<id>_story/  vo.wav, silent.mp4, ep<id>.mp4, contact_sheet.png (rebuilt from the above; not in git)
```

| Stage | Command | Input → output | It refuses when |
|---|---|---|---|
| script_received | `story.py new <id> script.md` | script → folder, state | the id is posted already |
| script_checked | `story.py check <id>` | runs every code block, writes the technical part of `check.md`; Claude adds points 1 to 5 | code fails or prints something other than the script says |
| voiced | Claude calls the ElevenLabs MCP once, then `story.py fetch-voice <id> <url>` | → `vo_elevenlabs.mp3` | a take already exists (no second generation) |
| timed | `story.py time <id>` | mp3 + the countdown places in the script → `vo.wav`, `timings.json` | a cut lands more than 40 ms from a quiet point |
| built | Claude writes `index.html` from `templates/story/`, keyed to `timings.json` | → page | — |
| rendered | `story.py render <id>` | page + `vo.wav` → `ep<id>.mp4` (HyperFrames, then mux and loudness) | the template files are missing |
| qa_passed | `story.py qa <id>` | → `qa.json`, `contact_sheet.png`, `review_sheet.md` | any check in WP4 fails |
| sent | Claude sends the video and review sheet | — | QA not passed |
| approved | the owner says "post"; Claude records it | — | — |
| posted | Composio steps (unchanged); `topics.json` `posted` record | — | not approved, or the media list shows it is already live |
| measured_24h / measured_72h | `story.py metrics <id>` writes the row Claude pulled from Composio | → `metrics.csv` | — |

`story.py status` lists every episode and its stage; `story.py next <id>` says the next step. A step
never redoes one whose output exists and matches its hash, so a new container carries on from where
the last one stopped.

## 4. Work packages, in order

### WP1 (P0): retire the old automated posting prompt. About 1 hour.
**Change:** `docs/SCHEDULE_PROMPTS.md`, `SETUP.md` (steps 6 and 7), `docs/WORKFLOW.md` (top diagram
and commands become "Legacy pipeline (EP32 and earlier)"), `docs/DECISIONS.md` (history row).
- The new "Daily post" prompt posts **only** an episode whose state is `approved`, and only that
  video (checked by its hash). It never writes, voices or renders an episode. With nothing approved it
  messages the owner ("nothing approved for today's 12:47 slot") and stops.
- Remove "authorized … without asking": the owner's "post", recorded in `state.json`, is the
  authorization.

**Done when:** `grep -n "run_daily\|ADD new episodes\|without asking" docs/SCHEDULE_PROMPTS.md`
finds nothing. A dry run of the prompt with no approved episode posts nothing and sends the message.

### WP2 (P0): one canonical story workflow, with its template in git. About 2 hours.
**Change:** new `templates/story/` (`hyperframes.json`, `meta.json`, a starter `index.html` with
the brand, the badge, the fade-out and a timeline that reads `timings.json`), `docs/WORKFLOW.md`
"Daily reel" (points at the template, not at `output/`), `content/topics.json` story entries point
to `content/episodes/ep<id>/`. Move `content/drafts/stories/ep33_index.html` and `ep35_index.html`
into `content/episodes/` (with `git mv`, so history is kept).
- `hyperframes.json` and `meta.json` are lost with the EP33 container: recreate them with
  `npx hyperframes@0.10.2 init` (or rebuild by hand) and prove them by re-rendering EP35's page.
- `render.py`, `render_hf.py`, `run_daily.py` and the `scenes` format stay, marked legacy: used only
  to re-render old episodes and as regression tests. No new episode uses them.

**Done when:** in a fresh container, `story.py render 35` builds EP35 from git alone, and its length
matches the posted EP35 within 0.1 s.

### WP3 (P1): `pipeline/story.py`: the steps as commands, plus state. About 1 day.
Subcommands from the table in section 3. Rules built in, so nobody has to remember them:
- `time`: `silencedetect=n=-35dB:d=0.3`; each cut moves to the lowest-energy 10 ms window within
  ±150 ms of the gap (ElevenLabs word times can be 0.15 s off); 25 ms fades in and out; the take is
  otherwise one piece; silent thinking time only where the script marks a countdown.
- `render`: `npx -y hyperframes@0.10.2 render`, then the mux from WORKFLOW.md (libx264 crf 18,
  `loudnorm=I=-14:TP=-1.5:LRA=11`, aac 192k), cut to the voice length plus the fade.
- `state.json` stores each finished stage with a time (UTC), its input and output files, and their
  SHA-256 hashes.

**Done when:** EP35 can be rebuilt from the voice to the final video with `time`, `render` and `qa`.
Every subcommand is safe to re-run. `fetch-voice` refuses when a take exists.

### WP4 (P1): automatic QA for story reels. About half a day.
`story.py qa <id>` (reusing `pipeline/qa.py` where it fits) checks:
- length 55 to 90 s; 1080×1920, 30 fps; H.264 and AAC; loudness −14 LUFS ±1;
- audio and video lengths match within 0.1 s; no silence over 6 s except a marked countdown;
- no click at a cut (the jump between samples at each cut stays under a set limit);
- motion from frame one (frames 0 and 15 differ);
- the code check from WP3 passed; no language name in the narration (the list in `content/voice.md`
  "Scope");
- writes `contact_sheet.png` (a frame every 2 s) for the by-eye check of overlaps and hidden text,
  which stays a human step.

**Done when:** the posted EP33 and EP35 pass, and planted faults (a 0.5 s audio offset, a cut
mid-word, an 8 s silence) each fail with a message that says what and where.

### WP5 (P2): metrics that feed the next script. About half a day, then 10 minutes a day.
**Change:** `content/research/metrics.csv` (new columns: `skip_rate, follows, hook_type,
opening_visual, analogy_at_s, posted_time_utc, renderer`), and a new `pipeline/hook_report.py`.
- Backfill EP32 to EP35 at 24 h and 72 h from Composio (blank where the API doesn't give a number;
  never estimate one).
- `hook_report.py` groups reels by hook type, opening visual and renderer: median skip rate,
  average watch %, saves + shares, follows per 1,000. It prints sample sizes and marks any group under
  3 reels as "signal, not proof".
- Before each script check, Claude adds one line to `check.md`: what the data says about this
  script's hook type. It's information for the owner, not a rewrite.

**Done when:** metrics.csv has EP32 to EP35, and `hook_report.py` runs and is quoted in the 9 Dec
review.

### WP6 (P2): bring the docs up to date. About 1 hour.
`CLAUDE.md` ("Next" points at EP36, 13.3), `docs/DECISIONS.md` (next review 9 Dec; the story workflow
in "Where things are recorded"), `docs/PLAN_NEXT_10.md` (drop the EP22 to EP31 table into a short
"done" note, keep 10 upcoming), `docs/WORKFLOW.md` (story workflow first, legacy after).

**Done when:** each fact appears in one place: the next episode, the next review date and the
workflow steps.

### WP7 (P3): the 9 Dec review. A decision milestone, not build work.
Run on the data from WP5, following `docs/EXPERIMENT_14DAY.md` "Review on 9 Dec". The owner decides
keep, change or stop. **If the review changes the format, only `templates/story/` changes;** WP1 to
WP5 hold for any format, which is why they come first.

### Not doing
New renderers, more agents, automatic script writing, automatic posting without the owner's "post",
and the weekly long-form video (on hold).

## 5. Files that change

| File | WP |
|---|---|
| `docs/SCHEDULE_PROMPTS.md`, `SETUP.md` | 1 |
| `templates/story/*` (new), `content/episodes/` (new; EP33 and EP35 moved in) | 2 |
| `pipeline/story.py` (new), `pipeline/qa.py` (shared helpers) | 3, 4 |
| `pipeline/hook_report.py` (new), `content/research/metrics.csv` | 5 |
| `docs/WORKFLOW.md`, `docs/DECISIONS.md`, `CLAUDE.md`, `docs/PLAN_NEXT_10.md` | 1, 2, 6 |
| `content/topics.json`: story entries' paths only; **posted fields unchanged** | 2 |
| `tests/test_story.py` (new) | 3, 4 |

## 6. Regression tests (`python3 -m pytest tests/`, under 1 minute; no network, no credits)

1. **Posted episodes don't change:** a stored hash of every `posted` episode in `topics.json`
   (scenes, caption, posted record) must match. Guards the rule that a live episode never changes.
2. **The legacy pipeline still works:** `python3 pipeline/lint_content.py` passes on EP22 to EP32 as it
   does today.
3. **Cutting is clean:** on a synthetic voice (tones with 0.4 s gaps), `time` inserts 5 s at a marked
   gap; the result is the original length + 5 s ± 10 ms, with no sample jump over the limit at the cut.
4. **A cut never lands inside a word:** a gap marked 150 ms off still cuts inside the silence.
5. **QA catches faults:** the planted faults from WP4 fail; a clean synthetic reel passes.
6. **State resumes:** after `time` is run twice, the hashes are unchanged and the second run does nothing.
7. **The posting prompt is safe:** a text check that `SCHEDULE_PROMPTS.md` holds no old-pipeline commands.

One slow test, run by hand before a template change: re-render EP35 from git and compare its length
and contact sheet with the posted video (WP2).

## 7. Suggested schedule
- **3 to 4 Dec:** WP1 and WP6 (docs only; removes the biggest risk at once), WP5's backfill (so the
  data exists before the review).
- **4 to 8 Dec:** WP2, then WP3 and WP4, used on the daily reels as they're built.
- **9 Dec:** WP7, the review.
