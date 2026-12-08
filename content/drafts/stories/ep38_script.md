# EP38: Is a word just a list of characters? (the owner's script, 8 Dec 2026)

Story reel, Bella (`eleven_v4`), language neutral. Core concept: text is a list of characters; every
character, spaces and symbols included, has its own position, starting from zero.
Story: a secret message at the radio station.

Six-point review on 8 Dec: concept, neutrality, analogy and technical accuracy passed (with notes);
storytelling and engagement needed fixes (the test repeated an answer already shown), and the script
was about 48 s. The owner approved all five fixes ("Approved"); they are marked *(fix n)* below.
Code checked: `"HI YOU"[3]` is Y; `"BIG SKY"[4]` is S (answer B).

## Narration (as voiced)

**Hook** (on screen: the studio screen shows HI YOU) *(fix 1)*
A secret message just arrived at the radio station. It says HI YOU. To win the prize, you have to
tell the computer exactly where the letter Y is!

**Mystery** (the presenter counts H, I, Y)
Easy, right? Just count: H, I, Y...

**Trap** (on screen: DOES SPACE COUNT?)
But wait! There's a space between HI and YOU. Does that space count too?

**Reveal** (tiles H, I, SPACE, Y, O, U with 0 to 5; on screen: EVERY CHARACTER HAS A POSITION!)
Yes! A space is a character too!
To a computer, text is a list of characters. A character is any single letter, number, space or
symbol. Each one has its own position, starting from zero. *(fix 3)*

**Challenge** (code below; options A to D; no position numbers while the question is open) *(fix 2)*
Now, let's test you! A second message arrives: BIG SKY. The computer looks at position four.
Which character will it find?
*[5 seconds of silent thinking time, countdown on screen]*

**Answer** (B, I, G, space, S light up in turn with 0 to 4) *(fix 4)*
The answer is B... S! If you picked K, you skipped the space. B, I, G, space, S.
The space is position three, so S is position four!

**Closing** *(fix 5)*
Even a space has a place in the computer's world! Text is a list of characters, and the computer
counts every one, starting from zero. Next: how do you split a sentence into words?

## On-screen code

```
message = "BIG SKY"
print(message[4])
```

Notes: "the quotes show where the text starts and ends"; `[4]` = position 4.
Options: A) G  B) S  C) K  D) Space. Answer B (S).
