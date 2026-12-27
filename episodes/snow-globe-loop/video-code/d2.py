import numpy as np,glob
from PIL import Image
f=sorted(glob.glob('fr/*.jpg'));N=len(f)
def L(p):
    im=Image.open(p);im.draft('L',(270,480));return np.asarray(im.convert('L').resize((180,320))).astype(float)
a=np.stack([L(p) for p in f]);d=np.abs(a-np.roll(a,1,0)).mean((1,2))
for i in range(N):
    n=min(d[(i-1)%N],d[(i+1)%N])
    if d[i]<.55*n and n>2:print('stall at',i,round(i/30,2),d[i].round(1),'around',n.round(1))
print('last 12',d[-12:].round(1));print('mean light last/first',a[-4:].mean((1,2)).round(1),a[:3].mean((1,2)).round(1))
print('per second',[float(d[i:i+30].mean().round(1)) for i in range(0,N,30)])
