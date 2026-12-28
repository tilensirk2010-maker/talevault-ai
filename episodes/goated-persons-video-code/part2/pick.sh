#!/bin/bash
# pick.sh film : stills over the whole story
cd "$(dirname "$0")"; T=$(node -e 'const L=JSON.parse(require("fs").readFileSync(process.argv[1]+"/tl.json")).L;const o=[];for(const l of L.slice(2,-2)){if(l.i==3)continue;const d=l.e-l.s,n=Math.max(2,Math.round(d/1.4));for(let i=0;i<n;i++)o.push((l.s+(i+.6)/n*d).toFixed(2))}console.log(o.join(" "))' $1); V=$1 C=9x5 SZ=210 N=5 bash te.sh ${2:-b} $T 2>&1 | grep -iE "err|word" 
