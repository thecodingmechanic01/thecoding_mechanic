# The Coding Mechanic 🛠️

**Setting this up for another account? Start with [SETUP.md](SETUP.md).**

Content engine for [@thecoding_mechanic](https://www.instagram.com/thecoding_mechanic/):
*the "why" behind how code works: real life → code → under the hood → your turn. One idea, every day.*

Each episode is written as data, voiced by an AI narrator, rendered to a 9:16 Reel, checked by
QA, and posted with a human approving each post.

```
content/topics.json ─► lint_content.py ─► render.py ─► qa.py ─► output/ep<id>/ ─► Instagram
 (script, voice lines)   (hook/caption/AI     (Kokoro voice   (format,   READY_TO_POST.md  (approved
                          checks: ig-skills)   + video)        loudness)                    post)
```

## Quick start
```powershell
powershell -ExecutionPolicy Bypass -File scripts\setup.ps1     # once
.venv\Scripts\python pipeline\run_daily.py                    # render + QA the next episode
# cloud (Claude Code on the web): bash scripts/setup_cloud.sh && python3 pipeline/run_daily.py
```

## Layout
| Path | What |
|---|---|
| `content/topics.json` | every episode: scenes, voiceover lines, caption |
| `content/research/` | channel research + series plan |
| `pipeline/render.py` | renderer (PIL frames → ffmpeg), Kokoro narration, music, mix |
| `pipeline/lint_content.py` | content gate using the Instagram skills |
| `pipeline/qa.py` | quality gate + contact sheet |
| `pipeline/run_daily.py` | daily job: next episode → render → QA → post package |
| `scripts/` | setup + Windows scheduled task |
| `output/ep<id>/` | finished reel, caption, contact sheet, READY_TO_POST.md |
| `analytics/` | dated Instagram Insights exports |
| `docs/WORKFLOW.md` | **the full 8-step workflow + episode formula** |
| `docs/STYLE.md` | visual + audio style guide |
| `content/voice.md` | channel voice + teaching rules |
| `.claude/skills/ig-*` | 13 Instagram skills (`/ig-reel`, `/ig-caption`, `/ig-audit`…) |

## Credits
- Voice: [Kokoro-82M](https://github.com/hexgrad/kokoro) (Apache-2.0)
- Instagram skills: [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) (MIT)
- Motion principles adapted from [bang-motion](https://github.com/bangtutorial/bang-motion) (MIT)
