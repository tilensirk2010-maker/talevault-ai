# Who Turns On The Lights?

- Long horizontal scary story for normal YouTube, about 8 minutes, 1920x1080. All invented.
- Look: same style as the scary house, but a whole abandoned city.
- Status: voice A (Leo, `am_michael`) chosen by the user on Dec 26. Film finished (24 frames per second, 11,946 pictures, 8:17). Approved by the user; goes live on Jan 2 at 18:30.
- Free voices: Kokoro (Apache-2.0). Model from the npm package `kokoro-q8-shards`, voices from `kokoro-js`, run with the Python package `kokoro-onnx`. The Composio wallet had only $0.24 on Dec 26, too little for 8 minutes.

## How it is made
- `video-code/`: three.js in a headless Chromium. `film_base.js` + `film_shots.js` + `film_end.js` joined = `main.js`. Textures (`tex/`), the font and three.js itself are not saved here.
- `voices.py` makes the voice lines and `tl.json` (all times), `subs.py` adds the sentence times, `mix.py` makes all sounds and music with numbers and mixes them with the voices.
- `sheet.sh dir fraction` takes one picture of every shot, `pick.sh dir fraction shots...` only some shots, `render.sh` makes the whole film (can be started again, it keeps finished pictures).
- Mistake to remember: `Vector3.copy(color)` gives NaN and the whole picture turns black. Use `.set(c.r, c.g, c.b)`.

Uploaded Jan 2, 2027, 09:08, private with publishAt: `ion5pHgyjVk`, public at 18:30.
- Thumbnail (Jan 2, third version, asked for by the user): a close face from the people of the second long film (`gate` project, person "mara"), white eyes, half in the lamp light. `video-code/thumb_face.js` runs in the folder of "How Many People Are Left?", `thumb_words.js` puts the words on.
