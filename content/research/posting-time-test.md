# Posting-time test (2 reels a day): closed 22 Nov

> **Closed on 22 Nov:** the user moved to one reel a day at 07:17 UTC (12:47 pm IST), see
> docs/DECISIONS.md. Only week A ran, with late and moved posts and format changes in between, so
> no slot result can be read from it. The best reel so far (EP22, 1,117 views) went out at 08:57 UTC
> on its own day's first slot.

Goal: find the posting times that get the most views in the first 24 hours.
Instagram gives no "when your followers are online" data below 100 followers, so we test.

| Week | Dates | Slot A | Slot B |
|---|---|---|---|
| A | Nov 18 – Nov 24 | 07:17 UTC (12:47 pm IST) | 13:17 UTC (6:47 pm IST) |
| B | Nov 25 – Dec 1 | 04:57 UTC (10:27 am IST) | 15:57 UTC (9:27 pm IST) |

Week B uses the two windows behind the best old reels (10:34 am and 9:48 pm IST).

**How it's measured:** every post records `posted.time_utc` and `posted.slot` in `content/topics.json`.
On Dec 2 the evening run pulls `media_views` and `media_reel_avg_watch_time` per reel from Composio (INSTAGRAM_GET_IG_MEDIA_INSIGHTS)
(views after ~24 h) and compares the four slots by median views. Topic quality varies, so a slot needs
to win clearly (about 1.3× the others) to count; otherwise keep the better week and test again.

**Result:** _(filled in on Dec 2)_

**19 Nov:** the reel format changed to 30 to 45 s from EP18 (see analytics-2026-11-19.md,
Decision 1). Compare slots using short-format reels only; EP15 to EP17 (long format) are excluded.

**19 Nov:** EP18 (Slot A) went out at 08:12 UTC instead of 07:17 because the session worker restarted mid-run. Count it as Slot A, but treat its 24 h number with care.

**19 Nov:** EP19 was rebuilt and reposted at 14:07 UTC (old version deleted). Leave it out of the slot comparison.

**20 Nov:** EP20 (Slot A) went out at 08:31 UTC (worker restart); Slot B moved to 13:35 UTC to keep 5 h spacing.

**20 Nov:** Slot B was missed (no run at 13:35 UTC). EP21 was posted at 15:59 UTC as a catch-up. Leave it out of the slot comparison.

**21 Nov:** EP22 (Slot A) went out at 08:57 UTC instead of 07:17 because the session worker restarted twice. Count it as Slot A, but treat its 24 h number with care. EP22 is the first reel in the production-standard format (77.5 s).

**21 Nov:** EP23 (Slot B) went out at 14:06 UTC instead of 13:17, to keep 5 h after the late EP22.

**22 Nov:** EP24 (Slot A) went out at 08:13 UTC instead of 07:17 (worker restart). First reel with a result-first curiosity hook (no countdown).
