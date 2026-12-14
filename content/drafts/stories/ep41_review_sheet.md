# EP41 review sheet: Dictionaries, keys and values (81.6 s)

Video: output/ep41_story/ep41.mp4 · sha256 6be3010cf39815d6188b1944a92bb19c9ced58a5aa05382c8ea5cd0ce1d942b9
Voice: Bella, eleven_v4, one take (544 credits). 5 s thinking gap inserted at 45.5 s.
Times come from the pauses in the voice (no transcript), so they are within about half a second.

| Start | Narration | On screen |
|---|---|---|
| 0:00 | You tap Mom, and your phone calls her. | "LOOK IT UP BY NAME, NOT BY NUMBER"; contacts list; tap on Mom; calling screen: Mom, 98765 43210 |
| 0:02.7 | You never typed her number. | "You never typed 98765 43210" |
| 0:04.6 | So how did your phone know it? | "So how did it know? 🤔" |
| 0:07.0 | Think about a list. To get an item, you use its position: | list: 0 → Mango, 1 → Guava, 2 → Banana; "A list: get an item by its position" |
| 0:10.8 | item zero, item one, item two. | rows 0, 1, 2 light up in turn |
| 0:14.1 | But your contacts don't work like that. | contacts list |
| 0:16.3 | You don't ask for contact number thirty-seven. | ✗ "contact number 37" |
| 0:19.0 | You ask for Mom. | ✓ "Mom"; Mom row turns green |
| 0:20.7 | That's where a dictionary comes in. It stores information in pairs: | Mom → 98765 43210, Dad → 91234 56780; "A DICTIONARY stores PAIRS" |
| 0:25.2 | a name called a key, | KEY label; "KEY = the name" |
| 0:26.9 | and the information connected to it called a value. | VALUE label; "VALUE = the information" |
| 0:30.2 | In code, curly brackets hold the pairs, | prices = {"mango": 60, "guava": 25}; { } lit; "{ } hold the pairs" |
| 0:33.5 | and a colon joins each key to its value. | colons lit; ": joins each key to its value" |
| 0:36.5 | Now, let's test your understanding. | |
| 0:39.1 | Imagine these are the prices at a fruit stall. | "🥭 Prices at a fruit stall"; print(prices["guava"]) appears |
| 0:42.1 | What will the computer display? | options A) 60  B) 25  C) "guava"  D) 1 |
| 0:44.1 | Think carefully... | |
| 0:45.6 | *(5 s silence)* | countdown 5 4 3 2 1 |
| 0:50.6 | The answer is B: twenty-five. | B turns green; OUTPUT 25 |
| 0:53.5 | The computer finds the key guava, and gives back the value joined to it. | "guava" lit in both lines, then 25 |
| 0:58.3 | Not one: a dictionary doesn't count positions. | D turns red ❌; "No positions counted: it finds the key" |
| 1:01.8 | And the order doesn't matter. | "Order doesn't matter" |
| 1:03.7 | Put guava first, and you still get twenty-five, | line becomes prices = {"guava": 25, "mango": 60}; OUTPUT 25 pulses |
| 1:06.9 | because the computer looks for the name, not the place. | "It looks for the name, not the place" |
| 1:10.4 | That's a dictionary: instead of asking for an item by its position, you look it up using its key. | recap: KEY → VALUE; Mom → 98765 43210; "guava" → 25; "Not by position: look it up by its key" |
| 1:17.1 | Next: how do you add a new fruit, or change a price? | "Next: add a new fruit, or change a price?"; "EP42: Adding and changing entries" |
