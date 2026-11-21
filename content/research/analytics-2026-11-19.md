# Analytics review, 19 Nov 2026

Source: Instagram Graph API insights for all 17 reels on @thecoding_mechanic (lifetime numbers,
pulled 19 Nov 03:00 UTC). YouTube was not available: the YouTube Data API quota was exhausted.

## Account
- 8 followers after 17 reels. Almost every view comes from non-followers (reach is about 85% of views).
- Likes 0 to 8 per reel, comments 0 on every reel, saves 0 to 3, shares 0 to 1.

## Every reel
| Posted (UTC) | Reel | Views | Reach | Avg watch | Likes | Saves |
|---|---|---|---|---|---|---|
| 22 Aug | Intro: how code thinks | 128 | 104 | 5.6 s | 1 | 1 |
| 23 Aug | Stuck before typing (pseudocode hook) | **189** | 155 | 7.4 s | 4 | 1 |
| 24 Aug | Pseudocode part 1 | 126 | 103 | **9.6 s** | 4 | 1 |
| 25 Aug | Pseudocode part 2 | 155 | 118 | 6.1 s | **8** | 2 |
| 26 Aug | Pseudocode part 3 | 123 | 99 | 5.3 s | 1 | 0 |
| 27 Aug | Flowcharts | 120 | 106 | 4.5 s | 2 | 1 |
| 28 Aug | Microwave (algorithms) | 120 | 108 | 4.6 s | 2 | 0 |
| 2 Sep | Variables vs constants | **178** | 162 | 5.6 s | 3 | 1 |
| 2 Sep (+5 min) | Variable in memory | 107 | 91 | 5.9 s | 2 | 0 |
| 3 Sep | Reassigning a variable | 41 | 38 | **10.6 s** | 1 | 0 |
| 4 Sep | Declaration vs assignment | 41 | 37 | 5.9 s | 2 | 0 |
| 6 Sep | Why constants | 15 | 10 | 9.5 s | 0 | 0 |
| 9 Sep | Data types | 109 | 95 | 5.4 s | 1 | **3** |
| 11 Sep | Integer vs float | 154 | 135 | 8.4 s | 2 | 0 |
| 17 Nov 22:15 | EP15 Strings (59 s) | 133 | 112 | 6.2 s | 2 | 1 |
| 18 Nov 13:02 | EP16 Booleans (61 s) | 20 | 12 | 7.6 s | 0 | 0 |
| 18 Nov 16:19 | EP17 Type conversion (58 s) | 98 | 85 | 4.4 s | 0 | 0 |

(The Nov reels are only 1 to 2 days old; Instagram views mostly settle within 2 to 3 days.)

## What the numbers say
1. **Every reel gets the same ~100 to 190 view test batch, and none has broken out of it.** Instagram
   shows a new reel to a small group of non-followers, and only pushes it further if they watch
   and share. No reel has earned that second push yet.
2. **People leave in the first 5 to 10 seconds.** Average watch time is 4.4 to 10.6 s. On the
   ~60 s reels that is 7 to 13% of the video. This is the main problem: it's the signal Instagram
   uses to decide on the second push. The hook and the first scene decide everything.
3. **The best openers name a pain the viewer already has.** "Stuck before you even start typing?"
   (189) and "Variables vs constants" (178) top the list; abstract openers ("how code thinks",
   "flowcharts") sit at the bottom of the batch.
4. **Two posts too close together hurt one of them.** "Variable in memory" went up 5 minutes after
   "Variables vs constants" and got 107 against 178. Booleans (20 views) went up about 3 hours
   before Type conversion; it is also only a day old, so watch it.
5. **No comments at all, even with a quiz ask on every reel.** The question is at the end, which
   almost nobody reaches (point 2).
6. **The September dip (41, 41, 15 views) came during the sharpest topic narrowing** (three reels in
   a row about variables) right before a 2-month gap. Variety across days helps.

## Changes worth making (all applied on 19 Nov, see Decision 1)
1. **Shorter reels: 30 to 45 s.** EP18 (94 s) and EP20 (89 s) are the longest yet, going the wrong
   way. Cut to one idea, one example, the recap card.
