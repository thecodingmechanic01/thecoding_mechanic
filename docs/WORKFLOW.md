# The workflow

How an episode goes from the owner's script to a posted reel. **What a reel must contain** is in
`docs/PRODUCTION_STANDARD.md`; **which rules are current** is in `docs/DECISIONS.md`. This file covers
the steps and the tools.

**Current path (from EP33): "Daily reel" below.** The owner writes the script; Claude checks it, voices
it with ElevenLabs and builds a HyperFrames story reel; the owner watches it and approves it; then it
is posted. The older `topics.json` scenes pipeline (Kokoro, `render.py`, `render_hf.py`,
`run_daily.py`) made EP15 to EP32 and EP34. It is **legacy**: kept to re-render old episodes and as a
regression check, never used for a new episode. Its steps are under "Legacy pipeline".

## Daily reel (from EP33, 2 Dec): the owner's script, ElevenLabs voice, story reel
1. **Script:** the owner sends it (timed sections, narration, on-screen text, visuals). Review it before
   any voice is made, on six points, and report each (pass, or the line and a suggested fix):
   1. **Concept accuracy:** is the programming idea explained correctly?
   2. **Language neutrality:** no language named in the narration; no language-specific keyword or
      syntax taught (`content/voice.md` "Scope").
   3. **Real-world analogy:** would a beginner get it?
   4. **Storytelling:** does the story build curiosity?
   5. **Engagement:** is there a guess question or challenge?
   6. **Technical accuracy:** run the code shown; does it print what the script claims, and do the
      answer letters match?
   Don't rewrite the narration yourself; the owner approves any change. On-screen notes may explain
   what a line does in plain words.
2. **Voice:** ElevenLabs MCP (not Composio). `creative_generate_speech` with the whole narration as one
   prompt, voice Bella `hpp4J3VqNfWAUOO0d1Us`, `model_id` `eleven_v4`, `generations_count` 1. Poll
   `creative_get_flow_run_status`, then `curl` the `content_url` into `output/ep<id>_story/vo_elevenlabs.mp3`
   (`elevenlabsusercontent.com` is in the environment's allowed hosts; if a link returns 403, poll the status
   again for a fresh one, which costs nothing). Never call generate twice to retry.
3. **Timing:** `ffmpeg -af silencedetect=n=-35dB:d=0.3` gives the gaps between lines. Keep the take as one
   piece; only cut it to insert silent thinking time (countdown) before an answer. Cut only at the quietest
   point near a gap (measure the audio; ElevenLabs word times can be 0.15 s off), with 20–30 ms fades,
   or a word gets split and sounds like two voices colliding (EP35). Write `vo.wav`.
4. **Picture:** hand-build `output/ep<id>_story/hf/index.html` (copy `hyperframes.json`/`meta.json` from
   `output/ep33_story/hf/`; each episode's page is also saved to `content/drafts/stories/ep<id>_index.html`), with a GSAP timeline keyed to the voice times. Motion from frame one; fade out at the end.
5. **Render:** `npx -y hyperframes@0.10.2 render --output ../silent.mp4` in `hf/` (about 4 min for 60 s), then
   mux: `ffmpeg -i silent.mp4 -i vo.wav -map 0:v -map 1:a -c:v libx264 -pix_fmt yuv420p -crf 18
   -af "apad,loudnorm=I=-14:TP=-1.5:LRA=11" -t <len> -c:a aac -b:a 192k ep<id>.mp4`.
6. **Check:** a contact sheet of frames (overlaps, hidden captions), fix, then send the video and its review
   sheet to the owner.
7. **Approve:** when the owner says "post" (or "approved"), upload that exact file to Composio storage and
   add `"approved": {date, by, video, sha256, s3key, length_s}` to the episode in `content/topics.json`;
   commit and push. Then post now if the owner asked to, or leave it for the scheduled 12:47 pm IST run
   (`docs/SCHEDULE_PROMPTS.md`), which posts only approved episodes.

## Legacy pipeline (EP32 and earlier; not for new episodes)

```
 1 PLAN ─► 2 BRIEF ─► 3 WRITE ─► 4 CHECK ─► 5 VOICE + RENDER ─► 6 QA ─► 7 POST ─► 8 MEASURE
                                            └──── pipeline/run_daily.py ────┘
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

### Legacy commands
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

### Legacy: the scenes renderer on HyperFrames (`render_hf.py`, made EP34)
`python3 pipeline/render_hf.py --id <n>` (or `--spec file.json` for a draft) builds each scene as a web
page (HTML + GSAP) and renders it with HyperFrames (Node 22, `npx hyperframes@0.10.2`), then adds the
same Kokoro voice. Real camera moves (zoom, pan), one yellow highlight at a time, scenes that flow
instead of slides. Same narration checks and review sheet as render.py. Scene types and fields are
documented at the top of `pipeline/render_hf.py`; the HTML project stays in `output/ep<id>/hf/`.
First episode made with it: the EP34 draft, `content/drafts/ep34_lists_hf.json`.

### Legacy: scenes (`content/topics.json`)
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

Only an episode with an `approved` record is posted.
Rules: one reel a day at 07:17 UTC (12:47 pm IST) and one carousel at 14:00 UTC (7:30 pm IST)
(docs/CAROUSEL_STANDARD.md); render once, publish once;
never delete and repost. Posting always waits for the owner's approval of the
finished video; the scheduled run posts only what is already approved.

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
