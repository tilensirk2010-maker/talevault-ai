from snd import *
X=Mix('cake');S,E,wd,add,MU,FX=X.S,X.E,X.wd,X.add,X.MU,X.FX;D=X.D;rng=np.random.default_rng(1);X.voice()
# sneaky detective walk, A minor, swung
def sneak(t0,t1,bpm,g,lead=1):
    b=60/bpm;t=t0;n=0;bs=[45,52,57,56,55,52,50,52, 50,57,53,52,52,56,59,56];ml=[(0,69),(1.66,72),(2,71),(3,68),(4.66,69),(6,64),(8,65),(9.66,69),(10,72),(11,71),(12,68),(13.66,71),(14,64)]
    while t<t1-.05:
        s=n%16;add(MU,pluck(bs[s],.45,.25,7),t,.55*g);
        if s%2:add(MU,flt(rng.standard_normal(3000),1500,6000)*np.exp(-np.arange(3000)/350),t,.13*g,.2)
        for o,v in((0,.05),(.66,.03)):add(MU,hp(rng.standard_normal(1500),7000)*np.exp(-np.arange(1500)/260),t+o*b,v*g,-.3)
        if s%4==2:[add(MU,pluck(x,.35,.6,9),t+.66*b,.14*g,-.3) for x in((60,64,69) if s<8 else (62,65,69) if s<12 else (59,62,68))]
        if lead:
            for o,m in ml:
                if int(o)==s and t+(o%1)*b<t1-.1:add(MU,clar(m,.30*b if o%1 else .55*b),t+(o%1)*b,.055*g,.3)
        t+=b;n+=1
sneak(.1,S(12)-.3,126,1);sneak(S(13)-.15,S(18)-.15,132,1)
def party(t0,t1,g):
    b=60/138;t=t0;n=0;ch=[(48,(60,64,67)),(53,(60,65,69)),(55,(59,62,67)),(48,(60,64,67))];ml=[72,72,76,79,77,76,77,81,79,77,74,71,72,76,79,84]
    while t<t1:
        r,c=ch[(n//4)%4];add(MU,pluck(r if n%2==0 else r+7,.5,.3,6),t,.5*g);[add(MU,pluck(x,.4,.7,7),t+b/2,.2*g,-.25) for x in c];add(MU,bell(ml[n%16]+12,.6),t,.09*g,.3)
        add(MU,flt(rng.standard_normal(3000),1500,6000)*np.exp(-np.arange(3000)/400),t+b/2,.1*g);t+=b;n+=1
party(S(20)-.35,D+1,1)
# rain outside until the birthday, softer in the line-up
r=nz(D,1500,9000,5)*(.8+.2*np.sin(q_(D)*1.3));t=np.arange(len(r))/SR;add(FX,r*np.interp(t,[0,2,S(4)-.3,S(4),S(7)-.2,S(7),S(9)-.2,S(9),S(12),S(17),S(18),S(20)-.4,S(20)],[.02,.03,.03,.012,.012,.06,.06,.02,.01,.045,.045,.03,0]),0,1)
# clock of the empty search time + countdown ticks
i=0
while S(12)-.1+i*.5<S(13)-.3:add(FX,tick(1500 if i%2 else 1900),S(12)-.1+i*.5,.20 if S(12)-.1+i*.5>E(12) else .1,(-.3,.3)[i%2]);i+=1
for i in range(10):add(FX,tick(1900),D-10+i,.05)
add(FX,stab((57,60,64,68),.9),.08,.13);add(FX,knock(2),.10,1.0);add(FX,whoosh(.35,2),S(1)-.3,.3)
for i in range(6):add(FX,tick(1700),S(3)-.1+i*.42,.10)
add(FX,whoosh(.4,8),wd(3,'four')-.35,.3);add(FX,pop(260),wd(3,'four')+.55,.3)
for i in range(4):add(FX,knock(3+i,900),S(4)-.05+i*.22,.7,(-.5,-.2,.2,.5)[i])
def card(t):add(FX,whoosh(.22,int(t*9),500,5000),t-.18,.35);add(FX,stab((45,52,57),.35),t,.16);add(FX,knock(9,1200),t,.6)
for i in(5,7,9):card(S(i)-.05)
card(wd(11,'dog')-.1)
q=q_(.9);add(FX,flt(np.random.default_rng(3).standard_normal(len(q))*(.3+.7*np.clip(np.sin(2*pi*26*q),0,1)),120,650)*bump(len(q)),S(6)-.2,.14)
def sniff(t,g=.16):
    for k in(0,.16):add(FX,nz(.11,1500,5000,int(k*9))*bump(int(.11*SR)),t+k,g)
sniff(wd(11,'says')+.55);sniff(wd(13,'nose')-.1,.12)
def glint(t,m=88,g=.10):[add(FX,bell(m+k,1.0),t+.05*j,g) for j,k in enumerate((0,5,12))]
add(FX,whoosh(.4,20),S(13)-.35,.3);glint(wd(13,'blue'));glint(wd(15,'blue'));glint(wd(16,'crumbs'),84);glint(wd(18,'dry'),91,.12)
def buzz(t):q=q_(.38);add(FX,lp(np.sign(np.sin(2*pi*118*q)),1400)*np.minimum(1,(.38-q)/.05),t,.13)
buzz(S(14)-.02);buzz(wd(15,'paint')-.05);buzz(wd(16,'but')-.05)
for i in range(4):add(FX,nz(.06,2500,8000,i)*bump(int(.06*SR)),wd(16,'chips')+.1+i*.14,.2)
add(FX,stab((45,51,57,60),1.2),S(17)-.12,.15);add(FX,boom(70,1.0),S(17)-.12,.35)
for i in range(14):q=q_(.03);add(FX,tick(900+60*i,120),S(18)-.05+i*.085,.05+.008*i)
add(FX,stab((56,59,62,65),1.4),wd(18,'dry')+.02,.17);add(FX,boom(62),wd(18,'dry')+.02,.45)
b_=wd(19,'blue');add(FX,whoosh(.4,33),b_-.42,.35);[add(FX,bell(m,1.6),b_+.02*j,.10) for j,m in enumerate((81,85,88,93))];add(FX,stab((57,61,64,69),1.0),b_,.16)
for m,o in((60,-.3),(65,-.2),(69,-.1),(72,0)):add(MU,pluck(m,.8,.8),S(20)-.35+o,.3)
for i,o in enumerate((.0,.35,.9)):add(FX,pop(300+90*i),S(20)-.3+o,.3,(-.5,.5,0)[i]);add(FX,nz(.5,2500,9000,60+i)*np.exp(-q_(.5)*9),S(20)-.3+o,.25,(-.5,.5,0)[i])
cl=np.zeros(int(3*SR))
for _ in range(150):
    i=int(rng.uniform(0,2.8)*SR);k=min(1400,len(cl)-i);cl[i:i+k]+=(flt(rng.standard_normal(1400),900,4500)*np.exp(-np.arange(1400)/220))[:k]*rng.uniform(.3,1)
add(FX,cl*np.interp(np.arange(len(cl)),[0,.4*SR,2*SR,3*SR],[0,1,.6,0]),E(20)-.1,.12)
for w,o in(('dog',0),('dad',1),('sister',2),('grandma',3)):add(FX,pop(330+70*o),wd(21,w)-.04,.28,(-.5,-.2,.2,.5)[o])
X.out(float(sys.argv[1]))
