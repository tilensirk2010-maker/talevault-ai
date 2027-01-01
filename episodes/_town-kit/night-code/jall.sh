#!/bin/bash
# joins and checks every finished film that has no video yet
cd "$(dirname "$0")"; while IFS='|' read n t; do f="../out/TaleVault - $t.mp4"; grep -qx $n done.txt || continue; [ -f $n/ok ] && continue; echo "== $n"; ./join.sh $n "$t"; ./chk.sh $n "$f" $(( $(ls $n/fr | wc -l)/40 )); touch $n/ok; done < titles.txt
