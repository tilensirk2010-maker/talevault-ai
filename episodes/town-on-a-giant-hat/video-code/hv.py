import sys,os,numpy as np,soundfile as sf
H=os.getcwd();os.chdir('../tts');from kokoro_onnx import Kokoro
from scipy.signal import resample
k=Kokoro('k.onnx','voices.bin');MX=k.get_voice_style('af_heart')*.6+k.get_voice_style('af_bella')*.4
def say(t,v,sp,p):
    a,sr=k.create(t,voice=MX if v=='mix' else v,speed=sp/p,lang='en-gb' if v[0]=='b' else 'en-us');a=resample(a,int(len(a)/p)) if p!=1 else a
    q=np.flatnonzero(abs(a)>.012*abs(a).max());return a[max(0,q[0]-240):q[-1]+1500],sr
NV=sys.argv[1];only=set(map(int,sys.argv[2:]))
for i,b in enumerate(open(H+'/hat.txt').read().strip().split('\n')):
    if only and i not in only:continue
    w,t=b.split('|');w=w[0]
    if w=='N':a,sr=say(t,NV,1.03,1.12)
    if w=='O':a,sr=say(t,'af_heart',.85,1.5)
    if w=='B':a,sr=say(t,'bm_george',.7,.68)
    if w=='G':
        P=[say(t,v,s,p)[0] for v,s,p in(('af_bella',.85,1.05),('am_michael',.85,1),('bf_emma',.9,1.1),('am_puck',.85,1.2),('bm_lewis',.85,.95),('af_sky',.9,1.3),('am_onyx',.85,.95))];L=max(map(len,P))+2600;a=np.zeros(L)
        for j,x in enumerate(P):
            o=(j*733)%2200;a[o:o+len(x)]+=x/abs(x).max()
        sr=24000
    sf.write(f'{H}/hat/v/{i:02d}.wav',a/abs(a).max()*.9,sr)
