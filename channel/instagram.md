# Instagram: @talevault.stories

Connected through Composio (toolkit `instagram`) since Dec 27. Post only what the user asked for or said yes to.

| Date | Reel | Id |
|---|---|---|
| Dec 27 | nobody-could-stop-dancing (test, first Reel) | 18140304112678392 |

How it worked: put the mp4 and the cover JPG on temporary Composio storage (`upload_local_file` or an upload address from the workbench), then `POST /me/media` through `proxy_execute` with `media_type REELS`, `video_url`, `cover_url`, `caption`, `share_to_feed true`; wait until `status_code` is FINISHED (keep each call under 60 s); then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`. Never send the publish step twice.

Caption: the YouTube description with `#reels` in place of `#shorts`, a question at the end, what is invented, no line about AI voices. The caption can't be changed by us afterwards; the user can in the app.
