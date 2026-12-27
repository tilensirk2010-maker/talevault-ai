# goated person: one sound kit, five films.  python mix.py film gain
import sys;from snd import *
F=sys.argv[1];X=Mix(F);S,E,wd,add,MU,FX=X.S,X.E,X.wd,X.add,X.MU,X.FX;D=X.D;rng=np.random.default_rng(5);nL=len(X.L)
X.voice();a2=S(2)-.12;aO=S(nL-2)-.12;aS=S(nL-1)-.12
def drum(f=70,d=.5,k=6):q=q_(d);return (np.sin(2*pi*(f*q+f*.8*(1-np.exp(-q*30))/30))*np.exp(-q*k)+.25*lp(rng.standard_normal(len(q)),900)*np.exp(-q*40))*np.minimum(1,q/.002)
def hat(d=.06):return hp(rng.standard_normal(int(d*SR)),7000)*np.exp(-q_(d)*70)
def snare(d=.22):q=q_(d);return .6*flt(rng.standard_normal(len(q)),900,7000)*np.exp(-q*18)+.5*np.sin(2*pi*190*q)*np.exp(-q*22)
def clap(d=.2):q=q_(d);return flt(rng.standard_normal(len(q)),900,3500)*(np.exp(-q*22)+.6*np.exp(-abs(q-.012)*400)+.6*np.exp(-abs(q-.024)*400))
def strs(m,d,v=1,br=2600):
    q=q_(d);y=0
    for c in(-.06,0,.05):
        f=hz(m+c)*(1+.004*np.sin(2*pi*5.3*q+c*50));p=2*pi*np.cumsum(f)/SR;y=y+sum(np.sin(h*p)/h for h in range(1,9))
    return lp(y,br)*np.minimum(1,q/.06)*np.minimum(1,(d-q)/.09)*v/3
def brass(m,d):q=q_(d);p=2*pi*hz(m)*q;return lp(sum(np.sin(h*p)/h**.8 for h in range(1,11)),1800)*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.08)*(.6+.4*np.exp(-q*5))/2
def flute(m,d):q=q_(d);f=hz(m)*(1+.006*np.sin(2*pi*5*q)*np.minimum(1,q/.3));p=2*pi*np.cumsum(f)/SR;return (np.sin(p)+.25*np.sin(2*p)+.06*flt(rng.standard_normal(len(q)),1500,6000))*np.minimum(1,q/.05)*np.minimum(1,(d-q)/.07)
def bass(m,d):q=q_(d);p=2*pi*hz(m)*q;return np.tanh(1.6*(np.sin(p)+.3*np.sin(2*p)))*np.minimum(1,q/.005)*np.minimum(1,(d-q)/.03)*np.exp(-q*1.5)
def cheer(d,s=3):
    y=nz(d,500,2600,s);q=q_(d);return y*(.7+.3*np.sin(2*pi*.8*q))*np.minimum(1,q/.25)*np.minimum(1,(d-q)/.5)
def thud(t,g=.6):add(FX,boom(62,1.0),t,g);add(FX,knock(int(t*9),1200),t,.3*g)
def hit(t,g=1):add(FX,boom(48,1.6),t,.9*g);add(FX,brass(38+KEY%12,.9),t,.22*g);add(FX,brass(45+KEY%12,.9),t,.18*g);add(FX,nz(.8,2500,9000,8)*np.exp(-q_(.8)*6),t,.16*g)
def sw(t,g=.25,p=0,d=.35):add(FX,whoosh(d,int(t*11)%97,400,4500),t-d*.6,g,p)
def ding(t,g=.14,m=84):[add(FX,bell(m+i,1.0),t+j*.06,g) for j,i in enumerate((0,4,7))]
def neg(t,g=.16):[add(FX,brass(m,.34),t+i*.16,g) for i,m in enumerate((55,51))]
def step_t(k0,k1,A,f):  # times when a new figure is in front
    ts=np.linspace(0,A,4000);k=np.array([f(x) for x in ts]);return [ts[np.argmax(k>=n+.45)] for n in range(int(k0),int(k1)) if (k>=n+.45).any()]
