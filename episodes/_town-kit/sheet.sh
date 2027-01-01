#!/bin/bash
# sheet.sh film : one still per shot
cd "$(dirname "$0")"; V=$1 node run.js stills $1/st > $1/st.log 2>&1; grep -i err $1/st.log|head; ffmpeg -nostdin -v error -y -pattern_type glob -i "$1/st/*.jpg" -vf "scale=270:-1,tile=5x3" -frames:v 1 $1/sheet.jpg; echo $1 done
