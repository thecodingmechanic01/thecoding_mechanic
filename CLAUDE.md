# The Coding Mechanic: rules for Claude

**Start with [docs/DECISIONS.md](docs/DECISIONS.md):** the current rules, which earlier decisions
were replaced, and where each thing is recorded. If anything else in the repo disagrees with it,
DECISIONS.md wins (and fix the other file).

## Rule 1: every reel must be understandable
A beginner must understand every line the first time they hear it.

- Use simple, everyday words. No vague lines: say exactly what you mean.
  Bad: "What if you need five?" (five what?). Good: "What if there are more than two answers,
  like a grade that can be A, B, C or F?"
- The concept is named on screen from the first frame, and its meaning is clear (through the
  analogy and the explanation) before any code detail. The hook may challenge first, but never with
  code the viewer hasn't been taught.
- Every number and example in the narration must match what is on screen.
- Before a reel is posted, read every line and ask: would a beginner understand this, exactly as
  heard? If not, rewrite it in simpler words.

## Teach from zero (25 Nov)
Assume the viewer has never written a single line of code. We teach coding from zero, not coding
words: never assume a viewer knows a word because programmers use it every day. Every new coding
word is explained in plain words the moment it appears.

## Daily reel (from EP33, 2 Dec)
**The owner writes the script every day.** Claude checks it (don't rewrite the narration; report fixes),
voices it with **ElevenLabs** (Bella, `eleven_v4`, through the owner's ElevenLabs MCP, never Composio),
and builds a story reel in HyperFrames. Steps: [docs/WORKFLOW.md](docs/WORKFLOW.md) "Daily reel".

## Language neutral (permanent, from EP33)
We teach programming fundamentals, not Python. Never name a language in the narration; explain what the
computer does; Python-style code is fine, but no language-specific keywords (like `global`) or syntax
lessons. Rule: `content/voice.md` "Scope". Every script gets the six-point review in WORKFLOW.md first.

## How every reel is made (from EP22)
**[docs/PRODUCTION_STANDARD.md](docs/PRODUCTION_STANDARD.md)** is permanent. In short:
- **Structure (from EP27):** everyday life + the problem → **real-world analogy** → introduce the
  concept → a very small code example → explain every new word → a second layer or common mistake →
  a simple visual recap.
- **Fair questions:** ask viewers to guess (with a 5-second countdown) only what they can work out
  without the new concept. For a new concept, show the surprising result first and ask how.
- **Length:** about a minute of real teaching, 55 to 90 s. Never padding.
- **Hooks:** challenge, code trap, surprising output or prediction. Never an explanation, a
  definition, "In programming…", "Today…", or "3 seconds…" as the opening. Three scored candidates
  of different archetypes; rotate archetypes, openings and endings.
- **Brief first:** every episode gets a `brief` in `content/topics.json` before its scenes;
  `pipeline/lint_content.py` fails it if anything is missing.
- **Words:** [content/voice.md](content/voice.md) (writing for the ear, pronunciation).

## 14-day experiment (26 Nov to 9 Dec)
The owner's growth brief is in **[docs/EXPERIMENT_14DAY.md](docs/EXPERIMENT_14DAY.md)**: motion from frame one,
analogy by about 3 to 8 s, about 60 s, hooks scored /25, metrics at 24 h and 72 h, review on 9 Dec.

## Series order
- The user decides the order. Reels follow `content/topics.json` by id; an episode with a `posted`
  field is live and must not change.
- Live: EP32 (global scope), EP33, EP35 (lists: adding and removing, 3 Dec) and **EP34** (lists, the numbered lockers; posted 1 Dec ahead of EP33 at the
  user's request, first reel on the HyperFrames renderer). **EP33** (why globals cause bugs, the owner's script, ElevenLabs voice) posted 2 Dec. Next:
  **[docs/PLAN_NEXT_10.md](docs/PLAN_NEXT_10.md)**, from
  `content/scripts/programming-fundamentals-7-55.md` 11.1 onward.
- When the user inserts a topic, renumber the unposted episodes after it and re-render them (the
  EP number is drawn into every video), then update PLAN_NEXT_10.md.

## Quality gate (23 Nov)
- **Nothing posts until the user has watched the final video.** Render a day ahead; send the video
  and its review sheet (every narration line with its start time). "Release now" still means the
  user has seen it first.
- New example every episode; never reuse an earlier episode's example or analogy.

## Posting
- **Every day: a reel at 07:17 UTC (12:47 pm IST) and a carousel at 14:00 UTC (7:30 pm IST).**
  The evening carousel is a normal **carousel post with music**. The Instagram API can't add music,
  so Claude prepares it (slides, caption, music mood) and sends it to the user, who posts it from the
  Instagram app and picks the track there. Carousels follow docs/CAROUSEL_STANDARD.md.
  Render once, publish once.
  **Never delete and repost** to fix low reach.
- Instagram and YouTube Shorts through Composio: [docs/SCHEDULE_PROMPTS.md](docs/SCHEDULE_PROMPTS.md).

## Recording decisions
When the user changes a rule, update **docs/DECISIONS.md** (history row + current rules) and the one
file that defines the rule. Don't append "amended" notes to other files.

## Not active
- Weekly long stickman video for YouTube: **on hold** since 20 Nov 2026. Don't schedule or build it
  until the user says to start. Notes: docs/LONGFORM.md.
