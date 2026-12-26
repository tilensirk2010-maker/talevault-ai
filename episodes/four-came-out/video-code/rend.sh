#!/bin/bash
cd "$(dirname "$0")"; N=1590; mkdir -p fr; for w in 0 1 2 3; do node run.js frames fr $((N*w/4)) $((N*(w+1)/4)) > w$w.log 2>&1 & done; wait; echo frames $(ls fr | wc -l) of $N; grep -h -i "err" w?.log | grep -v -i shader | cut -c1-200 | head -5
