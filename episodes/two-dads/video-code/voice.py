import os,sys,numpy as np,soundfile as sf
os.chdir('/tmp/claude-0/s/190609863419/scratchpad/tts')
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin')
D=[('O',"Hey, buddy? Wake up. We have to go."),('S',"Do not answer him."),('K',"Dad?"),('S',"Quiet! That is not me."),('O',"Who are you talking to?"),('S',"Turn off the light. He can see you."),('O',"Buddy? I have been at the car for one hour. Who is in there with you?"),('K',"Dad? Look at me."),('S',"I can't. Not while he is here."),('O',"Look for my boots. Are my boots in the tent?"),('S',"There is no moon tonight. So how can you see his shadow?"),('O',"Come here, buddy."),('S',"Come here, buddy.")]
dad,kid,out=sys.argv[1:4];os.makedirs(out,exist_ok=True)
for i,(w,t) in enumerate(D):
    v=kid if w=='K' else dad
    a,sr=k.create(t,voice=v,speed={'O':.92,'S':.88,'K':.95}[w],lang='en-us');n=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,n[0]-240):n[-1]+1500];sf.write(f'{out}/{i:02d}_{w}.wav',a,sr);print(i,w,round(len(a)/sr,2),end=' ')
print(dad)
