#!/bin/bash
# sheet.sh dir fraction : one picture of every shot + overview sheets
cd "$(dirname "$0")"; rm -rf $1; mkdir -p $1; for w in 0 1 2 3; do FR=$2 node run.js stills $1 $((w*42)) $((w*42+42)) > $1/w$w.log 2>&1 & done; wait; grep -h -i "err" $1/w?.log | grep -v -i shader | sort | uniq -c | cut -c1-200 | head
cd $1; for a in 0 1 2 3 4 5 6 7 8 9 10 11 12 13; do s=$((a*12)); ls | grep -q "^$(printf %02d $s).jpg" && ffmpeg -v error -y -start_number $s -i %02d.jpg -frames:v 1 -vf "scale=640:-1,drawtext=text='%{eif\:n+$s\:d}':x=8:y=8:fontsize=34:fontcolor=yellow:borderw=3,tile=3x4" s$a.jpg; done; ls *.jpg | wc -l
