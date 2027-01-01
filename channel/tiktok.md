# TikTok
Connected through Composio (toolkit `tiktok`) on Dec 28, checked the same evening: account "Tale Vault", @talevault141, https://vm.tiktok.com/ZN8q3HoDA/, 0 videos and 0 followers.

- Read works (`TIKTOK_GET_USER_STATS`, `TIKTOK_LIST_VIDEOS`). **Public posting does not work**: tested Dec 28 with the dancing video, `TIKTOK_UPLOAD_VIDEO` with `publish: true` gave 403 `unaudited_client_can_only_post_to_private_accounts` (rule of TikTok for the connected app, nothing we can change).
- The user does not want the TikTok inbox: **send the video, the thumbnail and the caption here in the chat**; the user posts it (Dec 28).

## Plan: TWO a day since Jan 1 (`tiktok-plan.json`; the user, Dec 31)

16:00 (reminder 15:45) and 21:15 (reminder 20:55), Jan 1 to 18, on @talevault1234. The 16:00 ones are entries with `time: 16:00`; entries without `time` are 21:15. Dancing, Dad and Dog are posted again because they had 0 views on the old account. All are public on YouTube before their TikTok time. From Jan 19 there are not enough new videos for two a day together with the open proposal (`plan-jan20-feb5-proposal.md`): decide around Jan 16.

The user posts at 21:15 (their choice, Dec 29; before that 22:00). A daily reminder at 20:55 (Dec 29 to Jan 18) sends today's video + cover with SendUserFile and the caption in the chat in a code block. The user also wants the title (Dec 28): send the first line of the caption alone in its own code block, then the whole text. Send only a video that is already public on YouTube. Then set `sent` in the plan and commit. Look with `TIKTOK_LIST_VIDEOS` which ones the user has posted and set `posted`. If the user is behind, do not pile up: say so kindly and ask.
Not in the plan: scary house (people write HOUSE, and we cannot answer on TikTok), the tent parts (the vote is over by then).

- Dec 31 only: two videos. Pause At Midnight, sent 12:45, posted by the user 13:00; Last Words 20:55 / 21:15.

## 0 views (open, Dec 29)

Dancing (Dec 28) and Dad (Dec 29) both show 0 views on the profile page. No lock sign seen on the videos or the account in the user's screenshot. Still to look at: the 2 messages in the TikTok inbox and the video analytics in TikTok Studio. TikTok says accounts under 16 are not shown in the For You feed: the user talks to the parent if that is the reason, no false birthday. Dad was posted without our cover.
- Dec 29, about 22:00: the user opened Dancing in a private window (not logged in) and it opened, so the video IS public. TikTok Studio shows no warning. So TikTok is not recommending it: under-16 rule or a new account that is still being checked (not known which).
- **Fri Jan 1, at the 20:55 message:** look at TIKTOK_LIST_VIDEOS. If all videos still have about 0 views, say it: the account is the reason, not the videos; the user looks at the account's age with the parent before more evenings go into TikTok. One or two views can be our own test.
- **Dec 31, test with the user's old TikTok account:** @talevault141 still has 0 views on three videos. The user wants to move to their old account and rebrand it. Agreed test first: Pause At Midnight goes ONLY on the old account (sent 12:29). Compare on Jan 1 in the evening: views there = rebrand and move; 0 there too = the account was not the reason. Before a rebrand: hide old videos that show face, name or school; never change the birthday to get around the age rule. The old account is not connected to us, so ask the user for the views.
- Bios for all channels were given on Dec 31 (YouTube, Instagram, TikTok).
- **NEW ACCOUNT since Dec 31: @talevault1234** (user's older account from 2023, already renamed "Tale Vault" with our bio; 56 followers, only our video on it). Pause At Midnight posted 12:30:56, looked at about 12:46: **91 views, 1 like**. The same kind of videos had 0 on @talevault141 in days, so the account was very likely the reason. One video only, no proof of more. Our TikTok connection still points to @talevault141; public numbers of the new one can be read with GETANYAPI_TIKTOK_PROFILE_VIDEOS.

- Dec 31: the user asked for a third TikTok today: Toys, sent at 19:00 (moved from Jan 5, 16:00, which is now free). Last Words was sent at 15:17, to post right away instead of 21:15.
- **Dec 31, 17:36, @talevault1234:** Last Words (posted 15:20): **506 views, 44 likes**, 2 shares, 2 saves after about 2 hours. Pause At Midnight (12:30): 260 views, 4 likes, 1 comment ("a puppy"; reply text given to the user, we can read TikTok comments with `GETANYAPI_TIKTOK_VIDEO_COMMENTS` {url}, about $0.00025, but not answer them). 56 followers, no change yet. The story got 8.7% likes, the game 1.5%.
- **Dec 31, 20:56, @talevault1234 (views / likes):** Toys (posted 19:20) 214 / 13 after 1.5 h; Last Words 516 / 44 (506 at 17:36, so it has stopped); Pause At Midnight 262 / 4. 56 followers, no change.
- **Jan 1, 20:55, @talevault1234 (views / likes):** Grandma (posted 20:31) 84 / 0 after 24 min; Sleeping Giant (17:05) 548 / 31 after 3.8 h (our most viewed there, 5.7% likes); Toys 226 / 13; Last Words 523 / 44; Pause At Midnight 263 / 4 (1 comment). The two "In this town" stories are again the two best.
