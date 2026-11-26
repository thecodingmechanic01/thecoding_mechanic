# The Coding Mechanic: content strategy (26 Nov 2026)

## 1. Who we're for and what we promise
- **Audience:** complete beginners. Many have never written a line of code.
- **Promise:** coding foundations, explained simply, one concept a day. We teach how code thinks,
  not a language: the code is written Python-style only because it's the easiest to read.
- **Voice:** warm, calm, plain everyday words. Every coding word is explained the moment it appears.
- **Goal:** followers who come back every day. The main measure is follows per 1,000 views.

## 2. What we post
| When | What | How |
|---|---|---|
| Daily, 12:47 pm IST | One teaching reel, 55 to 90 s, voice only, no music | Rendered a day ahead; posts only after you've watched it; Instagram + YouTube Shorts through Composio |
| Daily, 7:30 pm IST | One carousel post with music (10 slides, 1080×1350) | Claude prepares the slides, caption and a music mood; you post it from the Instagram app |
| On hold | Weekly long stickman video for YouTube | Not until you say so |

Rules that don't change: never two reels within 24 h, render once and publish once, never delete and
repost, reply warmly to every comment (praise the attempt, give the answer and the reason).

## 3. How every reel is built (teach from zero, from EP27)
1. **Everyday life + the problem** (the hook, first seconds)
2. **A real-world analogy**, shown as a picture
3. **The concept**, named and said in one plain sentence
4. **A tiny code example** (at most two code scenes)
5. **Every new word explained**, one at a time, lit up on screen
6. **A second layer or common mistake**, as a picture
7. **A simple visual recap** as the ending (no "follow for more")

Guardrails: a guess question with a countdown only when a beginner can work it out from everyday
logic; never reuse an earlier episode's example or analogy; three scored hook options per episode;
rotate hook types, opening scenes and endings. The content check (`pipeline/lint_content.py`) and QA
enforce most of this.

## 4. Series roadmap
| Done | Next |
|---|---|
| EP15–21 basics: types, booleans, if/else, else-if, switch, = vs == | EP28 parameters vs arguments (coffee order form) |
| EP22 and / or | EP29 return values (vending machine) |
| EP23–26 loops: for, while, break/continue, infinite loops | EP30 functions with no return (posting a letter) |
| EP27 why functions exist (tea recipe card) | EP31 local scope (whiteboard wiped after a meeting) |

The plan always holds 10 episodes ahead (`docs/PLAN_NEXT_10.md`); you decide the order.

## 5. What the numbers say so far (Instagram)
| EP | Topic | Views | Skipped in 3 s | Avg watch | Saves + shares |
|---|---|---|---|---|---|
| 22 | and / or | 1,175 | 64% | 9.2 s | 5 |
| 23 | for loop | 117 | 78% | 3.6 s | 1 |
| 24 | while loop | **1,252** | **56%** | **10.6 s** | **7** |
| 25 | break / continue | 155 | 58% | 9.3 s | 1 |
| 26 | infinite loops (repost) | 139 | 77% | 8.1 s | 0 |
| 27 | why functions (21 h old) | 125 | 74% | 4.1 s | 0 |

Followers: 13. The first music carousel hasn't gone out yet; the API-posted one reached 3 accounts.

**What works:** something visibly happening in the first second (EP24's battery charging and
stopping by itself, EP22's code challenge). Those two reels reached about 1,000 people each.
**What doesn't:** asking beginners to predict something they haven't learned (EP23), reposts (EP26),
and quiet openings where nothing moves (EP27). People leave at 4 to 10 seconds, before the teaching.

### Against the targets
| Metric | Target | Now |
|---|---|---|
| Average watch, % of length | 35% | 5 to 17% |
| Median views | 200 | about 140 (two reels past 1,000) |
| Comments on half the reels | 50% | 2 of 6 |
| Saves + shares per reel | 2 or more | 2 of 6 reels |
| Follows per 1,000 views | 10 | under 1 |

## 6. The biggest gaps and what to do next
1. **The first 3 seconds.** Keep teach-from-zero, but make the everyday problem move on screen from
   frame one (EP24 style), with a question about it. Apply from EP28.
2. **Watch time.** Get the analogy into the first 10 seconds; keep reels close to 60 s.
3. **Follows.** Give a reason to come back inside the lesson: end some reels on what tomorrow's
   episode solves (the "series" ending). Fix the Instagram bio, which still says "One Python concept
   a day. Quiz in every reel". Suggested: "Coding foundations, explained simply. One concept a day 🛠️
   Real life → code."
4. **Post on time.** None of the last six went out exactly at 12:47 pm, so the time slot is still untested.
5. **Carousels.** Start the evening music carousels; first up, a loops cheat sheet.
6. **YouTube.** Comments can't be read (missing permission) and today's request limit ran out;
   numbers there are small (28 to 173 views per Short).

Sources: `docs/DECISIONS.md` (current rules), `docs/PRODUCTION_STANDARD.md`, `docs/PLAN_NEXT_10.md`,
`content/research/metrics.csv`, `content/research/insights-2026-11-25.md`.
