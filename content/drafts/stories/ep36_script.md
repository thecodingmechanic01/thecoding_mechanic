# EP36: How does a computer go through a list? (the owner's script, 5 Dec 2026)

Story reel, Bella (`eleven_v4`), language neutral. Core concept: a loop visits every item in a list,
one at a time, in order. Story: checking passengers at an airport.

Six-point review on 5 Dec: concept, neutrality, analogy, engagement and technical accuracy passed;
storytelling needed stakes and a payoff. The owner approved all four fixes ("approve all"); they are
marked *(fix n)* below. Code checked: prints Anna, Ben, Chris (answer B).

## Narration (as voiced)

**Hook** (on screen: 5 PASSENGERS. 5 NAMES TO CHECK.)
Imagine you're working at an airport. Five passengers are on your list, and the plane can't leave
until every name is checked! *(fix 1)*

**Problem**
You check the first name. Then the second. Then the third.
But wait! There are still two more names. You can't stop before the end! *(fix 3)*

**Escalation** (on screen: TOO MANY NAMES!)
And imagine doing this for five hundred passengers!
You might miss someone, repeat a name, or lose track of where you stopped.

**Reveal** (on screen: ONE ITEM → NEXT ITEM → NEXT ITEM)
This is why computers use loops!
A loop can go through a list, visit one item at a time, and continue until every item has been checked.
It never skips a name, never repeats one, and never loses its place. Three names or five hundred,
the same two lines check them all. *(fix 2)*

**Challenge** (code below; options A to D; no highlighting while the question is open)
Let's test you!
The list has three names. The computer goes through the list and displays each name.
What will appear on the screen?
*[5 seconds of silent thinking time, countdown on screen]*

**Answer**
The answer is B!
Anna, Ben, and Chris. One at a time, in the same order!

**Closing** (all three names with check marks)
That's how a loop goes through a list. Next: what if the list has rows and columns? *(fix 4)*

## Code on screen

```
names = ["Anna", "Ben", "Chris"]

for name in names:
    print(name)
```
On-screen notes: `for name in names:` → "do this once for each name"; `print(name)` → "show it on the screen".

Options: A) Anna only · B) Anna, Ben, Chris · C) Chris only · D) Ben, Anna, Chris
