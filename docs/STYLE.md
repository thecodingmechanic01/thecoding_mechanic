# Visual style: "Mechanic's Blueprint"

| Token | Value | Use |
|---|---|---|
| Navy | `#081124` → `#0E1E3A` glow | background |
| Cyan | `#2EC5FF` | keywords, True, progress, grid |
| Orange | `#FF8A1F` | emphasis word, False/else, hazard tape, FOLLOW button |
| White | `#F0F6FF` | main text |
| Muted | `#8298B9` | file labels |
| Headline font | Arial Black | titles |
| Body font | Arial Bold | subtitles |
| Code font | Consolas Bold | code cards |

**World:** a blueprint grid that the camera travels upward through. Each scene is one "floor"
higher, with a push-through transition instead of fades. A gear turns slowly in the lower right, and
orange hazard tape runs along the top and bottom edges.

**Always on screen:** "THE CODING MECHANIC" badge, `EP nn`, progress bar.

**Motion rules** (adapted from bang-motion's anti-PPT checks):
- no static frame: grid drift + gear rotation + staggered entrances
- max 2 text levels per scene (title + one line)
- each line enters on its own (ease-out cubic, 60 px rise)
- code is typed at 34 chars/s, then the executed lines get highlighted with a ▶ marker

**Safe zone:** all text between y = 110 and y = 1590 (clear of Instagram's UI at the top and bottom).

**Audio:** female narration (Kokoro `af_heart`) on top; a synth pad + soft kick at 100 BPM that drops
55% while she speaks; a whoosh and tick on each scene change; normalised to −14 LUFS.
