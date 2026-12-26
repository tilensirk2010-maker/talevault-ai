import numpy as np,subprocess,json,os
D='/tmp/claude-0/s/190609863419/scratchpad/toys/voice/';SR=48000
T={'hook': ['Once a year, every toy in my town wakes up for one hour.', 'Mine never did.', 'And I found out why, with one minute left.'], 'a': ['You see, it happens on the last night of the year.', "Eleven o'clock, every toy opens its eyes.", 'At midnight, they freeze again.', 'Exactly how they are.', "Our neighbor's robot froze halfway up the fridge.", 'They just cook around him now.'], 'b': ["Dad's old army men spend the whole hour looking for the one he lost in 1994.", "My cousin's doll asked for a lawyer.", 'Nobody knows what my cousin did.', "And my teacher's rubber duck just screams."], 'c': ['But my name is Nina, and I had Button.', 'Button was a bear with one eye and one good ear.', 'Every year I sat in front of him and waited.', "Eleven o'clock.", 'Nothing.', 'Eleven thirty.', 'Nothing.', 'Every other toy in town was dancing.', 'Button just sat there.'], 'd': ['Kids at school said he was broken.', 'Then they said something worse.', 'I laughed.', 'Then I went home, and did not laugh.'], 'kid': ['Toys only wake up for kids they like!'], 'e': ['So the year I turned twelve, I was done.', 'I put Button in a box by the front door.', 'I wrote FREE on it.', "Eleven o'clock.", 'The whole street woke up.', 'Tiny cars raced down the stairs.', 'A plastic dinosaur proposed to a lamp.', 'The lamp said nothing, so he asked again.'], 'x': ['I looked at the box.', 'Nothing moved.', '"See?" I told Grandma.', '"He never liked me."', 'Grandma stopped smiling.'], 'gr': ['Nina...', 'Nobody told you?', 'When you were three, he woke up.', 'He ran straight to you.', 'He was so happy.', 'And you screamed.', 'You cried all night.', 'You were so scared of him.', 'So Button made you a promise.', 'He would never move in front of you again.'], 'f': ['I could not breathe.', 'He was awake.', 'Every single year, he was awake.', 'He had one hour to live, and he spent it sitting still.', 'For me.'], 'g': ['I looked at the clock.', 'Eleven fifty-nine!', 'I ran past the dinosaur.', 'He was still asking.', 'I got to the door.', 'The box was gone.', 'A little boy was carrying it down the street.', 'I ran out in my socks, in the snow.', '"Wait! That is my bear!"'], 'h': ['Ten seconds.', 'I pulled Button out, and held him up to my face.', '"I am not scared anymore," I said.', 'Five... Four...', 'His one eye blinked.', 'Three... Two...', 'And he jumped.'], 'i': ['Midnight.', 'Every toy in town froze, exactly how it was.', 'That was two years ago, and he is still hugging me.', 'He has had two chances to let go.']}
out={}
for k,S in T.items():
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',D+k+'.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
    h=SR//100;r=np.sqrt(np.array([np.mean(x[i:i+h]**2) for i in range(0,len(x)-h,h)]));q=r>max(r.max()*.025,.002)
    on=np.flatnonzero(q);a,b=on[0],on[-1]+1
    gaps=[];i=a
    while i<b:
        if not q[i]:
            j=i
            while not q[j]:j+=1
            gaps.append((j-i,i,j));i=j
        else:i+=1
    n=len(S)
    # choose n-1 gaps minimising mismatch of durations to text length among long gaps (dp)
    G=sorted([g for g in gaps if g[0]>=10],key=lambda g:g[1])
    L=np.array([len(s.replace("1994","nineteen ninety-four"))+4 for s in S],float);tot=b-a-sum(g[0] for g in sorted(gaps)[-(n-1):]) if n>1 else b-a
    exp=L/L.sum()*tot
    best={(0,-1):(0,[])}
    for s in range(n-1):
        nb={}
        for (st,gi),(c,p) in list(best.items()):
            begin=a if gi<0 else G[gi][2]
            for m in range(gi+1,len(G)):
                d=G[m][1]-begin
                if d<=5: continue
                cc=c+(np.log(d/exp[s]))**2*3-min(G[m][0],60)/25
                key=(s+1,m)
                if key not in nb or cc<nb[key][0]: nb[key]=(cc,p+[m])
        best=nb
    fin=min(best.items(),key=lambda kv:kv[1][0]+(np.log((b-(a if kv[0][1]<0 else G[kv[0][1]][2]))/exp[-1])**2*3 if b>(a if kv[0][1]<0 else G[kv[0][1]][2]) else 99))
    ms=fin[1][1];st=[a]+[G[m][2] for m in ms];en=[G[m][1] for m in ms]+[b]
    out[k]=[]
    for s,p,e in zip(S,st,en):
        out[k].append(dict(t=s,a=p/100,b=e/100));print(k,round((e-p)/100,2),round(len(s.split())/((e-p)/100),1),s)
json.dump(out,open(D+'seg.json','w'))
