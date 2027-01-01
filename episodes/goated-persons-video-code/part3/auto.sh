#!/bin/bash
# auto.sh film part(0..): one frame in the middle of every shot, in parts of 14; shot list from the film itself
cd "$(dirname "$0")"; V=$1 C=${4:-7x2} SZ=${SZ:-270} timeout 115 bash te.sh a$2 $3
