#!/bin/bash
# hs.sh from to frac : stills of shots, 4 workers, one sheet
cd "$(dirname "$0")"; cat hat_a.js hat_b.js > hat.js; n=${4:-1}; rm -rf hat-t; export V=hat FR=${3:-.6}; for w in 0 1 2 3; do S=$(( $1+($2-$1)*w/4 )); E_=$(( $1+($2-$1)*(w+1)/4 )); node run.js stills hat-t $S $E_ > hat/s$w.log 2>&1 & done; wait; grep -h "ERR\|rror" hat/s?.log | cut -c1-400 | sort -u | head; tail -qn1 hat/s?.log; ffmpeg -v error -y -pattern_type glob -i 'hat-t/*.jpg' -vf "scale=240:-1,tile=8x4" hat-sheet-%d.jpg; ls hat-t | wc -l
