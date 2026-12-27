from snd import *
X=Mix('bro');S,E,wd,add,MU,FX=X.S,X.E,X.wd,X.add,X.MU,X.FX;D=X.D;rng=np.random.default_rng(4);X.voice()
CH=[(48,(67,72,76)),(45,(64,69,72)),(41,(65,69,72)),(43,(62,67,71))]
def whis(m,d):q=q_(d);return np.sin(2*pi*hz(m)*q+.25*np.sin(2*pi*5.5*q))*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.05)
def uke(t0,t1,bpm,g,lead=1):
    b=60/bpm;t=t0;n=0;ml=[(0,84),(1,88),(1.5,86),(2,84),(3,79),(4,81),(5,84),(5.5,81),(6,79),(8,77),(9,81),(9.5,84),(10,86),(11,84),(12,83),(13,86),(13.5,83),(14,79)]
    while t<t1-.05:
        r,c=CH[(n//8)%4];s=n%8;be=n/2%16
        if s in(0,2,3,5,6,7):[add(MU,pluck(x,.4,.85,6),t+.008*(j if s%2==0 else 2-j),(.24 if s in(0,6) else .16)*g,(-.3,0,.3)[j]) for j,x in enumerate(c)]
        if s in(0,4):add(MU,pluck(r+(7 if s==4 else 0),.7,.2,4),t,.5*g)
        if s in(2,6):add(MU,flt(rng.standard_normal(2600),1000,5000)*np.exp(-np.arange(2600)/350),t,.16*g)
        add(MU,hp(rng.standard_normal(1600),6500)*np.exp(-np.arange(1600)/300),t,(.05,.03)[n%2]*g,-.25)
        if lead:
            for o,m in ml:
                if abs(o-be)<.01 and t+b*.45<t1:add(MU,whis(m,b*.45),t,.04*g,.3)
        t+=b/2;n+=1
nt=wd(11,'and')-.1;ask=S(15)-.15;ans=S(16)-.18
uke(.05,S(7)-.2,144,1);uke(S(9)-.2,S(11)-.25,120,.7,0)
def soft(t0,t1,g):
    b=60/92;t=t0;n=0
    while t<t1-.05:
        r,c=CH[(n//8)%4];p=[r+12,c[0],c[1],c[2],c[1],c[2],c[1],c[0]];add(MU,pluck(p[n%8],2.0,.35),t,(.32 if n%8==0 else .2)*g,(-.2,.2)[n%2])
        if n%8==0:add(MU,pluck(r,2.2,.15),t,.32*g)
        if n%4==0:add(MU,bell([84,79,88,84,81,84,83,79][(n//4)%8],1.8),t,.07*g,.3)
        t+=b/2;n+=1
soft(nt,ask,1);uke(wd(16,'one')-.02,D+1,144,1)
# money, table, things
def cash(t,g=.18):add(FX,knock(3,2500),t-.09,.6*g/.18);add(FX,coin(),t,g);add(FX,bell(100,.8),t+.02,.05)
def lose(t):q=q_(.4);add(FX,np.sin(2*pi*(620*q-560*q*q))*np.exp(-q*6),t,.13)
add(FX,pop(330),wd(0,'six')-.04,.3);cash(wd(0,'selling')-.05)
i=0;x=S(1)-.2
while x<wd(1,'and'):add(FX,knock(10+i,900),x,.5,(-.2,.2)[i%2]);x+=.36;i+=1
add(FX,whoosh(.35,3),wd(1,'the')-.35,.3);add(FX,knock(8,1100),wd(1,'the')-.02,.9);cash(wd(1,'dollar')-.02)
for i,a in enumerate((S(2)-.1,wd(2,'my',1)-.1,wd(2,'my',2)-.1)):add(FX,whoosh(.2,20+i,500,5000),a-.12,.35);add(FX,pop(300+90*i),a+.02,.32)
q=q_(.3);add(FX,np.sin(2*pi*(1300*q-900*q*q))*bump(len(q)),wd(2,'my',1)+.05,.04)   # bike bell comes from two bells
for o in(0,.13):add(FX,bell(96,.7),wd(2,'bike')-.02+o,.10)
add(FX,stab((60,63,66,69),.6),S(3)-.05,.16);add(FX,whoosh(.25,5),S(3)-.25,.3);cash(wd(4,'dollar'))
for i in(0,1,2):a=[S(5)-.15,wd(5,'i',1)-.1,wd(5,'i',2)-.1][i];add(FX,whoosh(.2,40+i),a-.1,.28);cash(a+.35,.14);lose(a+.45)
add(FX,knock(12,1500),wd(5,'sold')-.02,1.3);add(FX,stab((48,54,60),.5),wd(5,'sold')-.02,.15)
i=0;x=S(6)-.2
while x<E(6)+.1:add(FX,knock(30+i,(500,1500)[i%2]),x,.7);(i%2) and add(FX,np.sin(2*pi*(700*q_(.12)+2500*q_(.12)**2))*bump(int(.12*SR)),x+.02,.05);x+=.39;i+=1
for j,m in enumerate((67,66,65,64)):add(MU,clar(m-7,.30 if j<3 else .8),S(7)-.12+j*.30,.10)
q=q_(.5);add(FX,whoosh(.4,50),wd(7,'and')-.35,.3)
for j,m in enumerate((72,76,79,83)):add(FX,bell(m+12,1.5),S(8)-.15+.07*j,.07)
add(FX,knock(9,900),wd(8,'not')-.03,.8);add(FX,stab((45,51),.5),wd(8,'not')-.03,.13)
add(FX,pop(500),S(9)-.05,.2);add(FX,knock(14,600),S(10)-.12,.9);add(FX,whoosh(.2,51),S(10)-.28,.3)
o_=wd(11,'open');q=q_(.45);add(FX,flt(np.sign(np.sin(2*pi*(60*q+90*q*q))),400,2000)*bump(len(q)),o_-.1,.08)
f=wd(11,'it')-.12;[add(FX,bell(m,1.5),f+.05*j,.10,(-.4+.2*j)) for j,m in enumerate((84,88,91,96,100))]
for i in range(16):add(FX,nz(.09,1800,8000,i)*bump(int(.09*SR)),f+.05+rng.uniform(0,.9),.10,rng.uniform(-.7,.7))
add(FX,nz(.4,2000,7000,77)*bump(int(.4*SR)),nt+.05,.10)
for i in range(8):
    a=S(12)+rng.uniform(0,S(15)-S(12));q=q_(.12);[add(FX,np.sin(2*pi*(3400*q+2500*q*q*(1 if i%2 else -1)))*bump(len(q)),a+.15*j,.03,rng.uniform(-.8,.8)) for j in range(2)]
# he thinks : only a clock
x=ask;i=0
while x<ans-.1:add(FX,tick((1900,1500)[i%2]),x,.17);x+=.5;i+=1
add(FX,pop(420),ans+.05,.25);cash(wd(16,'one')+.0,.22);add(FX,knock(5,1500),wd(16,'one'),1.0);add(FX,stab((60,64,67,72),.7),wd(16,'one'),.13)
for o in(0,.13):add(FX,bell(96,.7),wd(16,'bike')+o,.08)
add(FX,pop(380),wd(17,'comment')-.03,.3);cash(D-.6,.15)
X.out(float(sys.argv[1]))
