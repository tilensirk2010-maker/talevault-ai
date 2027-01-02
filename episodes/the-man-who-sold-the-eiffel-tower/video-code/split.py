import subprocess,re,numpy as np
from pocketsphinx import Decoder
T=[["This man just sold the Eiffel Tower.","It is not his.","So the story goes.","Paris, 1925.","Victor Lustig opens a newspaper."],
["The tower is old, and keeping it costs a fortune.","Most people read that and think: how sad.","Victor reads it and thinks: how much?"],
["He needs three things.","A fancy hotel.","Fake government paper.","And a very serious face."],
["He invites men who buy old metal.","Gentlemen. The tower is coming down.","Seven thousand tons of iron. For sale.","But shh... It's a secret.","Of course it's a secret.","The tower doesn't know yet either."],
["One buyer is named André Poisson.","In French, that means fish.","And the fish smells something.","Why the secret?","Why the hurry?"],
["One more question, and Victor goes to prison.","So he does something crazy.","He asks for a bribe."],
["And the fish... relaxes.","Ah! He wants a bribe?","Then he really IS from the government.","He pays."],
["Victor takes a train to Austria, and waits for the police.","Nobody comes.","The fish is too ashamed to tell anyone."],
["So Victor goes back, and tries to sell it again!","But this buyer is not a fish.","Victor has to run."],
["Ten years later, New York.","They catch him for printing fake money.","He ties bedsheets together, and climbs out of the jail window.","People stop and stare."],
["So he takes out a rag, and cleans the windows.","All the way down.","Four weeks later, they had him again."],
["But here is the strange part.","We looked for proof that he ever sold the tower.","The oldest telling we found is a book from 1961.","He was already dead."],
["So who told this story first?","Maybe... Victor.","Maybe he never sold the tower.","Maybe he only sold the story.","And you just bought it.","True, or trick? One word."]]
SP=1.07;R=16000;n=0
def q(l):return [re.sub(r"[^a-zé']",'',w) for w in l.lower().replace('1925','nineteen twenty five').replace('1961','nineteen sixty one').split()]
for c,ls in enumerate(T):
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'G/mp/{c:02d}.mp3','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    a=np.frombuffer(raw,'i2')/32768;e=np.sqrt(np.convolve(a*a,np.ones(480)/480,'same'))[::160];on=e>.006
    P=[];i=0
    while i<len(on):
        if not on[i]:
            j=i
            while j<len(on) and not on[j]:j+=1
            if i>5 and j<len(on):P.append((j-i,i,j))
            i=j
        i+=1
    ch=[len(re.sub('[^a-z0-9]','',l.lower()))+(10 if '19' in l else 0) for l in ls];Q=[q(l) for l in ls]
    d=Decoder(samprate=R,loglevel='FATAL',beam=1e-100,wbeam=1e-80,pbeam=1e-100)
    for w_,p in(('shh','SH'),('lustig','L AH S T IH G'),('andré','AA N D R EY'),('poisson','P W AA S AO N'),('bedsheets','B EH D SH IY T S'),('bribe','B R AY B'),('eiffel','AY F AH L')):
        if d.lookup_word(w_) is None:d.add_word(w_,p)
    try:
        d.set_align_text(' '.join(sum(Q,[])));d.start_utt();d.process_raw(raw,full_utt=True);d.end_utt()
        s=[z.start_frame for z in d.seg() if not z.word.startswith(('<','[','+'))];assert len(s)>=sum(map(len,Q))-1
    except Exception as x:print('ALIGN',c,x);s=None
    w=np.where(on)[0];first,last=w[0],w[-1];cut=[];k=0
    for m in range(len(ls)-1):
        k+=len(Q[m]);tg=s[k] if s else first+(last-first)*sum(ch[:m+1])/sum(ch)
        pr=[p for p in P if (not cut or p[1]>cut[-1][1]) and p[0]>=8];p=min(pr,key=lambda p:abs(p[2]-tg)-min(p[0],40)*.25);cut.append(p)
        if abs(p[2]-tg)>12:print('far',c,ls[m+1],p,tg)
    st=[first]+[p[2] for p in cut];en=[p[1] for p in cut]+[last]
    for l,x,y in zip(ls,st,en):
        x=max(0,x/100-.05);y=y/100+.09
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(x),'-t',str(y-x),'-i',f'G/mp/{c:02d}.mp3','-af',f'atempo={SP},afade=t=in:d=0.015,areverse,afade=t=in:d=0.04,areverse','-ac','1','-ar','48000',f'G/v/{n:02d}.wav'])
        print(n,round((y-x)/SP,2),l);n+=1
