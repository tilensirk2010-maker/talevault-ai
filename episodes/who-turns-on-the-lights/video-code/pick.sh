#!/bin/bash
# pick.sh dir fraction shots... : a few shots only
cd "$(dirname "$0")"; d=$1; f=$2; shift 2; rm -rf $d; mkdir -p $d; a=("$@"); for w in 0 1 2 3; do ( l=(); for((i=w;i<${#a[@]};i+=4)); do l+=(${a[i]}); done; [ ${#l[@]} -gt 0 ] && FR=$f PICK=$(IFS=,; echo "${l[*]}") node run.js pick $d ) & done; wait
cd $d; ffmpeg -v error -y -pattern_type glob -i '???.jpg' -frames:v 1 -vf "scale=640:-1,tile=3x$(( (${#a[@]}+2)/3 ))" ../$d.jpg
