import os,sys,numpy as np,soundfile as sf
from scipy.signal import resample
H=os.getcwd();d=sys.argv[1];os.makedirs(f'{H}/{d}/v',exist_ok=True);os.chdir('../tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin');g=k.get_voice_style
v,p={'vid':(g('am_liam'),1.24),'vid2':(g('af_heart')*.5+g('am_puck')*.5,1.1)}[d]
for i,b in enumerate(open(H+f'/{d}.txt').read().strip().split('\n')):
    a,sr=k.create(b.split('|')[1],voice=v,speed=1.02/p,lang='en-us');a=resample(a,int(len(a)/p));q=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,q[0]-240):q[-1]+1500];sf.write(f'{H}/{d}/v/{i:02d}.wav',a/abs(a).max()*.9,sr)
