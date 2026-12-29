import numpy as np
from PIL import Image
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter
rng=np.random.default_rng(3);n=1024
def wor(k,jit=.9):
    m=int(np.sqrt(k));g=np.stack(np.meshgrid(np.arange(m),np.arange(m)),-1).reshape(-1,2)+.5+jit*(rng.random((m*m,2))-.5);p=g/m;p=np.concatenate([p+[a,b] for a in(-1,0,1) for b in(-1,0,1)])
    x=(np.arange(n)+.5)/n;q=np.stack(np.meshgrid(x,x),-1).reshape(-1,2);d,i=cKDTree(p).query(q,k=2,workers=4);return (d*m).reshape(n,n,2),(i[:,0]%(m*m)).reshape(n,n)
def nz(s):a=gaussian_filter(rng.normal(size=(n,n)),s,mode='wrap');return a/a.std()
a,i=wor(900);big=np.clip((a[...,1]-a[...,0])*2.6,0,1)**.6;big*=.7+.5*rng.random(900)[i]
b,j=wor(9000);sm=np.clip((b[...,1]-b[...,0])*2.4,0,1)**.7
mix=np.clip(nz(60)*.6+.45,0,1);h=big*mix*.75+sm*(.30+.35*(1-mix))
# cracks
w=nz(9);h-=.35*np.exp(-(w/.10)**2)*(nz(40)>.1)
h=gaussian_filter(h,.8,mode='wrap')
def save(h,f,am):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))/2*n/1024;gy=(np.roll(h,-1,0)-np.roll(h,1,0))/2
    k=(h-h.min())/(h.max()-h.min());Image.fromarray((np.clip(np.stack([.5+gx*am,.5+gy*am,k],-1),0,1)*255).astype(np.uint8)).save(f)
import os
os.makedirs('mt',exist_ok=True);save(h,'mt/scale.png',2.2)
# wet mud
m=nz(38)*.5+nz(14)*.3+nz(5)*.14+nz(2)*.06;save(m,'mt/mud.png',4.)
# bark
yy=nz(3);b=gaussian_filter(rng.normal(size=(n,n)),(60,5),mode='wrap');b/=b.std();b2=gaussian_filter(rng.normal(size=(n,n)),(16,2),mode='wrap');b2/=b2.std();save(-abs(b)*.6+b2*.25+yy*.06,'mt/bark.png',3.)
