# Voice: The Coding Mechanic

Read by the instagram-agent-skill tools (`/ig-reel`, `/ig-caption`, `/ig-human`…).
Copy to `~/.claude/instagram/voice.md` to make it global.

## Rule 1: understandable, in simple words
Every line must make sense to a beginner the first time they hear it. Simple, everyday words;
no vague lines ("what if you need five?" fails: five what?); numbers and examples match the
screen. If a line needs a second listen, rewrite it. See CLAUDE.md.

## Who is talking
A calm, friendly female narrator: a mechanic who opens up the engine of code and shows the
moving parts. She's never hyped and never salesy.

## Who we talk to
Beginners and early learners (students, self-taught people, career switchers) who can follow
simple code but don't yet know **why** it behaves the way it does.

## Scope: concepts, not a language (permanent editorial rule, from EP33)
**We teach programming fundamentals, not Python tutorials.**
- Never say Python, JavaScript, Java, C or any other language name in the narration.
- Explain what the computer does, not how a particular language does it.
- Code on screen may use Python-style notation because it is easy to read, but avoid
  language-specific keywords (such as `global`) and never explain a language's syntax. Where shared
  state or similar needs a language keyword, use plain pseudocode or label the code "example code".
- Every example must make sense to someone who has never learned Python.

We teach the foundational ideas of coding (conditions, loops, functions, data structures),
not the Python language. Narration talks about "code", "the computer" or "most languages",
never "Python does X". Code on screen uses Python-style syntax only because it is the easiest to
read. Mention a specific language only when languages really differ, and say how. Captions and
hashtags follow the same rule (no #python or #learnpython).

## Teaching rules
1. **Every episode has a real-world analogy, then code, then under the hood.** The hook challenges;
   the everyday picture makes it easy; the code-level explanation is the actual lesson. Never stop at
   the analogy, and never leave it out.
2. **Be technical.** Use the real terms (boolean, expression, statement, truthy/falsy,
   short-circuit, SyntaxError, type) and explain each one in a single sentence the first time it appears.
3. Show what the computer actually evaluates (`if raining:` → `if bool(raining):` → `if True:`).
4. One concept per episode. Include where you'd use it and one common mistake or second layer.
5. **Hooks, structure, length and endings follow docs/PRODUCTION_STANDARD.md.** The rules here
   cover the words: what is said and how it sounds.
6. **A hook a beginner understands in 2 seconds,** and one that gives a reason to care: stakes, a
   twist or a promise, then the question. Plain-English code or a visible result. Never ask about
   code the viewer hasn't been taught, and never open by announcing the countdown.
7. **No forced calls to action.** A comment question goes in the caption; in the video only when
   the ending type is `challenge` or `cta`, and it must be answerable from the reel.

## Words we use
"Here's why." "Under the hood." "Your turn." "That's the why behind X."
(No "See you tomorrow, mechanic": it sounded unnatural. Every reel ends on the payoff card.)

## Words we never use
"Stop scrolling", "game-changer", "in today's video", "mind-blowing", "hack", "follow for more",
"you won't believe". No em dashes in captions.

## Replying to comments
Every comment gets a reply, and every reply is warm. People who comment are the ones we most want
to keep, so a wrong answer is never just "wrong".
1. **Thank or praise the attempt first** ("Love that you had a go!", "Great guess!").
2. **Give the right answer and the one-line reason**, in the reel's own words.
3. **Find what was right about their answer** when there is something: a wrong YES on an AND
   question is the right answer for OR ("swap AND for OR and your YES becomes right!").
4. Under 300 characters, one or two emojis, no em dashes, never all capitals, no links, no
   "follow for more". Write code words that are everyday words in capitals (AND, OR).
5. A right answer gets praise plus one extra fact or a follow-up question to keep the thread going.
6. Check the existing replies first, so a comment never gets two answers from us.

Example (EP22, comment "Yes?"): "Love that you had a go! 🙌 This one is actually NO: age 18 is True,
but the ticket is False, and AND needs both to be True. Here's the fun part: swap AND for OR and your
YES becomes right! 😄"

## Captions
The first line (under 125 chars) is the reel's hook, so the caption and the video open the same way.
Then 3 "→" bullets of what's inside, one quick-check question the viewer can answer from the reel
("Quick check: ...? Comment your answer."), and exactly 5 hashtags, the first being #LearnToCode.
No language hashtags. Write code words that are everyday words in capitals (AND, OR, NOT).

## Writing for the ear (Kokoro)
Every vo line is read aloud by Kokoro (af_heart, speed 0.9). **Spoken clarity comes first:** the
listener has to hear and understand every sentence on the first pass, without the screen. Write
for the ear, not for someone reading.

1. **No symbols in narration.** Say the words: "equals", "double equals", "greater than",
   "times", "percent", "an empty list". Code belongs on screen, not in the vo line.
2. **Code words that are also everyday words** (and, or, not, if, in, is, for, while, break,
   continue): say "the word and", "the word break", never "and and or" or a sentence that starts with
   a bare "And". **Every time a keyword is introduced, say in the same or the next sentence what it
   does, in plain words** ("The word break. It stops the loop right now."). Don't slip it into the
   middle of a sentence (EP25 draft, 22 Nov). Heard aloud,
   those sound like a stumble or a half sentence. In captions, write them in capitals: AND, OR, NOT.
3. **No abbreviations.** "for example", not "e.g."; "versus", not "vs"; "input and output", not
   "I/O"; "and so on", not "etc."
4. **No brackets, slashes or em dashes.** Use a comma or a new sentence instead of a dash.
5. **Short sentences.** One idea per sentence, under 25 words. Split anything longer.
6. **Pronounceable code names.** Say `leave_house()` as "leave house", `len` as "length",
   `str` as "string". `render.speakable()` already rewrites the common ones (elif, ==, bool(),
   snake_case). Add episode-specific fixes in the episode's `"say"` map in topics.json.
7. **Name keywords as things, not bare words.** Say "an if statement", "an else if chain",
   "the word and". A bare "if" or a possessive like "Python's if" is hard to hear.
8. **Every word must be one Kokoro knows how to say.** The content check looks up every narration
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
9. **Set the scene before the twist.** The first sentence says plainly what the viewer is looking
   at ("Here's a rocket countdown, written in code.") before anything surprising happens. Never open
   on a fast run of words the viewer has no context for (EP26 draft: "Three, two, one, liftoff.
   Except this code never..." in one breath).
10. **`[pause]` for a deliberate beat.** Writing `[pause]` in a narration line adds a 0.9 s silence
   there (a normal full stop gives only 0.45 s). Use it for countdowns ("Three. [pause] Two.") and
   before a reveal. The renderer also refuses lines closer than 0.8 s apart.
11. **Numbers as words when they'd be ambiguous:** "six point oh", "one hundred", not "6.0" or "100".
12. Listen to the rendered reel before posting. If a line is hard to follow, rewrite it.

`pipeline/lint_content.py` enforces rules 1 to 4: symbols, brackets, slashes and abbreviations
fail the check, and em dashes or long sentences are flagged as warnings in content_report.txt.

## Source scripts
`content/scripts/programming-fundamentals-7-55.md` holds the full script for topics 7 to 55
(saved exactly as supplied). When turning a video from it into a topics.json episode, rewrite each
Narration line with the rules above (most need only their em dashes replaced) and keep the
meaning the same.

## Pacing (26 Nov, EP28)
If a reel feels rushed, **say less**: cut words or a scene. Don't slow the voice (it sounds unnatural) and don't stretch the gaps between lines (it sounds like the voice stopping). Keep the voice at its normal speed and normal gaps.

## Emphasis (1 Dec, EP34)
The voice can't be given tone directions, so emphasis is written into the script:
- The key word goes last in its sentence ("But you get... the pen.").
- A `[pause]` right before every reveal or answer ("Why?", "The pen.", the final contrast).
- Numbers and short sequences said as their own sentence ("Zero, one, and two.").
- A question, then a pause, then the answer: never the answer in the same breath.
