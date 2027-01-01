#!/bin/bash
cd "$(dirname "$0")"; for f in "$@"; do ( ./sheet.sh $f; grep -iv '^\[\[' $f/st.log ) & done; wait
