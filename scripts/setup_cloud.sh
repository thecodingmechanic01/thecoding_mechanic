#!/usr/bin/env bash
# Cloud / Linux setup: ffmpeg, Node 22 + HyperFrames (story reels), Kokoro fallback voice via kokoro-onnx (model files from GitHub releases)
# (Hugging Face is blocked in the cloud environment). Idempotent.
set -e
pip install -q kokoro-onnx soundfile numpy pillow cmudict
D="${KOKORO_DIR:-$HOME/.cache/kokoro}"; mkdir -p "$D"
URL=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do
  [ -s "$D/$f" ] || curl -sSL --fail -o "$D/$f" "$URL/$f"
done
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
echo "Kokoro ready in $D (fallback voice; the daily reels use ElevenLabs through its MCP connector)"
# HyperFrames (HTML + GSAP -> MP4) renders the story reels; it needs Node 22 or newer.
if command -v node >/dev/null && [ "$(node -p 'process.versions.node.split(".")[0]')" -ge 22 ]; then
  npx -y hyperframes@0.10.2 --version >/dev/null 2>&1 && echo "HyperFrames 0.10.2 ready" || echo "HyperFrames: npx could not fetch it (check the npm registry is reachable)"
else
  echo "TODO: install Node 22+ for HyperFrames (https://nodejs.org)"
fi
