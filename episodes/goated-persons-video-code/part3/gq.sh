#!/bin/bash
cd "$(dirname "$0")"; while [ $(grep -c . ../t5/done.txt) -lt 30 ]; do sleep 4; done
for n in kobe pele bolt pac mod curie ein bik man leo; do echo "$(date +%T) $n"; ./rend.sh $n 4; echo $n >> done.txt; done
