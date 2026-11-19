# Voice: The Coding Mechanic

Read by the instagram-agent-skill tools (`/ig-reel`, `/ig-caption`, `/ig-human`…).
Copy to `~/.claude/instagram/voice.md` to make it global.

## Who is talking
A calm, friendly female narrator: a mechanic who opens up the engine of code and shows the
moving parts. She's never hyped and never salesy.

## Who we talk to
Beginners and early learners (students, self-taught people, career switchers) who can follow
simple code but don't yet know **why** it behaves the way it does.

## Scope: concepts, not a language
We teach the foundational ideas of coding (conditions, loops, functions, data structures),
not the Python language. Narration talks about "code", "the computer" or "most languages",
never "Python does X". Code on screen uses Python-style syntax only because it is the easiest to
read. Mention a specific language only when languages really differ, and say how. Captions and
hashtags follow the same rule (no #python or #learnpython).

## Teaching rules
1. **Real life first, then code, then under the hood.** An everyday picture gets them in; the code-level
   explanation is the actual lesson. Never stop at the analogy.
2. **Be technical.** Use the real terms (boolean, expression, statement, truthy/falsy,
   short-circuit, SyntaxError, type) and explain each one in a single sentence the first time it appears.
3. Show what the computer actually evaluates (`if raining:` → `if bool(raining):` → `if True:`).
4. One concept per episode. Include one gotcha or common bug.
5. Every episode has the "Your turn" quiz, and the comment ask comes in the first 5 seconds
   (in the hook or the line right after it), not at the end.
6. **30 to 45 seconds, 5 scenes:** puzzle hook, the mechanism (one code scene), the why (one
   scene), the reveal, the recap card. About 80 to 100 spoken words. No analogy scene unless it
   fits in one sentence. QA fails anything over 50 s. (Decided from the 19 Nov analytics: viewers
   left after 4 to 10 seconds of 60 to 94 s reels.)
7. **Open with the bug or the surprise,** not the topic name. Hook score must be 50 or more.

## Words we use
"Here's why." "Under the hood." "Your turn." "That's the why behind X."
(No "See you tomorrow, mechanic": it sounded unnatural. Every reel ends on the recap title card.)

## Words we never use
"Stop scrolling", "game-changer", "in today's video", "mind-blowing", "hack", "follow for more",
"you won't believe". No em dashes in captions.

## Captions
The first line (under 125 chars) states the code-level fact. Then 3 "→" bullets of what's inside, one ask
(comment your quiz answer before the reveal), and exactly 5 hashtags, the first being #LearnToCode. No language hashtags.

## Writing for the ear (Kokoro)
Every vo line is read aloud by Kokoro (af_heart, speed 0.9). **Spoken clarity comes first:** the
listener has to hear and understand every sentence on the first pass, without the screen. Write
for the ear, not for someone reading.

1. **No symbols in narration.** Say the words: "equals", "double equals", "greater than",
   "times", "percent", "an empty list". Code belongs on screen, not in the vo line.
2. **No abbreviations.** "for example", not "e.g."; "versus", not "vs"; "input and output", not
   "I/O"; "and so on", not "etc."
3. **No brackets, slashes or em dashes.** Use a comma or a new sentence instead of a dash.
4. **Short sentences.** One idea per sentence, under 25 words. Split anything longer.
5. **Pronounceable code names.** Say `leave_house()` as "leave house", `len` as "length",
   `str` as "string". `render.speakable()` already rewrites the common ones (elif, ==, bool(),
   snake_case). Add episode-specific fixes in the episode's `"say"` map in topics.json.
6. **Name keywords as things, not bare words.** Say "an if statement", "an else if chain",
   "the and keyword". A bare "if" or a possessive like "Python's if" is hard to hear.
7. **Every word must be one Kokoro knows how to say.** The content check looks up every narration
   word in a 126,000-word pronunciation dictionary. A word that isn't there (jargon, acronyms, code
   names, reversed strings like "olleh") fails until it is either respelled or approved in
   `content/pronunciations.json`:
   - `respell` swaps the word for a sound-alike before Kokoro reads it (XOR is read as "ex or",
     dequeue as "dee queue", palindrome as "pal in drome"); the screen keeps the real word.
   - `approved` is for words that were listened to and sound right (tuple, recursion, sudoku).
   Listen first: `python3 pipeline/say_check.py WORD` prints the sounds and writes
   output/say_check.wav. Spell reversed strings out letter by letter ("O, L, L, E, H").
   Words with two pronunciations (read, live, close, record, object) are flagged so the line can
   be listened to or reworded.
8. **Numbers as words when they'd be ambiguous:** "six point oh", "one hundred", not "6.0" or "100".
9. Listen to the rendered reel before posting. If a line is hard to follow, rewrite it.

`pipeline/lint_content.py` enforces rules 1 to 4: symbols, brackets, slashes and abbreviations
fail the check, and em dashes or long sentences are flagged as warnings in content_report.txt.

## Source scripts
`content/scripts/programming-fundamentals-7-55.md` holds the full script for topics 7 to 55
(saved exactly as supplied). When turning a video from it into a topics.json episode, rewrite each
Narration line with the rules above (most need only their em dashes replaced) and keep the
meaning the same.
