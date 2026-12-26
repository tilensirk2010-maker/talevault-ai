import json,re,subprocess,glob,os,sys
import numpy as np
from pocketsphinx import Decoder
V={'four':[('diqfboycrj4f','me','Four of us went into this house.|Four of us came out.|That is the problem.|Our car died in the storm.|Dad, Mom, my little brother Sam, and me.|One window was on.|So Dad knocked.|Nobody came.|But the door opened.'),('bq11n72gbf59','me',"Inside, the table was ready.|Five plates.|The soup was still hot.|Then the light went out.|Three.|We ran.|I grabbed Sam's hand,|and I did not let go."),('28vt1zfcc3r2','me','At the gate, Dad counted us again.|Four.|Everybody was here.|Then the window turned on.|And Sam was standing in it.|He was waving.|So whose hand am I holding?'),('kugeif9lp0u6','dad','Everybody count, so I know you are here.|One.'),('pta7ezt0q9wa','mom','Two.'),('f32vjhqnc79w','sam','Four.|Five.')]}
G={'four':{'a0':.3,'a1':.45,'a2':.8,'a3':.35,'a4':.5,'a5':.35,'a6':1.0,'a7':.35,'a8':.7,'b0':.4,'b1':.55,'b2':.55,'b3':.9,'d0':.5,'d1':.75,'e0':.75,'b4':.75,'f0':1.5,'f1':1.0,'b5':.45,'b6':.12,'b7':.7,'c0':.35,'c1':.3,'c2':.8,'c3':.8,'c4':.7,'c5':1.1,'c6':0,'end':2.4}}
ORD='a0 a1 a2 a3 a4 a5 a6 a7 a8 b0 b1 b2 b3 d0 d1 e0 b4 f0 f1 b5 b6 b7 c0 c1 c2 c3 c4 c5 c6'.split()
NUM={}
d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
for w,p in(('honks','HH AA NG K S'),('honk','HH AA NG K'),('leftovers','L EH F T OW V ER Z'),('leo','L IY OW'),('sam','S AE M'),('mailman','M EY L M AE N')):
    if d.lookup_word(w) is None:d.add_word(w,p)
def rms(x,h=160):return np.sqrt([np.mean(x[i:i+h]**2) for i in range(0,len(x)-h,h)])
for name in (sys.argv[1:] or V):
    t=.05;L=[]
    for ci,(f,who,txt) in enumerate(V[name]):
        c=chr(97+ci);S=txt.split('|')
        raw=subprocess.run(['ffmpeg','-v','error','-i',f'v/{f}.mp3','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
        x=np.frombuffer(raw,np.int16).astype(float);r=rms(x);on=r>r.max()*.03
        toks=[];own=[]
        for si,s in enumerate(S):
            for wi,w in enumerate(s.split()):
                q=re.sub(r"[^a-z']",'',w.lower()).strip("'")
                if d.lookup_word(q) is None:print('OOV',q);continue
                toks.append(q);own.append((si,wi))
        d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
        sg=[(re.sub(r'\(\d\)','',z.word),z.start_frame/100,(z.end_frame+1)/100) for z in (d.seg() or []) if not z.word.startswith(('<','['))]
        if [z[0] for z in sg]!=toks:   # fall back: sound islands, split by text length
            print(name,c,'ALIGN FAILED',txt[:40]);a=np.flatnonzero(on)[0]/100;b=(np.flatnonzero(on)[-1]+1)/100;ln=[len(z)+1.5 for z in toks];z=a;sg=[]
            for k_,l in zip(toks,ln):sg.append((k_,z,z+(b-a)*l/sum(ln)));z+=(b-a)*l/sum(ln)
        for si,s in enumerate(S):
            q=[z for z,o in zip(sg,own) if o[0]==si];a,b=q[0][1],q[-1][2];i=int(b*100);nx=min([z[1] for z,o in zip(sg,own) if o[0]==si+1] or [len(x)/16000])
            while i<len(on) and on[i] and i/100<nx-.03:i+=1
            b=max(b,i/100);k=f'{c}{si}';W=[[w,round(t+z[1]-a,3)] for w,z in zip(s.split(),q)]
            L.append(dict(k=k,clip=c,file=f,who=who,a=a,b=b,s=round(t,3),e=round(t+b-a,3),t=s,w=W));t+=b-a+G[name].get(k,.2)
    for k_,a_,b_ in(('d0',0.02,1.56),('d1',1.76,2.0),('f0',0.0,.33),('f1',.49,.85)):
        l=next(l for l in L if l['k']==k_);q=[w for w,_ in l['w']];l['a']=a_;l['b']=b_;l['e']=l['s']+b_-a_;n=[len(w)+1 for w in q];l['w']=[[w,l['s']+(b_-a_)*sum(n[:i])/sum(n)] for i,w in enumerate(q)]
    t=.25;L=[next(l for l in L if l['k']==k) for k in ORD]
    for l in L:
        q=t-l['s'];l['s']=round(l['s']+q,3);l['e']=round(l['e']+q,3);l['w']=[[w,round(x+q,3)] for w,x in l['w']];t=l['e']+G[name][l['k']]
    dur=round(t+G[name]['end'],2);os.makedirs(name,exist_ok=True);json.dump(dict(dur=dur,L=L),open(f'{name}/tl.json','w'))
    print(name,dur,' '.join(f"{l['k']}:{l['s']:.1f}+{l['e']-l['s']:.2f}" for l in L))
