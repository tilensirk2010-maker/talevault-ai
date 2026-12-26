#!/bin/bash
# shots.sh name [fraction] : one picture of every shot, on sheets
cd "$(dirname "$0")"; n=$1; f=${2:-.72}; o=$n-t; rm -rf $o $o-*.jpg
T=$(node -e "
const fs=require('fs');const J=JSON.parse(fs.readFileSync('$n/tl.json')),L=J.L,K=Object.fromEntries(L.map(l=>[l.k,l]));
const s=fs.readFileSync('$n.js','utf8');const S=[...s.matchAll(/^sh\('(\w+)',([\d.]+)/gm)].map(m=>K[m[1]].s+m[2]*(K[m[1]].e-K[m[1]].s));
console.log(S.map((t,i)=>(t+$f*((S[i+1]??J.dur)-t)).toFixed(2)).join('\n'))")
for k in 0 1; do (V=$n timeout 280 node lv.js $o $(echo "$T" | awk "NR%2==$k") > $o.$k.log 2>&1) & done; wait; grep -h -i 'err' $o.*.log | head
ffmpeg -v error -y -pattern_type glob -i "$o/*.jpg" -vf "scale=300:-1,tile=6x3" $o-%d.jpg; ls $o | wc -l; ls $o-*.jpg
