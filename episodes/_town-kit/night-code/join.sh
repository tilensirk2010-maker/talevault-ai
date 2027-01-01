#!/bin/bash
# join.sh film "Title"
cd "$(dirname "$0")"
ffmpeg -nostdin -v error -y -framerate 30 -i $1/fr/%05d.jpg -i $1/mix.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -vf "scale=out_color_matrix=bt709:out_range=tv" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart $1/f.mp4 && mv $1/f.mp4 "../out/TaleVault - $2.mp4"; ffprobe -v error -show_entries format=duration,size -of csv "../out/TaleVault - $2.mp4"
