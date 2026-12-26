#!/bin/bash
# rend.sh name start end   -> 4 workers over the frames, resumable
cd /tmp/claude-0/s/190609863419/scratchpad/six; n=$1; N=$(python3 -c "import json;print(round(json.load(open('$n/tl.json'))['dur']*30))"); mkdir -p $n/fr
for w in 0 1 2 3; do V=$n node run.js frames $n/fr $((N*w/4)) $((N*(w+1)/4)) > $n/w$w.log 2>&1 & done; wait; echo $n $N $(ls $n/fr | wc -l); cat $n/w?.log | grep -v ^done
