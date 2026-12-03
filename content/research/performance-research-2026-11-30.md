# Why reach is low: research (30 Nov 2026)

Data: every row in `content/research/metrics.csv` (latest pull per reel), the first scene and first
line of every reel in `content/topics.json`, and what Instagram has said about Reels ranking.
Small samples (one reel per idea), so these are strong signals, not proof.

## 1. The ceiling: about 100 people per reel
| Period | Reels | Typical views | Typical reach |
|---|---|---|---|
| Aug to Sep (old text reels) | 14 | 107 to 189 | 91 to 162 |
| 17 to 21 Nov (60 s voiced) | 7 | 25 to 134 | 12 to 113 |
| 21 to 26 Nov (standard) | 6 | **1,175 and 1,252** for EP22 and EP24; 117 to 155 for the rest | 76 to 138 |
| 25 to 29 Nov (teach from zero, experiment) | 5 | 115 to 146 | 95 to 110 |

Across about 30 reels and five different styles, almost every reel lands at about 100 accounts
reached. With 14 followers, that's Instagram's first test audience of non-followers. **Only 2 of
about 30 reels got past it.** Changing what's inside the reel hasn't moved the ceiling, because
the reel loses the test before most people see the teaching.

## 2. What decides whether a reel leaves the test
Instagram's head, Adam Mosseri, has named three signals for Reels: **watch time, likes per reach,
and sends (shares in DMs) per reach**; sends matter most for reaching non-followers.

| Reel | Avg watch | Skip (3 s) | Likes / reach | Sends | Result |
|---|---|---|---|---|---|
| EP22 and/or | 9.2 s | 64% | 2.4% | 2 | broke out |
| EP24 while loop | **10.6 s** | **56%** | 2.0% | 1 | broke out |
| EP25 break/continue | 9.3 s | 58% | 1.4% | 0 | stalled |
| EP26 infinite loops (repost) | 8.1 s | 77% | 5.8% | 0 | stalled |
| EP27 to EP31 (experiment) | **2.5 to 7.1 s** | 69 to 84% | 0 to 4% | 0 | all stalled |

- **Watch time is the clearest dividing line.** Both breakouts held people 9 to 10.6 s. No reel under
  about 8 s broke out. EP25 shows it isn't enough on its own: 9.3 s, but no shares, and it stalled.
- **Sends:** the only reels with shares are the two that broke out.
- **Likes per reach didn't decide it**: EP27 (4%) and EP26 (5.8%) had more than the breakouts.

## 3. Why watch time fell during the experiment
| Reel | First line | Avg watch |
|---|---|---|
| EP24 | "Watch these three lines of code charge a phone." (battery fills, stops at 100) | 10.6 s |
| EP22 | "One small word decides who gets in. Will it print yes, or no?" | 9.2 s |
| EP25 | "Watch this code look for your keys in five boxes." | 9.3 s |
| EP28 | "This coffee machine only makes small coffee." | 7.1 s |
| EP30 | "You flip the light switch, and the room lights up." | 4.6 s |
| EP29 | "You press the button for a cola, and the screen says cola." | 4.5 s |
| EP27 | "Imagine writing the same tea steps for five friends." | 4.2 s |
| EP31 | "During a meeting, the plan is written on the board." | 2.5 s |

**The pattern:** the reels people stayed with opened on **a result with stakes and an open
question** (will it print yes? how does it stop at exactly 100?). The experiment reels open on **an
ordinary scene described calmly** (you flip a switch, a plan is on a board). Nothing is at stake
and nothing is unresolved in the first sentence, so there's no reason to stay. The pictures changed
every day (cups, hand, bulb, whiteboard); the skip rate didn't, which points at the words and the
idea of the opening, not the drawing.

Also in the first second: a heading in capitals ("WHERE DO VARIABLES LIVE?") that reads like a
lesson title. The breakouts showed the thing itself.

Not the cause, as far as the data shows: posting time (the breakouts went out at 1:43 and 2:27 pm
IST, the same window as the stalled reels), the topic (loops and functions both stalled), or the
real-world analogy (EP24 had one too; it just came after the hook).

## 4. Other things holding the account back
1. **Length vs attention:** reels are 60 to 86 s, but people leave at 3 to 10 s, so 5 to 17% of
   each reel is watched and almost nobody reaches the payoff.
2. **Nothing invites a send.** The ending recaps; there's rarely a moment someone would forward to a
   friend learning to code.
3. **The profile doesn't match the content.** The bio still says "One Python concept a day. Quiz in
   every reel." Viewers who check the profile find a different promise.
4. **No carousels yet** (the music carousel hasn't gone out), so there's no save-worthy content.
5. **Trial reels** (Instagram's way to test with non-followers) need 1,000 followers, so not available yet.
6. **Unknowns** we can't measure from the API: whether the voice sounds synthetic to new viewers,
   and how the visual style compares with others in the niche.

## 5. What I'd change (one at a time, per the experiment rules)
1. **Hook = result + question, in the first sentence** (the EP24 model), using everyday stakes a
   beginner understands: "This light switch gives you nothing back. So why does the code say None?"
   Then the analogy by 8 s, then teach from zero as now. The analogy stays; it just isn't the opening.
   Measure: skip rate and average watch.
2. **Shorter: 40 to 50 s** for a week, so the payoff comes before people leave. This needs your
   OK: the current rule is 55 to 90 s.
3. **One sendable moment per reel**: a mistake beginners make, said plainly enough to forward.
4. **Fix the bio** and **post the loops carousel** (account-level, no change to reels).

Sources:
- [Social Media Today: Instagram shares algorithm insights for 2025](https://www.socialmediatoday.com/news/instagram-shares-algorithm-insights-2025/738034/)
- [Buffer: How the Instagram algorithm works](https://buffer.com/resources//instagram-algorithms/)
- [Search Engine Journal: why sends matter more than ever](https://www.searchenginejournal.com/instagram-algorithm-shift-why-sends-matter-more-than-ever/521389/)
- [Instagram creators blog: Trial reels](https://creators.instagram.com/blog/instagram-trial-reels)
- [Social Media Today: Trial reels expanded access](https://socialmediatoday.com/news/instagram-expands-access-trial-reels/752895/)
