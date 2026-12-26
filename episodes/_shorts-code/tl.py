import json,re,subprocess,glob,os,sys
import numpy as np
from pocketsphinx import Decoder
V={
'mom':[('few0tif7i43r','n',"My mom can find anything.|It's honestly scary.|I looked for my shoes for twenty minutes.|I checked the whole house.|I checked the fridge."),('da9elp8n5xwt','m','"Did you look under your bed?"'),('gyh962j9ys15','n',"Yes! Twice!|She walked in.|Two seconds.|Shoes.|Under the bed.|My brother lost his homework.|Two seconds.|It was in his hand.|Dad lost the car.|The whole car.|Mom didn't even look up."),('ndfjhixmqqh4','m','"You took the bus, honey."'),('43njevaooymc','n',"So I asked her.|\"Mom, how do you do it?\""),('rdrbvjyae61f','m','"When you were three, you got lost at the beach.|It took me four minutes to find you.|I never stopped looking after that."'),('kiu1ap8a5taa','n','"Mom?|Where\'s my jacket?"'),('m3xppj6t3ahw','m','"You\'re wearing it."')],
'dog':[('byxv7tulhmle','n','Day one.|My human is gone.|He said, "Be right back."|That was four hundred years ago.|I looked out the window.|Nothing.|I checked his bed.|Nothing.|I ate his shoe.|Just to remember him.'),('c9owueuobo53','n','The mailman came.|I told him everything.|He ran away.|I have grown old.|I have named the couch.|Her name is Linda.|I am ready to say goodbye.|I am ready to...'),('vnu1tqf3so71','n',"Wait.|The door.|THE DOOR!|HE'S ALIVE!"),('pvihdi5hldjl','h','"Buddy, I took out the trash.|It was two minutes."'),('rme1rct4bk1x','n',"Two minutes.|Four hundred years.|Same thing.|But don't tell him this.|I would wait the whole four hundred.")],
'gran':[('08nql7p3ejy7','n','Round one!|In this corner, one hungry boy!|In that corner... Grandma!'),('s3iix5948qk3','g','"Just a little food."'),('361vivhsddqk','n','Soup!|She opens with soup!|He finishes it!|Oh, big mistake!|An empty plate means MORE!|Round two!|Chicken!|Potatoes!|More potatoes!|He says, "I\'m full!"|Grandma does not know that word!'),('moyzicg2qcd4','n',"Round three!|He hides a potato in the plant!|The plant is full too!|He stands up!|He's at the door!|He's free!|No!|She has a bag!|It's leftovers!"),('9ip4uly7n171','n',"Ladies and gentlemen, he's home.|He opens the bag.|There's a note."),('dr2s83d2q3bq','g','"You looked thin.|I love you."'),('hfx88vflzip4','n',"He's crying.|He's eating.|Grandma wins again.")],
'lie':[('z30oheh1odox','n','In this town, nobody can lie.|If you try, your nose honks.|Like a goose.|So the baker\'s sign just says, "Bread. It\'s okay."|My aunt asked if we liked her new haircut.|Nobody spoke for an hour.|And the mayor\'s big speech was four words long.'),('khdrdog5on4c','y','"I like the hat."'),('mnvk6hq9pqsy','n','I was the new kid.|On my first day, a girl asked me, "Are you okay?"|I said, "I\'m fine."|The whole room went quiet.|I wanted to disappear.|But she didn\'t laugh.|She pulled up a chair and sat down next to me.'),('hv50tj1r5am1','g','"I\'m fine too."'),('6bfi1kc3rph9','n','Best honk I ever heard.')],
'slice':[('sbqudqixjx6f','n','Here, in the wild kitchen, one slice remains.|Three hunters circle it.|The brother.|The sister.|The father.|The brother tries an old trick.'),('0l4aelifper2','b','"Does anybody want this?"'),('ss7mb7axqmds','n','It is a trap.|Say yes, and you are a monster.|The sister smiles.'),('a91c03mrmhi8','s','"No, you have it."'),('0fo8h1v5h0h5','n','She does not mean it.|She has never meant it.|The father pretends to clean the table.|He has never cleaned the table.|And then... darkness.|The light returns.|The slice is gone.|They will blame each other for nine years.'),('gkhs36vdczyw','n','But look closely.|High above the kitchen, one hunter is not hungry anymore.|Nature is beautiful.')],
'shadow':[('wyocspa55j1k','n','In this town, your shadow shows what you really feel.|Our teacher never smiles.|Her shadow is dancing.|The biggest kid in school looks so tough.|His shadow is hugging a teddy bear.|And old Mister Finch yells...'),('t6v70wyzzcm8','f','"Go away!"'),('8w58qruvu98k','n','But his shadow waves at everybody.|My best friend Leo is the funny one.|He makes everybody laugh.|Then one evening the sun went low, and I saw his shadow.|It was sitting all alone, with its head down.'),('99xdpsowl305','n',"I didn't know what to say.|So I didn't say anything.|I just sat next to him.|And on the wall, my shadow put its arm around his.")]}
G={'mom':{'a1':.4,'a4':.3,'b0':.25,'c1':.3,'c2':.4,'c4':.55,'c7':.5,'c10':.25,'d0':.7,'e0':.3,'e1':.6,'f0':.45,'f1':.6,'f2':1.2,'g0':.35,'g1':.5,'h0':.4,'end':1.5},
'dog':{'a0':.35,'a1':.4,'a2':.35,'a3':.45,'a5':.35,'a7':.35,'a8':.35,'a9':.5,'b2':.45,'b3':.35,'b5':.55,'b7':.35,'c0':.35,'c1':.25,'c3':.7,'d1':.6,'e2':.7,'e3':.45,'end':1.7},
'gran':{'a2':.35,'b0':.45,'c4':.45,'c10':.45,'d2':.3,'d5':.4,'d8':.7,'e0':.4,'e1':.35,'e2':.5,'f0':.4,'f1':.8,'g0':.4,'g1':.4,'end':1.5},
'lie':{'a1':.6,'a2':.4,'a3':.45,'a4':.35,'a5':.7,'a6':.4,'b0':.7,'c1':.4,'c2':1.05,'c3':.7,'c4':.4,'c6':.55,'d0':1.2,'end':1.5},
'slice':{'a0':.55,'a1':.35,'a2':.4,'a3':.4,'a4':.5,'a5':.3,'b0':.5,'c1':.5,'c2':.25,'d0':.45,'e1':.45,'e2':.35,'e3':.6,'e4':1.0,'e5':.35,'e6':.55,'e7':.6,'f0':.45,'f1':.6,'end':1.8},
'shadow':{'a0':.5,'a1':.35,'a2':.5,'a3':.3,'a4':.5,'a5':.15,'b0':.45,'c0':.6,'c1':.3,'c2':.6,'c3':.4,'c4':.8,'d0':.45,'d1':.45,'d2':.8,'end':2.4}}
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
