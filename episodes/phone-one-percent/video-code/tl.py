import json,re,subprocess,sys,numpy as np
from pocketsphinx import Decoder
from lines import F
G=dict(phone=[.12,.3,.3,.3,.3,.35,.35,.3,.45,.4,.35,.4,.75,.75,1.35,.55,.6,.5,.75],frig2=[.15,.3,.35,.35,.35,.35,.35,.45,.35,.45,.35,.45,.35,.4,.4,.45,.55,.35,.55,.5],quote=[.2,.35,2.1,.35,.35,.5,.35,.4,.7,.5,.8,1.5,.45,.7,.6,.9],boat=[.15,.3,.4,.12,.4,.12,.4,.12,.4,.15,.35,.7,1.15,.55,.2,.6,.3,.4,.5,1.5],
alex=[.35,.45,.55,.6,.55,.6,.3,.7,.65,.5,.7,.8,.35,.8,.9,1.1],
born=[.15,.3,.45,.4,.4,.4,.4,.45,.4,.55],
space=[.5,.7,.9,1.0,.6,.55,1.0,6.6,1.6,1.7],
cake=[.15,.35,.5,.45,.45,.5,.12,.45,.15,.5,.12,.5,.6,3.0,.5,.55,.6,.65,.4,.9,.55,1.0],
lift=[.2,.35,.5,.6,.45,.6,.45,.55,.5,.35,.45,.5,.5,.9,.5,.4,.35,.9,1.0,1.0,.5,.8,.35,.12,.7,.9],
huss=[.12,.18,.12,.15,.15,.4,.12,.25,.5,.5,.35,.1,.2,.55,.5,.35,.35,.6,.35,.15,.25,.75,.35,.55,.6],
fridge=[.15,.35,.45,.45,.35,.4,.5,.35,.4,.4,.45,.35,.4,.55,.35,.5,.55],
rocket=[.15,.4,.5,.45,.35,.5,.35,.45,.45,.35,.35,.35,.45,.35,.6,.35,.35,.45,.6,.55],
heat=[.15,.35,.35,.4,.35,.35,.45,.35,.5,.4,.45,.45,.5,.45,.45,.45,.4,.5,.5,.55],
bro=[.12,.4,.35,.12,.2,.35,.5,.6,.35,.35,.3,.45,.35,.5,.55,.45,1.1,.9])
END=dict(phone=1.7,frig2=1.7,quote=2.3,boat=1.6,alex=2.0,born=1.7,space=2.6,huss=1.5,fridge=1.6,rocket=1.6,heat=1.6,cake=2.2,lift=2.2,bro=2.2)
for n in sys.argv[1:]:
    B=[b.split(':',1) for b in F[n]['l'].split('\n')];assert len(B)==len(G[n]),(len(B),len(G[n]));d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100);t=0;L=[]
    for i,(o,b) in enumerate(B):
        f=f'{n}/v/{i:02d}.wav';raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout;D=len(raw)/32000
        W=b.split();q=[dict(huss='fuss',husses='fusses').get(z,z) for z in (re.sub(r"[^a-z']",'',w.lower()) for w in W)]
        try:
            d.set_align_text(' '.join(q));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt();s=[z.start_frame/100 for z in d.seg() if not z.word.startswith(('<','['))];assert len(s)==len(q)
        except Exception as e:
            print('fallback',n,i,repr(e)[:80]);c=np.cumsum([0]+[len(w)+1 for w in W[:-1]]);s=list(c/(c[-1]+len(W[-1]))*D)
            sn=[];cur=[]
            for w in W:
                cur.append(w)
                if w[-1] in '.!?':sn.append(cur);cur=[]
            if cur:sn.append(cur)
            x=np.abs(np.frombuffer(raw,'<i2').astype(float));v=np.convolve(x,np.ones(480)/480,'same');lo=v<v.max()*.05;g=[];a=None
            for z,b_ in enumerate(lo):
                if b_ and a is None:a=z
                if not b_ and a is not None:g.append((z-a,a,z));a=None
            g=sorted(sorted([y for y in g if y[1]>800])[-(len(sn)-1):],key=lambda y:y[1]) if len(sn)>1 else []
            if len(g)==len(sn)-1:
                st=[0]+[y[2]/16000 for y in g];en=[y[1]/16000 for y in g]+[D];s=[]
                for S_,a_,b_ in zip(sn,st,en):
                    c=np.cumsum([0]+[len(w)+1 for w in S_[:-1]]);s+=list(a_+c/(c[-1]+len(S_[-1]))*(b_-a_))
            if all('uss' in w for w in W):s=[j*(D-.2)/len(W) for j in range(len(W))]
        t+=G[n][i];L.append(dict(i=i,o=o,f=f,s=round(t,3),e=round(t+D,3),w=[[w,round(t+x,2)] for w,x in zip(W,s)]));t+=D
    dur=round((t+END[n])*30)/30;json.dump(dict(dur=dur,L=L),open(n+'/tl.json','w'));print(n,dur,round(dur*30))
    for l in L:print(l['i'],l['o'],l['s'],l['e'],' '.join(w+'@'+str(x) for w,x in l['w'][::4]))
