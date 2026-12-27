cd "$(dirname "$0")"; n=$1; shift; mkdir -p t_$n; node lv.js t_$n "$@" 2>&1 | tail -25; ffmpeg -y -v error -framerate 1 -i t_$n/%02d.jpg -vf "scale=${SZ:-300}:-1,tile=${C:-6x1}" -frames:v 1 $n.jpg
