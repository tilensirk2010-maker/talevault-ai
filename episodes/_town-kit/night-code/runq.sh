#!/bin/bash
cd "$(dirname "$0")"; touch q.txt done.txt
while true; do n=$(grep -vxFf done.txt q.txt | head -1); if [ -z "$n" ]; then [ -f stopq ] && exit; sleep 5; continue; fi
echo "$(date +%T) $n"; d=$([ -d "$n" ] && echo . ); ./rend.sh $n 4; echo $n >> done.txt; done
