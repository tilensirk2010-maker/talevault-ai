#!/bin/bash
# dense.sh film from to step out
cd "$(dirname "$0")"; V=$1 C=${6:-10x4} SZ=${7:-190} N=4 bash te.sh $5 $(seq $2 $4 $3 | tr ',' '.')
