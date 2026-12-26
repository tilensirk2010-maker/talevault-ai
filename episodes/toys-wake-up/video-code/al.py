import re,json,subprocess,sys
from pocketsphinx import Decoder
exec(open('split.py').read().split('out={}')[0].split('SR=48000')[1])
NUM={'1994.':'nineteen ninety four','1994':'nineteen ninety four','fifty-nine':'fifty nine'}
import numpy as np
res={}
d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
for w,p in(("button's",'B AH T AH N Z'),("fridge",'F R IH JH'),("nina",'N IY N AH')):
    if d.lookup_word(w) is None:d.add_word(w,p)
for k,S in T.items():
    x=subprocess.run(['ffmpeg','-v','error','-i',f'voice/{k}.mp3','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    toks=[];own=[]
    for si,s in enumerate(S):
        for wi,w in enumerate(s.split()):
            q=re.sub(r"[^a-z' ]",'',(NUM.get(w) or w.lower().replace('-',' ')).lower().replace('fifty-nine','fifty nine')).strip("'")
            for y in q.split():
                if d.lookup_word(y) is None:print('OOV',y);continue
                toks.append(y);own.append((si,wi))
    d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(x,full_utt=True);d.end_utt()
    segs=[(re.sub(r'\(\d\)','',z.word),z.start_frame/100,(z.end_frame+1)/100) for z in (d.seg() or []) if not z.word.startswith(('<','['))]
    ok=[z[0] for z in segs]==toks;print(k,'aligned' if ok else 'FAILED',len(segs),len(toks))
    if ok:
        o=[]
        for si,s in enumerate(S):
            W=[]
            for wi,w in enumerate(s.split()):
                q=[z for z,oo in zip(segs,own) if oo==(si,wi)];W.append([w,q[0][1],q[-1][2]])
            o.append(dict(t=s,a=W[0][1],b=W[-1][2],w=W))
        res[k]=o
json.dump(res,open('voice/al.json','w'))
old=json.load(open('voice/seg.json'))
for k in res:
    for u,v in zip(old[k],res[k]):
        if abs(u['a']-v['a'])>.12 or abs(u['b']-v['b'])>.15:print(k,v['t'][:40],'gap-split',u['a'],u['b'],'align',v['a'],v['b'])
