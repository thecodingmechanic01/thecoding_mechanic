#!/usr/bin/env bash
# Upload one rendered reel (.mp4) or carousel slide (.jpg/.png) to Composio's temporary storage,
# so Composio can post it to Instagram / YouTube. The presigned upload URL comes from the Composio workbench
# (tool router presigned_url, operation=upload); it expires after about an hour.
# usage: bash scripts/upload_to_composio.sh <presigned_upload_url> <video.mp4 | slide.jpg | slide.png>
set -euo pipefail
url="${1:?presigned upload URL}"; file="${2:?video file}"
case "$url" in https://*.r2.cloudflarestorage.com/*) ;; *) echo "refusing: not a Composio storage URL" >&2; exit 1;; esac
case "$file" in
  *.mp4) type=video/mp4;; *.jpg|*.jpeg) type=image/jpeg;; *.png) type=image/png;;
  *) echo "refusing: only .mp4 reels and .jpg/.png slides are uploaded" >&2; exit 1;;
esac
curl -sS --fail -X PUT -H "Content-Type: $type" --data-binary @"$file" "$url"
echo "uploaded $(basename "$file")"
