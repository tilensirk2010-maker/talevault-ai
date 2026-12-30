import json,re,sys,numpy as np,soundfile as sf
from math import gcd
from scipy.signal import resample_poly
from pocketsphinx import Decoder
W={}
def words(i,t,a,sr):
    raw=t.split();cl=[re.sub(r"[^a-z']",'',w.lower()) for w in raw];D=len(a)/sr
    # fallback : letters
    n=np.cumsum([0]+[len(w)+2+(5 if w[-1] in'.!?' else 2 if w[-1]==',' else 0) for w in raw]);fb=[D*x/n[-1] for x in n[:-1]]
    try:
        x=resample_poly(a,16000,sr);x=(x/abs(x).max()*20000).astype(np.int16)
        d=Decoder(samprate=16000,bestpath=False)
        for w in set(cl):
            if w and d.lookup_word(w) is None:d.add_word(w,{'mia':'M IY AH','theo':'TH IY OW','creepy':'K R IY P IY','liquorice':'L IH K ER IH SH','pyjamas':'P AH JH AA M AH Z','mum':'M AH M','ugh':'AH G','ps':'P IY EH S'}.get(w,'AH'),True)
        d.set_align_text(' '.join(c for c in cl if c));d.start_utt();d.process_raw(x.tobytes(),full_utt=True);d.end_utt()
        sg=[s for s in d.seg() if not s.word.startswith('<') and not s.word.startswith('[')and s.word!='(NULL)'];sg=[s for s in sg if s.word not in('<sil>','<s>','</s>')]
        if len(sg)==len(cl):return [round(s.start_frame/100,2) for s in sg],1
    except Exception as e:pass
    return [round(x,2) for x in fb],0
for V in ['']:
    t=.12;L=[];bad=0;sec=''
    for l in open(f'story{V}.txt'):
        l=l.rstrip('\n')
        if not l:continue
        if l[0]=='#':sec=l[1:];continue
        h,tx=l.split('|');w,i,g=h.split();a,sr=sf.read(f'v/{i}.wav')
        if i not in W:W[i]=words(i,tx,a,sr)
        ws,ok=W[i];bad+=1-ok
        n=sr//24;m=np.array([np.sqrt((a[k:k+n]**2).mean()) for k in range(0,len(a),n)]);m/=np.percentile(m,92)
        L.append(dict(i=i,w=w,t=tx,s=round(t,3),e=round(t+len(a)/sr,3),g=float(g),sec=sec,ws=ws,m=[round(float(min(1,max(0,v-.12)*1.15)),2) for v in m]))
        t+=len(a)/sr+float(g)+.1
    json.dump(dict(dur=round(-(-t*30//1)/30,4),L=L),open(f'tl{V}.json','w'));print(V,round(t,1),len(L),'not aligned',bad)
