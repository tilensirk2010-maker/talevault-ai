import sys,os,json,re,subprocess,numpy as np,soundfile as sf
H='/tmp/claude-0/s/190609863419/scratchpad/t4';n=sys.argv[1];C=json.load(open(H+'/cast.json'))[n];os.chdir(H+'/../tts');from kokoro_onnx import Kokoro
from scipy.signal import resample
k=Kokoro('k.onnx','voices.bin');os.makedirs(f'{H}/{n}/v',exist_ok=True);only=set(map(int,sys.argv[2:]))
for i,b in enumerate(open(f'{H}/{n}.txt').read().strip().split('\n')):
    if only and i not in only:continue
    w,t=b.split('|');v,sp,p=C[w.split()[0]];a,sr=k.create(t,voice=v,speed=sp/p,lang='en-gb' if v[0]=='b' else 'en-us')
    if p!=1:a=resample(a,int(len(a)/p))
    q=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,q[0]-240):q[-1]+1500];sf.write(f'{H}/{n}/v/{i:02d}.wav',a,sr)
