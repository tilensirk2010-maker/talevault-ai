#!/bin/bash
# draws all pictures, 4 workers, continues where it stopped
cd "$(dirname "$0")"; export V=wilma; N=$(python3 -c "import json;print(round(json.load(open('tl.json'))['dur']*30))"); mkdir -p fr
for a in $(seq 0 40 $((N-1))); do z=$((a+40)); [ $z -gt $N ] && z=$N; echo "$a $z"; done | xargs -P4 -L1 node run.js frames fr > r.log 2>&1; echo frames $(ls fr | wc -l) of $N; grep -i err r.log | head -5
