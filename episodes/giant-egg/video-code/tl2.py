# wavs + lines.json -> tl.json with a time for every word : tl2.py name voicedir default_gap end key=gap...
import sys,json,re,os,subprocess,numpy as np
from pocketsphinx import Decoder
nm,vd,g0,end,*gs=sys.argv[1:];G={a.split('=')[0]:float(a.split('=')[1]) for a in gs};LL=json.load(open(vd+'/lines.json'));d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
for w,p in(('humpty','HH AH M P T IY'),('scrambled','S K R AE M B AH L D'),('wobbles','W AA B AH L Z'),('knitted','N IH T IH D')):
    if d.lookup_word(w) is None:d.add_word(w,p)
t=.15;L=[]
for l in LL:
    f=f"{vd}/{l['i']:02d}.wav";raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout;W=l['t'].split();q=[re.sub(r"[^a-z']",'',w.lower()) for w in W];D=len(raw)/32000
    oov=[w for w in q if d.lookup_word(w) is None];sg=[]
    if not oov:
        d.set_align_text(' '.join(q));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt();sg=[(re.sub(r'\(\d\)','',z.word),z.start_frame/100) for z in (d.seg() or []) if not z.word.startswith(('<','['))]
    if [z[0] for z in sg]!=q:
        print('split by length:',l['i'],oov);n=[len(z)+1.5 for z in q];c=np.cumsum([0]+n[:-1])/sum(n)*D;sg=list(zip(q,c))
    k=f"l{l['i']:02d}";L.append(dict(k=k,clip=k,file=f,who=l['who'],s=round(t,3),e=round(t+D,3),t=l['t'],w=[[w,round(t+z[1],3)] for w,z in zip(W,sg)]));t+=D+G.get(k,float(g0))
dur=round(L[-1]['e']+float(end),2);os.makedirs(nm,exist_ok=True);json.dump(dict(dur=dur,L=L),open(nm+'/tl.json','w'));print(nm,dur);print(' '.join(f"{l['k']}:{l['s']:.1f}" for l in L))