KEY=dict(khan=2,novak=9,luka=5,messi=4,cleo=4)[F]
# ---- intro: roll, one whoosh and drum per figure, big hit when it stops
A=2.42
for i,t in enumerate(step_t(0,7,A,lambda t:7*(1-(1-min(1,t/A))**1.55))):add(FX,drum(95+i*7,.35,9),t,.75);add(FX,whoosh(.26,i+3,700,6000),t-.13,.42,(-.5,.5)[i%2]);add(FX,tick(1900+i*160,60),t,.16)
add(FX,drum(80,.5),.0,.8)
q=q_(A);add(MU,nz(A,300,2500,2)*(q/A)**2.2,0,.30);add(MU,strs(38+KEY%12,A,1)*(.3+.7*q/A),0,.30);add(MU,strs(50+KEY%12,A,1,4000)*(q/A)**1.5,0,.20)
hit(S(1)-.1,1.0);sw(a2,.3)
# ---- outro
hit(aO,.45);add(FX,cheer(aS-aO+.3),aO,.16)
A2=D-aS-.05
for i,t in enumerate(step_t(0,8,A2,lambda t:7*max(0,(t-.25)/(A2-.3))**.85 if t>.25 else 0)):add(FX,drum(95+i*7,.35,9),aS+t,.6);add(FX,whoosh(.26,i+3,700,6000),aS+t-.13,.36,(-.5,.5)[i%2])
q=q_(A2);add(MU,strs(38+KEY%12,A2,1)*(.5+.5*q/A2),aS,.28);add(MU,nz(A2,300,2500,2)*(q/A2)**1.6,aS,.18)
nm=E(3)-.75;add(FX,drum(60,.8,4),nm,.9);ding(nm+.02,.08,79)
def seq(t0,t1,b,f):
    t=t0;n=0
    while t<t1-.05:f(t,n);t+=b;n+=1
# ---- music of each film
def khan_(t0,t1,g=1):
    b=60/112/2
    def f(t,n):
        k=n%8;add(MU,drum({0:58,3:66,4:58,6:72}.get(k,140),.45 if k in(0,3,4,6) else .16),t,(.8 if k in(0,4) else .45 if k in(3,6) else .13)*g)
        if k in(2,5,7):add(MU,knock(n%5,2600),t,.12*g,.3)
        if n%16==0:add(MU,strs(38,min(16*b,t1-t)+.05,1,900),t,.34*g);add(MU,strs(45,min(16*b,t1-t)+.05,1,900),t,.2*g)
    seq(t0,t1,b,f);M=[62,65,67,69,67,65,62,60,62,69,72,69,67,65,67,62]
    for i in range(16*4):
        t=t0+.6+i*b*4
        if t+b*4<t1:add(MU,strs(M[i%16]+(0 if i%32<16 else 12),b*4+.04,1,3600),t,.13*g,.25)
def sad(t0,t1,ch=((45,60,64),(41,57,60),(38,53,57),(40,56,59)),g=1):
    h=2.0;n=0;t=t0
    while t<t1-.05:
        c=ch[n%len(ch)];d=min(h,t1-t);[add(MU,strs(m,d+.08,1,1500),t,.17*g) for m in c]
        for i in range(8):
            if t+i*h/8<t1-.05:add(MU,pluck(c[(0,1,2,1,0,2,1,2)[i]]+12,1.2,.5,2),t+i*h/8,.17*g,(-.3,.3)[i%2])
        t+=h;n+=1
