# EP42 review sheet: Adding, reading and changing dictionary entries (68.6 s)

Video: output/ep42_story/ep42.mp4 · sha256 43d78411f5938c037475c4ccef990d87cd5b8a59b5cc9e96582996c5938d2795
Voice: Bella, eleven_v4, one take (449 credits). 5 s thinking gap inserted at 41.0 s.
Times come from the pauses in the voice (no transcript), so they are within about half a second.

| Start | Narration | On screen |
|---|---|---|
| 0:00 | The scoreboard says Arjun has scored twenty-five runs. | "ADD · READ · CHANGE AN ENTRY"; scoreboard ARJUN 25; a cricket field |
| 0:04.0 | Then he hits a boundary: four more runs. | a ball races to the boundary rope; "FOUR! 🏏" |
| 0:07.4 | What should the scoreboard show now? | "What should it show now?"; a "?" pulses beside 25 |
| 0:09.9 | Think of a dictionary like this scoreboard. | "A dictionary works like this scoreboard" |
| 0:12.4 | Each player's name is the key, | ARJUN lit; "KEY = name" |
| 0:14.4 | and the number beside it is the value: their runs. | 25 glows; "VALUE = runs" |
| 0:18.0 | When a new batter comes in, we can add their name and score. | MAYA 0 slides onto the board; "➕ ADD a new batter" |
| 0:21.7 | And whenever we need a player's score, we can read it using their name. | MAYA lit, then her 0; "🔍 READ by name: MAYA → 0" |
| 0:25.9 | In code, the name goes in square brackets, | code: scores["Maya"] = 0 ← add / print(scores["Maya"]) ← read; [ ] lit; "[ ] hold the name" |
| 0:29.3 | and the equals sign puts the value under it. | = lit; "= puts the value under it"; OUTPUT 0 |
| 0:32.2 | Now let's give Arjun his four runs. | test code: scores = {"Arjun": 25} |
| 0:35.0 | We put a new score under the same name. | scores["Arjun"] = 29 appears and is lit |
| 0:37.7 | What will the computer display? | print(scores["Arjun"]); options A) 25  B) 29  C) 25, 29  D) Error |
| 0:39.9 | Think carefully... | |
| 0:41.0 | *(5 s silence)* | countdown 5 4 3 2 1 |
| 0:46.4 | The answer is B: twenty-nine. | B turns green; OUTPUT 29 |
| 0:49.4 | When you put a new value under the same name, the dictionary replaces the old one. | the change line is lit; a mini scoreboard: ARJUN 25 slides out, 29 slides in; "Same name → the old value is replaced" |
| 0:54.6 | It doesn't keep both scores, and it's not an error. | C, then D turn red ❌; "Not both scores. Not an error." |
| 0:58.2 | So: a new name adds, the name reads, and the same name changes. | recap rows: ADD scores["Maya"] = 0 / READ scores["Maya"] / CHANGE scores["Arjun"] = 29 |
| 1:04.1 | Next, when should you use a dictionary instead of a list? | "Next: dictionary or list? Which one when?"; "EP43: Lists or dictionaries?" |
