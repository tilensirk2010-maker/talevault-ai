#!/bin/bash
# at.sh t1 t2 ... : stills at times, 4 workers
cd "$(dirname "$0")"; cat vid_a.js vid_b.js > vid.js; rm -rf vid-at; sed "s/if(m=='stills'){.*/if(m=='at'){for(const t of process.env.TS.split(' ').filter((_,i)=>i%4==+a))await save(+t,\`\${dir}\/\${String(Math.round(t*100)).padStart(5,'0')}.jpg\`,.85)}/" run.js > runat.js
export V=vid TS="$*"; for w in 0 1 2 3; do timeout 100 node runat.js at vid-at $w > vid/a$w.log 2>&1 & done; wait; grep -h "rror\|ERR" vid/a?.log | sort -u | head -5
rm -f at-sheet.jpg; ffmpeg -v error -y -pattern_type glob -i 'vid-at/*.jpg' -vf "scale=240:-1,tile=8x5" at-sheet.jpg; ls vid-at | wc -l
