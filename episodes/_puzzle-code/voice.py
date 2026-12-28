import os,sys,numpy as np,soundfile as sf
from scipy.signal import resample_poly
H=os.path.dirname(os.path.abspath(__file__));os.chdir(H+'/../tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin')
for n,t,sp in (('k0',"One golden key. Sixteen chests. Don't lose it!",1.18),('k1',"Which chest?",1.0),('k2',"Number eight!",1.0),('k3',"Did you find it?",1.0),
 ('w0',"Sixty windows. One light never goes out.",1.08),('w1',"Can you find it?",1.0),('w2',"Look again.",.95),
 ('s0',"Zero percent soft.",1.05),('s1',"Twenty five percent.",1.05),('s2',"Fifty percent.",1.05),('s3',"Seventy five percent.",1.05),('s4',"One hundred percent!",1.0)):
    a,sr=k.create(t,voice='af_nova',speed=sp,lang='en-us');a=resample_poly(a,100,106);i=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,i[0]-240):i[-1]+1500];os.makedirs(H+'/v',exist_ok=True);sf.write(f'{H}/v/{n}.wav',a,sr);print(n,round(len(a)/sr,2),end='  ')
