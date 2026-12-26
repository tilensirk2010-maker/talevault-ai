# every line of the story -> its own sound file, plus a time table
import numpy as np,soundfile as sf,json,re,sys
from kokoro_onnx import Kokoro
OUT='../city/';k=Kokoro('k.onnx','voices.bin')
C={'Leo':('am_michael',.86),'Ana':('af_heart',.95),'Tomas':('bm_lewis',.80),'Them':('af_nicole',.78)}
import hashlib,os
os.makedirs('cache',exist_ok=True)
def say(q,v,sp):
    f='cache/'+hashlib.md5(f'{q}|{v}|{sp}'.encode()).hexdigest()+'.wav'
    if not os.path.exists(f):
        a,sr=k.create(q,voice=v,speed=sp,lang='en-gb' if v[0]=='b' else 'en-us');sf.write(f+'.tmp.wav',a,sr);os.replace(f+'.tmp.wav',f)
    return sf.read(f,dtype='float32')
gap=json.load(open('gaps.json'));L=[];t=1.2;sec=''
rows=[l.strip() for l in open('/home/user/talevault-ai/episodes/who-turns-on-the-lights/story.txt') if l.strip()]
i=0
for r in rows:
    if r[0]=='[':sec=r[1:-1];t+=gap['section'] if L else 0;continue
    who,tx=r.split(': ',1);v,sp=C[who];parts=[]
    chunk=re.split(r'(?<=[.!?]) +',tx) if who!='Leo' or re.search(r'Hers|No birds|One by one|Then the next|Every lamp',tx) else [tx]
    for q in chunk:
        a,sr=say(q,v,sp);n=np.flatnonzero(abs(a)>.012*abs(a).max());a=a[max(0,n[0]-240):n[-1]+1200];parts.append(a)
        if q is not chunk[-1]:parts.append(np.zeros(int(sr*(.62 if who=='Them' else .42)),np.float32))
    pp=None
    if len(chunk)>1:
        c=np.cumsum([0]+[len(x) for x in parts])/sr;pp=[[round(t+c[2*j],2),round(t+c[2*j+1],2),chunk[j]] for j in range(len(chunk))]
    a=np.concatenate(parts);f='v/%03d.wav'%i;sf.write(OUT+f,a,sr);d=len(a)/sr
    L.append(dict(i=i,who=who,t=tx,sec=sec,f=f,s=round(t,3),e=round(t+d,3),**({'p':pp} if pp else {})));t+=d+gap.get(str(i),gap['line']);i+=1
json.dump(dict(dur=round(t+gap['end'],2),L=L),open(OUT+'tl.json','w'),indent=0)
for l in L:0 and print(l['i'],l['who'],round(l['s'],1),round(l['e']-l['s'],1),l['t'][:60])
print('TOTAL',t)
