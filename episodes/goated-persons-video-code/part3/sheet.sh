cd "$(dirname "$0")"; mkdir -p $1/sh; rm -f $1/sh/*.jpg; n=0; for i in $(seq ${2:-10} ${3:-28} ${4:-3000}); do f=$1/fr/$(printf %05d $i).jpg; [ -f $f ] && { ln -s ../fr/$(printf %05d $i).jpg $1/sh/$(printf %04d $n).jpg; n=$((n+1)); }; done
ffmpeg -nostdin -y -v error -i $1/sh/%04d.jpg -vf "scale=160:-1,tile=${5:-15x5}" -frames:v 1 $1/sheet.jpg
