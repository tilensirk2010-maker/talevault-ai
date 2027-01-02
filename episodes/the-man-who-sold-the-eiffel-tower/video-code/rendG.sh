mkdir -p G/fr
for w in 0 1 2 3; do node runG.js G G/fr $w 4 & done; wait
for w in 0 1 2 3; do python3 postf.py G $w & done; wait; echo done $(ls G/fj|wc -l)
