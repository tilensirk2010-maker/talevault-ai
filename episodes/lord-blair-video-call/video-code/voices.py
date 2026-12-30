import numpy as np,soundfile as sf,sys
from scipy.signal import butter,sosfilt,resample_poly
from kokoro_onnx import Kokoro
T='/tmp/claude-0/s/190609863419/scratchpad/tts/'
k=Kokoro(T+'k.onnx',T+'voices.bin');a,n=int(sys.argv[1]),int(sys.argv[2])
V={'S':('am_michael',1.12,100,103),'B':('am_fenrir',.95,100,92),'L':('af_bella',1.1,100,108),'G':('bm_lewis',.95,100,97)}
L=[l.rstrip('\n') for l in open('story.txt') if l[0]!='#']
for l in L[a::n]:
    h,t=l.split('|');w,i,g=h.split()
    if w=='N':
        sr=24000;q=np.arange(int(1.5*sr))/sr;rng=np.random.default_rng(3);x=0*q
        for o,l_,f in((0,.75,62),(.85,.6,0)):
            m=(q>=o)&(q<o+l_);u=(q[m]-o)/l_;N=rng.normal(size=m.sum())
            if f:y=sosfilt(butter(2,[250,1500],'band',fs=sr,output='sos'),N)*(.4+.6*np.sign(np.sin(2*np.pi*np.cumsum(48-14*u)/sr)))*3
            else:y=sosfilt(butter(2,[900,1500],'band',fs=sr,output='sos'),N)*1.5+.25*np.sin(2*np.pi*np.cumsum(900-300*u)/sr)
            x[m]+=y*np.sin(np.pi*u)**.7
    else:
        v,s,p,q_=V[w]
        if i in('b1','b9'):t=t.replace('is there','is... there').replace('Blair does','Blair... does')
        if i=='b10':t='Blair... does not... share.'
        if i=='s12':t='Aaaaaaaah!'
        x,sr=k.create(t,voice=v,speed=s*(.85 if i in('b7','b9') else 1),lang='en-gb' if v[0]=='b' else 'en-us')
        nz=np.where(abs(x)>.012*abs(x).max())[0];x=x[max(0,nz[0]-400):nz[-1]+1800];x=resample_poly(x,p,q_)
        if i=='s12':x=resample_poly(x,100,125)
    x=x/np.sqrt((x[abs(x)>.03*abs(x).max()]**2).mean())*.12;sf.write(f'v/{i}.wav',x.astype(np.float32),sr)
