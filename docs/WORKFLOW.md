# The workflow

```
 1 RESEARCH ─► 2 WRITE ─► 3 CHECK ─► 4 VOICE ─► 5 RENDER ─► 6 QA ─► 7 POST ─► 8 MEASURE ─┐
     ▲                    └────────── automatic: pipeline/run_daily.py ──────┘              │
     └──────────────────────────── weekly: insights feed the next topics ◄─────────────────┘
```

| Step | Tool | Input → Output |
|---|---|---|
| 1 Research | `/ig-viral`, `/ig-audit`, Claude in Chrome (Insights) | niche + own stats → `analytics/*.csv`, `content/research/` |
| 2 Write | `/ig-reel` + [`content/voice.md`](../content/voice.md) | topic → episode in `content/topics.json` |
| 3 Check | `pipeline/lint_content.py` (runs ig-reel `hookscore`, ig-caption `caption.py`, ig-human `detect.py`) | hook ≥ 50, caption rules, script not AI-sounding → `content_report.txt` |
| 4 Voice | Kokoro `af_heart` (female), speed 0.9, 0.45 s between sentences | each `vo` line → narration; **scene length = speech length + pause** |
| 5 Render | `pipeline/render.py` | → `output/ep<id>/ep<id>.mp4` (1080×1920, 30 fps) |
| 6 QA | `pipeline/qa.py` | format, 15–180 s, −14 LUFS, `contact_sheet.png` |
| 7 Post | Claude in Chrome, **your approval every time** | `READY_TO_POST.md` → Instagram |
| 8 Measure | `/ig-audit` + Insights | weekly CSV; the target metric is **follows per 1,000 views** |

Steps 3–6 run unattended through `scripts/schedule_daily.ps1` (a Windows Task Scheduler job at 07:00).

---

## The episode formula (our signature)

Every episode follows the same path, and this is what makes it recognisably ours:

| # | Scene `type` | Job |
|---|---|---|
| 1 | `hook` | a code-level claim in under 3 s (scored by hookscore, must be ≥ 50) |
| 2 | `analogy` | **REAL LIFE**: a drawn road that splits into the choices (icons: umbrella, sun, box, scale, light_red/yellow/green, check, cross, question) |
| 3 | `code` | the real code, typed live, then the lines that execute light up with ▶ |
| 4 | `eval` | **UNDER THE HOOD**: what Python actually evaluates, step by step |
| 5 | `code` / `compare` | the gotcha / common bug and its fix |
| 6 | `quiz` | **YOUR TURN, MECHANIC**: predict the output, 3-2-1 countdown, reveal + explanation |
| 7 | `outro` | "That's the WHY." + one-line rule + FOLLOW + tomorrow's topic + sign-off |

Length follows the concept (typically 70–120 s). We don't rush to fit 60 s.

### Scene fields
| type | fields |
|---|---|
| `hook` | `title` [1–2 lines], `sub`, `vo` |
| `analogy` | `title`, `fork_icon`, `items` [{`icon`, `label` (use `\n`)}], `item_gap`, `vo` |
| `code` | `label`, `lines`, `active` (indexes that execute), `note`, `vo` |
| `eval` | `steps` [expression rewrites], `step_gap`, `note`, `vo` |
| `compare` | `left`/`right` {`head`,`body`,`color` c\|o}, `sub`, `vo` |
| `statement` | `title`, `sub`, `vo` |
| `quiz` | `label`, `lines`, `active` (answer lines), `question`, `answer`, `vo`, `vo_answer` |
| `outro` | `rule`, `next`, `vo` |
Episode-level: `id`, `slug`, `title`, `keywords` (2 search phrases that must appear in the caption), `caption`.
Colour words with `{c:cyan}` / `{o:orange}`.

## Commands
```powershell
.venv\Scripts\python pipeline\lint_content.py          # check all episodes (fast, no render)
.venv\Scripts\python pipeline\run_daily.py             # check → voice → render → QA next episode
.venv\Scripts\python pipeline\run_daily.py --id 16     # a specific one
```
A 90–110 s episode takes about 10–15 min to render on this PC.

