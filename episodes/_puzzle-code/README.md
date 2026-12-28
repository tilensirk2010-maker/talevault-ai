# Code for the short puzzles and the soft star
`V=key|win|star bash rend.sh` draws the pictures into `fr_<name>/`, `mix_<name>.py` makes the sound. `keys.js` = copy of `keys.mjs`, `wins.js` = copy of `wins.mjs` (browser needs .js).
- key: `chk.mjs` picks a mix in which no chest touches another and the key visits many places, and writes `key.json`. New puzzle = other seed.
- win: exactly one window has only "on" steps; every other one goes dark, never lit for longer than about 5 s. 15.0 s, end fits the start.
- star: `soft.c` calculates the soft body (599 points, 6945 springs) and writes `s0.bin` ... `s100.bin`:
  `./soft 0 140 s0.bin .5 .35 0 1 .1 0` / `./soft 25 140 s25.bin .7 -.3 1e-4 0 .1 5` / `./soft 50 175 s50.bin .5 .35 1e-3 0 .08 10` / `./soft 75 140 s75.bin .35 .6 3e-3 0 .06 9` / `./soft 100 150 s100.bin .5 .35 2e-2 0 .04 3`