def drive(t0,t1,bpm,ch,g=1,mel=None):
    b=60/bpm/2
    def f(t,n):
        c=ch[(n//8)%len(ch)];k=n%8
        if k in(0,4):add(MU,drum(56,.35,9),t,.75*g)
        if k in(2,6):add(MU,snare(),t,.28*g)
        add(MU,hat(),t,(.10,.06)[k%2]*g,.3)
        add(MU,bass(c[0]-12,b*.95),t,.34*g)
        if k==0:[add(MU,strs(m,min(8*b,t1-t)+.04,1,2200),t,.12*g) for m in c]
        add(MU,pluck(c[(0,1,2,1)[k%4]]+12,.5,.8,5),t,.17*g,(-.35,.35)[k%2])
        if mel and k%2==0:
            m=mel[(n//2)%len(mel)]
            if m:add(MU,brass(m,b*1.9),t,.10*g,.15)
    seq(t0,t1,b,f)
def hop(t0,t1,g=1,bpm=92):
    b=60/bpm/4;C=[(41,60,63,68),(39,58,63,67),(37,56,60,65),(36,55,60,64)]
    def f(t,n):
        k=n%16;c=C[(n//16)%4];sg=t+(b*.22 if n%2 else 0)
        if k in(0,3,8,10):add(MU,drum(50,.5,6),sg,.9*g)
        if k in(4,12):add(MU,clap(),sg,.42*g)
        if k%2==0 or k==15:add(MU,hat(),sg,.10*g,.3)
        if k in(0,3,8,10,13):add(MU,bass(c[0]-(0 if k<13 else -7),b*2.6),sg,.42*g)
        if k in(0,6,10):[add(MU,pluck(m,.9,.35,4)+.0,sg,.13*g,(-.3,0,.3)[j]) for j,m in enumerate(c[1:])]
        if k in(2,5,8,11,14):add(MU,bell(c[1+(k//3)%3]+12,.5),sg,.05*g,.4)
    seq(t0,t1,b,f)
def tango(t0,t1,g=1,bpm=118):
    b=60/bpm/2;C=[(40,59,64,67),(45,57,60,64),(47,59,63,66),(40,59,64,67)];M=[76,75,76,79,78,76,71,72,74,72,71,69,71,67,66,64]
    def f(t,n):
        k=n%8;c=C[(n//8)%4]
        if k in(0,3,4,6):add(MU,pluck(c[0],.7,.4,4),t,.5*g)
        if k in(0,3,6):add(MU,drum(78,.3,10),t,.5*g)
        if k in(2,4,7):[add(MU,pluck(m,.6,.85,5),t+j*.012,.18*g,(-.3,0,.3)[j]) for j,m in enumerate(c[1:])]
        if k%2:add(MU,knock(n%4,3000),t,.07*g,.4)
        if n%2==0 and (n//32)%2==0:add(MU,strs(M[(n//2)%16],b*2+.03,1,3400),t,.085*g,.2)
    seq(t0,t1,b,f)
def nile(t0,t1,g=1,bpm=104):
    b=60/bpm/2;S_=[64,65,68,69,71,72,75,76]
    def f(t,n):
        k=n%8
        if k in(0,3,4):add(MU,drum(74 if k!=3 else 120,.35,9),t,(.65 if k!=3 else .3)*g)
        if k in(1,2,5,6,7):add(MU,knock(n%6,3400),t,.10*g,.35)
        if n%16==0:[add(MU,strs(m,min(16*b,t1-t)+.05,1,1100),t,.17*g) for m in(40,47,52)]
        P=[0,2,3,2,4,3,2,1,0,1,2,4,5,4,3,2];add(MU,pluck(S_[P[n%16]],.8,.75,3.5),t,.22*g,(-.3,.3)[k%2])
    seq(t0,t1,b,f);M=[76,0,75,76,72,0,71,72,69,68,69,71,68,0,64,0]
    for i in range(96):
        t=t0+1+i*b*2;m=M[i%16]
        if m and t+b*2<t1:add(MU,flute(m,b*2.4),t,.07*g,-.25)
def sea(t0,t1,g=.1):q=q_(t1-t0);add(FX,nz(t1-t0,150,1400,6)*(.6+.4*np.sin(2*pi*.35*q))*np.minimum(1,q/.3)*np.minimum(1,(t1-t0-q)/.3),t0,g)
def horses(t0,t1,g=.3):
    t=t0
    while t<t1:
        for o in(0,.1,.2):add(FX,knock(int(t*50+o*90)%60,900),t+o,g*rng.uniform(.6,1),rng.uniform(-.4,.4))
        t+=.42
def dribble(t0,t1,f=2.2,g=.5):
    t=t0
    while t<t1:add(FX,drum(105,.18,22),t,g);t+=1/f
def cr(t,w,g=.12):add(FX,cheer(w,int(t)),t,g)
if F=='khan':
    khan_(a2,S(4)-.1);sad(S(4)-.1,S(6)-.1);khan_(S(6)-.1,S(7)-.1,.8);sad(S(7)-.1,S(9)-.1,((38,53,57),(45,60,64)),.8);khan_(S(9)-.1,S(10)-.1);khan_(S(12)-.1,wd(14,'but')-.1);sad(wd(14,'but')-.1,aO);add(MU,strs(38,S(12)-S(10),1,700),S(10)-.1,.3)
    horses(a2,wd(2,'and')-.1,.22);sw(wd(2,'built')-.1,.4);thud(wd(2,'built'),.6);add(FX,knock(3,900),wd(4,'poisoned')+.15,.7);horses(wd(4,'and')-.1,wd(4,'they')-.1,.3)
    t=wd(5,'puts')+.12;add(FX,knock(8,600),t,1.1);add(FX,drum(70,.4),t,.6);h=wd(6,'hits')+.12;add(FX,knock(9,1100),h,1.3);add(FX,drum(180,.25,14),h,.7);thud(h+.36,.4);horses(wd(6,'and')-.1,S(7)-.1,.14);sea(S(7)-.1,S(9)-.1,.13)
    horses(S(9)-.1,wd(9,'hits'),.3);sw(wd(9,'hits')+.05,.5,.4);add(FX,knock(5,2200),wd(9,'hits')+.05,.8);add(FX,drum(60,.6),wd(9,'who')-.05,.7)
    for i in range(3):add(FX,drum(66,.3,10),S(10)+.1+i*.38,.5)
    hit(wd(12,'general')-.05,.5);sw(wd(12,'jebe')-.05,.35,.3);ding(wd(12,'arrow'),.10);cr(S(13)-.1,2.2,.12);hit(wd(13,'biggest')-.05,.5);thud(wd(14,'but')-.1,.6);add(FX,nz(E(14)-wd(14,'but')+.4,120,700,9),wd(14,'but')-.1,.10);ding(wd(15,'nobody'),.10,76)
if F=='novak':
    CH=[(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62)]
    drive(a2,wd(2,'during')-.1,124,CH,.8);sad(S(4)-.1,wd(5,'and')-.1);drive(wd(5,'and')-.1,S(6)-.1,124,CH,.8);sad(S(6)-.1,S(7)-.1,g=.9);drive(S(7)-.1,S(10)-.1,132,CH,1,(76,76,79,81,79,76,72,74));sad(S(10)-.1,S(12)-.1);drive(S(12)-.1,wd(13,'he')-.1,140,CH,1);drive(wd(13,'he')-.1,aO,96,[(48,55,60,64),(43,55,59,62),(45,57,60,64),(41,57,60,65)],.8,(72,0,76,0,79,0,84,0))
    sad(wd(2,'during')-.1,S(3)-.1)
    pk=lambda t,g=.6:(add(FX,drum(210,.12,30),t,g),add(FX,knock(int(t*5)%50,2400),t,.4*g))
    for t in np.arange(a2+.05,wd(2,'during')-.2,.55):pk(t,.5)
    for t in np.arange(wd(5,'and'),S(6)-.2,.55):pk(t,.4)
    for t in np.arange(S(12),wd(13,'and',0)-.2,.575):pk(t,.55)
    q=q_(1.9);add(FX,np.sin(2*pi*np.cumsum(420+170*np.sin(2*pi*.45*q-1.2))/SR)*np.minimum(1,q/.2)*np.minimum(1,(1.9-q)/.4),wd(2,'during')-.1,.045)
    for t in(wd(2,'during')-.05,S(4)+.2,S(4)+1.9,S(4)+3.1,S(5)+.7,S(5)+2.0):add(FX,lp(boom(44,1.8),240),t,.8)
    add(FX,coin(),wd(6,'expensive'),.14);add(FX,nz(.35,2000,8000,4)*bump(int(.35*SR)),wd(6,'borrows'),.12);t=wd(7,'wins')-.1;hit(t,.5);cr(t,2.4,.2)
    a=wd(8,'twenty')-.1
    for i in range(23):add(FX,bell(72+i,.4),a+.2+i*.95/23,.07,(-.4,.4)[i%2])
    hit(a+1.1,.5);cr(S(9)-.1,E(9)-S(9),.10)
    for i in range(16):add(FX,tick(1500+i*60),wd(9,'four')-.1+i*.075,.14)
    f=wd(10,'four')-.1
    for i in range(4):neg(f+i*(E(10)+.15-f)/4,.10)
    for i in range(4):add(FX,np.sin(2*pi*880*q_(.09))*bump(int(.09*SR)),S(11)+.1+i*.62,.10)
    t=S(13)-.05;hit(t,.6);cr(t,aO-t,.24);ding(wd(13,'he')+.95,.16,76)
if F=='luka':
    hop(a2,S(3)-.12);hop(S(4)-.1,S(5)-.1,.95);sad(wd(5,'and',1)-.1,wd(6,'he',1)-.1,((41,56,60),(37,53,56),(39,55,58),(36,55,60)));hop(S(5)-.1,wd(5,'and',1)-.1,.7);hop(wd(6,'he',1)-.1,S(10)-.1,1,98);sad(S(10)-.1,wd(11,'and')+.2,((41,56,60),(37,53,56)));sad(wd(11,'and')+.2,S(12)-.1,((44,56,60),(39,55,58)));hop(S(12)-.1,aO,1.05,100)
    dribble(a2+.1,wd(2,'after'),2.6);dribble(wd(2,'after'),S(3)-.2,1.6,.4)
    for i in range(16):add(FX,tick(1800),wd(2,'after')+.1+i*.044,.12)
    ding(wd(2,'minutes'),.12);swish=lambda t:(add(FX,nz(.3,2500,9000,int(t))*bump(int(.3*SR))**.5,t,.3),add(FX,drum(105,.2,20),t+.45,.4))
    swish(wd(4,'after')+1.05);add(FX,tick(2800,9)*0+0,0,0);dribble(wd(4,'the')+.2,S(5)-.2,1.6,.35);ding(wd(4,'eleven'),.10);sw(wd(5,'moves'),.4,-.3,.9);add(FX,pop(420),wd(5,'hello'),.4);ding(wd(5,'hello'),.08)
    for i in range(3):
        t=wd(6,'he',1)+.8+i*1.05
        if t<S(7)-.4:swish(t)
    t=wd(7,'wins')-.1;hit(t,.6);cr(t,wd(7,'a')-t,.22);sw(wd(7,'a')+.3,.35,0,.8);add(FX,drum(60,.6),wd(7,'two'),.6);cr(S(8)-.1,2.5,.1);hit(wd(8,'youngest')-.08,.45);sw(S(9)+.3,.3);t=S(9)+1.35;add(FX,drum(60,.7),t,1);add(FX,knock(3,1500),t,.9);cr(t,3,.2)
    for i in range(15):add(FX,tick(1500+i*70),wd(9,'one')+i*.075,.15)
    hit(wd(9,'only')-.05,.35);t=wd(10,'trades')-.1
    for i in range(3):add(FX,np.sin(2*pi*(65)*q_(.16))*np.sign(np.sin(2*pi*130*q_(.16)))*.6,t+i*.24,.3)
    neg(t+.1,.12);dribble(S(11),wd(11,'they')-.1,2.2,.35);cr(wd(11,'they'),S(12)-wd(11,'they'),.10);swish(S(12)+1.05)
    for i in range(12):add(FX,tick(1500+i*80),wd(12,'forty')-.1+i*.06,.15)
    t=wd(12,'and')-.1;hit(t,.5);cr(t,aO-t+.1,.24)
if F=='messi':
    tango(a2,S(3)-.12);E4=((40,55,59),(45,57,60),(47,59,63),(40,55,59));sad(S(4)-.1,S(7)-.1,E4);tango(S(7)-.1,S(8)-.1);sad(S(8)-.1,S(9)-.1,((40,55,59),(47,54,59)),.8);tango(S(9)-.1,wd(10,'but')-.1);sad(wd(10,'but')-.1,S(12)-.1,E4);tango(S(12)-.1,S(14)-.1,1.05,128);tango(S(14)-.1,aO,.8)
    wr=lambda a,b:[add(FX,nz(.09,2500,7000,int(t*30)%90)*bump(int(.09*SR)),t,.13,.2) for t in np.arange(a,b,.115)]
    wr(a2,S(3)-.3);wr(wd(9,'writes')-.4,S(10)-.2);sw(wd(4,'grow'),.2,0,.8);add(FX,tick(2500,60),wd(5,'injection')+.2,.3);add(FX,nz(.2,3000,9000,3)*bump(int(.2*SR)),wd(5,'injection')+.25,.08)
    for i in range(13):add(FX,nz(.12,1500,7000,i)*bump(int(.12*SR)),S(6)+i*.12,.12,(-.3,.3)[i%2])
    add(FX,coin(),wd(6,'expensive'),.12);sw(S(7)+.9,.4,.3,1.3);kk=lambda t,g=.6:(add(FX,drum(120,.2,18),t,g),add(FX,knock(int(t*7)%50,1000),t,.4*g))
    for t in np.arange(wd(7,'he',1),S(8)-.2,.42):kk(t,.35)
    t=S(8);i=0
    while t<wd(8,'so')-.1:add(FX,tick((1500,1150)[i%2]),t,.2);t+=.3;i+=1
    add(FX,drum(80,.4),wd(8,'or'),.6);ding(wd(9,'napkin')-.1,.10)
    for i in range(20):add(FX,bell(74+i%12,.35),S(10)-.07+i*.055,.05,(-.4,.4)[i%2])
    f=wd(10,'but')-.1
    for i in range(4):neg(f+i*(E(10)+.1-f)/4,.10)
    k=wd(11,'misses')+.05;kk(k,1.0);t=k+.35;q=q_(1.8);add(FX,nz(1.8,250,900,7)*np.minimum(1,q/.2)*np.minimum(1,(1.8-q)/.9),t,.26)
    for i in range(6):add(FX,drum(66,.25,12),S(12)+i*.33,.4)
    hit(wd(12,'comes')-.05,.5);cr(wd(12,'comes'),2.2,.14);cr(S(13)-.1,2.6,.12);g1=wd(13,'he')-.1;w=wd(13,'and',1)-.1
    for t in(g1+.03,(g1+w)/2+.03):kk(t,.9);cr(t+.4,1.6,.24)
    hit(w+.1,.7);cr(w,S(14)-w,.26);t=wd(14,'sold')+.1;add(FX,knock(2,1300),t,1.3);add(FX,drum(120,.3,14),t,.7)
    for i in range(16):add(FX,tick(1500+i*70),wd(14,'almost')-.1+i*.07,.14)
    ding(wd(14,'dollars'),.14)
if F=='cleo':
    nile(a2,S(3)-.12);nile(S(4)-.1,S(6)-.1);PH=((40,56,59),(41,57,60),(38,53,57),(40,56,59));sad(S(6)-.1,S(8)-.1,PH);nile(S(8)-.1,S(9)-.1,.75,92);nile(S(9)-.1,S(10)-.1,1.05,116);nile(S(10)-.1,wd(10,'and')-.1,1,112);sad(wd(10,'and')-.1,S(12)-.1,PH);nile(S(12)-.1,aO,.85)
    t=wd(2,'moon')-.1;q=q_(1.0);add(FX,nz(1.0,60,900,4)*np.minimum(1,q/.1)*np.minimum(1,(1-q)/.2),t,.5);ding(wd(2,'pyramid')-.05,.12);ding(S(4)+.2,.08,76);add(FX,pop(500),wd(4,'ten'),.4);sw(wd(5,'greece'),.3,.2,.8);ding(wd(5,'one'),.12);add(FX,pop(420),wd(5,'one'),.3)
    sw(S(6)+.2,.4);thud(S(6)+1.42,1.0);add(FX,knock(4,500),S(6)+1.42,1.0);add(FX,brass(52,.6),wd(7,'caesar'),.16);add(FX,brass(59,.6),wd(7,'caesar'),.13)
    for i in range(4):add(FX,drum(75,.3,12),wd(7,'and')-.1+i*.13,.7);add(FX,knock(20+i,2600),wd(7,'and')-.1+i*.13,.35)
    add(FX,nz(.6,1200,6000,6)*bump(int(.6*SR)),wd(8,'climbs'),.14)
    for t in np.arange(wd(8,'and'),S(9)-.2,.41):add(FX,drum(85,.2,18),t,.3)
    t=S(9)+.1;add(FX,pop(350),t,.5);ding(t+.1,.12);t=wd(9,'she')-.1;hit(t,.45);cr(t,S(10)-t,.18);sea(S(10)-.1,S(11)-.1,.16)
    for t in np.arange(S(10),wd(10,'and')-.2,.72):add(FX,drum(62,.5,7),t,.45)
    t=wd(10,'and')-.1;add(FX,nz(E(10)+.3-t,200,2500,7)*(.5+.5*rng.random(int((E(10)+.3-t)*SR))),t,.13);thud(t,.8);thud(wd(10,'lose'),.7);thud(wd(11,'and'),.8);[thud(wd(11,'and')+.1*i+.2,.35) for i in range(3)];ding(wd(12,'nobody'),.10,76)
X.out(float(sys.argv[2]) if len(sys.argv)>2 else 1.0,mg=.28,fg=.46,dk=.34)
