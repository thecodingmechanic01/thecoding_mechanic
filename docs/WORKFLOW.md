# The workflow

How an episode goes from idea to a posted reel. **What a reel must contain** (structure, hooks,
analogy, length, endings) is in `docs/PRODUCTION_STANDARD.md`; **which rules are current** is in
`docs/DECISIONS.md`. This file covers the steps and the tools.

```
 1 PLAN ─► 2 BRIEF ─► 3 WRITE ─► 4 CHECK ─► 5 VOICE + RENDER ─► 6 QA ─► 7 POST ─► 8 MEASURE ─┐
    ▲                                       └──── pipeline/run_daily.py ────┘                  │
    └───────────────────────── review every 3 reels / weekly ◄──────────────────────────────┘
```

| Step | Tool | Input → output |
|---|---|---|
| 1 Plan | `docs/PLAN_NEXT_10.md` | the next topic, its hook archetype, analogy, opening scene and ending |
| 2 Brief | `content/topics.json` → `brief` | objective, payoff, five hook-readiness answers, 3 scored hooks, analogy and what maps to what, application, mistake or second layer, ending |
| 3 Write | `content/topics.json` → `scenes`, `caption` | narration per `content/voice.md`; scenes per the standard |
| 4 Check | `pipeline/lint_content.py` | brief complete, banned openers, rotation, analogy, on-screen text length, pronunciation, caption rules → `output/ep<id>/content_report.txt` |
| 5 Voice + render | `pipeline/render.py` (Kokoro `af_heart`, speed 0.9) | `output/ep<id>/ep<id>.mp4`, 1080×1920, 30 fps; scene length follows the narration |
| 6 QA | `pipeline/qa.py` + a frame grid by eye | format, 55 to 90 s from EP22, about −14 LUFS, `contact_sheet.png`; nothing runs off a card; run every code example and check it prints what the narration says |
| 7 Post | Composio (see below) | Instagram Reel + YouTube Short; record `posted` in `topics.json` |
| 8 Measure | Composio insights → `content/research/metrics.csv` | per reel: views, reach, skip rate, average watch, % watched, likes, comments, saves, shares |

## Commands
```bash
python3 pipeline/lint_content.py            # check every unposted episode (fast, no render)
python3 pipeline/lint_content.py 22         # one episode
python3 pipeline/run_daily.py               # check → voice → render → QA the next unposted episode
python3 pipeline/run_daily.py --id 22       # a specific episode
python3 pipeline/qa.py 22                   # QA an existing render again
```
On Windows use `.venv\Scripts\python` instead of `python3` (set up with `scripts/setup.ps1`).
In a Claude cloud session run `bash scripts/setup_cloud.sh` once per container first: it installs
kokoro-onnx and the model files from GitHub releases (Hugging Face is blocked there), and the
renderer uses Linux stand-in fonts. A one-minute reel renders in about 2 minutes in the cloud.

## New renderer: HyperFrames (30 Nov, being tried)
`python3 pipeline/render_hf.py --id <n>` (or `--spec file.json` for a draft) builds each scene as a web
page (HTML + GSAP) and renders it with HyperFrames (Node 22, `npx hyperframes@0.10.2`), then adds the
same Kokoro voice. Real camera moves (zoom, pan), one yellow highlight at a time, scenes that flow
instead of slides. Same narration checks and review sheet as render.py. Scene types and fields are
documented at the top of `pipeline/render_hf.py`; the HTML project stays in `output/ep<id>/hf/`.
First episode made with it: the EP34 draft, `content/drafts/ep34_lists_hf.json`.

## Scenes (`content/topics.json`)
Episode fields: `id`, `slug`, `title`, `keywords` (2 search phrases that must appear in the caption),
`brief`, `scenes`, `caption`, and `posted` once it's live. Colour words with `{c:cyan}` / `{o:orange}`.

