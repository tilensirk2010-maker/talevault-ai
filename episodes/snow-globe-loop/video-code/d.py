import numpy as np,glob
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as P
f=sorted(glob.glob('fr/*.jpg'));N=len(f)
def L(p):
    im=Image.open(p);im.draft('RGB',(270,480));return np.asarray(im.convert('RGB').resize((180,320))).astype(float)
a=np.stack(list(P(2).map(L,f)));d=np.abs(a-np.roll(a,1,0)).mean((1,2,3))
print('seam (last->first)',d[0].round(2),'steps before',d[-6:].round(2),'after',d[1:7].round(2),'median',np.median(d).round(2))
# single-frame jumps: step much bigger than both sides
for i in range(N):
    n=max(d[(i-1)%N],d[(i+1)%N],d[(i-2)%N],d[(i+2)%N])
    if d[i]>1.7*n+1:print('jump at',i,round(i/30,2),d[i].round(1),'around',n.round(1))
