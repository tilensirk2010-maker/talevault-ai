cd /tmp/claude-0/s/190609863419/scratchpad/goat3
while pgrep -f "rend.sh alex" >/dev/null; do sleep 2; done
for f in haal ryu; do bash rend.sh $f 4 > $f/rend.log 2>&1; done
