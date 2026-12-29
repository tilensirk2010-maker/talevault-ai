import numpy as np,soundfile as sf,sys,os,json,re
from scipy.signal import butter,sosfilt,resample_poly
from kokoro_onnx import Kokoro
T='/tmp/claude-0/s/190609863419/scratchpad/tts/'
k=Kokoro(T+'k.onnx',T+'voices.bin');a,n=int(sys.argv[1]),int(sys.argv[2])
V={'L':('am_michael',.98),'G':('af_heart',.95),'M':('af_sarah',1.),'C':('bm_lewis',.8),'Y':('am_puck',1.05),'B':('bm_fable',.86),'P':('bm_daniel',1.02),'N':('bm_george',1.)}
L=[l.rstrip('\n') for l in open(sys.argv[3]) if l.strip() and l[0]!='#']
for l in L[a::n]:
    h,t=l.split('|');w,i,g=h.split()
    if os.path.exists(f'v/{i}.wav'):continue
    t=t.replace('Thimble\'s','Thimbles')
    v,s=V[w];x,sr=k.create(t,voice=v,speed=s,lang='en-gb' if v[0]=='b' else 'en-us')
    nz=np.where(abs(x)>.012*abs(x).max())[0];x=x[max(0,nz[0]-400):nz[-1]+1800]
    if w=='G':x=resample_poly(x,100,113)
    if w=='Y':x=resample_poly(x,100,111)
    if w=='B':x=resample_poly(x,100,94)
    if w=='C':
        f=lambda q,b,m:sosfilt(butter(2,b,m,fs=sr,output='sos'),q)
        x=f(x,[260,4200],'band');d=int(.021*sr);y=x.copy();y[d:]+=.45*x[:-d];x=y
    if w=='M':x=sosfilt(butter(2,[320,3400],'band',fs=sr,output='sos'),x)
    x=x/np.sqrt((x[abs(x)>.03*abs(x).max()]**2).mean())*.12
    sf.write(f'v/{i}.wav',x.astype(np.float32),sr)
