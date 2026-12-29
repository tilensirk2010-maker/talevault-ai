#!/bin/bash
# pk.sh film out frac [from to] : one still per shot
cd "$(dirname "$0")"; V=$1 node lsh.js $1 ${3:-.55} ${4:-0} ${5:-99} > $1/times.txt; V=$1 C=${C:-10x5} SZ=${SZ:-190} N=12 bash te.sh $2 $(cat $1/times.txt)
