# Analytics notes (data and findings only)

> Decisions that came from these numbers, and which of them are still current, are in
> **docs/DECISIONS.md**. This file keeps only the data and what it showed.

# Review, 19 Nov 03:00 UTC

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

## What we changed at the time (19 Nov)
These were tried and later replaced (short puzzle-first reels, early comment asks); see
docs/DECISIONS.md for what is current. The list is kept as a record:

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

---

# Update, 20 Nov 17:05 UTC

Viewers leave in the first 4 to 8 s on every reel (Instagram skip rate 61 to 78%). Watch is 6 to
22% of length against a 35% target; Switch (opened on a statement) was worst at 6%. Median
Instagram views for EP16 to EP20: 30. YouTube Shorts is ahead of Instagram (714 vs 399 views for
EP15 to EP21) and has the only comments. Per-reel numbers: content/research/metrics.csv.

---

# Update, 21 Nov 13:48 UTC

Instagram: 11 followers (up 2 since 20 Nov). EP22 is the first reel in the production-standard
format (code challenge + 5 s countdown + analogy + application + mistake, 77.5 s).

| Reel | Age | IG views | Reach | Skip rate | Avg watch | Watch % | Likes | Saves | YouTube views |
|---|---|---|---|---|---|---|---|---|---|
| EP22 And / Or | 5 h | **561** | **415** | **60%** | **9.7 s** | 12.5% | **12** | **3** | 32 |
| EP21 = vs == | 22 h | 113 | 70 | 70% | 7.9 s | 13.1% | 3 | 1 | 95 |
| EP20 Switch | 29 h | 45 | 42 | 81% | 3.3 s | 5.1% | 0 | 0 | 126 |
| EP19 Else-if | 47 h | 26 | 12 | 63% | 7.9 s | 12.1% | 0 | 0 | 102 |
| EP18 If / else | 54 h | 126 | 96 | 76% | 7.2 s | 18.0% | 0 | 1 | 120 |
| EP17 Type conversion | 47 h | 48 | 31 | 74% | 5.9 s | 10.3% | 1 | 0 | 155 |
| EP16 Booleans | 73 h | 29 | 14 | 76% | 6.1 s | 10.1% | 0 | 0 | 67 |
| EP15 Strings | 88 h | 134 | 113 | 72% | 6.1 s | 10.4% | 2 | 1 | 199 |

**What it shows**
1. **EP22 broke out of the test batch in 5 hours:** 561 views is about 3 times the account's best
   reel ever (189) and 5 times the series median. It's the first reel to get Instagram's second push.
2. **The hook works better:** the lowest skip rate of the series (60%, against 70 to 81%) and the
   longest average watch on Instagram (9.7 s). It stood alone in its slot (17 h after EP21).
3. **Retention through the reel is still the gap:** 9.7 s of 77.5 s is 12.5%, far below the 35%
   target. More people stop, but most leave around the reveal (about 10 to 12 s in).
4. **More engagement than any reel so far:** 12 likes and 3 saves; still no comments on Instagram.
5. One reel, 5 hours old: a strong early signal, not a verdict. Judge at 48 h and at the 26 Nov review.

---

# Update, 22 Nov 01:41 UTC

Instagram: 12 followers (8 on 19 Nov). YouTube comments can't be read: the YouTube connection
lacks the comment permission.

| Reel | Age | IG views | Reach | Skip rate | Avg watch | Watch % | Likes | Comments | Saves | Shares | YouTube views |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EP22 And / Or (guess question) | 17 h | **1,117** | **879** | 64% | **9.0 s** | 11.6% | **22** | **3** | **3** | **2** | 64 |
| EP23 For loop (predict an untaught concept) | 12 h | 109 | 68 | **78%** | **3.8 s** | 5.6% | 3 | 0 | 1 | 0 | 42 |
| EP21 = vs == | 34 h | 127 | 76 | 68% | 8.2 s | 13.7% | 5 | 0 | 1 | 0 | 102 |
| EP20 Switch | 41 h | 47 | 44 | 82% | 3.2 s | 5.0% | 0 | 0 | 0 | 0 | 135 |
| EP19 Else-if | 59 h | 26 | 12 | 63% | 7.9 s | 12.1% | 0 | 0 | 0 | 0 | 110 |
| EP18 If / else | 66 h | 126 | 96 | 76% | 7.2 s | 18.0% | 0 | 0 | 1 | 0 | 122 |
| EP17 Type conversion | 59 h | 48 | 31 | 74% | 5.9 s | 10.3% | 1 | 0 | 0 | 0 | 156 |
| EP16 Booleans | 85 h | 30 | 14 | 73% | 6.1 s | 10.0% | 0 | 0 | 0 | 0 | 67 |
| EP15 Strings | 100 h | 134 | 113 | 72% | 6.1 s | 10.4% | 2 | 0 | 1 | 0 | 199 |

**What it shows**
1. **EP22 is a real breakout, not a blip:** 561 views at 5 h became 1,117 at 17 h (6 times the
   account's previous best). First shares ever (2), first Instagram comments (3, including a
   conversation after our reply), most likes and saves.
2. **A fair guess question gets comments.** EP22's YES/NO could be worked out from everyday
   English, so people answered. Our warm reply to a wrong answer brought a second comment.
3. **EP23 is the worst opener of the new format:** the highest skip rate since Switch (78%) and
   3.8 s average watch. It asked beginners to predict a for loop before teaching it (the problem the
   user spotted). It also went up 5 h after EP22 while EP22 was being pushed, so both causes overlap.
4. **Retention after the reveal is still the gap.** Even EP22 averages 9 s of 77.5 s (11.6%):
   people stay through the question and the answer, then leave around 10 to 12 s.
5. **YouTube moves separately:** a steady 40 to 200 views per Short whatever the format.

---

# Update, 22 Nov 16:24 UTC

Instagram: 12 followers. Comments counted below are viewers' only (our replies excluded).

| Reel | Opening | Age | IG views | Skip rate | Avg watch | Watch % | Likes | Comments | Saves | Shares | YouTube views |
|---|---|---|---|---|---|---|---|---|---|---|---|
| EP24 While loop | result first, then "how did it know?" | 8 h | **900** | **52%** | **10.8 s** | **16.9%** | 16 | 1 | **4** | 1 | **145** |
| EP22 And / Or | fair guess question + countdown | 31 h | **1,170** | 64% | 9.3 s | 11.9% | **22** | **2** | 3 | **2** | 69 |
| EP23 For loop | guess about an untaught concept | 26 h | 117 | 78% | 3.7 s | 5.4% | 3 | 0 | 1 | 0 | 46 |
| EP21 = vs == | older 60 s format | 48 h | 128 | 69% | 8.1 s | 13.5% | 5 | 0 | 1 | 0 | 111 |

**What it shows**
1. **Two of three production-standard reels broke out** (EP22 and EP24, 900 to 1,170 views against a
   previous best of 189). The one that didn't (EP23) broke the "fair question" rule.
2. **Result-first (EP24) beats every opener so far on holding people:** the lowest skip rate ever
   (52%), the longest average watch (10.8 s) and the best watch % of the new format (16.9%), and the
   best YouTube start (145 views in 8 h).
3. **Comments come from questions people can answer:** EP24's commenter pointed at the `<` as the
   reason the loop stops (correct). EP22's came from the YES/NO guess.
4. **Retention is improving but still the gap:** 16.9% against the 35% target.
