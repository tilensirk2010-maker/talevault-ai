cd /tmp/claude-0/s/190609863419/scratchpad/goat3
while pgrep -x -f "bash q.sh" >/dev/null; do sleep 2; done
for f in cr fed; do bash rend.sh $f 4 > $f/rend.log 2>&1; done
