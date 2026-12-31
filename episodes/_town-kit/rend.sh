#!/bin/bash
# rend.sh film [workers] : draws all pictures, continues where it stopped
cd "$(dirname "$0")"; export V=$1; N=$(python3 -c "import json;print(round(json.load(open('$1/tl.json'))['dur']*30))"); mkdir -p $1/fr
for a in $(seq 0 60 $((N-1))); do z=$((a+60)); [ $z -gt $N ] && z=$N; echo "$a $z"; done | xargs -P${2:-4} -L1 node run.js frames $1/fr > $1/r.log 2>&1; echo frames $(ls $1/fr | wc -l) of $N; grep -i err $1/r.log | head -5
