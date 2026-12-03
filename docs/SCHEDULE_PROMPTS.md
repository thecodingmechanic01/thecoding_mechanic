# Scheduled posting prompts

Paste these into a Claude Code cloud session (or create them as scheduled tasks) to post one reel and
one carousel a day. They read every account-specific value from `config/account.json`, so they work for any account
that has been set up with SETUP.md. Replace `<BRANCH>` with your working branch (or `main`).

## Daily post (use once per posting time)

This run **only posts a reel the owner has already watched and approved**. It never writes, voices
or renders an episode: the owner writes every script and watches every video first (docs/DECISIONS.md).

**How a reel becomes approved:** when the owner says "post" (or "approved") about a finished video in a
session, that session uploads the exact file to Composio storage (step a and b below) and adds to the
episode in `content/topics.json`:
`"approved": {"date", "by": "owner", "video": "<path>", "sha256": "<of the mp4>", "s3key": "<from the upload>", "length_s"}`,
then commits and pushes. Posting straight away in that session is fine too; this prompt is for the
scheduled 12:47 pm IST slot.

```
Daily reel run for this repo. Read CLAUDE.md and docs/DECISIONS.md first, and config/account.json for
the account values. Repo: git pull on <BRANCH>.
This run posts ONLY an episode the owner has approved. It never writes, voices, renders or changes an
episode, and never posts anything without an "approved" record.
1) FIND the episode: the lowest id in content/topics.json that has "approved" and no "posted".
   If there is none, stop: send the owner "Nothing approved for today's 12:47 pm IST reel slot." and
   do steps 3 and 4 only.
2) POST it.
   a. Start a Composio session (COMPOSIO_SEARCH_TOOLS, generate_id). First list the latest Instagram
      media (INSTAGRAM_GET_IG_USER_MEDIA, ig_user_id "me") so a restarted run never double-posts: if a
      reel with this episode's caption is already there, record it (step e) and stop.
   b. The video: use approved.s3key. If Composio can't read it (expired or missing), use the local
      file approved.video only if its sha256 matches approved.sha256, and upload it: in
      COMPOSIO_REMOTE_WORKBENCH POST os.environ.get("BACKEND_URL","https://backend.composio.dev") +
      "/api/v3/tool_router/internal/presigned_url" with {"operation":"upload"}, then
      bash scripts/upload_to_composio.sh '<upload_url>' <approved.video>. If neither works, stop and
      tell the owner the approved video needs uploading again. Never render a replacement.
   c. Instagram: INSTAGRAM_POST_IG_USER_MEDIA {ig_user_id: instagram_user_id from config,
      video_file {name, mimetype "video/mp4", s3key}, media_type "REELS", caption from topics.json,
      thumb_offset = (approved.length_s - 1.6 s) in ms, share_to_feed true}, then
      INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH {ig_user_id, creation_id, max_wait_seconds 240}.
      If a call times out, list the latest media again before retrying. Never double-post.
   d. YouTube (only if youtube_channel_id is set; in the workbench with run_composio_tool):
      YOUTUBE_MULTIPART_UPLOAD_VIDEO {title "<concept>: <plain one-line idea> #Shorts" (max 100
      chars; name the concept, never a language), description = caption without < or > plus
      "#Shorts", tags, categoryId: youtube_category_id from config, privacyStatus "public", the same
      video file}. Upload once. On 403 quotaExceeded (resets 08:00 UTC) finish Instagram, record
      "youtube_id": null and schedule a YouTube-only retry after 08:20 UTC with send_later.
   e. Add "posted": {date, media_id, time_utc, slot, permalink, youtube_id} to the episode; write
      topics.json with json.dumps(indent=1, ensure_ascii=False); commit, push.
3) METRICS: for every reel posted 24 h or 72 h ago (within 6 h either way), pull
   INSTAGRAM_GET_IG_MEDIA_INSIGHTS (views, reach, likes, comments, saved, shares,
   ig_reels_avg_watch_time, reels_skip_rate) and append a row to content/research/metrics.csv
   (columns as in its header; leave a number blank when the API doesn't give it, never estimate).
   Commit, push.
4) REPLY to new comments on our last 7 reels (Instagram and YouTube) following content/voice.md
   "Replying to comments": warm, praise the attempt, the answer and the reason, what was right
   about a wrong answer. Check existing replies first so nothing gets two replies.
5) Schedule the next run of this same message for the next posting time (posting_times_utc in
   config/account.json) with send_later.
End with a short summary: what was posted (links) or that nothing was approved, the metrics rows added,
and the replies sent.
```

## Evening carousel (once a day, carousel_times_utc in config/account.json)

```
Evening carousel run for this repo. The account owner posts the carousel from the Instagram
app (with music); this run prepares it. Read CLAUDE.md, docs/DECISIONS.md and docs/CAROUSEL_STANDARD.md first.
Repo: git pull on <BRANCH>.
1) PICK the topic: the cheat sheet for the concept of today's reel (or, on the last reel of a
   cluster in docs/PLAN_NEXT_10.md, a recap of the whole cluster). Skip a topic already in
   content/carousels/posted.md.
2) WRITE content/carousels/<name>.html (10 slides, copy the structure of how-code-decides.html),
   following CAROUSEL_STANDARD.md. Run every code line on the slides in Python.
3) BUILD: node scripts/build_carousel.js content/carousels/<name>.html output/carousels/<name>,
   convert the PNGs to JPEG, look at every slide (nothing cut off, nothing over 25 words).
4) SEND it to the user (the Instagram API can't add music, so the user posts it from the app):
   SendUserFile the 10 JPEGs in order, the caption, the cover alt text and a suggested music mood
   (calm instrumental), with the note: "Post at 7:30 pm IST from the Instagram app: select the 10
   slides in order, Add music, paste the caption, share." Don't post it through Composio.
5) LATER (next run): find the carousel in the latest Instagram media and record it.
6) RECORD the post in content/carousels/posted.md once it's live, commit, push. Reply to new comments
   (content/voice.md "Replying to comments").
7) Schedule the next run of this same message for the next carousel time with send_later.
End with what was sent to the user and when to post it.
```
