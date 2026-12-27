# te.sh out times... : test pictures with 4 workers
cd "$(dirname "$0")"; o=$1; shift; rm -rf $o; A=("$@"); for j in 0 1 2 3; do L=""; for((i=j;i<${#A[@]};i+=4)); do L="$L ${A[i]}"; done; [ -n "$L" ] && (V=globe timeout 100 node lv.js $o $L 2>&1 | grep -i err | head -5) & done; wait; ffmpeg -v error -y -pattern_type glob -i "$o/*.jpg" -vf "scale=${SZ:-360}:-1,tile=${C:-6x2}" -frames:v 1 $o.jpg
