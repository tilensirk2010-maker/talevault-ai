import json,re,subprocess,sys
import os
from pocketsphinx import Decoder
SUB=dict(achoo='ah',bartholomew='barth',um='um')
for n in sys.argv[1:]:
    d0=Decoder(samprate=16000,loglevel='FATAL');t=0;L=[]
    for w_,p in(('achoo','AA CH UW'),('bartholomew','B AA R TH AA L AH M Y UW'),('matchbox','M AE CH B AA K S')):
        pass
    for i,b in enumerate(open(n+'.txt').read().strip().split('\n')):
        h,x=b.split('|');o,g=h.split();f=f'{n}/v/{i:02d}.wav';raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout;D=len(raw)/32000;W=x.split();q=[re.sub(r"[^a-z']",'',w.lower()) for w in W]
        d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
        for w_,p in(('achoo','AA CH UW'),('bartholomew','B AA R TH AA L AH M Y UW'),('matchbox','M AE CH B AA K S'),('ooh','UW'),('shh','SH'),('lustig','L AH S T IH G'),('andr','AA N D R EY'),('poisson','P W AA S AO N'),('bedsheets','B EH D SH IY T S'),('bribe','B R AY B'),('eiffel','AY F AH L')):
            if d.lookup_word(w_) is None:d.add_word(w_,p)
        try:
            d.set_align_text(' '.join(q));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt();s=[z.start_frame/100 for z in d.seg() if not z.word.startswith(('<','[','+'))]
            if len(s)==len(q)-1:s.append(max(s[-1]+.12,min(D-.12-.06*len(q[-1]),s[-1]+.09*len(q[-2]) if len(q)>1 else 0)))
            assert len(s)==len(q)
        except Exception as e:
            print('FALLBACK',n,i,[z.word for z in (d.seg() or [])][:14]);c=[0]
            for w in W[:-1]:c.append(c[-1]+len(w)+1)
            s=[y/(c[-1]+len(W[-1]))*D for y in c]
        t+=float(g);L.append(dict(i=i,o=o,f=f,s=round(t,3),e=round(t+D,3),w=[[w,round(t+y,2)] for w,y in zip(W,s)]));t+=D
    dur=round((t+1.5)*30)/30;json.dump(dict(dur=dur,L=L),open(n+'/tl.json','w'));print(n,dur,' '.join(f"{l['i']}:{l['s']:.1f}" for l in L))