| type | What it shows | Fields |
|---|---|---|
| `run` | code card + live OUTPUT panel; optional battery-style meter, stamp, countdown | `label`, `lines`, `active`, `output`, `out_gap`, `rows`, `run_at` or `countdown`, `question`, `kicker`, `meter` {min, max, unit, start}, `forever`, `stamp`, `note`, `open`, `vo`, `vo_answer` |
| `quiz` | code + question + 5 s countdown + reveal | `label`, `lines`, `active`, `question`, `answer`, `badge`, `open`, `vo`, `vo_answer` |
| `ask` | real-life question with A/B choices + countdown + reveal | `kicker`, `question` [lines], `options` [A, B], `correct`, `answer`, `vo`, `vo_answer` |
| `analogy` | REAL LIFE: a road splitting into choices with icons | `title`, `fork_icon`, `items` [{`icon`, `label`}], `item_gap`, `vo` |
| `chars` | REAL LIFE: beads on a string (cards, letters) | `kicker`, `title`, `chars`, `index`, `item_gap`, `note`, `vo` |
| `code` | code typed live, executing lines light up | `label`, `lines`, `active`, `note`, `instant` (no retyping), `vo` |
| `eval` | step-by-step evaluation | `kicker`, `steps`, `step_gap` (time steps to the narration), `note`, `vo` |
| `compare` | two cards side by side | `kicker`, `left`/`right` {`head`, `body`, `color` c or o}, `sub`, `vo` |
| `statement` | the payoff card | `title` [lines], `sub`, `vo` |
| `hook` | big title card | `title`, `sub`, `vo` |
| `card` | REAL LIFE: a written card (a recipe), copied many times or used many times; a mistake marked and fixed | `kicker`, `title`, `lines`, `copies`, `wrong` (line index), `wrong_on`, `fix_to`, `uses`, `beats`, `open` |

**`beats`** (`card`, `code`): narration in short lines, each `{vo, ...}`; the picture changes when its
line starts (copies, wrong_on, fixed, uses, note for `card`; `lines` lit + caption `text` for `code`,
with `first` for what shows during the scene's own `vo`). `run_after_vo` on a `run` scene runs the code
after the explanation. The renderer writes `output/ep<id>/review_sheet.md` (every line and its start time).

`"open": true` makes a scene fully visible on frame 0 (for openings). Icons for `analogy`: umbrella,
sun, box, scale, light_red/yellow/green, check, cross, question. Code lines: 26 characters or fewer.
`outro` (the old FOLLOW card) still exists in the renderer but isn't used: endings are part of the lesson.

## Posting (Composio: Instagram + YouTube Shorts)
The exact steps, including the double-post check, are in `docs/SCHEDULE_PROMPTS.md`. In short:
1. List the latest Instagram media first, so a restarted run never posts twice.
2. Get a presigned upload URL from Composio and upload with
   `bash scripts/upload_to_composio.sh <upload_url> output/ep<id>/ep<id>.mp4`.
3. Instagram: `INSTAGRAM_POST_IG_USER_MEDIA` (REELS, caption, `thumb_offset`, `share_to_feed`), then
   `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`.
4. YouTube: `YOUTUBE_MULTIPART_UPLOAD_VIDEO` once (title "<concept>: <plain idea> #Shorts",
   category 27). Titles and tags name the concept, not a language.
5. Add `"posted": {date, media_id, time_utc, slot, permalink, youtube_id}` to the episode and push.

Rules: one reel a day at 07:17 UTC (12:47 pm IST) and one carousel at 14:00 UTC (7:30 pm IST)
(docs/CAROUSEL_STANDARD.md); render once, publish once;
never delete and repost. Posting waits for the user's yes unless they have authorized the scheduled
runs (SCHEDULE_PROMPTS.md).

## Review
- **After each post (24 h and 72 h, docs/EXPERIMENT_14DAY.md):** pull insights for every reel through Composio
  (`INSTAGRAM_GET_IG_MEDIA_INSIGHTS`: views, reach, likes, comments, saved, shares,
  `ig_reels_avg_watch_time`, `reels_skip_rate`; `YOUTUBE_GET_VIDEO_DETAILS_BATCH` for YouTube) and
  append rows to `content/research/metrics.csv`.
- **Every 3 reels:** compare against our own baseline using the review rules in
  PRODUCTION_STANDARD.md §9, record what changed in `docs/DECISIONS.md`, and roll
  `docs/PLAN_NEXT_10.md` forward so it always holds 10 episodes.
- **Comments:** reply to every new comment following content/voice.md "Replying to comments"
  (Composio: `INSTAGRAM_GET_IG_MEDIA_COMMENTS`, check `INSTAGRAM_GET_IG_COMMENT_REPLIES` so nothing
  gets two replies, then `INSTAGRAM_POST_IG_COMMENT_REPLIES`; YouTube comments too).
- `/ig-reply` for drafting tricky replies; `/ig-audit`, `/ig-viral`, `/ig-plan` for the weekly look at the
  niche. `pipeline/analyze.py` reads the older `analytics/posts.csv` (the 17 Nov snapshot of the
  text-only reels); new numbers go to metrics.csv.
