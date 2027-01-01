import sys,os,re,numpy as np,soundfile as sf
H='/tmp/claude-0/s/190609863419/scratchpad/t5';sys.path.insert(0,H);from cast import C
os.chdir(H+'/../tts');from kokoro_onnx import Kokoro
from scipy.signal import resample
k=Kokoro('k.onnx','voices.bin')
for n in sys.argv[1:]:
    os.makedirs(f'{H}/{n}/v',exist_ok=True)
    for i,b in enumerate(open(f'{H}/{n}.txt').read().strip().split('\n')):
        f=f'{H}/{n}/v/{i:02d}.wav'
        if os.path.exists(f) and os.path.getmtime(f)>os.path.getmtime(f'{H}/{n}.txt'):continue
        w,t=b.split('|');v,sp,p=C[n][w.split()[0]];kw=dict(voice=v,speed=sp/p,lang='en-gb' if v[0]=='b' else 'en-us')
        a,sr=k.create('fˈʃː.',is_phonemes=True,**kw) if t=='Fsh.' else k.create(t,**kw)
        if p!=1:a=resample(a,int(len(a)/p))
        q=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,q[0]-240):q[-1]+1500];sf.write(f,a,sr)
    print(n,flush=True)
