import json,re,subprocess,glob,os,sys
import numpy as np
from pocketsphinx import Decoder
V={'house':[('0g6dnqknrw2w','n','This is a scary story.|And this is how it started.|Step one, details.|Windows, a fence, dead trees.|Step two, textures.|Old wood.|Rust.|Nobody painted this for years.'),('34o7ai9gzvuu','n','Step three, rain.|Now the ground is a mirror.|Step four, light.|One window turns on.|But nobody lives there.'),('whl248fmzq6b','n','Step five, fog.|Wait.|Who is that?|Step six, movie colors.|And the shadow is gone.'),('hvtr9ncy2x1b','n','I made the house.|I made the rain.|I never made the shadow.|So I went back to the first version.|It was already there.')]}
G={'house':{'a0':.3,'a1':.4,'a2':.1,'a3':.35,'a4':.1,'a5':.12,'a6':.12,'a7':.35,'b0':.1,'b1':.35,'b2':.25,'b3':.25,'b4':.4,'c0':.45,'c1':.4,'c2':.6,'c3':.25,'c4':.65,'d0':.2,'d1':.25,'d2':.45,'d3':.35,'end':1.3}}
if not os.path.exists('v'):
    os.mkdir('v');s=''.join(open(f).read() for f in glob.glob('/root/.claude/projects/-home-user-talevault-ai/ca883119*.jsonl'))
    u=set(re.findall(r'https://temp\.[^"\\ ]+?/files/\w+\.mp3\?[^"\\ ]+',s))
    for v in V.values():
        for i,_,_ in v:
            x=[y for y in u if i in y][0];r=subprocess.run(['curl','-sSf','-m','30','-o',f'v/{i}.mp3',x]).returncode
            if r:print('DL',i,r)
NUM={}
d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
for w,p in(('honks','HH AA NG K S'),('honk','HH AA NG K'),('leftovers','L EH F T OW V ER Z'),('leo','L IY OW'),('mailman','M EY L M AE N')):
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
    dur=round(t+G[name]['end']-.2,2);os.makedirs(name,exist_ok=True);json.dump(dict(dur=dur,L=L),open(f'{name}/tl.json','w'))
    print(name,dur,' '.join(f"{l['k']}:{l['s']:.1f}+{l['e']-l['s']:.2f}" for l in L))
