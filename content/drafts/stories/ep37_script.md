# EP37: How do computers find something in a grid? (the owner's script, 7 Dec 2026)

Story reel, Bella (`eleven_v4`), language neutral. Core concept: a grid has rows and columns; to find
an item you need two positions, the row first and then the position in that row, both counted from zero.
Story: the lost treasure map.

Six-point review on 7 Dec: concept, neutrality, analogy and technical accuracy passed; storytelling and
engagement needed fixes, and the script was about 52 s (under the 55 s minimum). The owner approved all
five fixes ("approve all"); they are marked *(fix n)* below. Code checked: prints 💎 (answer C).

## Narration (as voiced)

**Hook** (on screen: ROWS + COLUMNS = GRID; a treasure map with nine squares) *(fix 1)*
You found a treasure map. It has nine squares, and the treasure is hidden in one of them.
Your friend has to dig in exactly the right square. How do you tell them where to look?

**Two positions** (on screen: 1. ROW  2. COLUMN; a row lights up, then a spot in it)
You need two pieces of information!
First, which row? Then, which position in that row?

**Counting twist** (on screen: 0, 1, 2 along both edges; First row = 0, First column = 0)
And here's something important. Remember, computers start counting from zero!
So the very first row is row zero, and the very first column is column zero.

**Challenge** (code below; options A to D; no highlighting while the question is open)
Now, let's test you!
The computer looks at row one, column two. What does it find? *(fix 2)*
*[5 seconds of silent thinking time, countdown on screen]*

**Answer** (row 1 lights up, then spot 2; the diamond is revealed)
The answer is C... a diamond!
If you picked the star, you started counting at one. Row one is the second row! *(fix 3)*
First, the computer finds the row. Then it finds the column!

**Closing** (the explorer finds the chest; recap) *(fix 5)*
That's how computers find things inside a grid. Row first, then column, and both start at zero!
Next: what if a word is a list of letters?

## On-screen code *(fix 4: `grid`, not `map`)*

```
grid = [
    ["🌳", "🌳", "⭐"],
    ["🌳", "🌳", "💎"],
    ["🌳", "🌳", "🌳"]
]

print(grid[1][2])
```

Notes: `grid[1]` → "row 1 (the second row)"; `[2]` → "spot 2 in that row (the third)".
Options: A) 🌳 Tree  B) ⭐ Star  C) 💎 Diamond  D) Nothing. Answer C.
