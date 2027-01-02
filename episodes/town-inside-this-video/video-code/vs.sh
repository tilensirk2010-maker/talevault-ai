#!/bin/bash
# vs.sh from to frac
cd "$(dirname "$0")"; cat vid_a.js vid_b.js > vid.js; rm -rf vid-t; export V=vid FR=${3:-.6}; for w in 0 1 2 3; do S=$(( $1+($2-$1)*w/4 )); E_=$(( $1+($2-$1)*(w+1)/4 )); timeout 100 node run.js stills vid-t $S $E_ > vid/s$w.log 2>&1 & done; wait; grep -h "ERR\|rror" vid/s?.log | cut -c1-400 | sort -u | head; tail -qn1 vid/s?.log | cut -c1-300; rm -f vid-sheet-*; ffmpeg -v error -y -pattern_type glob -i 'vid-t/*.jpg' -vf "scale=240:-1,tile=8x4" vid-sheet-%d.jpg; ls vid-t | wc -l
