import json,re,subprocess,numpy as np
from pocketsphinx import Decoder
exec(re.search(r'B=\[.*\]\nJ=.*',open('story.py').read())[0])
V='v/bm_fable';d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
def al(i,t):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'{V}/{i}.wav','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    W=t.split();q=[re.sub(r"[^a-z']",'',w.lower()) for w in W];d.set_align_text(' '.join(q));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
    s=[(z.word,z.start_frame/100) for z in d.seg() if not z.word.startswith(('<','['))];assert len(s)==len(q),(i,s);return [[w,z[1]] for w,z in zip(W,s)],len(raw)/32000
w,DJ=al(8,J);i=next(i for i,x in enumerate(w) if x[0]=='And,');from scipy.io import wavfile;sr,a=wavfile.read(f'{V}/8.wav');a=a/32768.;c=w[i+1][1]
# quietest moment between "And," and "there"
lo,hi=int((w[i][1]+.15)*sr),int((c+.06)*sr);e=np.convolve(a[lo:hi]**2,np.ones(480)/480,'same');cut=(lo+int(np.argmin(e)))/sr;print('and',w[i][1],'there',c,'cut',cut,'rms',float(e.min()**.5))
gap=[.40,.40,.45,.45,.60,.55,.45,.50,.75] # before each line 0..7 and before the last
first=[[x,round(t-cut,3)] for x,t in w[i+1:]];t=DJ-cut;L=[dict(k='l0',s=0,e=round(t,3),w=first)]
for n,b in enumerate(B):
    ww,D=al(n,b);t+=gap[n];L.append(dict(k=f'l{n+1}',f=f'{V}/{n}.wav',s=round(t,3),e=round(t+D,3),w=[[x,round(t+y,3)] for x,y in ww]));t+=D
t+=gap[8];T=t+cut;dur=round(T*30)/30;t+=dur-T;L.append(dict(k='l9',f=f'{V}/8.wav',s=round(t,3),e=round(dur,3),w=[[x,round(t+y,3)] for x,y in w[:i+1]]))
json.dump(dict(dur=dur,cut=cut,L=L),open('tl.json','w'));print(dur,dur*30);[print(l['k'],l['s'],l['e'],' '.join(f'{x}@{y}' for x,y in l['w'])) for l in L]