2. **First 2 seconds: say the problem, show it on screen.** "Your form says 5 plus 5 is 55" beats
   "Type conversion explained". Lead with the bug or the pain, not the topic name.
3. **Ask for the comment early,** right after the hook ("Guess before I show you, comment it"),
   not at the end.
4. **Keep at least 5 to 6 hours between posts** (the current 07:17 / 13:17 UTC slots do).
5. **Watch saves and shares, not likes.** Those are the signals that unlock the second push. A
   cheat-sheet style recap card is the most saveable thing we make.

---

# Decision 1 (19 Nov): short, puzzle-first reels

**Problem:** viewers leave after a median of 5.9 s, so no reel gets past Instagram's first
test audience (~100 to 190 views).

**What changed, from EP18 onward:**
- 30 to 45 s, 5 scenes: puzzle hook, mechanism, why, reveal, recap card (QA fails over 50 s).
- Hook opens with the bug or the surprise (hook score 50 or more).
- Comment ask in the first 5 seconds instead of at the end.
- EP18 to EP23 rewritten this way (EP18: 94 s down to 40 s).

**Baseline (all 17 reels so far)**
| Metric | Baseline |
|---|---|
| Median views | 123 |
| Median average watch | 5.9 s (about 10% of a 60 s reel) |
| Comments per reel | 0 |
| Saves + shares per reel | 0.6 |
| Best reel | 189 views |

**Targets for the new format** (judged on the first 10 short reels, each measured once it is at
least 48 hours old)
| Metric | Target | Why it matters |
|---|---|---|
| Average watch as % of length | 35% or more | The main signal for the second push |
| Median views | 200 or more | Means reels are getting past the test batch |
| Comments | at least 1 on half the reels | Proves the early ask works |
| Saves + shares per reel | 2 or more | The strongest share signals |

**Review: 26 Nov 2026** (EP18 to EP27 posted and at least 48 h old by then).

**What we do depending on the result**
| Result | Next move |
|---|---|
| Watch % up, views up | Keep the format. Next test: topic choice (bug-style vs concept-style hooks). |
| Watch % up, views flat | Retention is fixed; work on shareability: recap card as a saveable cheat sheet, sharper bug-style topics. |
| Watch % not up | Cut further to 20 to 30 s and test text-first hooks on screen in the first frame. |
| Comments still 0 | Test a caption question that asks for one word, and a pinned comment with the quiz. |

**Note on the posting-time test:** EP15 to EP17 were long-format, so they are left out of the
slot comparison; the time test compares short reels only.

Raw numbers: `content/research/metrics.csv` (one row per reel per pull, appended by the Slot B run).

---

# Decision 1 amended (19 Nov, evening): clarity first

The user watched the puzzle-first reels (EP18, EP19) and found them impossible to follow: they
opened on a bug before saying what the concept was, dropped the analogy, and explained code that
wasn't the code from the opening. Watch time rose a little (EP18: 19% vs about 10%), but a reel
nobody understands teaches nothing and won't earn follows.

**New format from EP20:** the five beats of the user's script (hook with the concept and why it
matters, analogy, breakdown, example, recap), 45 to 60 s, comment question in the caption.
EP20 to EP23 were rebuilt from content/scripts/programming-fundamentals-7-55.md.

**The 26 Nov review** keeps the same targets, judged on the clear-format reels (EP20 onward), and
also reports EP18/EP19 separately as the puzzle-first comparison.

---

# Update, 20 Nov 01:20 UTC

Instagram (19 reels live, 9 followers, up 1). YouTube numbers unavailable: the daily API quota was
used up by yesterday's five uploads (the rebuilds), resets 08:00 UTC.

| Reel | Format | Age | Views | Avg watch | Watch % |
|---|---|---|---|---|---|
| EP15 Strings | old 59 s | 51 h | 134 | 6.1 s | 10% |
| EP16 Booleans | old 61 s | 36 h | 28 | 6.3 s | 10% |
| EP18 if/else | puzzle 40 s | 17 h | 124 | 7.3 s | 18% |
| EP19 else-if (v3) | clear 64 s | 11 h | 13 | 12.6 s | 20% |
| EP17 type conversion (rebuilt) | clear 58 s | 11 h | 22 | 6.3 s | 11% |

