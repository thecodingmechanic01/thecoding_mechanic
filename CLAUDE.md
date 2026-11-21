# The Coding Mechanic: rules for Claude

## Rule 1: every reel must be understandable
A beginner must understand every line the first time they hear it.

- Use simple, everyday words. No vague lines: say exactly what you mean.
  Bad: "What if you need five?" (five what?). Good: "What if there are more than two answers,
  like a grade that can be A, B, C or F?"
- Say what the concept is and why it matters before any detail.
- Every number and example in the narration must match what is on screen.
- Before a reel is posted, read every line and ask: would a beginner understand this, exactly as
  heard? If not, rewrite it in simpler words.

More detail: content/voice.md (teaching rules, writing for the ear, pronunciation).

## Series order (updated 20 Nov 2026)
- Short reels follow content/topics.json by id. On 20 Nov the user inserted **EP20 Switch statements**
  (from script 9.3) before = vs ==, so the queue is now: EP20 Switch → EP21 = vs == → EP22 and/or/not
  → EP23 for loop → EP24 while loop → then the script from 10.3 (break and continue) onward.
- The user decides the order. When they insert a topic, renumber the unposted episodes after it
  and re-render them (the EP number is drawn into every video).

## Production standard (permanent, from EP22)
Every reel follows **docs/PRODUCTION_STANDARD.md**: hook (0-3 s) → challenge → reveal and
explanation → application → payoff, about a minute of real teaching (55 to 90 s). Before production each episode gets a `brief` in
topics.json: objective, payoff, answers to the five hook-readiness questions, three hook candidates
of different archetypes scored /25, the chosen hook, and the ending type. `pipeline/lint_content.py`
enforces it (banned openers, archetype rotation, no repeated opening scene or ending, short
on-screen text). Plan ahead with **docs/PLAN_NEXT_10.md** (rolling 10 episodes).
- Hooks must be understood by a beginner in 2 seconds; never ask about code not yet taught.
- **Every episode has a real-world analogy** (we're teaching the foundations of coding): an everyday
  situation that maps one-to-one onto the code, shown right after the reveal. The content check
  fails an episode without one.
- Consistent brand, varied scenes: rotate archetypes, openings and endings.
- Render once, publish once, then evaluate. Never delete and repost to fix low reach.
- At least 5 hours between posts.

## Future plan (not active): weekly long stickman video
- Idea: a 6 to 10 minute stickman story on YouTube every Sunday that uses every concept covered so
  far in the reels. On hold since 20 Nov 2026: do not schedule or build it until the user says to
  start. Notes and engine study: docs/LONGFORM.md.
