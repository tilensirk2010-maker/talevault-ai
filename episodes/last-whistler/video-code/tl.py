import json,re,subprocess,numpy as np
from pocketsphinx import Decoder
from voice import B;V='v/nova';d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
G=[.10,1.1,.45,.5,.95,1.15,1.5,.5,1.5,.7,.35,.8,.5,.5,2.1,.5,1.9,1.7,.45,2.0,1.6,3.1];t=0;L=[]
for i,b in enumerate(B):
    o=b.startswith('G:');b=b[2:] if o else b;f=f'{V}/{i:02d}.wav';raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout;D=len(raw)/32000
    W=b.split();q=[re.sub(r"[^a-z']",'',w.lower()) for w in W];q=['solo' if w=='olo' else w for w in q]
    try:
        d.set_align_text(' '.join(q));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt();s=[z.start_frame/100 for z in d.seg() if not z.word.startswith(('<','['))];assert len(s)==len(q)
    except Exception as e:
        print('fallback',i,e);c=np.cumsum([0]+[len(w)+1 for w in W[:-1]]);s=list(c/(c[-1]+len(W[-1]))*D)
    t+=G[i];L.append(dict(i=i,o=o,f=f,s=round(t,3),e=round(t+D,3),w=[[w,round(t+x,2)] for w,x in zip(W,s)]));t+=D
dur=round((t+2.4)*30)/30;json.dump(dict(dur=dur,L=L),open('tl.json','w'));print(dur)
for l in L:print(l['i'],l['s'],l['e'],' '.join(w+'@'+str(x) for w,x in l['w'][::3]))
