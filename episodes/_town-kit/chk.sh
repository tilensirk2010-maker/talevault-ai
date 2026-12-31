#!/bin/bash
# chk.sh film file : black, frozen, loudness, one sheet of all pictures
cd "$(dirname "$0")"
ls $PWD/$1/fr/*.jpg | awk 'NR%'${3:-57}'==20' > $1/l.txt; sed -i "s/^/file '/;s/$/'/" $1/l.txt; mkdir -p $1; 
ffmpeg -nostdin -v error -y -f concat -safe 0 -i $1/l.txt -vf "scale=225:-1,tile=8x5" -frames:v 1 $1/all.jpg &
[ -n "$2" ] && ffmpeg -nostdin -hide_banner -i "$2" -vf "scale=120:-1:flags=neighbor,blackdetect=d=.1:pix_th=.08,freezedetect=n=.0005:d=.8" -an -f null - 2>&1 | grep -E "black_start|freeze_start" &
[ -n "$2" ] && ffmpeg -nostdin -hide_banner -i "$2" -vn -af ebur128 -f null - 2>&1 | grep " I:" | tail -1 & wait
