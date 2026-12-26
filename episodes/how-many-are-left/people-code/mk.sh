cd "$(dirname "$0")"; n=0; for q in "$@"; do ../bl/bin/python mh.py $q & n=$((n+1)); [ $((n%4)) = 0 ] && wait; done; wait
