#!/bin/bash
cd "$(dirname "$0")"; mkdir -p frames
for pass in 1 2 3; do for a in $(seq 0 200 11945); do z=$((a+200)); [ $z -gt 11946 ] && z=11946; echo "$a $z"; done | xargs -P4 -L1 node run.js frames frames >> render.log 2>&1; [ $(ls frames | grep -c 'jpg$') -ge 11946 ] && break; done; echo ALLDONE >> render.log
