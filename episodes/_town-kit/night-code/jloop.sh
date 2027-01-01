#!/bin/bash
cd "$(dirname "$0")"; while true; do ./jall.sh; [ $(ls */ok 2>/dev/null | wc -l) -ge 30 ] && exit; sleep 10; done
