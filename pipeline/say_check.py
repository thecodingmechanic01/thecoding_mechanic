"""Hear how Kokoro says words or a line, before it goes into a reel.

  python3 pipeline/say_check.py palindrome XOR dequeue       # each word, in a short sentence
  python3 pipeline/say_check.py --line "A tuple never changes."

Prints the phonemes and writes output/say_check.wav (respellings from content/pronunciations.json applied).
"""
import os, sys
import numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

args = sys.argv[1:]
lines = [" ".join(args[1:])] if args[:1] == ["--line"] else [f"The word is {w}. {w}." for w in args]
say = render.voice_engine()
from kokoro_onnx import Kokoro
d = os.path.expanduser("~/.cache/kokoro")
k = Kokoro(os.path.join(d, "kokoro-v1.0.onnx"), os.path.join(d, "voices-v1.0.bin"))
clips = []
for line in lines:
    spoken = render.speakable(line)
    print(f"{line!r:45} -> {spoken!r:45} {k.tokenizer.phonemize(spoken, 'en-us')}")
    clips += [say(spoken), np.zeros(12000, np.float32)]
out = os.path.join(render.ROOT, "output", "say_check.wav"); os.makedirs(os.path.dirname(out), exist_ok=True)
sf.write(out, np.concatenate(clips), 24000); print("wrote", out)
