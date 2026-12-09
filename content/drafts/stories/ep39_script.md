# EP39: Where did the spaces go? (the owner's script, 9 Dec 2026)

Story reel, Bella (`eleven_v4`), language neutral. Core concept: text can be split into a list of
pieces and joined back; whatever you split at disappears, so you put it back when you join.
Analogy: train carriages uncoupled and coupled again.

Six-point review on 9 Dec: concept, neutrality, analogy and technical accuracy passed; storytelling
needed a small fix and engagement needed a new test (the answer was given before the question).
The owner approved the three fixes ("approved"); they are marked *(fix n)* below. The optional
"Next:" line was not added. Code checked: `"MEET AT NOON".split(" ")` is ["MEET", "AT", "NOON"];
`"TEA,MILK,EGGS".split(",")` is ["TEA", "MILK", "EGGS"] (answer B).

## Narration (as voiced; Bella's text writes MEETATNOON as "Meetatnoon")

**Hook** (on screen: MEETATNOON, "Message received!")
MEETATNOON?! What happened to this message?

**Problem** (MEET AT NOON, then the spaces vanish)
It was supposed to say, "Meet at noon." But now all three words look like one!

**Analogy** (three train carriages, one word each) *(fix 1)*
To see why, imagine every word is a separate train carriage.
What if we disconnect those carriages so we can handle each word separately?

**Complication** (on screen: MEET + AT + NOON = MEETATNOON)
Now we have three separate words! But wait... the spaces are gone too!
If we put the words back together without anything between them, we get MEETATNOON again!

**Reveal** (carriages become list entries; on screen: SENTENCE → WORDS → SENTENCE)
This is something computers can do with text!
They can split a sentence into a list of words. And when we want the sentence back, we join those
words with spaces between them.

**Challenge** (code below; no answer list before the countdown) *(fix 2)*
Your turn! A shopping order arrives: TEA, MILK, EGGS, with commas between them.
This time, the computer splits it wherever there's a comma. What will it give us?
*[5 seconds of silent thinking time, countdown on screen]*

**Payoff** *(fix 3)*
The answer is B! The commas are gone, just like the spaces. Whatever you split at disappears,
so to rebuild the text, you have to put it back!

**Closing** (the train moves off)
That's how text can come apart and come together again!

## On-screen code

```
order = "TEA,MILK,EGGS"
items = order.split(",")
print(items)
```

Notes: `split(",")` = cut wherever there's a comma; "a list of the pieces".
Options: A) ["TEA,MILK,EGGS"]  B) ["TEA", "MILK", "EGGS"]  C) ["TEA,", "MILK,", "EGGS"]  D) ["T", "E", "A"]. Answer B.
