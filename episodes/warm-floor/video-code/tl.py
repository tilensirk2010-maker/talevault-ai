import json,re,subprocess,sys,numpy as np
from pocketsphinx import Decoder
from lines import F
G=dict(cake=[.15,.35,.5,.45,.45,.5,.12,.45,.15,.5,.12,.5,.6,3.0,.5,.55,.6,.65,.4,.9,.55,1.0],
lift=[.2,.35,.5,.6,.45,.6,.45,.55,.5,.35,.45,.5,.5,.9,.5,.4,.35,.9,1.0,1.0,.5,.8,.35,.12,.7,.9],
heat=[.15,.35,.35,.4,.35,.35,.45,.35,.5,.4,.45,.45,.5,.45,.45,.45,.4,.5,.5,.55],
bro=[.12,.4,.35,.12,.2,.35,.5,.6,.35,.35,.3,.45,.35,.5,.55,.45,1.1,.9])
END=dict(heat=1.6,cake=2.2,lift=2.2,bro=2.2)
for n in sys.argv[1:]:
    B=[b.split(':',1) for b in F[n]['l'].split('\n')];assert len(B)==len(G[n]),(len(B),len(G[n]));d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100);t=0;L=[]
    for i,(o,b) in enumerate(B):
        f=f'{n}/v/{i:02d}.wav';raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout;D=len(raw)/32000
        W=b.split();q=[re.sub(r"[^a-z']",'',w.lower()) for w in W]
        try:
            d.set_align_text(' '.join(q));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt();s=[z.start_frame/100 for z in d.seg() if not z.word.startswith(('<','['))];assert len(s)==len(q)
        except Exception as e:
            print('fallback',n,i,repr(e)[:80]);c=np.cumsum([0]+[len(w)+1 for w in W[:-1]]);s=list(c/(c[-1]+len(W[-1]))*D)
        t+=G[n][i];L.append(dict(i=i,o=o,f=f,s=round(t,3),e=round(t+D,3),w=[[w,round(t+x,2)] for w,x in zip(W,s)]));t+=D
    dur=round((t+END[n])*30)/30;json.dump(dict(dur=dur,L=L),open(n+'/tl.json','w'));print(n,dur,round(dur*30))
    for l in L:print(l['i'],l['o'],l['s'],l['e'],' '.join(w+'@'+str(x) for w,x in l['w'][::4]))
