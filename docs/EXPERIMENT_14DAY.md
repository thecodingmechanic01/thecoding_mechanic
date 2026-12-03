# 14-day growth experiment (26 Nov to 9 Dec 2026)

The owner's brief of 26 Nov ("Master Content Pipeline & 14-Day Growth Experiment"), recorded here.
It's an **experiment**: none of it becomes a permanent rule until the 9 Dec review and the owner's
decision. Permanent rules stay in docs/DECISIONS.md and docs/PRODUCTION_STANDARD.md.

## What we're testing (priority order)
1. The first three seconds (skip rate)
2. Retention and pacing (average watch time and %)
3. Analogy placement: the everyday picture within about 3 to 8 s
4. Follower conversion (follows per 1,000 views)
5. Carousel usefulness (saves, shares)
6. Posting consistency: reels at 12:47 pm IST exactly
7. Content quality

Don't change everything at once: each change gets a hypothesis, one variable, a measurement and a
decision. Small samples are signals, not proof.

## Reel timing during the experiment (target about 60 s, still 55 to 90 s)
| Scene | Time | Job |
|---|---|---|
| 1 Hook | 0 to 3 s | A visual problem a beginner gets at once. **Something moves from frame one.** No static title card, logo, greeting, definition or "Today we're going to learn". |
| 2 Everyday analogy | about 3 to 8 s | A familiar situation that matches the concept exactly |
| 3 Concept | about 8 to 15 s | One plain sentence |
| 4 Tiny code | about 15 to 32 s | Simplest correct code; at most two code scenes |
| 5 Explain the code | about 32 to 42 s | Each line, each new word, what happens when it runs |
| 6 Second layer or mistake | about 42 to 52 s | Stays inside the one concept |
| 7 Recap | about 52 to 60 s | Visual recap; may point to the next episode ("you gave a function information; next, it gives information back"). No generic follow request. |

**Opening motion (29 Nov, owner):** the movement in the first second comes from that episode's own
analogy (an eraser for a whiteboard, a cup filling); no drawn object (such as the pressing hand)
opens two reels in a row.

## Per episode (Mode A)
Objective, beginner assumptions, **three hooks** (type, first-frame visual, narration, curiosity,
link to the concept) **scored out of 25**: visual movement, relatability, curiosity, clarity,
relevance (1 to 5 each; brief.hooks scores use the keys `movement, relatability, curiosity, clarity,
relevance` from EP28, enforced by lint). Then narration, a storyboard (per scene: duration, visual,
action, voice-over, on-screen text, transition, purpose), code with a code-accuracy review, the
mistake, recap, caption, content QA (hook, teaching, retention, visual, ending audits), then the
render QA (Mode C) and the owner's approval before posting.

## Tracking
Each reel at **24 h and 72 h** in content/research/metrics.csv: views, skip rate, average watch,
length, watch %, likes, comments, saves, shares, follows (marked unavailable when the API doesn't
give it), follows per 1,000 views, actual posting time, hook type and description, analogy, topic.
Carousels separately. Never fill a missing number.
Formulas: watch % = avg watch / length × 100; follows per 1,000 = follows / views × 1,000;
save and share rate = (saves + shares) / views × 100.

Diagnosis: high skip → fix the opening first; low skip but short watch → pacing, late analogy, too
much narration; good watch but few saves → weak recap or carousel; good watch but few follows → no
reason to return; low views but strong retention → don't discard, check distribution and time.

## Review on 9 Dec
Executive summary; EP22 to EP27 baseline vs the experiment; retention; hooks; content; conversion;
carousels; posting times; strong evidence vs weak signals vs unknowns; keep / change / stop / test
next for 30 days. The owner decides; the experiment doesn't extend itself.
