#!/bin/bash
for n in "$@"; do mkdir -p $n/fr; for w in 0 1 2 3; do node run.js $n $n/fr $w 4 & done; wait; for w in 0 1 2 3; do python3 postf.py $n $w & done; wait; echo $n $(ls $n/fj | wc -l); done
