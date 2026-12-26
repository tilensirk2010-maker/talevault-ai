cd "$(dirname "$0")"; N=11998
for pass in 1 2 3; do for a in $(seq 0 100 $((N-1))); do z=$((a+100)); [ $z -gt $N ] && z=$N; echo "$a $z"; done | xargs -P4 -L1 node run.js frames frames >> render.log 2>&1; [ $(ls frames | grep -c 'jpg$') -ge $N ] && break; done; echo ALLDONE >> render.log
