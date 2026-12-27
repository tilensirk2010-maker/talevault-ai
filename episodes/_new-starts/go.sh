cd /tmp/claude-0/s/190609863419/scratchpad
while read d v n; do for p in "$d/$v/fr"; do [ $v = monster ] && p=quote/fr; mkdir -p new6/bak/$v new6/fr/$v; for i in $(seq 0 $((n-1))); do f=$(printf %05d.jpg $i); [ -e new6/bak/$v/$f ] || cp $p/$f new6/bak/$v/$f; done; done; h=$((n/2)); echo "$d $v 0 $h"; echo "$d $v $h $n"; done <<'L' > new6/jobs
trio giant 95
trio storm 123
trio snow 94
two crane 52
t3 frig2 55
quote monster 74
L
time xargs -P4 -L1 sh -c 'cd $0; V=$1 node run.js frames ../new6/fr/$1 $2 $3 > ../new6/$1.$2.log 2>&1' < new6/jobs
for v in giant storm snow crane frig2 monster; do echo $v $(ls new6/fr/$v | wc -l); done; grep -il "err" new6/*.log
