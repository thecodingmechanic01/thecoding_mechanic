# Visual and audio style: "Mechanic's Blueprint"

This is the brand that stays the same in every reel. What changes per episode (hook, scene
composition, metaphor, motion) is in `docs/PRODUCTION_STANDARD.md` §4. Values below match
`pipeline/render.py`.

| Token | Value | Use |
|---|---|---|
| Navy | `#081124` → `#0E1E3A` glow | background |
| Cyan | `#2EC5FF` | True and False in code, progress bar, grid, kickers |
| Orange | `#FF8A1F` | emphasis word, keywords in code (`if`, `else`, `and`, `or`, `for`, `while`), countdown ring |
| Green | `#3CDC78` | correct answer tick, OUTPUT panel edge, a full meter |
| White | `#F0F6FF` | main text |
| Muted | `#8298B9` | file labels, dimmed lines |
| Headline font | Arial Black (cloud: DejaVu Sans Bold) | titles |
| Body font | Arial Bold (cloud: Liberation Sans Bold) | subtitles, notes |
| Code font | Consolas Bold (cloud: DejaVu Sans Mono Bold) | code cards; no ligatures, so `>=` and `==` look exactly as typed |

**World:** a blueprint grid the camera travels upward through: each scene is one "floor" higher,
with a 0.8 s push-through transition instead of a fade. A gear turns slowly in the lower right.
No header or footer stripes.

**Always on screen:** the "THE CODING MECHANIC" badge, `EP nn`, and the progress bar.

**Motion:** every movement has a reason (PRODUCTION_STANDARD.md §4). Code types at 20 characters a
second unless the viewer has already seen it (`instant`); executing lines light up with ▶;
evaluation steps appear as the narration reaches them; output lines appear as the code produces
them; the thinking countdown is 5 seconds. Keywords are coloured only in code, never inside
strings or comments. At most two text levels per scene (title + one line), short lines only.

**Safe zone:** all text between y = 110 and y = 1590, clear of Instagram's UI at the top and bottom.

**Audio:** female narration (Kokoro `af_heart`, speed 0.9, 0.45 s pause after each sentence) on top
of the channel tune, a soft lo-fi loop (92 BPM, generated, no licence needed) mixed very low
(0.04) and ducked while she speaks. No whooshes or sound effects. Loudness normalised to about
−14 LUFS, true peak at or below −1 dBTP.
