# Channel research: @thecoding_mechanic

_Last updated 2026-11-17. Raw numbers: [analytics/insights_2026-11-17.csv](../../analytics/insights_2026-11-17.csv)._

## What the data says (Instagram Insights, last 90 days)

| Signal | Number | Meaning |
|---|---|---|
| Views | 1,610 (all Reels) | Reels are the only format that reaches anyone. Keep 100% Reels. |
| Non-follower share of views | 94.5% | The algorithm *is* showing the videos to new people. Distribution is not the problem. |
| Profile visits → followers | 26 visits, 8 followers | **Conversion is the problem.** People watch and leave. |
| Interactions / views | 48 / 1,610 ≈ 3% | Low. Viewers have no prompt to comment or save. |
| Last 30 days | 5 views | Posting stopped around Sep 10. Reach drops to almost zero without new posts. |

Best performers were the **variables/constants** and **ints vs floats** reels, which give a concrete
"A vs B" contrast. Abstract "mindset" reels (pseudocode, consistency) did about average.

## Decisions this research drives (already built into the pipeline)

1. **Post consistently.** The bio promises "every day". The daily scheduled render exists so the
   promise can be kept. Minimum target: 4 per week.
2. **Every reel ends on a follow reason**: an outro card with "FOLLOW +", plus a *next episode* teaser
   ("Next: elif…"). This makes it a series and gives people a reason to follow.
3. **A vs B contrast in every episode** (the `compare` scene), because that's the format that performed best.
4. **Voiceover** (female, Kokoro `af_heart`). Earlier reels were text-only; narration keeps
   people watching with sound on and makes it work for people who'd rather listen than read.
5. **One question in every caption** ("What would YOUR first if-statement check? 👇") to lift comments.
6. **Not slides.** Following bang-motion's anti-PPT rules: the camera travels through one
   blueprint "world" between scenes (push-through, not a fade). There are at most 2 text levels per
   scene, and something is always moving (gear, grid drift, typing).

## General Reels practices applied (guidance, not measured on this account)

- First 1–2 seconds carry the hook; no logo intro.
- Keep text inside the middle of the 9:16 frame, clear of Instagram's UI at the top and bottom
  (the renderer keeps all text between y=110 and y=1590).
- 20–45 s for teaching reels. Long enough for one idea, short enough to be rewatched.
- Use 3–8 specific hashtags; a large pile of hashtags doesn't help reach.

## What to measure every week

Record these in `analytics/` (date-stamped CSV, same columns as now):
views per reel, interactions, profile visits, follows. **The metric to move first is follows per
1,000 views.** Baseline: about 5 (8 follows on 1,610 views).

## Series plan (see `content/topics.json`)

Arc 1, *Decisions & Loops*: if/else (15) → elif (16) → comparison operators (17) → and/or/not →
while loop → for loop → break/continue → nested ifs.
Arc 2, *Functions*: what a function is → parameters vs arguments → return vs print → scope.
Arc 3, *Data*: lists → indexes start at 0 → dictionaries → mutable vs immutable.
