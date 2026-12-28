# reads the finished pictures : how bright is every window over time ; exactly one may never go dark
import json,sys,numpy as np
from PIL import Image
G=json.load(open('win.json'));part=int(sys.argv[1]);out=[]
for f in range(part*113,min(450,part*113+113)):
    a=np.asarray(Image.open(f'fr_win/{f:05d}.jpg').convert('RGB'),float)/255;out.append([a[int(262/0.4623*1),0,0]]) if 0 else out.append(a[::4,::4].mean(2))
np.save(f'px{part}.npy',np.array(out,'f4'))
