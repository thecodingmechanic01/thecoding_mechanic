# EP42: Adding, reading and changing dictionary entries (the owner's script, 15 Dec 2026)

Story reel, Bella (`eleven_v4`), language neutral. Core concept: you add a pair by putting a value under a
new name, read it back by its name, and change it by putting a new value under the same name (the old value
is replaced). Analogy: a cricket scoreboard (player name → runs).

Six-point review on 15 Dec: the numbers didn't match (a boundary is four runs, the test said five), "entry"
wasn't explained, add and read had no code, the test gave the answer away, the countdown was spoken, the
reveal had no "why", and there was no spoken recap. The owner approved all seven fixes ("approve all").
They are marked *(fix n)* below. Code checked: `scores["Arjun"] = 29` replaces 25; print shows 29 (answer B).

## Narration (as voiced)

**Hook** (scoreboard ARJUN 25; a ball races to the boundary; FOUR!) *(fix 1)*
The scoreboard says Arjun has scored 25 runs. Then he hits a boundary: four more runs.
What should the scoreboard show now?

**Dictionary** (Arjun = KEY, 25 = VALUE) *(fix 2)*
Think of a dictionary like this scoreboard. Each player's name is the key, and the number beside it
is the value: their runs.

**Add and read** (Maya → 0 appears; code `scores["Maya"] = 0` / `print(scores["Maya"])`) *(fix 3)*
When a new batter comes in, we can add their name and score. And whenever we need a player's score,
we can read it using their name. In code, the name goes in square brackets, and the equals sign puts
the value under it.

**Test** *(fix 4, fix 5)*
Now let's give Arjun his four runs. We put a new score under the same name.
What will the computer display? Think carefully...
*[5 seconds of silent thinking time, countdown on screen]*

**Reveal** (output 29; the scoreboard changes 25 → 29) *(fix 6)*
The answer is B: twenty-nine. When you put a new value under the same name, the dictionary replaces
the old one. It doesn't keep both scores, and it's not an error.

**Recap and close** (three code lines: add, read, change; "EP43: Lists or dictionaries?") *(fix 7)*
So: a new name adds, the name reads, and the same name changes.
Next, when should you use a dictionary instead of a list?

## On-screen code

```
scores = {"Arjun": 25}
scores["Arjun"] = 29
print(scores["Arjun"])
```

Options: A) 25  B) 29  C) 25, 29  D) Error. Answer B.
Add/read example: `scores["Maya"] = 0`, `print(scores["Maya"])` → 0.
