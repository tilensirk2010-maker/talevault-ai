#!/bin/bash
# nxt.sh film title next : waits for the pictures, joins the film, starts the next film
cd "$(dirname "$0")"; while pgrep -f "rend.sh $1 4" >/dev/null; do sleep 5; done; bash rend.sh $1 4; [ -n "$3" ] && (setsid bash rend.sh $3 4 </dev/null >/dev/null 2>&1 &)
bash fin.sh $1 "$2"
