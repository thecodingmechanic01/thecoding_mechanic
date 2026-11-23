# Carousels posted

| Date (UTC) | Carousel | Slides | Posted as | Instagram | Source |
|---|---|---|---|---|---|
| 2026-11-22 17:53 | How code makes decisions | 10 | carousel post | https://www.instagram.com/p/DgDYwuHCXKF/ (media 18230932837335499) | `how-code-decides.html` |

From 23 Nov carousels are **carousel posts with music, posted by the user from the Instagram app**
(the API can't add music): Claude builds and sends the slides, caption and music mood
(docs/CAROUSEL_STANDARD.md). The API route below still works for a carousel without music.

Build: `node scripts/build_carousel.js content/carousels/<name>.html output/carousels/<name>`, then
convert the PNGs to JPEG (Instagram wants JPEG) and post through Composio: upload each slide with
`scripts/upload_to_composio.sh`, create one `INSTAGRAM_POST_IG_USER_MEDIA` item per slide with
`is_carousel_item: true` (alt text on the cover), then a `media_type: CAROUSEL` container with the
children in slide order and the caption, then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`.
