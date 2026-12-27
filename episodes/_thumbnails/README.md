# Custom thumbnails (rule from the user, Dec 27)

Every Short we upload gets its own custom thumbnail that looks good and matches the video. Vertical 1080 x 1920 JPG, under 2 MB, a strong picture from the video and 1 to 4 big words. Look at it before using it. A new video needs a new one: add a line to `list.txt` and `cfg.json`, then `node mk.js <name>`.

Right after an upload: POST `https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId=<id>` for the Tale Vault channel (through Composio), then check with videos.list. Not tested yet; the first test is on Dec 28 at 9:12. If it fails, still keep the video public, tell the user, and send them the picture for YouTube Studio.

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
| alex, boat, fridge, earths, phone | alexander-the-great (speech), ship-toy, fridge-v2, two-earths, phone-one-percent |
| gkhan, gnovak, gluka, gmessi, gcleo | goated-genghis-khan, goated-novak-djokovic, goated-luka-doncic, goated-lionel-messi, goated-cleopatra |
