cd "$(dirname "$0")"; exec </dev/null; export V=$1; mkdir -p $V/fr; N=$(python3 -c "import json,sys;print(round(json.load(open('$V/tl.json'))['dur']*30))")
for a in $(seq 0 130 $((N-1))); do z=$((a+130)); [ $z -gt $N ] && z=$N; echo "$a $z"; done | xargs -P${2:-4} -L1 node run.js frames $V/fr > $V/r.log 2>&1; echo frames $(ls $V/fr | wc -l) of $N; grep -iE "err" $V/r.log | head -5
