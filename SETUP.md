# Setup: use this project with any account

This repo turns scripts into narrated reels of about a minute (Kokoro voice, Python renderer) and posts
them to Instagram Reels and YouTube Shorts. Everything account-specific lives in one file,
`config/account.json`. Follow these steps to run it for your own brand.

## 1. Get the code
- **Claude Code on the web (recommended):** start a cloud session with this repository attached.
- **Your own computer:** `git clone <your fork>` (Windows users can use `scripts/setup.ps1`).

## 2. Install the tools
```bash
bash scripts/setup_cloud.sh
```
It installs the Python packages (kokoro-onnx, soundfile, numpy, pillow, cmudict), downloads the
Kokoro voice files from GitHub (the fallback voice), installs ffmpeg if it's missing, and checks that
Node 22+ and HyperFrames 0.10.2 (the story-reel renderer) are ready. Run it again any time; it skips
what's already there.

## 3. Connect your accounts in Composio (free plan is enough)
Posting goes through [Composio](https://composio.dev), which acts with your own logins.
1. Create a Composio account and add its MCP server to Claude
   (claude.ai, Settings, Connectors, or `claude mcp add` in the terminal).
2. In the Composio dashboard, connect **Instagram**. It must be a **Business or Creator** account
   (Instagram app, Settings, Account type). Personal accounts can't post through the API.
3. Connect **YouTube** with the Google account that owns your channel (optional).

## 3b. Connect ElevenLabs (the voice)
Daily reels are voiced by ElevenLabs (voice Bella, model `eleven_v4`), through the **ElevenLabs MCP
connector**, not Composio. Add the ElevenLabs connector to Claude (claude.ai, Settings, Connectors).
The free plan gives 10,000 credits a month, about 600 to 900 per reel. In a cloud environment, allow the
host `elevenlabsusercontent.com` (environment settings, Network access) so the audio can be downloaded.
The voice and model are in `config/account.json` (`elevenlabs_voice_id`, `elevenlabs_model`).

## 4. Find your account IDs
Ask Claude in a session with Composio connected:
> "Use Composio to call GET /me on Instagram and GET /channels?part=id&mine=true on YouTube, and
> tell me my Instagram user ID and YouTube channel ID."

The Instagram user ID is a long number; the YouTube channel ID starts with `UC`.

## 5. Fill in the config
```bash
python3 scripts/setup_account.py
```
It asks for your brand name, @handle, the two IDs, your timezone and voice settings (press Enter to
keep a value), writes `config/account.json`, then checks everything. Non-interactive version:
```bash
python3 scripts/setup_account.py --brand-name "My Brand" --handle @mybrand \
  --instagram-user-id 17841400000000000 --youtube-channel-id UCxxxxxxxxxxxxxxxxxxxxxx \
  --timezone Europe/London
```
Check only: `python3 scripts/setup_account.py --check`.

The brand name appears in the badge on every reel and the handle on the closing card.

## 6. Make your first reel
**Daily story reels (current, from EP33):** the owner writes the script; Claude reviews it, voices it with
ElevenLabs and builds it in HyperFrames. The steps are in `docs/WORKFLOW.md` "Daily reel".

**Older template reels** (Kokoro voice, `topics.json` scenes):
```bash
python3 pipeline/lint_content.py 20     # spoken-clarity and pronunciation checks
python3 pipeline/run_daily.py --id 20   # renders output/ep20/ep20.mp4 and runs QA
```
Look at `output/ep20/contact_sheet.png`, watch the video, then ask Claude to post it ("post ep20").
Episodes live in `content/topics.json`; replace them with your own topics (format: docs/WORKFLOW.md).

## 7. Post automatically, once a day
Copy the prompt in `docs/SCHEDULE_PROMPTS.md` into a cloud session. Each run posts the next
episode to Instagram and YouTube, prepares the one after, writes new episodes from
`content/scripts/` when the queue runs low, and schedules the next run. Set your posting times in
`posting_times_utc` (reels) and `carousel_times_utc` (carousels) in the config.

## What each file is for
| File | What it does |
|---|---|
| `config/account.json` | Your brand, handle, account IDs, timezone, voice |
| `CLAUDE.md` | Rules Claude follows every session (every reel must be understandable) |
| `content/voice.md` | Teaching and narration rules, pronunciation rules |
| `content/topics.json` | Every episode: scenes, narration, caption, posting record |
| `content/scripts/` | Source scripts that new episodes are built from |
| `content/pronunciations.json` | Respellings so Kokoro says tech words correctly |
| `pipeline/render.py` | Builds the reel: visuals and the Kokoro voice (no music) |
| `pipeline/lint_content.py` | Clarity, pronunciation and caption checks before rendering |
| `pipeline/run_daily.py` | Lint, render and QA for one episode |
| `scripts/upload_to_composio.sh` | Uploads a finished reel to Composio storage for posting |

## Good to know
- Instagram's API can't delete posts; delete in the Instagram app. YouTube videos can be deleted
  through Composio.
- YouTube's upload quota resets at 08:00 UTC; the posting prompt retries after that if it runs out.
- Composio's paid "instant" data tools (for reading other people's profiles) need wallet credit;
  posting to your own accounts doesn't.
