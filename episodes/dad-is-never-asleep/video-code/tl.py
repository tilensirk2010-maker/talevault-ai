import json,re,subprocess,numpy as np
from pocketsphinx import Decoder
T={'p':["My dad has never been asleep.","Ask him.","His eyes are closed.","His mouth is open.","He is snoring so loud that the cat moved out."],
'q':["But touch the remote, and he says...","It was a cooking show.","In Spanish.","We don't speak Spanish.","Last year, fireworks went off right outside our window.","He didn't move.","My cousin put eleven crackers on his face.","He didn't move."],
's':["Then one night, I had a bad dream.","I didn't yell.","I just whispered.","\"Dad?\""],
'u':["He was at my door before I finished the word.","One sock on.","Holding a broom."],
'v':["I said, \"I thought you were asleep.\"","He sat down on the floor next to my bed, and he closed his eyes."],
'da':["\"I was watching that!\""],'db':["\"I'm here!","What is it?\""],'dc':["\"Me?","Never.\""]}
seq=['p0','p1','p2','p3','p4','q0','da0','q1','q2','q3','q4','q5','q6','q7','s0','s1','s2','s3','u0','u1','u2','db0','db1','v0','v1','dc0','dc1']
gap={'p0':.3,'p1':.45,'p2':.2,'p3':.25,'p4':.5,'q0':.12,'da0':.5,'q1':.25,'q2':.35,'q3':.5,'q4':.35,'q5':.55,'q6':.4,'q7':.75,'s0':.35,'s1':.25,'s2':.45,'s3':.35,'u0':.35,'u1':.25,'u2':.45,'db0':.2,'db1':.6,'v0':.5,'v1':.6,'dc0':.65}
d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100);A={}
for k,S in T.items():
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'voice/{k}.mp3','-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(float);h=160;r=np.sqrt([np.mean(x[i:i+h]**2) for i in range(0,len(x)-h,h)]);on=r>r.max()*.03
    toks=[];own=[]
    for si,s in enumerate(S):
        for wi,w in enumerate(s.split()):
            q=re.sub(r"[^a-z']",'',w.lower()).strip("'")
            if d.lookup_word(q) is None:print('OOV',q)
            toks.append(q);own.append((si,wi))
    d.set_align_text(' '.join(toks));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
    sg=[(re.sub(r'\(\d\)','',z.word),z.start_frame/100,(z.end_frame+1)/100) for z in (d.seg() or []) if not z.word.startswith(('<','['))]
    ok=[z[0] for z in sg]==toks;print(k,ok,round(len(x)/16000,2))
    if k=='s' and not ok:   # whispered word breaks the aligner: use the measured pauses
        P=[[(0.0,.73,3),(1.31,2.25,5)],[(3.22,3.95,3)],[(4.71,5.52,3)],[(6.79,7.14,1)]];A[k]=[]
        for S1,pp in zip(S,P):
            w=S1.split();W=[];i=0
            for a,b,n in pp:
                ws=w[i:i+n];ln=[len(z)+1.6 for z in ws];z=a
                for x1,l in zip(ws,ln):W.append([x1,z]);z+=(b-a)*l/sum(ln)
                i+=n
            assert i==len(w),(S1,i);A[k].append(dict(a=max(0,pp[0][0]-.02),b=pp[-1][1]+.03,w=W,t=S1))
        continue
    A[k]=[]
    for si,s in enumerate(S):
        q=[z for z,o in zip(sg,own) if o[0]==si];a,b=q[0][1],q[-1][2]
        i=int(b*100)                       # stretch to the real end of the sound
        nx=min([z[1] for z,o in zip(sg,own) if o[0]==si+1] or [len(x)/16000])
        while i<len(on) and on[i] and i/100<nx-.03:i+=1
        A[k].append(dict(a=a,b=max(b,i/100),w=[[w,z[1]] for w,z in zip(s.split(),q)],t=s))
t=.05;L=[]
for k in seq:
    c,i=re.match(r'(\D+)(\d)',k).groups();s=A[c][int(i)];D=s['b']-s['a']
    L.append(dict(k=k,clip=c,a=s['a'],b=s['b'],s=round(t,3),e=round(t+D,3),t=s['t'],w=[[w,round(t+q-s['a'],3)] for w,q in s['w']]));t+=D+gap.get(k,.2)
print([(l['k'],l['s'],round(l['e']-l['s'],2)) for l in L]);json.dump(dict(dur=round(t+1.6,2),L=L),open('web/tl.json','w'));print('dur',t+1.6)
