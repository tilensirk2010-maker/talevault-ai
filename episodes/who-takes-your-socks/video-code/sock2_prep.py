import os,sys,re,json,subprocess,numpy as np,soundfile as sf
H='/tmp/claude-0/s/190609863419/scratchpad/t3';os.chdir(H+'/../tts');from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin')
NL=["I put two socks in the washing machine. One came out.","So tonight, I left a camera inside. At two in the morning, somebody turned on the light."]
for i,t in enumerate(NL):
    a,sr=k.create(t,voice='bm_george',speed=1.08,lang='en-gb');q=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,q[0]-240):q[-1]+1500];sf.write(f'{H}/sock2/v/{i:02d}.wav',a,sr);print(i,len(a)/sr)
