# Instagram: @talevault.stories

Connected through Composio (toolkit `instagram`) since Dec 27. Post only what the user asked for or said yes to.

| Date | Reel | Id |
|---|---|---|
| Dec 27 | nobody-could-stop-dancing (test, first Reel) | 18140304112678392 |
| Dec 28 15:20 | dad | 18448035112199597 |
| Dec 30 12:37 (planned 11:30) | sock | 18166767751511344 |
| Dec 30 14:50 | lie | 17974246710231289 |
| Dec 30 19:24 | slice | 18122779946129842 |
| Dec 31 11:30 | ny27 | 18138835423704271 |
| Dec 31 16:30 | words | 18159894331536133 |
| Dec 31 19:40 | toys | 18138229810749635 |
| Jan 1 11:59 (planned 11:30, restart) | plane | 18127190729122819 |

How it worked: put the mp4 and the cover JPG on temporary Composio storage (`upload_local_file` or an upload address from the workbench), then `POST /me/media` through `proxy_execute` with `media_type REELS`, `video_url`, `cover_url`, `caption`, `share_to_feed true`; wait until `status_code` is FINISHED (keep each call under 60 s); then `INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH`. Never send the publish step twice.

Caption: the YouTube description with `#reels` in place of `#shorts`, a question at the end, what is invented, no line about AI voices. The caption can't be changed by us afterwards; the user can in the app.

## Plan: two Reels a day from Dec 28 (**the user said yes on Dec 27** to these times and to the vote comments)

Each video goes on YouTube first, on Instagram the same day later or a day after. [P] = vote comment under the Reel.

| Day | First | Second |
|---|---|---|
| Dec 28 | 15:20 Dad | 19:10 Mom |
| Dec 29 | 16:05 Dog | 19:45 Grandma |
| Dec 30 | 14:50 Nobody can lie | 19:20 Pizza |
| Dec 31 | 16:30 Last words | 19:40 Toys |
| Jan 1 | 15:10 Sleeping giant | 21:20 Scary house |
| Jan 2 | 14:35 We live inside a chimney (Santa) | 19:50 Stolen crown [P: colour] |
| Jan 3 | 16:15 Crown answer | 20:25 Crane [P: YES or NO] |
| Jan 4 | 15:55 Storm | 21:10 Tent 1 [P: TENT or OUTSIDE] |
| Jan 5 | 15:05 Giant egg | evening Tent 2 [P] |
| Jan 6 | 16:40 Snow globe | evening Tent 3 [P] |
| Jan 7 | 15:35 Pause When The Egg Lands (in place of Last leaf, Jan 1) | evening Tent 4 [P] |
| Jan 8 | 14:45 Snowman | evening Tent 5 |
| Jan 9 | 13:25 Wilma | 19:15 Cake [P: DOG, DAD, SISTER or GRANDMA] |
| Jan 10 | 14:10 Gravity [P: HOLD or FLY] | 19:30 Duck |
| Jan 11 | 15:25 Elevator [P: STAY or RUN] | 19:05 Brother |
| Jan 12 | 16:20 Ronaldo [P: STOP or STAY] | 19:25 Warm floor [P: WARM or COLD] |
| Jan 13 | 15:00 Statues [P: YES or NO] | 19:15 Born in 2010 |
| Jan 14 | 16:25 Max [P: YES or NO] | 19:20 Rocket [P: SPACE or SOFA] |
| Jan 15 | 15:15 Monster | 19:35 Marathon |
| Jan 16 | 14:20 Alexander [P: GREAT or GREEDY] | 19:05 Shadow |
| Jan 17 | 13:55 Ship [P: YES or NO] | 19:20 Fridge [P: YES or NO] |
| Jan 18 | 15:50 Phone | 20:05 Dončić |

