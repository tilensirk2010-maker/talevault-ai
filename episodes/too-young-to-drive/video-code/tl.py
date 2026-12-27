import json,re,subprocess
from pocketsphinx import Decoder
B=re.search(r'B="""(.*?)"""',open('voice.py').read(),re.S)[1].split('\n');V='v/george';d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
assert 1;G=[.08,.4,.35,.35,.4,.4,.3,.5,.3,.55,.4,.5,.4,.35,.4,.45,.35,.3,.6,.3,.5,.3,.45,.6];t=0;L=[]
FX={'verstappen':'fair stop pen','gokart':'go cart','kart':'cart'}
for i,b in enumerate(B):
    f=f'{V}/{i:02d}.wav';raw=subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout;D=len(raw)/32000
    W=[(x,j) for j,w in enumerate(b.split()) for x in FX.get(re.sub('[^a-z]','',w.lower()),re.sub(r"[^a-z' ]",'',w.lower().replace('-',' '))).split()]
    miss=[w for w,_ in W if d.lookup_word(w) is None]
    if miss:print('MISSING',i,miss)
    def al(raw,ws):
        for pad in(0,3200,8000,16000):
            d.set_align_text(' '.join(ws));d.start_utt();d.process_raw(bytes(pad)+raw+bytes(pad),full_utt=True);d.end_utt();s=[z.start_frame/100-pad/32000 for z in d.seg() if not z.word.startswith(('<','['))]
            if len(s)==len(ws):return s
        print('no align',ws,len(s))
    s=al(raw,[w for w,_ in W])
    if s is None:
        c=[0]
        for w,_ in W[:-1]:c.append(c[-1]+len(w)+1)
        s=[x/(c[-1]+len(W[-1][0]))*D for x in c]
    0 and d.set_align_text(' '.join(w for w,_ in W))
    s=[s[[k for k,(w,q) in enumerate(W) if q==j][0]] for j in range(len(b.split()))];s[0]=0
    t+=G[i];L.append(dict(i=i,f=f,s=round(t,3),e=round(t+D,3),w=[[w,round(t+x,2)] for w,x in zip(b.split(),s)]));t+=D
dur=round((t+1.7)*30)/30;json.dump(dict(dur=dur,L=L),open('tl.json','w'));print(dur)
for l in L:print(l['i'],l['s'],l['e'],' '.join(w+'@'+str(x) for w,x in l['w'][::2]))
