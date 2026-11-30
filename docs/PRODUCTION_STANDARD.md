# Production standard (permanent, from EP22, 21 Nov 2026)

Every reel follows this standard. The goal isn't "a Python video": it's a repeatable format that
makes a viewer stop scrolling, stay, understand, and want the next episode. Nothing here is decided
from scratch per episode; what changes per episode is the hook, the visual story and the scenes.

The standard works together with `CLAUDE.md` (Rule 1: every line understandable by a beginner) and
`content/voice.md` (writing for the ear, pronunciation). Where they overlap, the stricter rule wins.

---

## 1. The framework: teach from zero (25 Nov; about a minute; the concept decides the pacing)

**Assume the viewer has never written a line of code.** We teach coding from zero; we don't impress
anyone with coding words. Never assume a viewer knows a word just because programmers use it every
day: every new coding word is explained in plain words the moment it appears (on screen and in the
narration). The episode should feel easy to someone who has never opened a code editor.

| Order | Beat | Job |
|---|---|---|
| 1 (0 to 10 s) | **Everyday life + the problem** | Start with something from everyday life and say what goes wrong, in ordinary language. This is the hook: it stops the scroll because the viewer recognises it. |
| 2 | **Real-world analogy** | The everyday way people already solve it (one recipe card), shown as a picture. |
| 3 | **Introduce the concept** | Name it, and say what it is in one plain sentence. |
| 4 | **A very small code example** | The smallest code that shows the idea. |
| 5 | **Explain every new coding word** | One word at a time, its line lit up and a caption on screen while it's explained (`code` with `beats`). |
| 6 | **A second layer or common mistake** | One more useful twist, shown as a picture; where you'd use it if there's room. |
| 7 | **Simple visual recap** | The payoff on one screen (for example without vs with). |

**Earn the surprise (1 Dec, EP34):** set up the expectation before breaking it (Expectation → wrong
result → explanation). Show what the viewer wants first ("You want the bag"), then the unexpected
result, then why. A surprise the viewer had no reason to expect isn't a surprise.

Hook rules in section 2 still apply (no "Today...", no definitions first; a guess with a countdown
only on everyday logic). The earlier order (challenge, reveal, analogy, explanation, application,
mistake, payoff; 21 Nov) is replaced by this one from EP27 (docs/DECISIONS.md).

**Not too much code (22 Nov):** at most **two scenes that show code** per reel (`code`, `run`, `quiz`;
lint enforces from EP25). Show where you'd use it and the common mistake as pictures and plain words
(`analogy`, `compare`, `statement`), not as more code. The new keyword is named clearly ("the word
break") and explained in plain words the moment it appears.

Length: **at least a minute of valuable content**, 55 to 90 s (QA fails outside that from EP22 on).
Every second has to teach: length comes from more value (application, a mistake, a second example),
never from padding. Why this replaced the shorter formats: docs/DECISIONS.md.

### The real-world analogy is required (21 Nov)
We are teaching the foundations of coding to beginners, so **every episode has a real-world
analogy**, and the content check fails an episode without one. The hook challenges; the analogy
makes it easy to understand.
- **Where:** right after the reveal (within the first three scenes), before the code mechanics, so
  the viewer has an everyday picture to hang the code on.
- **What:** one everyday situation anyone has lived (a concert door, dealing cards, charging a phone,
  stirring soup), with no technical words.
- **Same shape as the code:** the analogy's parts map one-to-one onto the code (two checks at the
  door = two conditions joined by and). If it needs explaining, it's the wrong analogy.
- **Shown, not just said:** an `analogy`, `chars` or `ask` scene, or any scene marked
  `"real_life": true`. Recorded in the brief as `analogy` (the picture) and `analogy_maps` (what maps
  to what).

## 2. Hooks: the most important rule

**Never start with** "Today we're going to learn…", "In Python, there is…", "In programming, …",
"Let's understand…", "Have you ever wondered…", a definition, a long introduction, or branding that
uses up the first seconds. The content check rejects these openers.

**Every episode picks one archetype:**

| Archetype | Formula | Example |
|---|---|---|
| `prediction` | Predict the output, only from knowledge the viewer already has | "Two lines of code. YES or NO?" (everyday meaning of a word, or an earlier episode) |
| `code-trap` | Code looks right, something unexpected happens | "This loop looks fine. It never ends." |
| `challenge` | A short task | "You have 3 seconds. Which line runs?" |
| `surprise` | An unexpected outcome | "Python just turned 10 into False. How?" |
| `mistake` | A common error | "Most beginners make this mistake." |
| `comparison` | Two things that look alike, behave differently | "These two lines look the same. They're not." |
| `real-world` | A relatable situation | "You're 18, but you forgot your ticket. Can you get in?" |
| `mystery` | A result without the explanation | "Why did this loop run 3 times?" |
| `myth-busting` | Challenge a misconception | "No, = and == are not the same." |
| `visual-transformation` | Watch something change | "Watch the battery. The code stops it at 100." |

