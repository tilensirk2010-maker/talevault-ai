import json,re,subprocess,sys,numpy as np
from pocketsphinx import Decoder
from lines import F
GP=dict(rex={0:.75,1:.55,2:.2,3:.6,4:.75,5:.65,6:.65,7:.6,8:.75,9:1.0,10:1.1,11:1.2,12:1.15,13:2.6,14:.8})
GG=lambda n,k:[.06]+[.32]*(k-1)
EN=dict(rex=2.0)
for n in sys.argv[1:]:
    B=[b.split(':',1) for b in F[n].split('\n')];G={n:GG(n,len(B))};[G[n].__setitem__(k,v) for k,v in GP[n].items()];d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100);t=0;L=[]
    for i,(o,b) in enumerate(B):
        f=f'{n}/v/{i:02d}.wav';raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout;D=len(raw)/32000
        W=b.split();q=[dict(ember='member',haaland='holland',erling='sterling',ryu='you',edna='edna',federer='federal',wimbledon='wimbledon',nadal='medal',cristiano='christian',ronaldo='ronald',aristotle='bottle',genghis='gang',khan='con',djokovic='jock',doncic='donkey',ljubljana='liana',jebe='jet',messi='messy',euroleague='euro',mongolia='mongolian',cleopatra='cleo').get(z,z) for z in (re.sub(r"[^a-z']",'',w.lower()) for w in W)]
        try:
            d.set_align_text(' '.join(q));d.start_utt();d.process_raw(raw+(np.random.default_rng(1).normal(0,30,6400)).astype('<i2').tobytes(),full_utt=True);d.end_utt();s=[z.start_frame/100 for z in d.seg() if not z.word.startswith(('<','['))];assert len(s)==len(q)
        except Exception as e:
            print([z for z in q if d.lookup_word(z) is None]);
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
    dur=round((t+EN[n])*30)/30;json.dump(dict(dur=dur,L=L),open(n+'/tl.json','w'));print(n,dur,round(dur*30))
    for l in L:print(l['i'],l['o'],l['s'],l['e'],' '.join(w+'@'+str(x) for w,x in l['w'][::4]))
