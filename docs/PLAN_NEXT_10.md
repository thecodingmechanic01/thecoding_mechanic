# Rolling 10-episode plan (EP22 to EP31, written 21 Nov 2026)

**From EP27, teach from zero (25 Nov):** everyday life and the problem first, then the analogy, the
concept, a tiny code example with every new word explained, and a visual recap
(docs/PRODUCTION_STANDARD.md section 1). Hook ideas for EP28 onward get rewritten that way.

Follows `docs/PRODUCTION_STANDARD.md`. Hook archetypes, opening scenes and endings rotate on purpose
so we can compare them with real data and the audience never sees a fixed template. The chosen hook
for EP25 onward is a starting point: each episode still gets three scored candidates in its `brief`
before production, and the plan is updated after every 48-hour review.

Order follows the series order in `CLAUDE.md` (the user decides it). Topics after EP24 come from
`content/scripts/programming-fundamentals-7-55.md` (10.3 onward).

| EP | Cluster | Topic | Viewer should leave knowing | Hook archetype | Hook idea | Real-world analogy | Opening scene | Ending |
|---|---|---|---|---|---|---|---|---|
| 22 | Logic | and / or | AND needs both checks, OR needs one | challenge | "3 seconds. Will this code print YES or NO?" | A guard at a concert door checks age and ticket | `run` + countdown | contrast |
| 23 | Loops | for loop | It runs once for each item | prediction | "Two lines of code. How many lines will this print?" | Dealing one card to each kid at the table | `quiz` | series |
| 24 | Loops | while loop | It repeats while the condition is True, checks every round | visual-transformation | "Watch this code charge a phone. It stops at exactly 100. How does it know?" | Stirring soup while it isn't boiling yet | `run` + meter, result first (no countdown) | takeaway |
| 25 | Loops | break and continue | break leaves the loop, continue skips one round | comparison | "These two loops differ by one word. One stops, one skips." | Eating cookies from a box: you're full, stop (break); a burnt one, skip it (continue) | `compare` | challenge |
| 26 | Loops | infinite loops | Something inside must make the condition False | code-trap | "This loop looks fine. It never ends." | Waiting at a bus stop for a cancelled bus: nothing changes, so you wait forever | `run` (forever) | application |
| 27 | Functions | why functions exist | Write it once, use it whenever you need; fix it in one place | mistake | "Imagine writing the same tea steps for five friends. And every copy has the same mistake." (user's outline, 25 Nov) | A recipe card: write it once, use it any time | `card` (five copies) | contrast (without vs with) |
| 28 | Functions | parameters vs arguments | The parameter is the name in the function; the argument is the value you pass | myth-busting | "Parameters and arguments are NOT the same thing." | A coffee order form: the 'size' box (parameter) vs the 'large' you write in it (argument) | `hook` | takeaway |
| 29 | Functions | return values | return hands the answer back; print only shows it | surprise | "This function did the math. So why is the answer None?" | A vending machine hands you the can (return); a price screen only shows it (print) | `run` | application |
| 30 | Functions | functions with no return | Some functions do a job instead of giving an answer | real-world | "You ask a friend to post a letter. Do you get anything back?" | Asking a friend to post a letter: the job gets done, nothing comes back | `ask` | challenge |
| 31 | Scope | local scope | A variable made inside a function disappears when it ends | mystery | "The variable is right there. So why does the code say it doesn't exist?" | Notes on a meeting-room whiteboard, wiped when the meeting ends | `run` (error) | series |

**Every episode has a real-world analogy** (docs/PRODUCTION_STANDARD.md section 1): it shows up
right after the reveal and maps one-to-one onto the code.

**Rotation check:** no archetype repeats within the 10; no two neighbouring episodes open on the
same scene type or end the same way.

**Optional insert (user's call):** a `not` episode after EP22 (Logic: and → or → not → compound
conditions). EP22 covers and/or only. If added, renumber the unposted episodes after it.

## What we're testing over these 10
- Which archetypes stop the scroll best: compare skip rate and 3-second hold per archetype.
- Guess questions with a 5 s countdown (EP22: answerable from everyday logic) vs curiosity hooks that
  show the result first (EP24 onward). EP23's countdown asked about a concept not yet taught: a
  mistake we don't repeat (docs/DECISIONS.md).
- Challenge-first vs real-life-first openings (EP22 vs EP30).
- Whether challenge endings (EP25, EP30) get more comments than takeaway or contrast endings.
- Whether a series ending (EP23, EP31) brings more follows.

## Review points
- **26 Nov:** first review of EP22 to EP24 against EP20 and EP21 (`content/research/metrics.csv`).
- After every 3 new reels: update this table (archetype, opening, ending, result) and move the
  plan forward so there are always 10 planned episodes.

## Next 10 (EP32 to EP41, from the course outline, rolled forward 29 Nov)
Same order as `content/scripts/programming-fundamentals-7-55.md` (12.2 onward). Analogies are first
ideas; each episode still gets three scored hooks, and the opening motion comes from its own analogy
(no drawn object opens two reels in a row).

| EP | Outline | Topic | Viewer should leave knowing | Analogy idea |
|---|---|---|---|---|
| 32 | 12.2 | Global scope | A box made outside every function can be used everywhere | The office notice board everyone can read |
| 33 | 12.3 | Why global variables cause bugs | Anyone can change a global box, so mistakes are hard to trace | A shared fridge note anyone can rewrite |
| 34 | 13.1 | What a list (array) is, and indexing | A list keeps many items in order; counting starts at 0 | Numbered lockers in a row |
| 35 | 13.2 | Adding and removing items | Lists grow and shrink | A shopping list you add to and cross off |
| 36 | 13.3 | Going through a list | A loop visits each item in turn | Checking every seat on a bus |
| 37 | 13.4 | Grids (lists inside lists) | Rows and columns, two numbers to find a spot | Cinema seats: row and seat number |
| 38 | 14.1 | A piece of text is a list of characters | Text is a row of characters, each at a numbered position | Letter tiles on a name badge |
| 39 | 14.2 | Turning text into a list and back | A sentence can become a list of words, and a list can become one sentence | Train carriages coupled and uncoupled |
| 40 | 14.3 | Values you can't change | Some values can't be edited; you make a new one instead | A printed receipt: reprint it, don't edit it |
| 41 | 15.1 | Dictionaries: keys and values | Look things up by a name, not a number | A phone's contact list: name to number |
