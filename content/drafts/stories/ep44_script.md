# EP44: Sets, each item only once (the owner's script, 17 Dec 2026)

Story reel, Bella (`eleven_v4`), language neutral. Core concept: a set keeps one copy of each item; adding
an item that is already there changes nothing. Second layer: a set doesn't keep the order you added things in.
Analogy: a guest list at a party door (each name written once).

Six-point review on 17 Dec: "duplicates" and "unique" weren't explained; the curly brackets were mentioned
before any set code; the test repeated the line just before it; the countdown was spoken with no thinking
time; no second layer; the teaser was vague. The owner approved all seven fixes ("approve all"), marked
*(fix n)* below. Code checked: {"Asha","Ben"} + add Asha + add Maya → 3 items (answer B).

## Narration (as voiced)

**Hook** (party door; Asha arrives, the host writes her name; Asha arrives again)
Asha arrives at the party. Her name goes on the guest list. A few minutes later, she arrives again.
Should we write her name a second time?

**Problem** (a paper list: Asha, Ben, Asha, Maya, Ben; repeats highlighted)
Imagine writing every arrival down. Soon, the same person could appear again and again.
But what if we only want each name recorded once?

**Set** (repeats vanish: Asha, Ben, Maya; SET = EACH ITEM ONLY ONCE) *(fix 1)*
That's what a set is for. It stores items without keeping extra copies of the same item.
If the same item is added again, it still appears only once.

**Notation** (set {"Asha", "Ben"} vs dictionary {"Asha": 7, "Ben": 9}, name → table number; colons lit) *(fix 2)*
In code, a set is written with curly brackets, just like a dictionary. But a set holds single items,
and a dictionary holds pairs joined by a colon.

**Test** *(fix 3, fix 4)*
Let's test it. We start with Asha and Ben. Then we add Asha again, and Maya for the first time.
How many names will the set contain? Think carefully...
*[5 seconds of silent thinking time, countdown on screen]*

**Reveal** *(fix 4)*
The answer is B: three. Asha was already there, so adding her again changed nothing.
Maya was new, so she was added.

**Second layer** (print(guests) → {'Maya', 'Asha', 'Ben'}) *(fix 5)*
One more thing: a set doesn't keep the order you added things in. When you print it, the names can come
out in any order.

**Close** (guest list Asha, Ben, Maya; "EP45: Is it in the set?") *(fix 6, fix 7)*
Remember: a set keeps each item only once. Next: how can a set tell you, fast, whether a name is on the list?

## On-screen code

```
guests = {"Asha", "Ben"}
guests.add("Asha")
guests.add("Maya")
print(len(guests))
```

Note: `len()` counts the items. Options: A) 2  B) 3  C) 4. Answer B.
