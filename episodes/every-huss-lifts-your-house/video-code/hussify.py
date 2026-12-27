# our own HUSS : the free voice, made short and loud, with a chest bark under it and a hiss after it
import numpy as np,soundfile as sf,shutil,os
from scipy.signal import resample,butter,sosfilt
rng=np.random.default_rng(4);D='huss/v/'
def bp(x,a,b,sr):return sosfilt(butter(3,[a,b],'band',fs=sr,output='sos'),x)
for i,vs in {1:(1,),3:(1,),6:(1,),11:(1,.8,1.22,1.45),19:(1,.74,.88,1.18,1.4,1.6)}.items():
    f=D+'%02d.wav'%i;o=D+'%02d_raw.wav'%i
    if not os.path.exists(o):shutil.copy(f,o)
    x,sr=sf.read(o);n=len(x);out=np.zeros(n+int(.2*sr))
    for j,p in enumerate(vs):
        y=resample(x,int(n/p));y=np.pad(y,(0,max(0,n-len(y))))[:n] if p>=1 else y[:n];d=int(rng.random()*.03*sr) if j else 0
        out[d:d+n]+=y/(1+.5*j)
    e=np.convolve(abs(out),np.ones(int(.012*sr))/int(.012*sr),'same');e/=e.max()
    hf=abs(bp(out,3800,9500,sr));hf=np.convolve(hf,np.ones(int(.02*sr))/int(.02*sr),'same');hf/=hf.max()+1e-9
    v=out/abs(out).max();v=np.tanh(3.2*v)*.8                     # shout
    t=np.arange(len(v))/sr;bark=np.tanh(2*bp(v,140,900,sr))*.5   # chest
    hiss=bp(rng.normal(size=len(v)),2600,10000,sr)*hf**.8*.34    # sss
    puff=np.zeros(len(v));lo=e>.35;st=np.flatnonzero(np.diff(lo.astype(int))==1)
    last=-1e9
    for q in st:
        if q-last<.14*sr:continue
        last=q;a=max(0,q-int(.05*sr));m=min(int(.09*sr),len(v)-a);puff[a:a+m]+=bp(rng.normal(size=m),500,5000,sr)*np.hanning(m)*.5   # the H
    y=v+bark+hiss+puff;sf.write(f,.9*y/abs(y).max(),sr);print(i,round(len(y)/sr,2),len(st))
x,sr=sf.read(D+'15.wav');sf.write(D+'15.wav',x*.35,sr) if abs(x).max()>.3 else 0
