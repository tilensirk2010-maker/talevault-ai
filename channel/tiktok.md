# TikTok
Connected through Composio (toolkit `tiktok`) on Dec 28, checked the same evening: account "Tale Vault", @talevault141, https://vm.tiktok.com/ZN8q3HoDA/, 0 videos and 0 followers.

- Read works (`TIKTOK_GET_USER_STATS`, `TIKTOK_LIST_VIDEOS`). Posting is not tested yet. `TIKTOK_UPLOAD_VIDEO`: `publish: false` puts the video in the TikTok inbox, the user finishes it in the app; `publish: true` can fail with `unaudited_client_can_only_post_to_private_accounts`.
- No upload plan yet: nothing goes up before the user says yes.
