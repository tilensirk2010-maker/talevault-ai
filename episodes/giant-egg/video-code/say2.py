# story.txt -> one wav per line : say2.py story outdir Who=voice:speed ...
import sys,os,re,hashlib,json,numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
k=Kokoro('k.onnx','voices.bin');st,out,*c=sys.argv[1:];C={a.split('=')[0]:a.split('=')[1].split(':') for a in c};os.makedirs(out,exist_ok=True);L=[];i=0
for r in open(st):
    r=r.strip()
    if not r or r[0]=='[':continue
    who,t=r.split(': ',1);v,sp=C[who];sp=float(sp)
    parts=[t] if not re.fullmatch(r'(\w+\. ){1,2}\w+\.',t) else t.split()
    o=[]
    for p in parts:
        f='cache/'+hashlib.md5(f'{p}|{v}|{sp}'.encode()).hexdigest()+'.wav'
        if not os.path.exists(f):a,sr=k.create(p,voice=v,speed=sp,lang='en-gb' if v[0]=='b' else 'en-us');sf.write(f,a,sr)
        a,sr=sf.read(f,dtype='float32');n=np.flatnonzero(abs(a)>.012*abs(a).max());o.append(a[max(0,n[0]-240):n[-1]+1200])
        if p is not parts[-1]:o.append(np.zeros(int(sr*.32),np.float32))
    a=np.concatenate(o);sf.write(f'{out}/{i:02d}.wav',a,sr);L.append(dict(i=i,who=who,t=t,d=round(len(a)/sr,3)));i+=1
json.dump(L,open(out+'/lines.json','w'));print(out,len(L),'lines',sum(l['d'] for l in L));print([(l['i'],l['d']) for l in L])
