#!/bin/bash
cd "$(dirname "$0")"; export V=$1; rm -rf fr_$1; mkdir fr_$1; printf '0 64\n64 128\n128 192\n' | xargs -P3 -L1 node run.js frames fr_$1 > r_$1.log 2>&1; echo "$(ls fr_$1 | wc -l) frames"; grep -i err r_$1.log
