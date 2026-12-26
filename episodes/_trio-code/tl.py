import json,re,subprocess,glob,os,sys
import numpy as np
from pocketsphinx import Decoder
V={'giant': [('ca65if3h8hca', 'n', 'In this town, we live on the back of a sleeping giant.|And nobody is allowed to be loud.|You see, if he wakes up, he stands up.|And if he stands up, we all fall off.|So our dogs wear slippers.|Our school bell is a man who waves.|And at birthdays, we clap with one finger.'), ('x06ytt5l3y8v', 'n', 'But my name is Milo, and I was born loud.|I sneeze like a truck.|So they built my house on his elbow, far away from his ear.|Then came the quietest morning in three hundred years.|No dogs. No steps. Not even me.|And the giant opened one eye.'), ('0tqfpp5ekchf', 'n', 'It was bigger than our church.|The ground tipped.|The bakery slid past my window.|The mayor screamed, very quietly.|Then everybody looked at me.|But I didn\'t make a sound.|I ran to the oldest stone in town.|Our only rule is written there: "Or he will wake up."|But the top was covered in moss.|I wiped it off.'), ('6akm2ebdl09w', 'n', '"Never stop singing, or he will wake up."|Nobody knew a song.|So I opened my mouth.|I was loud.|I was terrible.|The big eye looked at me.|And slowly, it closed.|Now everybody in this town sings.|And I am the school bell.')], 'storm': [('t12q64p8d5pp', 'n', "In this town, five thousand people pretend to be one thunderstorm.|Because dragons are afraid of thunder.|You see, we live on a giant wooden cloud.|A thousand people pour the rain.|The mirror team makes the lightning.|My grandma is the wind.|She is very good at it.|But my name is Juna, and I had the biggest job.|I carried the thunder.|It's a drum, as big as a house.|And there is only one."), ('pbfrfnehgvxk', 'n', 'Then one night, the dragons came closer than ever.|I ran.|I slipped.|And I dropped the thunder.|It rolled off the cloud.|It fell for a long time.|And it hit the biggest dragon right on the nose.|Everything stopped.|The rain stopped.|Grandma stopped.|And the dragon said...'), ('q84gzmzikijt', 'd', "Ow.|Please don't hurt us.|We only pretend to be dragons, to keep the thunderstorm away.|No."), ('8mdhrylx3d4r', 'n', 'Dragons don\'t say "ow."|Then his head fell off.|Inside was a man with a bicycle.|Behind him were five thousand people.|So there was no dragon.|And there was no storm.|We laughed until morning.|Then the sky went dark, and something very big roared.|I looked at him.|He looked at me.|"Is that you?"')], 'snow': [('993kk4e9air5', 'n', 'In this town, everybody lives inside one snowman.|And every year, summer comes one day earlier.|You see, the rich people live in his head, behind the button eyes.|The carrot is a hotel.|We live in his left foot, and it drips.|Hot soup is against the law.|And if you want to say "I love you," you say it from far away, because hugs are warm.'), ('sggcl3xyc5o9', 'n', 'I\'m Ella. My little brother is Pip.|He asks questions nobody wants to hear.|Like, "What happens when summer comes first?"|This year, it did.|We tried umbrellas.|We tried nine hundred fans.|The left arm fell off on Monday.|On Tuesday, the hotel fell out of his face.|On Wednesday, Mom opened the door and said, "Take your coat."'), ('9o4nl6jfsvxq', 'n', 'We stood on the hill, all of us, and watched him get smaller.|Then there was only a hat, a carrot, and two buttons in the grass.|Everybody cried.|Except Pip.|He picked up the carrot and said, "Okay. So we wait."|The first snow came at night.|Nobody called us.|We all just went outside.|Nine hundred people, one handful each.|And for the first time, we could hug.|By morning, he was back.|And this time, we made him a friend.')]}
G={'giant':{'a1':.35,'a3':.3,'a5':.3,'a6':.45,'b0':.3,'b1':.7,'b2':.35,'b3':.45,'b4':.75,'b5':1.0,'c0':.3,'c3':.45,'c4':.35,'c5':.4,'c7':.3,'c8':.25,'c9':.35,'d0':.6,'d1':.35,'d2':.3,'d3':.55,'d4':.45,'d5':.5,'d6':.6,'d7':.35,'end':1.9},'storm':{'end':1.5},'snow':{'a0':.35,'a1':.45,'a2':.3,'a3':.3,'a4':.4,'a5':.45,'a6':.55,'b0':.25,'b1':.25,'b2':.75,'b3':.7,'b4':.25,'b5':.35,'b6':.4,'b7':.4,'b8':.65,'c0':.5,'c1':.6,'c2':.4,'c3':.4,'c4':.8,'c5':.4,'c6':.3,'c7':.3,'c8':.45,'c9':.8,'c10':.45,'end':2.4}}
if len(os.listdir('v'))<11:
    s=''.join(open(f).read() for f in glob.glob('/root/.claude/projects/-home-user-talevault-ai/ca883119*.jsonl'))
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