## Rendering in a Claude cloud session
The cloud container can't reach Hugging Face, so the renderer uses **kokoro-onnx** (the same Kokoro
`af_heart` voice, ONNX model files from GitHub releases) when it finds them in `$KOKORO_DIR` or
`~/.cache/kokoro`, and Linux stand-in fonts when the Windows fonts are missing.
```bash
bash scripts/setup_cloud.sh                 # once per container: kokoro-onnx + model files (~350 MB)
python3 pipeline/run_daily.py --id 16       # check → voice → render → QA, same as on the PC
```

## Posting from the cloud (Windsor.ai)
Tell Claude **"post ep16"** in a cloud session. Claude shows you the video and caption and **waits for
your yes**, then:
1. pushes `output/ep16/ep16.mp4` to the session branch (`git add -f`, since `output/` is ignored) so it
   has a public `raw.githubusercontent.com` link (the repo is public);
2. publishes it with Windsor.ai's Instagram action `create_video_post` (`video_url` = that link,
   `caption` = `caption.txt`). Instagram publishes it as a Reel;
3. checks the post appears, and marks `READY_TO_POST.md` as posted.

## Posting with Composio (Instagram + YouTube Shorts, repo can stay private)
1. In the Composio workbench, request a presigned upload URL (`/api/v3/tool_router/internal/presigned_url`,
   `{"operation": "upload"}`); keep its `key` (the s3key) and `upload_url`.
2. `bash scripts/upload_to_composio.sh <upload_url> output/ep<id>/ep<id>.mp4` (allowed in
   `.claude/settings.json`; the script only accepts Composio's storage host and `.mp4` files).
3. Instagram: `INSTAGRAM_POST_IG_USER_MEDIA` with `video_file = {name, mimetype: video/mp4, s3key}`,
   `media_type REELS`, caption, `thumb_offset`, `share_to_feed`, then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`.
4. YouTube: `YOUTUBE_MULTIPART_UPLOAD_VIDEO` with the same `videoFile`, title, description (+ `#Shorts`),
   tags, `categoryId 27` (Education), `privacyStatus public`. Upload once; re-running creates a duplicate.
   Titles and tags name the concept, not a language ("Else-if chains: why order matters #Shorts",
   not "... in Python"); see content/voice.md "Scope".

## Posting (step 7)
Tell Claude **"post ep16"**. Claude shows you the video and caption and **waits for your yes**. Then, in
Chrome, it goes to Instagram → Create (+) → Post → upload `output/ep16/ep16.mp4` → crop *Original
9:16* → paste `caption.txt` → Share. It checks the profile afterwards and marks `READY_TO_POST.md`
as posted.

After posting, use `/ig-reply` for the comment thread (quiz answers are the main source of comments)
and `/ig-comment` for 10 comments a day on other coding creators' posts (from `/ig-plan`).

## Daily review (every day, about 5 min)
Tell Claude **"daily review"**. Claude:
1. opens every reel → *View insights* in Chrome and appends one row per post to `analytics/posts.csv`
   (views, viewers, follower %, avg watch time, likes, comments, saves, shares, profile visits, follows).
   New voiced episodes get `format = voiced-v2` so the two formats can be compared.
2. runs `python pipeline/analyze.py` → `analytics/reports/<date>.md` (account rates vs targets, per-post
   change since yesterday, format comparison, and a **Next episode changes** list).
3. applies those changes to the upcoming episodes in `content/topics.json` (hooks, quiz wording, captions,
   order of topics) and re-runs `lint_content.py`. Anything that changes the account or posts publicly
   still waits for your yes.

Targets: avg watch ≥ 8 s · engagement ≥ 5% · saves+shares ≥ 15/1k · comments ≥ 5/1k · **follows ≥ 10/1k**.

## Weekly (step 1 + 8)
- *"check our Instagram insights"* → new `analytics/insights_<date>.csv`
- `/ig-audit` → which episodes over/under-performed, by sends and saves per reach
- `/ig-viral` → what's working in the coding-education niche → `~/.claude/instagram/swipe.md`
- `/ig-plan` → next week's topics, written into `topics.json` with `/ig-reel`
- `/ig-profile` → the bio still says "60 seconds"; update it now that episodes run longer
