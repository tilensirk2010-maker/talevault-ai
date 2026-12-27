import json,re,subprocess,numpy as np
from pocketsphinx import Decoder
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,correlate,resample_poly
def rd(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','s16le','-ac','1','-ar','16000','-'],capture_output=True).stdout,'<i2').astype(float)
u=rd('out/User - Alexander Speech.mp4');m=rd('alexs/mix.wav');n=min(len(u),len(m));
# take our own sound effects out, piece by piece
x=u[:n].copy();c=correlate(u[:n],m[:n],'full',method='fft');lag=int(np.argmax(abs(c[n-1-4000:n-1+4000]))-4000);mm=np.roll(m[:n],lag);B=8000
for i in range(0,n,B):
    a,b=u[i:i+B],mm[i:i+B];g=(a@b)/(b@b+1e3);x[i:i+B]-=np.clip(g,0,2)*b
print('lag',lag,'left after removing effects',round(np.std(x)/np.std(u),2))
x=sosfilt(butter(4,[110,6500],'band',fs=16000,output='sos'),x);x=(x/abs(x).max()*30000).astype('<i2');wavfile.write('subs/v.wav',16000,x)
G=[(0,"But since you all wish to go,"),(2.6,"then all of you"),(4.04,"go."),(5.76,"Go home and tell them that your"),(7.36,"king, Alexander,"),(9.92,"conqueror of the Persians, Medes,"),(12.44,"Bactrians, and Scythians, who now rules"),(15.32,"over the Parthians, Chorasmians,"),(17.52,"and Hyrcanians as far as the Caspian"),(19.92,"Sea,"),(21.32,"who's marched over the mountains of the"),(23.08,"Hindu Kush,"),(24.88,"crossed the Oxus and Tanais rivers,"),(27.84,"even the Indus,"),(29.68,"first to cross it since Dionysus"),(31.72,"himself."),(33.24,"I would have crossed the Hydaspes, too,"),(35.08,"if you hadn't cowered in fear."),(37.76,"Who sailed into the Great Sea from the"),(39.96,"mouth of the Indus,"),(42,"who crossed the desert of Gedrosia,"),(44.16,"where no one had ever led an army,"),(47.52,"who took Carmania"),(49.56,"while my fleet sailed the Persian Gulf."),(53.92,"When you get home,"),(55.96,"you tell them that when you made it back"),(57.96,"to Susa, you abandoned him and went"),(60.48,"home,"),(61.52,"leaving him under the protection of the"),(63.36,"foreigners you'd conquered."),(66.6,"Perhaps this report of yours"),(68.56,"will seem glorious in the eyes of men"),(71.16,"and worthy in the eyes of the gods."),(75.12,"Be gone.")]
d=Decoder(samprate=16000,loglevel='FATAL',beam=1e-120,wbeam=1e-100,pbeam=1e-120)
add=dict(medes='M IY D Z',bactrians='B AE K T R IY AH N Z',scythians='S IH TH IY AH N Z',parthians='P AA R TH IY AH N Z',chorasmians='K ER AE Z M IY AH N Z',hyrcanians='HH ER K EY N IY AH N Z',kush='K UH SH',oxus='AA K S AH S',tanais='T AE N EY IH S',indus='IH N D AH S',dionysus='D AY AH N AY S AH S',hydaspes='HH AY D AE S P IY Z',gedrosia='G EH D R OW ZH AH',carmania='K AA R M EY N IY AH',susa='S UW Z AH',cowered='K AW ER D');add.update({"who's":'HH UW Z',"you'd":'Y UW D'})
W=[(w,re.sub(r"[^a-z']",'',w.lower()),t,i,j) for i,(t,s) in enumerate(G) for j,w in enumerate(s.split())]
for w in {q[1] for q in W}:
    if not d.lookup_word(w):print('add',w);d.add_word(w,add[w],True)
# sections split at real pauses
cut=[0,2,3,10,12,14,16,17,18,20,22,23,24,25,26,28,29,30,33,34]
out=[]
for a,b in zip(cut,cut[1:]):
    t0=max(0,G[a][0]+.05);t1=80;ws=[q for q in W if a<=q[3]<b];raw=x[int(t0*16000):int(t1*16000)].tobytes()
    for EX in(.42,.3,.5,.15,.6,.7,.8,0,1.0,1.3):
      t1=G[b][0]+EX if b<34 else 80;raw=np.concatenate([x[int(t0*16000):int(t1*16000)],(np.random.default_rng(1).standard_normal(6400)*30).astype('<i2')]).tobytes()
      try:
        d.set_align_text(' '.join(q[1] for q in ws));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt();sg=[z for z in d.seg() if not z.word.startswith(('<','[','+'))];assert len(sg)==len(ws),(len(sg),len(ws))
        out+=[[q[0],round(t0+z.start_frame/100,2),round(t0+z.end_frame/100,2),q[3],q[4]] for q,z in zip(ws,sg)]
        break
      except Exception as e:
        EX==9 and print(a,b,repr(e)[:60],[z.word for z in (d.seg() or [])])
        d.end_utt() if 0 else None
    else:print('FAIL',a,b);out+=[[q[0],None,None,q[3],q[4]] for q in ws]
json.dump(out,open('subs/w.json','w'))
for i,(t,s) in enumerate(G):print(t,' '.join(f"{o[0]}@{o[1]}" for o in out if o[3]==i))

E_=np.sqrt(np.convolve(sosfilt(butter(4,[250,3500],'band',fs=16000,output='sos'),x.astype(float))**2,np.ones(480)/480,'same'))[::160];db=20*np.log10(E_/E_.max()+1e-6)
print('pauses (quiet 0.18 s or more):');r=0;L=[]
th=np.percentile(db,50)-9
for i,v in enumerate(db):
    if v<th:r+=1
    else:
        if r>=18:L.append(f"{(i-r)/100:.2f}-{i/100:.2f}")
        r=0
print(' '.join(L));gap=[f"{p[2]}-{q[1]}" for p,q in zip(out,out[1:]) if p[2] and q[1] and q[1]-p[2]>.18];print('gaps between words:',' '.join(gap))