**Default preference (21 Nov):** challenge, code trap, surprising output and prediction hooks come
first. Don't begin by teaching: challenge the viewer, and teach only after they've made a
prediction. A real-life question that the viewer answers instantly has no tension: it reads like a
classroom question. Real-life situations belong in the analogy, not the hook. Score hooks on what
makes people stop scrolling, not only on whether the lesson is correct.

**The spoken hook line must sound inviting, not like an instruction.** "3 seconds. Yes or no?"
felt flat. Give the viewer a reason to care first: stakes ("One small word decides
this."), a twist ("Most people get this wrong."), or a promise ("This loop has a secret."). Then the
question. The thinking countdown is 5 seconds, shown on screen; don't announce it as the hook.

**Rotation:** an episode can't use the same archetype as either of the two episodes before it, and
its opening scene type must differ from the previous episode's (so the template never shows).

**A hook is ready only when all five have an answer** (written in the episode's `brief`):
1. What is the curiosity gap?
2. What does the viewer want to know after the first 2 seconds?
3. Is it answered within this video?
4. Does it work for someone who hasn't seen earlier episodes?
5. Is the first frame interesting with the sound off?

**And it passes our clarity rule:** a beginner must understand the question the first
time they see it, and **a viewer who has never heard of the concept must be able to have a go at
the answer.** Code that "reads like plain English" isn't enough when the answer depends on how the
new concept behaves (EP23 asked "how many lines will this for loop print?" before teaching what a
for loop does: a beginner can only guess blindly).

**Two kinds of opening question:**
| Kind | When | How |
|---|---|---|
| **Guess question** | The answer can be reasoned from everyday logic or an earlier episode (EP22: "and" means both in plain English, so 18 + no ticket = NO) | Code or situation on screen, the question, a **5-second countdown**, then the reveal. Write in `brief.guessable_because` how a beginner can work it out. |
| **Curiosity question** | The episode teaches a new behaviour the viewer can't predict yet (a loop, a function, scope) | **Show the surprising result first** (it printed 3 lines; it stopped at exactly 100; it never ends; the answer came out None), then ask *how* or *why*. No countdown: the viewer can't solve it, they want to see it explained. Archetypes: `mystery`, `surprise`, `visual-transformation`, `code-trap`. |

Never put a countdown on a question the viewer has no way to answer.

## 3. Three hook candidates, scored, before production

Write three hooks with **three different archetypes** (not three rewrites of one). Score each 1 to 5:

| Criterion | Meaning |
|---|---|
| `stop` | Scroll-stopping potential |
| `curiosity` | How much the viewer wants the answer |
| `clarity` | Understood in 2 seconds by a beginner |
| `visual` | Can be shown, not just said |
| `relevance` | Leads straight into the lesson |

Pick the highest total (out of 25). If two tie, pick the higher `clarity`. Record all three in the
episode's `brief` so we can later compare what we chose with how it performed. The score is a
selection tool, not a prediction: audience data decides.

## 4. Visual and editing standard

**Stays the same (the brand):** colours, fonts, code card style, narration voice, 1080×1920,
caption style, transition quality, the header with the EP number.

**Changes every episode:** the hook structure, the visual metaphor, the scene composition and
order, the movement, the problem shown, and how the answer is revealed. If two episodes in a row
would look the same with the sound off, change one of them.

**Motion has a reason.** Things move when the concept changes: code lines appear when explained,
conditions light up when evaluated, values change on screen when they change in the code, output
appears when the code runs, a wrong answer shows its consequence, a right answer gets a clear
confirmation. No decorative motion; no scene that sits still with nothing new for more than 3 s.

Scene types available (`pipeline/render.py`): `ask` (real-life A/B question with countdown),
`run` (code + live output, optional value meter and stamp), `quiz` (code + question + countdown),
`code` (`"instant": true` when the viewer has already seen the code: no retyping), `eval`
(step-by-step evaluation; set `step_gap` so each step appears as the narration reaches it),
`compare`, `analogy`, `chars`, `statement`, `hook`.

## 5. Teaching progression

1. **Show the problem.** A situation to think about.
2. **Let them predict.** Before the answer.
3. **Reveal the result.** What actually happens.
4. **Picture it in real life.** The everyday analogy (required, see section 1).
5. **Explain the mechanism.** Why it happens in the code, not just what.
6. **Apply it.** A new example, code, or real situation.
7. **Reinforce it.** One takeaway they can remember.

Cover at least: what it is, how it works, and one of (why it exists / a common mistake / where it's
used). Never only the definition. Technically exact, beginner-friendly, every number on screen
matching the narration.

## 6. Retention

| Time | Objective |
|---|---|
| 0 to 2 s | Stop the scroll |
| 2 to 5 s | Establish curiosity |
| 5 to 10 s | 5 seconds to think: the question stays open |
| 10 to 20 s | A meaningful reveal, then the real-world picture |
| 20 to 45 s | Explanation, then where they'll use it |
| 45 to 55 s | One more layer: a mistake or a twist |
| 55 to 65 s | The payoff |
| last seconds | A satisfying close |

**Don't:** greet; repeat the hook in the explanation; leave a scene unchanged with no purpose; show
paragraphs of text (on-screen lines stay short); explain what the viewer can already see; delay the
answer for its own sake; end with an outro that eats the last seconds; force a call to action.
Every few seconds the viewer should learn something, see something change, expect something, or
get an answer.

## 7. Endings

Pick one per episode (`brief.ending`), and rotate them:
- `takeaway`: "The word and needs both checks to be True."
- `contrast`: "The word and needs both. The word or needs one."
- `challenge`: "Now change False to True. What prints?"
- `application`: "This is how every login check decides."
- `series`: "Next, a loop that doesn't know when to stop."
- `cta`: a comment or follow ask, only when it genuinely fits.

No "follow for more". The ending is part of the lesson. A challenge ending must be answerable from
what the reel just taught; A/B choices make it a one-letter comment.

## 8. Planning: a learning journey, not single videos

Episodes are planned in clusters (see `docs/PLAN_NEXT_10.md`, a rolling 10-episode plan). Each
video stands on its own; the series builds knowledge. We can refer to an earlier episode, but never
assume the viewer has seen it.

## 9. Performance review

Track per reel (`content/research/metrics.csv`, from Instagram and YouTube via Composio): views,
skip rate (viewed vs swiped away), average watch time, % watched, likes, comments, shares, saves,
follows. Retention graphs are only in the apps: check them by hand for outliers.

| What we see | Where to look |
|---|---|
| People swipe away fast (high skip rate) | The hook and the first frame |
| They stay at first but leave early | Pacing and setup |
| They leave during the explanation | Simplify or improve the teaching |
| They leave before the ending | Shorten the middle, add progression |
| High views, few follows | The value and the series identity |
| Strong saves and shares | What made it useful or relatable: do more of it |

Compare against our own baseline (the median of our last 10 reels), not generic benchmarks.
Record the hook archetype with each reel, so archetypes can be compared once each has 3+ reels.

## 10. Workflow (every episode)

1. **Topic:** concept, what the viewer already knows, the learning objective.
2. **Payoff:** exactly what they should understand by the end.
3. **Three hooks**, different archetypes.
4. **Score and select.**
5. **Storyline:** hook → challenge → reveal → real-world analogy → explanation → application → payoff.
6. **Narration:** natural, short, no wasted words (content/voice.md).
7. **Scenes:** the visual for every narration line, decided before rendering.
8. **Motion:** what moves, why, when.
9. **Produce:** brand identity, varied visual story.
10. **Quality check:** `lint_content.py` (brief, openers, rotation, pronunciation), `qa.py`
    (format, length, loudness), contact sheet + frame grid by eye, run every code example.
11. **Publish:** caption (first line = the hook), at least 5 h after the last post. Render once,
    publish once: never delete and repost to fix reach.
12. **Analyse:** after 48 h, update metrics.csv and the plan.

## 11. Constitution

- Hook before explanation. Never a generic introduction.
- At least three hook concepts, of different archetypes, before production.
- Every hook creates curiosity, a challenge, a problem, a surprise or a prediction, and a beginner
  understands it in 2 seconds.
- Every video works for someone who hasn't seen the earlier ones.
- Every episode has a real-world analogy that makes the concept easy: we're building foundations.
- Teach by showing, not by text slides. Meaningful motion, not decoration.
- Reveal without padding the suspense.
- Technically accurate and beginner-friendly.
- A clear payoff.
- Consistent brand, varied scenes.
- No forced calls to action.
- Review published performance; change the strategy on evidence, not taste.
- The viewer's understanding and retention come before fitting a template.
