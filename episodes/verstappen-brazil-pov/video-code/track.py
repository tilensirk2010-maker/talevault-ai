# Interlagos-like lap (counter-clockwise, all corners in order), closed by least squares, with height, speed and time
import numpy as np,json
from scipy.optimize import least_squares
from scipy.ndimage import gaussian_filter1d as gf
K=.62
# (length m, turn degrees left+, name)
C=[(300,8,'start'),(62,78,'T1'),(28,0,''),(62,-62,'T2'),(40,8,''),(300,122,'T3'),(610,4,'Reta Oposta'),(85,82,'T4'),(95,0,''),(130,62,'T5'),(430,8,'up'),(110,-78,'T6'),(70,-10,''),(95,-62,'T7'),(90,0,''),(62,-100,'T8'),(140,6,''),(115,172,'T9'),(120,0,''),(62,-150,'T10'),(110,4,''),(130,88,'T11'),(210,2,''),(85,64,'T12'),(130,4,''),(220,28,'T13'),(200,24,'T14'),(260,20,'T15'),(290,0,'finish')]
L0=np.array([c[0] for c in C],float);A0=np.radians([c[1] for c in C],dtype=float);A0*=1;ds=1.0
def path(L,A):
    n=int(round(L.sum()/ds));e=np.concatenate([[0],np.cumsum(L)]);s=(np.arange(n)+.5)*ds;i=np.clip(np.searchsorted(e,s)-1,0,len(L)-1);k=A[i]/L[i];k=gf(k,9/ds,mode='wrap');h=np.cumsum(k)*ds;return s,k,h,np.cumsum(np.sin(h))*ds,np.cumsum(np.cos(h))*ds
W=np.array([1 if c[1]==0 or abs(c[1])<10 else 2.5 for c in C])
def res(p):
    L=L0*np.exp(p[:len(L0)]);A=A0+p[len(L0):];_,_,h,x,z=path(np.round(L,3),A);return np.concatenate([[x[-1]/12,z[-1]/12,(A.sum()-2*np.pi)*200],p[:len(L0)]*W*1.0,p[len(L0):]*np.where(np.abs(A0)>.15,3,8)])
r=least_squares(res,np.zeros(2*len(L0)),diff_step=1e-3,max_nfev=60);p=r.x;L=L0*np.exp(p[:len(L0)]);A=A0+p[len(L0):]
s,k,h,x,z=path(L,A);n=len(s);f=s/s[-1];x-=f*x[-1];z-=f*z[-1]
print('len',n,'close',round(float(np.hypot(x[0]-x[-1],z[0]-z[-1])),2));print([(c[2],round(np.degrees(a)),round(l)) for c,l,a in zip(C,L,A) if c[2]])
# resample to scaled metres
x*=K;z*=K;e=np.concatenate([[0],np.cumsum(np.hypot(np.diff(x),np.diff(z)))]);M=int(e[-1]);q=np.arange(M)+.0;x=np.interp(q,e,x);z=np.interp(q,e,z);x=gf(x,3,mode='wrap');z=gf(z,3,mode='wrap')
dx=np.gradient(x);dz=np.gradient(z);dx[0]=dx[-1]=(x[1]-x[-2])/3;dz[0]=dz[-1]=(z[1]-z[-2])/3;hd=np.unwrap(np.arctan2(dx,dz));kv=gf(np.gradient(hd),3)
ed=np.cumsum(np.concatenate([[0],L]))/L.sum()*M;mid=lambda nm:ed[[c[2] for c in C].index(nm)]
ys=dict(start=0,T1=-1,T3=-12,T4=-20,up=-19,T6=-6,T7=-9,T8=-10,T9=-17,T10=-13,T11=-17,T12=-23,T13=-15,T14=-8,T15=-3)
pts=sorted((mid(a),b) for a,b in ys.items());px=[p[0] for p in pts];py=[p[1] for p in pts];y=np.interp(q,px+[M],py+[0]);y=gf(y,26,mode='wrap')*.8
v=np.minimum(np.sqrt(46/np.maximum(np.abs(kv),1e-4)),82.);v=gf(v,3,mode='wrap')
v=np.concatenate([v,v,v])
for i in range(1,len(v)):v[i]=min(v[i],np.sqrt(v[i-1]**2+2*17*(1-(v[i-1]/95)**2)))
for i in range(len(v)-2,-1,-1):v[i]=min(v[i],np.sqrt(v[i+1]**2+2*52))
v=gf(v,2)[M:2*M];T=np.cumsum(1/v)
print('M',M,'lap s',round(T[-1],1),'min',round(v.min()*3.6),'max',round(v.max()*3.6),'names',{c[2]:int(a) for c,a in zip(C,ed) if c[2]})
json.dump(dict(M=M,x=x.round(3).tolist(),y=y.round(3).tolist(),z=z.round(3).tolist(),h=hd.round(5).tolist(),k=kv.round(5).tolist(),v=v.round(2).tolist(),names={c[2]:float(a) for c,a in zip(C,ed) if c[2]}),open('track.json','w'))
from PIL import Image,ImageDraw
im=Image.new('RGB',(700,700),'#fff');d=ImageDraw.Draw(im);sc=640/max(np.ptp(x),np.ptp(z));P=[((a-x.min())*sc+30,670-(b-z.min())*sc) for a,b in zip(x,z)]
for i in range(M-1):t=v[i]/82;d.line([P[i],P[i+1]],fill=(int(255*(1-t)),int(200*t),60),width=9)
d.ellipse([P[0][0]-9,P[0][1]-9,P[0][0]+9,P[0][1]+9],fill='blue');im.save('track.png')