Likes 0 and comments 0 on all five; one save (EP18).

**What this shows**
1. **Reels posted close together get almost no reach.** EP16 (3 h before EP17) got 28 views;
   the EP19 and EP17 reposts went up 5 minutes apart and have 13 and 22. In September, a reel posted
   5 minutes after another got 107 against 178. Every reel that stood alone reached 100 to 190.
2. **Delete-and-repost costs reach.** The reposts went out on the same day as the deleted versions
   and next to each other; Instagram showed them to very few people. It also used up the YouTube
   quota. Getting a reel right before it posts matters more than fixing it after.
3. **The clear format holds attention better, early sign only.** EP19 v3 has the longest average
   watch of any reel so far (12.6 s), but from 13 views; EP17 v2 is at 6.3 s from 22 views.
   Not enough data yet; the 26 Nov review will judge it.

**Decisions**
- At least 5 hours between posts, never two in the same hour (the scheduled slots already do this).
- No more same-day delete-and-repost; if a posted reel has to be replaced, the replacement takes the
  next normal posting slot.
- The 26 Nov review compares clear-format reels that were posted in a normal slot.

---

# Decision 2 (20 Nov, evening): code challenge first, 20 to 30 s

**Data (20 Nov 17:05 UTC, metrics.csv):** viewers leave in the first 4 to 8 s on every reel
(Instagram skip rate 61 to 78%). Watch is 6 to 22% of length against a 35% target; Switch
(opened on a statement) was worst at 6%. Median Instagram views for EP16 to EP20: 30. YouTube
Shorts is ahead of Instagram (714 vs 399 views for EP15 to EP21) and has the only comments.

**User's decision:** the problem is the opening and the pacing, not the topics. From EP22:
- the code and a question are on screen from frame 0, with no intro;
- a countdown, the reveal, then why, on the same code;
- 20 to 30 s, one concept, a comment question at the end;
- render once, publish once, evaluate; at least 5 hours between posts.
EP22 (and/or, 25.9 s), EP23 (for loop, 27.1 s) and EP24 (while loop, 24.6 s) were rewritten this way.

**26 Nov review:** compare EP22 onward (challenge format) with EP20 and EP21 (clear 60 s format)
on watch %, views and comments, using reels posted in a normal slot and at least 48 h old.

**Amended (20 Nov, later):** the user watched the code-challenge versions and rejected them: the
opening ("They're eighteen. Do they get in?" + countdown) didn't say what the reel was teaching, and
it didn't feel like a programming-foundations channel. EP22 to EP24 were rebuilt concept-first:
"In programming, ..." as the first line, the concept name on frame 0, real-life picture, one code
example, recap card with a comment question. 32 to 35 s (EP22 32.0 s, EP23 34.5 s, EP24 35.0 s).
The 26 Nov review compares these with EP20 and EP21 (same teaching order, 60 s).

**Amended again (20 Nov, night):** the user wants to open on a question, as long as anyone can
understand it and wants to answer it. EP22 to EP24 now open on a real-life A/B question (ticket,
dealing cards, stirring soup) with a countdown, then show the same situation in code, then end on an
A/B question about the code. 40 to 43 s. Ideas and sources: attention-ideas-2026-11-20.md.

---

# Decision 3 (21 Nov): a permanent production standard

The user set a permanent standard for every reel (docs/PRODUCTION_STANDARD.md) and a rolling
10-episode plan (docs/PLAN_NEXT_10.md), so hooks, pacing and endings aren't decided from scratch.
EP22 to EP24 were rebuilt under it with three different hook archetypes (real-world, prediction,
visual-transformation), three different openings (ask, quiz, run with a battery meter) and three
different endings (contrast, series, takeaway). 37 to 44 s.

**Amended (21 Nov):** reels had shrunk from about 60 s (EP15 to EP21) to 42 to 46 s through the
19 Nov cut, the 20 to 30 s plan and the 45/50 s caps. The user wants at least a minute of valuable
content. From EP22: 55 to 90 s, every reel adds where you'd use it and a common mistake or second
layer, the thinking countdown is 5 s, and the spoken hook gives a reason to care instead of
announcing the countdown. EP22 77.5 s, EP23 68.1 s, EP24 68.1 s.
