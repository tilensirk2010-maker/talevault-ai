#!/bin/bash
# rend.sh name : draw every picture with 4 workers (picks up where it stopped)
cd "$(dirname "$0")"; n=$1; export V=$n; N=$(python3 -c "import json;print(round(json.load(open('$n/tl.json'))['dur']*30))"); mkdir -p $n/fr
for w in 0 1 2 3; do node run.js frames $n/fr $((N*w/4)) $((N*(w+1)/4)) > $n/w$w.log 2>&1 & done; wait; echo $n frames $(ls $n/fr | wc -l) of $N; grep -h -i "err" $n/w?.log | cut -c1-200 | head -5; exit 0
