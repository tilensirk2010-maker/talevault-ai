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
KEY=dict(alex=2,haal=9,ryu=9,cr=4,fed=7,khan=2,novak=9,luka=5,messi=4,cleo=4)[F]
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
def march(t0,t1,g=1,bpm=100):
    b=60/bpm/2;C=[(38,50,57,62),(43,50,58,62),(41,53,57,60),(45,52,57,61)];M=[74,0,77,76,74,0,69,0,70,0,74,72,70,0,69,0,65,0,69,67,65,0,72,0,73,0,69,73,76,0,0,0]
    def f(t,n):
        k=n%8;c=C[(n//8)%4]
        if k in(0,3,4):add(MU,drum(60 if k!=3 else 90,.5,6),t,(.85 if k!=3 else .4)*g)
        if k in(2,6,7):add(MU,snare(.14),t,(.17 if k!=7 else .10)*g,.2)
        if k==0:[add(MU,strs(m,min(8*b,t1-t)+.05,1,1700),t,.15*g) for m in c]
        if k%2==0:add(MU,pluck(c[1+(k//2)%3]+12,.7,.7,4),t,.18*g,(-.3,.3)[k//2%2])
        m=M[n%32]
        if m and (n//32)%2==0:add(MU,brass(m-12,b*1.8),t,.12*g,.1)
        elif m:add(MU,flute(m,b*2),t,.08*g,-.2)
    seq(t0,t1,b,f)
def pulse(t0,t1,g=1,bpm=120,m0=45):
    b=60/bpm/2
    def f(t,n):
        k=n%8;add(MU,bass(m0-12+(0,0,0,0,0,0,1,0)[k],b*.8),t,.34*g)
        if k in(0,1):add(MU,drum(54,.4,8),t,(.8,.45)[k]*g)
        if k%2:add(MU,tick(3000,90),t,.05*g,.3)
        if n%16==0:[add(MU,strs(m,min(16*b,t1-t)+.05,1,1500),t,.12*g) for m in(m0,m0+7,m0+(12 if (n//16)%2 else 13))]
    seq(t0,t1,b,f)
def hope(t0,t1,g=1,C=((48,55,60,64),(43,55,59,62),(45,57,60,64),(41,53,57,60))):
    h=1.9;t=t0;n=0
    while t<t1-.05:
        c=C[n%len(C)];d=min(h,t1-t);[add(MU,strs(m,d+.08,1,2300),t,.14*g) for m in c]
        for i in range(8):
            if t+i*h/8<t1-.05:add(MU,pluck(c[(1,2,3,2,1,3,2,3)[i]]+12,1.1,.55,2.4),t+i*h/8,.2*g,(-.3,.3)[i%2])
        add(MU,drum(52,.5,6),t,.4*g);t+=h;n+=1
def fado(t0,t1,g=1):
    b=60/104/2;C=[(40,59,64,67),(45,60,64,69),(47,59,63,69),(40,59,64,71)];M=[71,0,72,71,69,67,66,64,69,0,71,69,67,66,64,63]
    def f(t,n):
        k=n%8;c=C[(n//8)%4];add(MU,pluck(c[(0,2,3,1,0,3,2,1)[k]]+(0 if k in(0,4) else 12),1.1,.7,3),t,(.34 if k in(0,4) else .2)*g,(-.3,.3)[k%2])
        if k==0:[add(MU,strs(m,min(8*b,t1-t)+.05,1,1200),t,.08*g) for m in c[1:]]
        m=M[n%16]
        if m and (n//16)%2:add(MU,pluck(m+12,.7,.9,3),t,.16*g,.35);add(MU,pluck(m+12,.5,.9,3),t+b/2,.09*g,.35)
    seq(t0,t1,b,f)
def waltz(t0,t1,g=1,bpm=150):
    b=60/bpm;C=[(43,59,62,67),(48,60,64,67),(50,57,62,66),(43,59,62,71)];M=[74,79,78,76,72,76,74,69,66,71,67,0]
    def f(t,n):
        k=n%3;c=C[(n//3)%4]
        if k==0:add(MU,bass(c[0]-(12 if c[0]>45 else 0),b*.9),t,.34*g);add(MU,drum(58,.35,9),t,.4*g)
        else:[add(MU,pluck(m,.6,.7,5),t,.14*g,(-.3,0,.3)[j]) for j,m in enumerate(c[1:])]
        m=M[n%12]
        if m:add(MU,strs(m,b+.03,1,3600),t,.085*g,.2)
    seq(t0,t1,b,f)
ch=lambda i,w,n=0:wd(i,w,n)-.1
def cnt(t,d,k=14,g=.13):[add(FX,tick(1400+i*70),t+i*d/k,g) for i in range(k)]
def pk(t,g=.55):add(FX,drum(210,.12,30),t,g);add(FX,knock(int(t*5)%50,2400),t,.4*g)
def kick(t,g=.9):add(FX,drum(120,.2,18),t,g);add(FX,knock(int(t*7)%50,1000),t,.4*g)
def steps(a,b,d=.36,g=.25):[add(FX,knock(int(t*9)%60,800),t,g,rng.uniform(-.3,.3)) for t in np.arange(a,b,d)]
def wind(a,b,g=.12):q=q_(b-a);add(FX,nz(b-a,200,900,9)*(.6+.4*np.sin(2*pi*.4*q))*np.minimum(1,q/.3)*np.minimum(1,(b-a-q)/.3),a,g)
def water(a,b,g=.2):[add(FX,nz(.5,300,2600,int(t*7)%90)*bump(int(.5*SR)),t,g*rng.uniform(.7,1),rng.uniform(-.4,.4)) for t in np.arange(a,b-.3,.34)]
def burn(a,b,g=.15):n=int((b-a)*SR);y=nz(b-a,150,1200,4);c=(rng.random(n)>.9996)*1.0;add(FX,y*.6+hp(np.convolve(c,np.exp(-np.arange(400)/60),'same')*rng.standard_normal(n),1200)*3,a,g)
def siren(a,d,g=.05):q=q_(d);add(FX,np.sin(2*pi*np.cumsum(np.where((q*1.8)%1<.5,660,880))/SR)*np.minimum(1,q/.1)*np.minimum(1,(d-q)/.3),a,g)
def beats(a,b,g=.8,d=.95):[(add(FX,lp(boom(46,.6),160),t,g),add(FX,lp(boom(42,.6),160),t+.22,.7*g)) for t in np.arange(a,b,d)]
if F=='alex':
    march(a2,S(3)-.12);nile(S(4)-.1,S(5)-.1,.8,96);march(S(5)-.1,S(7)-.1,1,112);sad(S(7)-.1,ch(9,'if'),((38,53,57),(43,58,62),(45,57,61),(38,53,57)));march(ch(9,'if'),S(10)-.1,.9);pulse(S(10)-.1,ch(10,'and'),1,104,38);sad(ch(10,'and'),S(12)-.1,((38,53,57),(43,58,62)));pulse(S(12)-.1,S(13)-.1,.9,116,38);nile(S(13)-.1,ch(13,'breaks'),.7,92);march(ch(13,'breaks')+1.0,aO,.7)
    add(FX,brass(62,.3),ch(2,'horse'),.16);add(FX,brass(69,.5),ch(2,'horse')+.16,.16);[add(FX,np.sin(2*pi*np.cumsum(520-1500*q_(.13))/SR)*bump(int(.13*SR)),ch(2,'dog')+.1+i*.2,.20) for i in range(2)];ding(ch(4,'aristotle'),.12);sw(S(4),.2)
    sw(S(5)-.05,.3);hit(ch(5,'king'),.5);cr(ch(5,'king'),1.2,.12);horses(ch(5,'and'),S(6)-.1,.4);cr(ch(5,'and'),S(6)-ch(5,'and'),.12);thud(ch(5,'never'),.6)
    [(add(FX,pop(380+60*i),ch(6,w),.4),sw(ch(6,w),.25)) for i,w in enumerate(('greece','egypt','india'))];hit(ch(6,'ten'),.4);wind(S(7)-.1,S(10)-.1,.13);steps(S(7),ch(7,'and'),.5,.2);thud(ch(7,'and')+.2,.4)
    sw(ch(8,'helmet'),.3);add(FX,bell(86,.8),ch(8,'helmet')+.05,.12);t=ch(9,'pours')+.35;q=q_(2.0);add(FX,nz(2.0,700,5000,7)*np.minimum(1,q/.15)*np.minimum(1,(2-q)/.4),t,.26);cr(ch(9,'if')+.4,1.8,.12);hit(ch(9,'if'),.35)
    burn(ch(10,'he',1),ch(10,'and'),.2);hit(ch(10,'he',1),.55);wind(ch(10,'and'),S(12)-.1,.12);cnt(ch(11,'thirty'),.6,12);add(FX,nz(.4,300,2500,3)*np.exp(-q_(.4)*9),ch(11,'and'),.2);thud(ch(11,'dead'),.8);beats(S(11)+.1,ch(11,'and'),.6)
    horses(S(12),S(13)-.2,.22);sw(ch(12,'steals'),.4);thud(ch(12,'steals')+.05,.7);ding(ch(12,'and')+.3,.09,76);burn(S(13)-.1,ch(13,'breaks'),.08);steps(S(13),S(13)+1.5,.42,.22)
    t=ch(13,'breaks')+.1;add(FX,knock(3,2600),t,1.4);add(FX,tick(900,40),t,.4);[add(FX,knock(9+i,2200),t+.45+i*.13,.5/(i+1)) for i in range(4)];neg(t+.75,.16)
if F=='haal':
    CH=[(45,57,60,64),(41,57,60,65),(43,55,59,62),(40,55,59,64)];HO=[(48,55,60,64),(43,55,59,62),(45,57,60,64),(41,57,60,65)]
    drive(a2,S(3)-.12,132,CH,1);hope(S(4)-.1,S(6)-.1,1);drive(S(6)-.1,S(7)-.1,128,CH,1,(76,76,79,81,79,76,72,74));sad(S(7)-.1,ch(7,'so'),g=.9);drive(ch(7,'so'),S(9)-.1,140,CH,1,(81,79,76,79,84,83,79,76));sad(S(9)-.1,S(10)-.1);drive(S(10)-.1,S(11)-.1,128,CH,.9);pulse(S(11)-.1,S(12)-.1,.75,140,45);sad(S(12)-.1,ch(12,'and'),g=.8);drive(ch(12,'and'),aO,132,HO,1,(72,76,79,84,83,79,76,79))
    D9=(E(2)-S(2)-.35)/9;[(kick(a2+i*D9+.05,.6),add(FX,nz(.25,900,5000,i)*bump(int(.25*SR)),a2+(i+.6)*D9,.12),add(FX,tick(1500+i*120),a2+(i+.6)*D9,.2)) for i in range(9)];cr(a2,E(2)-a2+.3,.2);hit(ch(2,'nine'),.4)
    t=ch(4,'jumps');sw(t+.35,.45,0,.7);add(FX,nz(.4,500,4000,5)*np.exp(-q_(.4)*9),t+.75,.4);thud(t+.75,.5);cnt(t+.75,.5);[sw(ch(4,'without')+.3+i*1.5,.2) for i in range(1)];ding(ch(4,'world'),.12);cr(ch(4,'world'),2,.10)
    steps(S(5),ch(5,'dad'),.28,.22);[kick(t,.3) for t in np.arange(ch(5,'dad')+.3,ch(5,'mom'),.63)];sw(ch(5,'mom')+.6,.4,0,.6);sw(ch(5,'mom')+1.3,.3,.3,.9);[add(FX,pop(360+i*50),ch(5,'seven')+i*.09,.3) for i in range(7)]
    cr(S(6)-.1,S(7)-S(6),.13);cnt(ch(6,'twelve'),.7,12);hit(ch(6,'twelve')+.6,.4);[add(FX,pop(360+i*40),ch(6,'and')+.12+i*.11,.4) for i in range(9)]
    neg(ch(7,'they'),.16);sw(ch(7,'so')+.2,.3);h=ch(7,'twenty');L3=(S(8)-.12-h)/3
    for i in range(3):kick(h+(i+.22)*L3,1);cr(h+(i+.5)*L3,L3*.8,.24);hit(h+(i+.55)*L3,.3)
    cnt(ch(8,'thirty'),1.1,24);hit(ch(8,'thirty')+.9,.4);cr(ch(8,'thirty')+.8,2,.14);ding(ch(8,'nobody'),.10);cnt(ch(9,'has'),1.8,20,.09);thud(ch(9,'twenty'),.7);[add(FX,bell(m,.9),ch(9,'he')+i*.26,.08) for i,m in enumerate((84,83,79,76,79))]
    cr(S(10)-.1,S(11)-S(10),.12);hit(ch(10,'norway'),.5);thud(ch(10,'and'),.8);hit(ch(10,'brazil'),.45);beats(S(11)-.1,S(12)-.3,.3,.7)
    for i in(0,1):t=ch(11,'goal',i)-.12;kick(t,1);hit(t+.3,.5);cr(t+.25,1.6,.3)
    [add(FX,drum(58,.6,5),ch(12,'and')+t,.9) for t in np.arange(.1,aO-ch(12,'and')-.2,1.5)];cr(ch(12,'and'),aO-ch(12,'and'),.2);hit(ch(12,'quarter'),.4);ding(ch(12,'first'),.12)
if F=='ryu':
    HO=((45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62));pulse(a2,S(3)-.12,1);sad(S(4)-.1,S(5)-.1);hope(S(5)-.1,S(6)-.1,.9,HO);pulse(S(6)-.1,ch(6,'and'),1,128);sad(ch(6,'and'),S(8)-.1);pulse(S(8)-.1,S(9)-.1,.8,92,40);pulse(S(9)-.1,S(10)-.1,1,132);pulse(S(10)-.1,S(11)-.1,.7,132);sad(S(12)-.1,S(12),g=.01);hope(S(12)-.1,S(13)-.1,1.1,((48,55,60,64),(43,55,59,62),(45,57,60,64),(41,53,57,60)));hope(S(13)-.1,aO,.9)
    water(a2,S(3)-.2,.3);hit(ch(2,'twice'),.8);sw(a2+.5,.2,-.3,.9);wind(S(4)-.1,S(5)-.1,.12);steps(ch(4,'and')+.3,S(5)-.2,.4,.12);water(S(5)-.1,ch(5,'to'),.3);ding(ch(5,'to')+.3,.12);cr
    siren(S(6)-.1,ch(6,'and')-S(6),.05);thud(ch(6,'catch'),.8);q=q_(S(7)-ch(6,'and'));add(FX,lp(rng.standard_normal(len(q)),160)*np.minimum(1,q/.2),ch(6,'and'),.5);thud(ch(6,'back'),.8);add(FX,nz(.3,1500,6000,3)*np.exp(-q_(.3)*12),ch(6,'back'),.25)
    wind(S(7)-.1,ch(7,'this'),.12);steps(S(7),ch(7,'this'),.5,.15);a,b=ch(7,'food'),ch(7,'one',1)+1.2;[add(FX,tick(2300+(i*37)%900,140),t,.10,rng.uniform(-.3,.3)) for i,t in enumerate(np.linspace(a,b,75))];thud(b,.6)
    for t in np.arange(S(8)-.1+.55,S(9)-.2,.909):add(FX,knock(int(t*7)%50,2600),t,.9);add(FX,bell(91,.4),t,.05)
    steps(S(9)-.1,ch(9,'he',1),.2,.35);[(add(FX,knock(3,500),t,.6),add(FX,knock(4,500),t+.12,.5)) for t in np.arange(ch(9,'he',1),S(10)-.2,.62)];q=q_(S(10)-ch(9,'he',1));add(FX,lp(rng.standard_normal(len(q)),220)*np.minimum(1,q/.3),ch(9,'he',1),.4);t=ch(9,'and');[add(FX,clar(m,.8),t,.05) for m in(69,73,76)]
    beats(S(10)-.1,S(11)-.1,.3);thud(ch(10,'but'),.35);thud(ch(10,'shoot'),.45);beats(S(11)-.1,ch(11,'he'),.38,.6);q=q_(1.8);add(FX,(np.sin(2*pi*110*q)+.6*np.sin(2*pi*165.5*q))*bump(len(q))**2,S(11)-.1,.10);sw(S(11)+.9,.2,0,1.6);water(ch(11,'he'),S(12)-.1,.25)
    sw(S(12)+.3,.3,.2,.9);sea(ch(12,'all'),S(13)-.1,.12);hit(ch(12,'america'),.5);ding(ch(12,'america')+.1,.14);[add(FX,tick(2600+(i*53)%700,120),t,.12) for i,t in enumerate(np.arange(S(13),ch(13,'and'),.085))];add(FX,tick(1300,30),ch(13,'and')+.1,.25);ding(ch(13,'charles'),.12)
if F=='cr':
    HO=[(48,55,60,64),(43,55,59,62),(45,57,60,64),(41,57,60,65)];CH=[(40,55,59,64),(48,55,60,64),(43,55,59,62),(50,57,62,66)]
    fado(a2,S(3)-.12);fado(S(4)-.1,S(6)-.1,.9);sad(S(6)-.1,ch(7,'and',1),((40,55,59),(45,57,60),(47,59,63),(40,55,59)));hope(ch(7,'and',1),S(8)-.1,1,HO);fado(S(8)-.1,S(9)-.1,1);drive(S(9)-.1,ch(10,'two'),124,CH,1,(76,79,83,79,78,74,76,71));drive(ch(10,'two'),S(12)-.1,128,CH,.9);drive(S(12)-.1,aO,132,CH,1,(83,79,76,79,86,83,79,78))
    k=ch(2,'knocked');[add(FX,knock(3+i,700),k+i*.31,1.2) for i in range(3)];sw(ch(2,'back')+.1,.3);ding(ch(2,'back')+.35,.10);add(FX,pop(420),S(4),.2);sw(ch(4,'like'),.3);ding(ch(4,'ronald')+.05,.10);[add(FX,bell(m,.8),ch(4,'his')+i*.2,.07) for i,m in enumerate((79,83,86))]
    sea(S(5)-.1,ch(5,'tiny'),.14);[kick(t,.25) for t in np.arange(ch(5,'tiny'),S(6)-.2,.71)];[add(FX,bell(88+i%3,.25),ch(5,'tin')+i*.07,.05) for i in range(6)];sw(S(6)+.8,.35,.3,1.6);cnt(ch(6,'twelve'),.35,8);steps(ch(6,'alone'),ch(6,'and'),.42,.18);q=q_(.7);add(FX,lp(rng.standard_normal(len(q)),140)*(.6+.4*np.sign(np.sin(2*pi*17*q)))*bump(len(q)),ch(6,'hungry'),.8);neg(ch(6,'money'),.13)
    [add(FX,knock(5+i,700),S(7)+.2+i*.31,.9) for i in range(5)];t=ch(7,'and',1);sw(t+.1,.3);ding(t+.3,.12);[add(FX,pop(380+i*50),t+1.0+i*.1,.4) for i in range(4)];hit(ch(7,'edna'),.3);[add(FX,tick(3000,120),t,.22,rng.uniform(-.5,.5)) for t in np.arange(S(8),ch(8,'and'),.11)];cr(S(8)-.1,ch(8,'and')-S(8),.12);sw(ch(8,'find'),.25);ding(ch(8,'dinner'),.12)
    t=ch(9,'five')-.25;[(add(FX,pop(400+i*60),t+i*.16,.4),add(FX,bell(79+i*2,.8),t+i*.16,.08)) for i in range(5)];cr(t,2,.18);hit(t+.7,.4);steps(S(10)-.1,ch(10,'jumps'),.2,.3);j=ch(10,'jumps');sw(j+.4,.55,0,.8);q=q_(2.6);add(MU,strs(76,2.6,1,3000)*.6,j+.4,.12);beats(j+.6,j+2.3,.35,.7);kick(j+2.55,1.1);cr(j+2.8,2,.28);ding(ch(10,'head')+.1,.1);hit(ch(10,'two'),.45)
    cr(S(11)-.1,S(12)-S(11),.12);cnt(ch(11,'forty'),.6,14);t=ch(11,'scores');kick(t,1);hit(t+.3,.45);cr(t+.25,1.6,.28);thud(S(12)+.75,.9);cr(S(12)+.2,2,.2);y=ch(12,'goal');d6=(E(12)-y-.2)/6;[(add(FX,pop(380+i*50),y+i*d6,.4),add(FX,bell(76+i*2,.8),y+i*d6,.09)) for i in range(6)]
    sw(S(13),.25);cnt(ch(13,'nine')-.0,.7,18);t=ch(13,'more');hit(t,.6);cr(t,aO-t,.2);[kick(t+.2+i*.19,.3) for i in range(6)]
if F=='fed':
    CH=[(43,59,62,67),(40,55,59,64),(48,55,60,64),(50,57,62,66)];waltz(a2,S(3)-.12);waltz(S(4)-.1,S(5)-.1,.9);pulse(S(5)-.1,ch(5,'and'),1,120,43);G=((43,58,62),(39,55,58),(48,60,63),(38,54,57));sad(ch(5,'and'),S(7)-.1,G);hope(S(7)-.1,S(8)-.1,1.1,CH);drive(S(8)-.1,S(9)-.1,122,CH,.9,(74,79,78,76,74,71,72,74));waltz(S(9)-.1,ch(9,'and'),.9);sad(ch(9,'snaps')+.3,S(11)-.1,G);drive(S(11)-.1,ch(11,'and'),124,CH,.9);pulse(ch(11,'and'),S(12)-.1,.75,128,43);drive(S(12)-.1,S(13)-.1,138,CH,1,(79,83,86,83,81,78,79,74));waltz(S(13)-.1,aO,1.1,156)
    [pk(t,.6) for t in np.arange(a2+.16,ch(2,'until'),.8)];cr(a2,ch(2,'until')-a2,.13);[add(FX,bub(.12,i),ch(2,'until')+.1+i*.17,.12) for i in range(9)];ding(ch(2,'bath'),.10);[kick(ch(4,'ball')+i*.35,.25/(i+1)) for i in range(3)];steps(ch(4,'ball'),ch(4,'ball')+1.2,.18,.25);cr(S(4)-.1,3.5,.06)
    neg(ch(5,'angry'),.15);t=ch(5,'throws');sw(t+.3,.5);add(FX,knock(3,1900),t+.75,1.3);[add(FX,knock(9+i,1700),t+.95+i*.13,.6/(i+1)) for i in range(4)];q=q_(1.0);add(FX,nz(1.0,300,1600,5)*bump(int(1.0*SR))**2,S(6)+1.0,.3);thud(S(6)+1.4,.5)
    t=ch(6,'roger');add(FX,nz(S(7)-t,900,7000,6),t,.09);steps(t,S(7)-.2,.26,.3);cnt(ch(6,'twenty'),.35,8);t=ch(7,'wins');hit(t,.5);cr(S(7)-.1,S(8)-S(7),.13);cr(t,2,.22);sw(S(8),.3);cnt(ch(8,'two')+.1,1.3,28);hit(ch(8,'two')+1.35,.4);[sw(S(8)+.4+i*.5,.12,(-.4,.4)[i%2]) for i in range(6)]
    [add(FX,bub(.12,i),S(9)+i*.23,.10) for i in range(12)];cnt(ch(9,'thirty'),.4,8);t=ch(9,'snaps');add(FX,knock(4,3000),t+.08,1.6);add(FX,tick(700,30),t+.08,.6);hit(t+.08,.6);[add(FX,np.sin(2*pi*980*q_(.12)),t,.09) for t in np.arange(S(10),ch(10,'later'),.7)];[add(FX,nz(.14,1500,7000,i)*bump(int(.14*SR)),ch(10,'six')+i*.2,.2) for i in range(6)];sw(ch(10,'and')+.4,.45,0,.6);thud(ch(10,'and')+.5,.7)
    cr(S(11)-.1,ch(11,'and')-S(11),.13);hit(S(11)+.05,.4);hit(ch(11,'against'),.45);beats(ch(11,'and'),S(12)-.2,.3,.7);[pk(t,.6) for t in np.arange(S(12),ch(12,'at'),.588)];g5=(E(12)-S(12)-.9)/5;[add(FX,bell(79+i*2,.6),S(12)-.1+i*g5,.12) for i in range(5)];t=ch(12,'at');hit(t,.6);cr(t,S(13)-t+.6,.26);[(add(FX,pop(380+i*30),ch(13,'won')+i*.1,.35)) for i in range(10)]
    t=ch(13,'pizza');ding(t,.14);cr(t,aO-t,.13);[add(FX,pop(500),ch(13,'there')+i*.12,.3) for i in range(3)]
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
