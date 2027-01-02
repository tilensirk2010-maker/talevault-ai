# Posting plan

- **Days and times: `planner/videos.json`** (the same as `glow-planner/videos.json`). Nova Gorica time. Nothing else is the plan.
- Which folder belongs to which video, and how each day was decided: `posting-plan-history.md`. Each video also has its own reminder with file, title and thumbnail.
- What may go up, how many a day, what never: `channel/rules.md`.
- Tent story (`two-dads`): Part 1 Jan 4, 20:41. Count the TENT and OUTSIDE votes (YouTube and Instagram together), then write the next part. Parts 2 to 5 on Jan 5 to 8 only after a yes; backup Short: `phone-one-percent`.
- Related videos (the user sets them in Studio): Scary House, Four Came Out, Ship -> Who Turns On The Lights; Snow globe, Elevator, Statues -> How Many People Are Left.

## Upload rules (the user, Jan 1, 2027: "every morning you can schedule videos for that day with thumbnail and title")

- YouTube only, only the same day, only videos with a yes. Daily reminder 09:06 (`trig_01Cbje64tKQ1Acq1eghGjiGk`). The older reminders of each video say "upload live, not scheduled": the morning run changes them to "check only". If such a reminder fires and the video is already on the channel (private with publishAt, or public): do not upload, only check.
- Upload: POST `https://www.googleapis.com/upload/youtube/v3/videos` `uploadType=resumable&part=snippet,status`, header `X-Upload-Content-Type: video/mp4`; status `privacyStatus private, publishAt <UTC>, selfDeclaredMadeForKids false, embeddable true, publicStatsViewable true, license youtube`; then `curl -X PUT -T file` to the `location`.
- Thumbnail: `thumbnails/set` (resumable, `X-Upload-Content-Type image/jpeg` and length). Jan 1, 10:52: still 403, the channel's phone number is not verified.
- Jan 1: Santa J3nizOU8gBs (16:40), Stolen crown WNVN4dQ9Qec (20:15) uploaded 10:51 and scheduled.
- Jan 2: Storm bydKt0kHdhE (15:50), long film ion5pHgyjVk (18:30), Crown answer oQwpGGlmINA (21:10) uploaded 09:08 and scheduled. Thumbnail still 403.
- **When switching a video to public (PUT part=status), always send also `"embeddable":true,"publicStatsViewable":true,"license":"youtube"`**: what is left out is reset to false.
