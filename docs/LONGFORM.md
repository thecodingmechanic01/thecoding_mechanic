# Sunday long-form stickman video (future plan, on hold)

**Status (20 Nov 2026):** the user put this on hold as a future plan. Nothing is scheduled; start only when they ask.

Every Sunday: one 6 to 10 minute YouTube video (16:9) where stick figures act out a story that uses
every coding concept covered so far in the reels. Built on Saturday. Rule 1 (CLAUDE.md) applies.

## Concepts to cover in the first one (posted or queued by 22 Nov)
Pseudocode, flowcharts, variables and constants, data types (strings, numbers, booleans), type
conversion, if/else, else-if chains, switch, = vs ==, and/or/not, for loop, while loop.

## Story idea (draft, to confirm with the user)
"Mo's first robot": a stick figure, Mo, builds a simple robot to run a tiny tea stall.
- Mo plans the robot in plain steps (pseudocode) and draws the flow (flowchart).
- The robot remembers the price and the customer's name (variables, constants, strings, numbers).
- A customer types "5" cups and the robot charges for "55" (type conversion bug, then the fix).
- Is the shop open? (booleans, if/else). Tea size small, medium or large (else-if chain), the day's
  special by weekday (switch). Mo mixes up = and == and the robot breaks (= vs ==).
- Free tea if you're a member or it's your birthday (and/or/not).
- Serve every customer in the queue (for loop); keep the kettle heating until it boils (while loop).
- Ending: the whole day runs smoothly; a quick recap of every idea in one picture.

## Engine study: kaomei/stickman-video-director (read 20 Nov)
The repo is a Claude skill with two modes:
- **A · Model Engine:** writes prompts for AI video models (Google Flow etc.). Needs paid video
  generation. Not our route.
- **B · Code Engine:** story-specific still artwork + code animation + narration + captions, rendered
  locally with Node 20 (@napi-rs/canvas, sharp) and FFmpeg. Styles: B1 Minimal Line Art (stick figures
  on near-white grid paper; closest to what we want), B2 Colorful Hand-Drawn, B3 Retro TV,
  B4 Survival Thriller, B5 Character Explainer, B6 Dynamic Meme, B7 Pixel Theater.
- Voice: any TTS the user picks, at native speed; our Kokoro af_heart works (no Gemini or
  ElevenLabs needed). Captions come from the actual audio (Whisper optional).
- **The catch:** B1 to B6 expect new artwork for each story from an image-generation tool
  (character poses, props, scenes). We have no image generator configured. B7 Pixel Theater is the
  only style drawn fully in code.
- Quality bar: each style has an approved sample and a long acceptance checklist; B1 asks for
  slender expressive stick figures, whole-body acting, hand-lettered text, short captions, a
  settled frame after each action, and a picture change at least every 2.5 seconds.
- Not yet run here: installing and running its code needs the user's go-ahead (third-party code).

## Options for Saturday
1. **B1 with an image generator.** Closest to the samples. Needs an image API (for example Gemini
   image generation with the existing key; check free-tier limits first) or the user's own drawings.
2. **Our own code-drawn stick figures** in pipeline/render.py style, B1 look (near-white grid paper,
   fine black lines, hand lettering), Kokoro voice. Free and fully under our control; simpler
   acting than the samples.
3. **B7 Pixel Theater:** no image service needed, but pixel art rather than line-drawn stickmen.
