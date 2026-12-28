#!/bin/bash
# draws all pictures, 4 workers, continues where it stopped
cd "$(dirname "$0")"; export V=${V:-key}; N=$(python3 -c "import json,os;print(round(json.load(open(os.environ['V']+'.json'))['dur']*30))"); mkdir -p fr_$V
for a in $(seq 0 40 $((N-1))); do z=$((a+40)); [ $z -gt $N ] && z=$N; echo "$a $z"; done | xargs -P4 -L1 node run.js frames fr_$V > r_$V.log 2>&1; echo frames $(ls fr_$V | wc -l) of $N; grep -i err r_$V.log | head -5
