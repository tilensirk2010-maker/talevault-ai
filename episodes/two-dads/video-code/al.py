import json,re,subprocess
from pocketsphinx import Decoder
d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100);T=json.load(open('tl.json'))
for l in T['L']:
    raw=subprocess.run(['ffmpeg','-v','error','-i',l['f'],'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    W=[(re.sub(r"[^a-z']",'',w.lower()),i) for i,p in enumerate(l['p']) for w in p[0].split()];d.set_align_text(' '.join(w for w,_ in W));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt();s=[z.start_frame/100 for z in d.seg() if not z.word.startswith(('<','['))];assert len(s)==len(W)
    n=[]
    for i,p in enumerate(l['p']):n.append([p[0],round(l['s']+(0 if i==0 else s[[k for k,(w,j) in enumerate(W) if j==i][0]]),2)])
    print(l['i'],[(a[0],a[1],b[1]) for a,b in zip(l['p'],n) if abs(a[1]-b[1])>.05]);l['p']=n
json.dump(T,open('tl.json','w'),indent=0)
