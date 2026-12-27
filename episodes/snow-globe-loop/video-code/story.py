import os,sys,numpy as np,soundfile as sf
os.chdir('/tmp/claude-0/s/190609863419/scratchpad/tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin')
B=["Behind it sits a boy, and he is looking into a snow globe.","In the globe there is a tiny street, and it is snowing.","He shakes it. Just a little.","And his own house starts to shake!","He stops. The house stops.","So he looks up at the sky, very slowly.","And in the sky, there is a giant eye.","It is his own eye."]
J="So he leans closer to the glass, to see who is in there. And, there is one window on this street that never goes dark."
v,sp,out=sys.argv[1],float(sys.argv[2]),sys.argv[3];os.makedirs(out,exist_ok=True)
for i,t in enumerate(B+[J]):
    a,sr=k.create(t,voice=v,speed=sp,lang='en-gb' if v[0]=='b' else 'en-us');n=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,n[0]-240):n[-1]+1500];sf.write(f'{out}/{i}.wav',a,sr);print(i,round(len(a)/sr,2),end=' ')
print(v)
