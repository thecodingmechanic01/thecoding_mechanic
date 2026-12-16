# EP43: Lists or dictionaries, which one to use? (the owner's script, 16 Dec 2026)

Story reel, Bella (`eleven_v4`), language neutral. Core concept: use a numbered list when the order is the
point, and a dictionary when you look things up by a name. Analogy: a book series on a shelf (read in order)
vs a labelled spice rack (grab "chilli", not "jar 4").

Six-point review on 16 Dec: a single book is found by its title (works against the lesson), so it became a
book series; the common mistake used students' marks and gave away question 2, so it moved to the spice jars;
the spoken countdowns became 5 s on screen; the reveals got a "why"; a small code example was added; the
teaser explained "set". The owner approved all seven fixes ("approve all"). Marked *(fix n)* below.
Code checked: race[0] → "Riya"; marks["Riya"] → 82.

## Narration (as voiced)

**Hook** (split screen: book series 1 2 3 | spice jars CHILLI, PEPPER, TURMERIC) *(fix 1, 7)*
You need the third book in a series, and the chilli from the spice rack. Do you find each one by its
position, or by its name?

**Lists** (books light up 1 → 2 → 3; LIST = POSITION / ORDER) *(fix 1)*
A list is useful when order matters. Like a book series on a shelf: book one, book two, book three.
You find an item using its position.

**Dictionaries** (a hand goes straight to CHILLI; DICTIONARY = NAME / KEY)
But what if you want chilli? You don't need to remember which jar number it is. You look for the label
that says chilli. That's how a dictionary works: you look up an item by its name.

**Common mistake** (jars checked one by one until CHILLI, then straight to the label) *(fix 2)*
If you store the spices in a list, the computer may need to check jar after jar to find chilli.
A dictionary lets you ask for chilli directly.

**Challenge** *(fix 3, fix 4)*
Your turn! First: storing the finishing order of a race. List or dictionary?
*[5 seconds, countdown on screen]*
That's a list! The order is the whole point.
Now, storing each student's marks so you can find them by name. List or dictionary?
*[5 seconds, countdown on screen]*
That's a dictionary! You look each student up by name.

**Code and close** *(fix 5, fix 6)*
In code, you read a list by its position number, and a dictionary by its name.
Remember: lists are for positions and order; dictionaries are for looking things up by name.
Next: what if every item may appear only once? That's called a set.

## On-screen code

```
race = ["Riya", "Sam", "Zoya"]        marks = {"Riya": 82, "Sam": 74}
race[0]  → Riya                       marks["Riya"]  → 82
```
