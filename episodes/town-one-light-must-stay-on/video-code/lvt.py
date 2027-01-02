import os,sys,re,numpy as np,soundfile as sf,difflib
from scipy.signal import resample
H=os.getcwd();os.chdir('../tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin');g=k.get_voice_style
A=dict(nova=(g('af_nova'),1.14),sky=(g('af_sky'),1.1),aoede=(g('af_aoede'),1.14),kore=(g('af_kore'),1.12),jess=(g('af_jessica'),1.1),skybella=(g('af_sky')*.5+g('af_bella')*.5,1.14),isa=(g('bf_isabella'),1.12),sarah=(g('af_sarah'),1.12))
names=sys.argv[1].split(',')
L=[l.split('|')[1] for l in open(H+'/lig-full.txt').read().strip().split('\n') if l[0]=='N']
for n in names:
    v,p=A[n];os.makedirs(f'{H}/lig/t/{n}',exist_ok=True)
    for i,t in enumerate(L):
        a,sr=k.create(t,voice=v,speed=.96/p,lang='en-us');a=resample(a,int(len(a)/p));sf.write(f'{H}/lig/t/{n}/{i:02d}.wav',a/abs(a).max()*.9,sr)
