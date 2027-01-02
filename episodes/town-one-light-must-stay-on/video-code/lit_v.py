import os,sys,numpy as np,soundfile as sf
from scipy.signal import resample
H=os.getcwd();os.chdir('../tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin');g=k.get_voice_style
V=dict(N=(g('af_kore'),1.12,.96),G=(g('af_heart')*.5+g('bf_emma')*.5,.9,.84))
w=int(sys.argv[1])
for i,l in enumerate(open(H+'/lit.txt').read().strip().split('\n')):
    if i%2!=w:continue
    h,t=l.split('|');v,p,s=V[h[0]];a,sr=k.create(t,voice=v,speed=s/p,lang='en-us');a=resample(a,int(len(a)/p))
    q=np.where(abs(a)>.012*abs(a).max())[0];a=a[max(0,q[0]-int(.03*sr)):q[-1]+int(.09*sr)];sf.write(f'{H}/lit/v/{i:02d}.wav',a/abs(a).max()*.9,sr)
