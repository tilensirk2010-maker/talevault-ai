#!/bin/bash
# st.sh name  -> build + stills + sheets
cd /tmp/claude-0/s/190609863419/scratchpad/six; n=$1; cat head.js $n/shots.js tail.js > $n/main.js; node --check --input-type=module < $n/main.js || exit 1
rm -f $n/st/*; V=$n timeout 200 node run.js stills $n/st 0 99 > $n/log.txt; grep '^\[\[' $n/log.txt > $n/shots.json; grep -v '^\[\[' $n/log.txt | head -5; python3 -c "
import json;print(len(json.load(open('$n/shots.json'))),'shots')"
ffmpeg -v error -y -pattern_type glob -i "$n/st/*.jpg" -vf "scale=216:-1,tile=8x4" -frames:v 1 $n/all.jpg
