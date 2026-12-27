cd "$(dirname "$0")"; mkdir -p fr; N=$(python3 -c "import json;print(round(json.load(open('tl.json'))['dur']*30))")
for a in $(seq 0 103 $((N-1))); do z=$((a+103)); [ $z -gt $N ] && z=$N; echo "$a $z"; done | xargs -P${1:-4} -L1 node run.js frames fr > r.log 2>&1; echo frames $(ls fr | wc -l) of $N; grep -iE "err" r.log | head -5
