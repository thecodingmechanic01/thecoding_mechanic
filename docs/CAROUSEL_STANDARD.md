# Carousel standard (one every evening, 7:30 pm IST, a carousel post with music)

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

## Posting it with music (from 23 Nov)
The evening carousel is a normal swipeable **carousel post with a music track**. Instagram's API
can't attach music to a post, so it's posted from the Instagram app:
1. Claude builds the slides, converts them to JPEG, checks them, and **sends the 10 images, the
   caption and a suggested music mood** to the user (by about 7:00 pm IST, `SendUserFile`).
2. The user posts it in the Instagram app at 7:30 pm IST: select the 10 images in order, tap
   **Add music**, pick a calm instrumental track that fits the mood, paste the caption, add the
   alt text to the cover, share.
3. Claude finds the post the next time it checks (Composio, latest media), records it in
   content/carousels/posted.md and replies to its comments.

Music mood: calm, low-key instrumental (lo-fi, soft piano or chill beats); never lyrics that fight
the text, never a loud drop. The slides carry the lesson; the music only sets the mood.

## Caption
First line = the hook (under 125 characters), three "→" bullets, one quick-check question people
can answer from the slides, exactly 5 hashtags starting with #LearnToCode. Alt text on the cover.

## Before posting
Every code line run in Python; every slide looked at full size (nothing cut off or overlapping);
at least 5 hours after the day's reel; checked that it isn't already posted.
