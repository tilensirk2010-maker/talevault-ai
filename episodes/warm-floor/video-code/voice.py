import os,sys,numpy as np,soundfile as sf
H='/tmp/claude-0/s/190609863419/scratchpad/t3';sys.path.insert(0,H);from lines import F
os.chdir(H+'/../tts');from kokoro_onnx import Kokoro
from scipy.signal import resample
k=Kokoro('k.onnx','voices.bin');n=sys.argv[1];f=F[n];os.makedirs(f'{H}/{n}/v',exist_ok=True);T=0
only=set(map(int,sys.argv[2:]))
for i,b in enumerate(f['l'].split('\n')):
    if only and i not in only:continue
    w,t=b.split(':',1);v,sp,p=f['v'][w];a,sr=k.create(t,voice=v,speed=sp/p,lang='en-gb' if v[0]=='b' else 'en-us')
    if p!=1:a=resample(a,int(len(a)/p))
    q=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,q[0]-240):q[-1]+1500];sf.write(f'{H}/{n}/v/{i:02d}.wav',a,sr);T+=len(a)/sr;print(f'{i}{w}:{len(a)/sr:.2f}',end=' ')
print(n,round(T,1))
