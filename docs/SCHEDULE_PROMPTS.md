# Scheduled posting prompts

Paste these into a Claude Code cloud session (or create them as scheduled tasks) to post one reel and
one carousel a day. They read every account-specific value from `config/account.json`, so they work for any account
that has been set up with SETUP.md. Replace `<BRANCH>` with your working branch (or `main`).

## Daily post (use once per posting time)

```
Daily reel run for this repo. The account owner has authorized rendering and posting to Instagram
and YouTube Shorts without asking. Read CLAUDE.md and docs/DECISIONS.md first (the current rules;
Rule 1: every reel must be understandable, in simple words) and config/account.json for the account values.
Repo: git pull on <BRANCH>; on a fresh container run bash scripts/setup_cloud.sh and
python3 scripts/setup_account.py --check.
1) POST the next episode = lowest id in content/topics.json without a "posted" field. If
   output/ep<id>/ep<id>.mp4 is missing, render it with python3 pipeline/run_daily.py --id <id> and
   check output/ep<id>/contact_sheet.png (no text running off a code box).
   a. Start a Composio session (COMPOSIO_SEARCH_TOOLS, generate_id). In COMPOSIO_REMOTE_WORKBENCH,
      first list the latest Instagram media (proxy GET /me/media) so a restarted run never
      double-posts; then POST os.environ.get("BACKEND_URL","https://backend.composio.dev") +
      "/api/v3/tool_router/internal/presigned_url" with {"operation":"upload"}; print key and upload_url.
   b. bash scripts/upload_to_composio.sh '<upload_url>' output/ep<id>/ep<id>.mp4
   c. Instagram: INSTAGRAM_POST_IG_USER_MEDIA {ig_user_id: instagram_user_id from config,
      video_file {name, mimetype "video/mp4", s3key: key}, media_type "REELS", caption from
      topics.json, thumb_offset = (duration - 1.6 s) in ms, share_to_feed true}, then
      INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH {ig_user_id, creation_id, max_wait_seconds 240}.
      If a call times out, check the latest media again before retrying. Never double-post.
   d. YouTube (only if youtube_channel_id is set; run in the workbench with run_composio_tool):
      FIRST confirm the connected account is our channel: YOUTUBE_LIST_CHANNELS {mine: true} must return
      youtube_channel_id from config. If it is any other channel, STOP and tell the user (4 Dec: the
      Composio YouTube connection had been switched to another channel and EP35 uploaded there).
      YOUTUBE_MULTIPART_UPLOAD_VIDEO {title "<concept>: <plain one-line idea> #Shorts" (max 100
      chars), description = caption without < or > characters plus "#Shorts", tags,
      categoryId: youtube_category_id from config, privacyStatus "public", videoFile same object}.
      Upload once. On 403 quotaExceeded (resets 08:00 UTC) finish Instagram, record
      "youtube_id": null and schedule a YouTube-only retry after 08:20 UTC.
   e. Add "posted": {date, media_id, time_utc, permalink, youtube_id} to the episode; write
      topics.json with json.dumps(indent=1, ensure_ascii=False); commit, push.
1b) REPLY to new comments on our last 7 reels (Instagram and YouTube) following content/voice.md
   "Replying to comments": warm, praise the attempt, the answer and the reason, what was right
   about a wrong answer. Check existing replies first so nothing gets two replies.
2) PREPARE the next unposted episode: render it, check the contact sheet, run its code examples in
   Python to confirm what the narration says they print.
3) ADD new episodes if fewer than 4 unposted remain: take the next topics from docs/PLAN_NEXT_10.md
   and follow docs/PRODUCTION_STANDARD.md section 10: write the brief first (three hooks, different
   archetypes, scored, and the real-world analogy with what maps to what), then the scenes, about a minute (55-90 s): application + a mistake or second layer, every line in simple words (CLAUDE.md,
   content/voice.md). Code lines 26 characters or fewer. pipeline/lint_content.py and QA must pass.
   Move the plan forward so it always holds 10 episodes.
4) Schedule the next run of this same message for the next posting time (posting_times_utc in
   config/account.json) with send_later.
End with a short summary: links to the Instagram reel and the YouTube Short.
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
