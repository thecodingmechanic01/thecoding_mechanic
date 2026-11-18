#!/usr/bin/env bash
# Upload one rendered reel to Composio's temporary storage, so Composio can post it to
# Instagram / YouTube. The presigned upload URL comes from the Composio workbench
# (tool router presigned_url, operation=upload); it expires after about an hour.
# usage: bash scripts/upload_to_composio.sh <presigned_upload_url> <video.mp4>
set -euo pipefail
url="${1:?presigned upload URL}"; file="${2:?video file}"
case "$url" in https://*.r2.cloudflarestorage.com/*) ;; *) echo "refusing: not a Composio storage URL" >&2; exit 1;; esac
case "$file" in *.mp4) ;; *) echo "refusing: only .mp4 reels are uploaded" >&2; exit 1;; esac
curl -sS --fail -X PUT -H "Content-Type: video/mp4" --data-binary @"$file" "$url"
echo "uploaded $(basename "$file")"
