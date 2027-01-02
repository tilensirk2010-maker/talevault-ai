n=$1; o="../out/Inside This Video - first seconds, voice $2.mp4"
L=$(ls $n/fr | wc -l)
D=$(python3 -c "print(round($L/30,3))"); F=$(python3 -c "print(round($L/30-0.15,3))")
ffmpeg -v error -y -threads 2 -framerate 30 -i $n/fr/%05d.jpg -i $n/mix.wav -t $D -af "afade=t=out:st=$F:d=0.15" -c:v libx264 -preset fast -crf 18 -maxrate 18M -bufsize 30M -pix_fmt yuv420p -vf "scale=out_color_matrix=bt709:out_range=tv" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -movflags +faststart "$o"
echo "$2 files $L last $(ls $n/fr | tail -1)"
ffprobe -v error -show_entries format=duration -of csv=p=0 "$o"
ffmpeg -hide_banner -nostats -i "$o" -af ebur128=peak=true -f null - 2>&1 | grep -E ' I:|Peak:' | tail -2
ffmpeg -v error -y -i "$o" -ar 16000 -ac 1 -f s16le $n/asr.raw
python3 hear.py $n/asr.raw
ffmpeg -v error -y -i "$o" -vf "fps=2.5,scale=230:-1,tile=8x2" $n/c.jpg
