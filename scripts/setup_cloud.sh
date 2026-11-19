#!/usr/bin/env bash
# Cloud / Linux setup: Kokoro voice via kokoro-onnx, model files from GitHub releases
# (Hugging Face is blocked in the cloud environment). Idempotent.
set -e
pip install -q kokoro-onnx soundfile numpy pillow cmudict
D="${KOKORO_DIR:-$HOME/.cache/kokoro}"; mkdir -p "$D"
URL=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$D/$f" ] || curl -sSL --fail -o "$D/$f" "$URL/$f"
done
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
echo "Kokoro ready in $D"
