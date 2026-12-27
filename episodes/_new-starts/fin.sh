cd /tmp/claude-0/s/190609863419/scratchpad; v=$1; p=$2; t="$3"; S=new6/seq/$v; mkdir -p $S "out/New start"
for f in $p/*.jpg; do ln -sf $PWD/$f $S/; done; for f in new6/fr/$v/*.jpg; do ln -sf $PWD/$f $S/; done
o="out/New start/$t.mp4"; ffmpeg -nostdin -y -v error -framerate 30 -i $S/%05d.jpg -i "out/$t.mp4" -map 0:v -map 1:a -c:v libx264 -threads 2 -preset fast -crf 17 -maxrate 12M -bufsize 20M -pix_fmt yuv420p -vf "scale=out_color_matrix=bt709:out_range=tv" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a copy -movflags +faststart "$o"
two/chk.sh "$o"; echo "old/new: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "out/$t.mp4") $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$o")"
ffmpeg -nostdin -y -v error -i "$o" -t 6 -vf "fps=2,scale=150:-1,tile=12x1" -frames:v 1 new6/x_$v.png
