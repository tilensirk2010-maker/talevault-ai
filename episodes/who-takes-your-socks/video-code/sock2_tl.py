import json,re,subprocess
from pocketsphinx import Decoder
O=json.load(open('../two/sock/tl.json'));NL=["I put two socks in the washing machine. One came out.","So tonight, I left a camera inside. At two in the morning, somebody turned on the light."]
t=0;L=[]
for i,(b,g) in enumerate(zip(NL,(.1,.4))):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'sock2/v/{i:02d}.wav','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout;D=len(raw)/32000;W=b.split()
    d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100);d.set_align_text(' '.join(re.sub(r"[^a-z']",'',w.lower()) for w in W));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
    s=[z.start_frame/100 for z in d.seg() if not z.word.startswith(('<','['))];assert len(s)==len(W)
    t+=g;L.append(dict(i=i,o='N',f=f'sock2/v/{i:02d}.wav',s=round(t,3),e=round(t+D,3),w=[[w,round(t+x,2)] for w,x in zip(W,s)]));t+=D
sh=round((t+.6-O['L'][2]['s'])*30)
for l in O['L'][2:]:
    L.append(dict(i=l['i'],o='N',f=l['f'],s=round(l['s']+sh/30,3),e=round(l['e']+sh/30,3),w=[[w,round(x+sh/30,3)] for w,x in l['w']]))
json.dump(dict(dur=O['dur']+sh/30,L=L,shift=sh,new=140+sh),open('sock2/tl.json','w'));print('shift frames',sh,'new frames',140+sh,'dur',O['dur']+sh/30);print(L[0]['w'],L[0]['e'],L[1]['w'],L[1]['e'],L[2]['s'])
