# Carousel standard (one every evening, 7:30 pm IST, posted as a reel with music)

The reel teaches a concept by showing it; the evening carousel is what people **save and send**:
the same foundations, laid out to re-read. All of `CLAUDE.md` Rule 1 and `content/voice.md`
(simple words, "the word and", no em dashes) applies to every slide.

## What it covers
- Default: the **cheat sheet for the concept of that day's reel** (the reel at 12:47 pm, the
  carousel at 7:30 pm), so a viewer who liked the reel can save the summary.
- On the last reel of a cluster (docs/PLAN_NEXT_10.md), a **recap of the whole cluster**
  ("How code makes decisions" covered EP16 to EP22).
- Never repeat a topic in `content/carousels/posted.md`.

## Ten slides
| Slide | Job | Rule |
|---|---|---|
| 1 Cover | The hook | 6 words or fewer, huge, inside the middle (clear of 120 px on every side); one promise line under it |
| 2 Stake | Why it matters | One or two sentences; it must work as a second cover on its own |
| 3 to 8 | One idea per slide | A headline of 3 to 7 words, at most 25 words under it, **an everyday picture on every slide** (umbrella, ticket, keys), at most 2 short lines of code |
| 9 Recap | The screenshot slide | The whole thing as a numbered list, readable with no context |
| 10 CTA | One action | Usually "Save this…"; no "follow for more" |

## Look
The reels' blueprint brand (docs/STYLE.md): navy grid, cyan and orange, DejaVu Sans / Sans Mono.
1080×1350 (4:5). Type at least 32 px. Slide number (n/10) top right, "THE CODING MECHANIC" badge
top left, @thecoding_mechanic bottom right on every slide. Build from HTML with
`scripts/build_carousel.js`; post as JPEG.

## Posting it as a reel with music (from 23 Nov)
The evening carousel goes out as a **reel**, not a carousel post:
`python3 pipeline/carousel_reel.py output/carousels/<name>` plays the slides in order on a 9:16
(1080×1920) blueprint canvas, holds each long enough to read (3.5 to 6.5 s by word count, 8 s for
the recap), cross-fades between them, and lays the channel's generated lo-fi tune underneath
(no licence needed, no voice). About 60 s. It's posted like any reel (Instagram Reels + YouTube
Shorts). Teaching reels stay voice-only; only the carousel reel has music.

## Caption
First line = the hook (under 125 characters), three "→" bullets, one quick-check question people
can answer from the slides, exactly 5 hashtags starting with #LearnToCode. Alt text on the cover.

## Before posting
Every code line run in Python; every slide looked at full size (nothing cut off or overlapping);
at least 5 hours after the day's reel; checked that it isn't already posted.
