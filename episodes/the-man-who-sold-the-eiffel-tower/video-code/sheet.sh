#!/bin/bash
# sheet.sh outname times...
o=$1;shift;T=$(echo $*|tr ' ' ',');mkdir -p tstG/$o;for w in 0 1 2 3;do node runG.js G tstG/$o $w 4 0 $T & done;wait
python3 -I - $o <<'P'
import sys,glob
from PIL import Image,ImageDraw
f=sorted(glob.glob(f'tstG/{sys.argv[1]}/*.png'));W=216;H=384;c=8;im=Image.new('RGB',(W*c,(H+14)*-(-len(f)//c)))
for i,x in enumerate(f):
    im.paste(Image.open(x).convert('RGB').resize((W,H)),(i%c*W,i//c*(H+14)+14));ImageDraw.Draw(im).text((i%c*W+4,i//c*(H+14)+1),f"{int(x[-8:-4])/12:.1f}",fill='white')
im.save(f'tstG/{sys.argv[1]}.jpg',quality=85)
P
