#!/bin/bash
# shots.sh name fraction [from to] : a picture of every shot on sheets
cd "$(dirname "$0")"; n=$1; f=${2:-.72}; o=$n-t; rm -rf $o $o-*.jpg
T=$(node -e "
const fs=require('fs');const J=JSON.parse(fs.readFileSync('$n/tl.json')),K=Object.fromEntries(J.L.map(l=>[l.k,l]));
const S=[...fs.readFileSync('$n.js','utf8').matchAll(/^sh\('(\w+)',([\d.]+)/gm)].map(m=>[m[1],K[m[1]].s+m[2]*(K[m[1]].e-K[m[1]].s)]);
const only='$3'?'$3'.split(','):null;console.log(S.map(([k,t],i)=>[k,(t+$f*((S[i+1]?.[1]??J.dur)-t)).toFixed(2)]).filter(x=>!only||only.includes(x[0])).map(x=>x[1]).join('\n'))")
for k in 0 1 2; do (V=$n timeout 110 node lv.js $o $(echo "$T" | awk "NR%3==$k") > $o.$k.log 2>&1) & done; wait; grep -h -i 'err' $o.*.log | head -5
ffmpeg -v error -y -pattern_type glob -i "$o/*.jpg" -vf "scale=300:-1,tile=7x${4:-2}" $o-%d.jpg; echo $(ls $o | wc -l) of $(echo "$T" | wc -l); ls $o-*.jpg
