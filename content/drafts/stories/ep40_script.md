# EP40: Why can't you change this text? (the owner's script, 12 Dec 2026)

Story reel, Bella (`eleven_v4`), language neutral. Core concept: in many languages text can't be changed
where it sits; an operation like upper() makes a new text, and the original stays the same. If you want
the new version, you keep (store) the copy. Analogy: a printed receipt; you reprint it, you don't edit it.

Six-point review on 12 Dec: concept, neutrality, analogy and technical accuracy passed; engagement
needed a new test (the answer was given before the question) and "immutability" needed a plain
explanation. The owner approved all five fixes ("approve all"; fix 4 taken as option a). They are
marked *(fix n)* below. Code checked: `name.upper()` on its own line leaves name as "zara" (answer B).

## Narration (as voiced)

**Hook** (on screen: TEXT CAN'T BE EDITED → MAKE A NEW ONE; a receipt prints "zara") *(fix 1)*
Wait! The receipt says zara, but the customer wants the name in capital letters. There's one problem...

**Problem** (the cashier tries to rub the ink out; the paper smudges and tears)
You can't simply edit the letters on a printed receipt. The ink is already there! What's the solution?

**Escalation** (old receipt aside, a new one prints; OLD: zara / NEW: ZARA)
Instead of changing the old receipt, you print a new one! And look... the original is still exactly the same!

**Reveal** (receipts become two text values; OLD VALUE ≠ NEW VALUE) *(fix 4a)*
Something similar happens with text in many programming languages. You can't change the original text
where it sits. Instead, the computer creates a new text value. Programmers call this immutable.
It simply means: it can't be changed.

**Challenge** (code below; no second receipt while the question is open) *(fix 2)*
Let's test you! This time, the computer makes a capital-letter copy, but we don't keep it anywhere.
Then it displays the name. What will we see?
*[5 seconds of silent thinking time, countdown on screen]*

**Payoff** (a ZARA copy appears and fades; then loud = name.upper() and both values side by side) *(fix 3)*
The answer is B... zara! The copy was made, but nobody kept it, so it's gone. The original never changed.
To keep the capital letters, store the copy: loud equals name dot upper.

**Closing** (both receipts side by side) *(fix 5)*
Sometimes, changing something means creating a new copy! So if you want the new version, keep the copy.
Next: how do you look something up by its name instead of its number?

## On-screen code

```
name = "zara"
name.upper()
print(name)
```

Note: `upper()` = makes a capital-letter copy. Options: A) ZARA  B) zara  C) Zara  D) Nothing. Answer B.
Payoff code: `loud = name.upper()` → name: zara, loud: ZARA.
