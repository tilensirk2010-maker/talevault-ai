# Custom thumbnails (rule from the user, Dec 27)

Every Short we upload gets its own custom thumbnail that looks good and matches the video. Vertical 1080 x 1920 JPG, under 2 MB, a strong picture from the video and 1 to 4 big words. Look at it before using it. A new video needs a new one: add a line to `list.txt` and `cfg.json`, then `node mk.js <name>`.

Right after an upload: POST `https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=<id>` for the Tale Vault channel (through Composio), then check with videos.list. Tested on Dec 28 at 9:15 with mom.jpg: YouTube answered 403, "The authenticated user doesn't have permissions to upload and set custom video thumbnails". Custom thumbnails are not switched on for the Tale Vault channel. The user has to verify the phone for THIS channel at youtube.com/verify (the first channel was verified, this one is new); after they say it is done, test again with one video (start the upload with uploadType=resumable, then PUT the picture to the upload address). Until then, still keep the video public, tell the user, and send them the picture for YouTube Studio.

| Picture | Video folder |
|---|---|
| mom, dog, gran, lie, slice, shadow | mom-finds-everything, my-dog-waits, grandma-vs-me, nobody-can-lie, last-slice, shadows-tell-the-truth |
| giant, house, words, toys | sleeping-giant, six-steps-scary-house, last-words-of-the-year, toys-wake-up |
| four, crown, storm, answer | four-came-out, stolen-crown, fake-thunderstorm, stolen-crown (the answer) |
| crane, egg, globe, dads | crane-down, giant-egg, snow-globe-loop, two-dads |
| leaf, snowman, wilma, cake | last-leaf, inside-the-snowman, wilma-rudolph, missing-cake |
| gravity, duck, lift, bro | gravity-off-at-noon, quack-in-court, elevator-button, brother-sells-my-things |
| cried, floor, statues, born | boy-who-cried, warm-floor, six-statues, born-in-2010 |
| max, marathon, rocket, quote | too-young-to-drive, marathon-1904, how-a-rocket-works, monster-on-my-street |
| whis | last-whistler |
| key, win, star | puzzle-golden-key, puzzle-sixty-windows, soft-golden-star (Instagram covers) |
| robot, sock, train, plane, roof, pov | robot-make-me-rich, who-takes-your-socks, train-toy, plane-toy, train-roof, pov-pompeii |
| alex, boat, fridge, earths, phone | alexander-the-great (speech), ship-toy, fridge-v2, two-earths, phone-one-percent |
| gkhan, gnovak, gluka, gmessi, gcleo | goated-genghis-khan, goated-novak-djokovic, goated-luka-doncic, goated-lionel-messi, goated-cleopatra |
| galex, ghaal, gryu, gcr, gfed | goated-alexander-the-great, goated-erling-haaland, goated-charles-ryu, goated-cristiano-ronaldo, goated-roger-federer |
| ny27, trex, f1 | pause-at-midnight, trex-ten-steps, verstappen-brazil-pov (trex and f1: `verstappen-brazil-pov/video-code/thumb.py`) |
| balloon | secrets-are-balloons (made with a copy of its `film.js`) |
| drag1, drag2, drag3, drag4 | last-dragon, parts 1 to 4 (made with `video-code/th.js` there, TikTok size is a crop) |

## TikTok size (the user, Dec 28)

TikTok cuts a 9:16 cover to **3:4**, so TikTok gets its own pictures: `tiktok/<name>.jpg`, 1080 x 1440, made with `mk_tiktok.js` (add the name and the shift to `D`). Always send the TikTok one for TikTok.

## When the user uploads from the phone (Dec 30)

The user could not add our thumbnail picture on the phone. So for a video the user uploads: also send a version with the thumbnail as its last 0.5 seconds. When uploading a Short, the YouTube app lets you pick a frame of the video as the thumbnail (not tested by us yet; ask the user if it worked).
Still without our thumbnail: Sleeping Giant (Dec 30).