After that: the other goated persons, each a little after YouTube. Not in the list: Two Earths (the user's own version with the song is only on their phone) and the two long films.

Votes: our connection can only write a normal comment, not make a poll with buttons, and can't pin it. Tent: count the votes from YouTube and Instagram together.

## A third Reel at 11:30 from December 29 to January 6 (the user, evening of Dec 28)

Three Reels a day from Dec 29 to Jan 6, **from Jan 7 two a day again** (this replaces "third Reel from Jan 4"). The normal two stay as they are.
11:30: Dec 29 Robot, Dec 30 Socks, Dec 31 Pause At Midnight (the Train [P] moved to Jan 19, 19:50), Jan 1 Plane [P], Jan 2 Roof fight [P], Jan 3 Pompeii [P], Jan 4 Golden key, Jan 5 60 windows, Jan 6 Golden star without voice (+ answer B7 as a comment under 60 windows). All nine go on Instagram before YouTube, on purpose. No 11:30 Reel from Jan 7: the user said no to Whistler, Khan, Messi, Cleopatra and Djokovic on Jan 7 to 11.
One daily reminder at 11:25 does this slot until Jan 6 (own reminder, not the one of the normal two). Jan 4, 10:00: numbers of the first week.

## What to do each day (one reminder a day, 5 minutes before the first Reel)

Live uploads only: nothing is ever scheduled on Instagram itself (the user, Dec 27). The daily reminder only wakes us up. Never use "Boost post" (paid advert).

Everything is ready in `instagram-plan.json`: time, file, cover, caption, vote comment. `media_id` is empty until it is posted.

1. First of all: set `send_later` for the day's second Reel (5 minutes before its time), so it can't be forgotten. Look if yesterday's two have a `media_id`; if one is missing, tell the user and ask before posting it late.
2. Check: the user has not changed the plan; the Reel is not on Instagram already (`INSTAGRAM_GET_IG_USER_MEDIA`, ig_user_id `me`); the same video is out on YouTube (if not, tell the user and wait). The quota on Instagram is separate from YouTube.
3. Upload the mp4 and the cover JPG to temporary Composio storage, make the container (`caption` exactly from the plan), wait for FINISHED in short calls, publish ONCE at the time in the plan. If the publish call times out, look at the media list before doing anything again.
4. If there is a `vote` text: write it as a comment with `INSTAGRAM_POST_IG_MEDIA_COMMENTS` right after posting. One time only.
5. Write the `media_id` in the plan, commit, push. Send the user the link in one or two sentences.
6. If it fails: send the user the video file, cover and caption right away, ready to copy; the user posts it. Do not post it later unless the user asks.

Tent parts 2 to 5 (Jan 5 to 8, evening): add them to the plan when a part is finished and the user has said yes to it. Vote comment under parts 2 to 4.
If the mp4 is gone: take it from the chat or rebuild it from the episode folder.

## Stories (tested Dec 28, works on this account)

`POST /me/media` with `media_type STORIES` and `video_url` (no caption, no cover; at most 60 s), wait for FINISHED, publish once. Look with `GET /me/stories`. It is the video itself, not the "shared Reel" card, so tapping it does not open the Reel; the user can make that card in the app (Reel, paper plane, "Add to story"). A Story is gone after 24 hours. The user asked for it for Mom on Dec 28; for others ask first.

- **First comment ever (Dec 31, 12:35, Pause At Midnight): "i got puppy!"** The user asked to answer it and invite them to follow; replied about 13:02 (puppy name question, "Can you catch the legendary one?", follow). Liking a comment is not possible through our connection: the user does it in the app.
- Dec 31, 13:45: same Reel, "I got all 8" answered; they wrote "I honestly want money in 2027". The user asked to offer a Claude prompt for a follow: replied "follow us, write PROMPT here". **When somebody writes PROMPT: answer with the text from `episodes/pause-at-midnight/prompt-for-viewers.txt` as a public reply (max 300 characters per reply, so two or three replies), no private messages.** Check it together with the HOUSE check (9:23 and 17:23) and the daily Reels.
