# Posting plan

- **Days and times: `planner/videos.json`** (the same as `glow-planner/videos.json`). Nova Gorica time. Nothing else is the plan.
- Which folder belongs to which video, and how each day was decided: `posting-plan-history.md`. Each video also has its own reminder with file, title and thumbnail.
- What may go up, how many a day, what never: `channel/rules.md`.
- Tent story (`two-dads`): Part 1 Jan 4, 20:41. Count the TENT and OUTSIDE votes (YouTube and Instagram together), then write the next part. Parts 2 to 5 on Jan 5 to 8 only after a yes; backup Short: `phone-one-percent`.
- Related videos (the user sets them in Studio): Scary House, Four Came Out, Ship -> Who Turns On The Lights; Snow globe, Elevator, Statues -> How Many People Are Left.

## Upload rules (the user, Jan 1, 2027: "every morning you can schedule videos for that day with thumbnail and title")

- YouTube only, only the same day, only videos with a yes. Daily reminder 09:06 (`trig_01Cbje64tKQ1Acq1eghGjiGk`). The older reminders of each video say "upload live, not scheduled": the morning run changes them to "check only". If such a reminder fires and the video is already on the channel (private with publishAt, or public): do not upload, only check.
- Upload: POST `https://www.googleapis.com/upload/youtube/v3/videos` `uploadType=resumable&part=snippet,status`, header `X-Upload-Content-Type: video/mp4`; status `privacyStatus private, publishAt <UTC>, selfDeclaredMadeForKids false, embeddable true, publicStatsViewable true, license youtube`; then `curl -X PUT -T file` to the `location`.
- Thumbnail: **works since Jan 2** (phone verified). `thumbnails/set?videoId=..&uploadType=resumable` (headers `X-Upload-Content-Type image/jpeg` and length), then `curl -X PUT -T picture` to the `location`; the answer must contain `shortsAspectRatio`. YouTube allows only about 9 in a row, then 429 "too many thumbnails recently": wait and try later; the videos of the day go first.
- Jan 2, 10:45: the user wants our thumbnail on every Short that is uploaded or scheduled (delete nothing). Done: storm, answer, crown, chim, toys, words, ny27, house. Own picture already: long film, Two Earths. STILL TO DO: giant oqLuKRYgRmE, slice 7cor9hPdUqY, lie ultjVVCkP3M, gran vEguK4yTvzI, dog UJUfCBUK13U, mom -PKq2CRwE3c, dad j0e8Kkntre4, dance ninIw_YJCeE, shadow 5Rg6Gg-GuyA (private).
- Jan 1: Santa J3nizOU8gBs (16:40), Stolen crown WNVN4dQ9Qec (20:15) uploaded 10:51 and scheduled.
- Jan 2: Storm bydKt0kHdhE (15:50), long film ion5pHgyjVk (18:30), Crown answer oQwpGGlmINA (21:10) uploaded 09:08 and scheduled, thumbnails on.
- **When switching a video to public (PUT part=status), always send also `"embeddable":true,"publicStatsViewable":true,"license":"youtube"`**: what is left out is reset to false.
