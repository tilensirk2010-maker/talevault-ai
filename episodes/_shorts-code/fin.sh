#!/bin/bash
cd /tmp/claude-0/s/190609863419/scratchpad/six; n=$1; o="$2"
ffmpeg -y -v error -framerate 30 -i $n/fr/%05d.jpg -i $n/mix.wav -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -vf "scale=out_color_matrix=bt709:out_range=tv" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart "$o"
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames:format=duration,size -of csv=p=0 "$o" | tr '\n' ' '
./chk.sh "$o"
ffmpeg -y -v error -i "$o" -vf "fps=1,scale=160:-1,tile=12x4" -frames:v 1 $n/contact.jpg
