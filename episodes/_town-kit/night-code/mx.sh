#!/bin/bash
# mx.sh film : mix at -14 LUFS
cd "$(dirname "$0")"; G=1.2; for k in 1 2; do ../tts/ve/bin/python mixall.py $1 $G > mx/$1.txt 2>&1; I=$(ffmpeg -nostdin -hide_banner -i $1/mix.wav -af ebur128 -f null - 2>&1 | grep " I:" | tail -1 | awk '{print $2}'); G=$(python3 -c "print(round($G*10**((-14-($I))/20),3))"); done; echo $1 $I $G $(grep -E "word|no sound|rror" mx/$1.txt)
