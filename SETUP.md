# Setup: use this project with any account

This repo turns the owner's scripts into narrated story reels of about a minute (ElevenLabs voice,
HyperFrames renderer) and posts them to Instagram Reels and YouTube Shorts. Everything account-specific lives in one file,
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
**Daily story reels (the current way, from EP33):** the owner writes the script; Claude reviews it, voices
it with ElevenLabs and builds it in HyperFrames, then sends the video for the owner to watch. The steps
are in `docs/WORKFLOW.md` "Daily reel".

The older template reels (Kokoro voice, `topics.json` scenes, `pipeline/run_daily.py`) are legacy, kept
only to re-render old episodes: `docs/WORKFLOW.md` "Legacy pipeline".

## 7. Post on schedule, once a day
When the owner approves a finished video, Claude records the approval in `topics.json`
(`docs/WORKFLOW.md` "Daily reel" step 7). The daily prompt in `docs/SCHEDULE_PROMPTS.md` then posts
approved reels only, at the time in `posting_times_utc`, pulls the 24 h and 72 h numbers and replies to
comments. It never writes or renders an episode. The evening carousel prompt prepares the slides for
the owner to post from the Instagram app (`carousel_times_utc`).

## What each file is for
| File | What it does |
|---|---|
| `config/account.json` | Your brand, handle, account IDs, timezone, voice |
| `CLAUDE.md` | Rules Claude follows every session (every reel must be understandable) |
| `content/voice.md` | Teaching and narration rules, pronunciation rules |
| `content/topics.json` | Every episode: scenes, narration, caption, posting record |
| `content/scripts/` | Source scripts that new episodes are built from |
| `content/pronunciations.json` | Respellings so Kokoro says tech words correctly |
| `pipeline/render.py` | Legacy: builds a scenes reel with the Kokoro voice (old episodes only) |
| `pipeline/lint_content.py` | Clarity, pronunciation and caption checks before rendering |
| `pipeline/run_daily.py` | Legacy: lint, render and QA for one scenes episode |
| `scripts/upload_to_composio.sh` | Uploads a finished reel to Composio storage for posting |

## Good to know
- Instagram's API can't delete posts; delete in the Instagram app. YouTube videos can be deleted
  through Composio.
- YouTube's upload quota resets at 08:00 UTC; the posting prompt retries after that if it runs out.
- Composio's paid "instant" data tools (for reading other people's profiles) need wallet credit;
  posting to your own accounts doesn't.
