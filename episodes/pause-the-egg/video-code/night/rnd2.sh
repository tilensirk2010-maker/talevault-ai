#!/bin/bash
cd "$(dirname "$0")"; for g in "$@"; do export V=$g; mkdir -p fr_$g; printf '0 96\n96 192\n' | xargs -P2 -L1 node run.js frames fr_$g > r_$g.log 2>&1; echo "$g $(ls fr_$g | wc -l) frames $(date +%T)"; done
