import os,numpy as np,soundfile as sf
from scipy.signal import resample
H=os.getcwd();os.chdir('../tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin');g=k.get_voice_style
V=dict(N=(g('am_liam'),1.24,1.02),M=(g('bm_george'),.95,.98),G=(g('af_heart')*.5+g('bf_emma')*.5,.9,.84))
import sys;only=set(map(int,sys.argv[1:]))
for i,b in enumerate(open(H+'/vid.txt').read().strip().split('\n')):
    if only and i not in only:continue
    v,p,s=V[b[0]];a,sr=k.create(b.split('|')[1],voice=v,speed=s/p,lang='en-us');a=resample(a,int(len(a)/p));q=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,q[0]-240):q[-1]+1500];sf.write(f'{H}/vid/v/{i:02d}.wav',a/abs(a).max()*.9,sr)
