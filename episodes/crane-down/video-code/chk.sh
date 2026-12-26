#!/bin/bash
ffmpeg -hide_banner -nostats -i "$1" -vf "scale=270:-1,blackdetect=d=0.3:pix_th=0.06,freezedetect=n=0.0004:d=0.8" -af ebur128=peak=true -f null - > "$1.log" 2>&1; echo "$1 exit $?"; grep -aE "black_start|freeze_start|freeze_end|^ +I:|^ +Peak:|rror" "$1.log"; rm "$1.log"
