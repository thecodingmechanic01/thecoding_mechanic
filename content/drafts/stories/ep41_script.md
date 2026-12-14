# EP41: Dictionaries, keys and values (the owner's script, 14 Dec 2026)

Story reel, Bella (`eleven_v4`), language neutral. Core concept: a dictionary stores pairs, a key (a name)
and a value (what goes with it); you look a value up by its key, not by a position.
Analogy: a phone's contact list; you tap "Mom", the phone finds her number.

Six-point review on 14 Dec: the hook logic was reversed (an incoming call looks up the name from the number),
two lines were vague, the code symbols weren't taught, the café example repeated EP28 and EP40, and there was
no second layer. The owner approved all eight fixes ("approve all"). They are marked *(fix n)* below.
Code checked: `prices["guava"]` gives 25 (answer B); order of the pairs doesn't change the lookup.

## Narration (as voiced)

**Hook** (tap "Mom" in contacts, the calling screen shows 98765 43210) *(fix 1)*
You tap Mom, and your phone calls her. You never typed her number. So how did your phone know it?

**Problem** (a numbered list 0 Mango, 1 Guava, 2 Banana; then the contact screen) *(fix 2)*
Think about a list. To get an item, you use its position: item zero, item one, item two.
But your contacts don't work like that. You don't ask for contact number thirty-seven. You ask for Mom.

**Concept** (KEY → VALUE; Mom → 98765 43210)
That's where a dictionary comes in. It stores information in pairs: a name called a key,
and the information connected to it called a value.

**Code words** (highlight { } and :) *(fix 3)*
In code, curly brackets hold the pairs, and a colon joins each key to its value.

**Test** *(fix 4, fix 5)*
Now, let's test your understanding. Imagine these are the prices at a fruit stall.
What will the computer display? Think carefully...
*[5 seconds of silent thinking time, countdown on screen]*

**Reveal** *(fix 6)*
The answer is B: twenty-five. The computer finds the key guava, and gives back the value joined to it.
Not one: a dictionary doesn't count positions.

**Second layer** (the two pairs swap; output still 25) *(fix 7)*
And the order doesn't matter. Put guava first, and you still get twenty-five,
because the computer looks for the name, not the place.

**Close** (KEY → VALUE recap; "EP42: Adding and changing entries") *(fix 8)*
That's a dictionary: instead of asking for an item by its position, you look it up using its key.
Next: how do you add a new fruit, or change a price?

## On-screen code

```
prices = {"mango": 60, "guava": 25}
print(prices["guava"])
```

Options: A) 60  B) 25  C) "guava"  D) 1. Answer B.
Second layer: `prices = {"guava": 25, "mango": 60}` → still 25.
