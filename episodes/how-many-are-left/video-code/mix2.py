# sound for "How Many People Are Left?" - everything is made here with numbers, no bought sounds
import json,sys,numpy as np,subprocess,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
SR=48000;d=json.load(open('tl.json'));L=d['L'];D=d['dur'];N=int(D*SR)+SR*3;rng=np.random.default_rng(9)
S=lambda i:L[i]['s'];E=lambda i:L[i]['e'];P=lambda i,k:L[i]['p'][k][0];pi=np.pi
fx=np.zeros((N,2),np.float32);mus=np.zeros((N,2),np.float32);sil=np.ones(N,np.float32)
def F(x,f,k):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def env(n,a,r):e=np.ones(n);a=max(1,min(n,int(a*SR)));r=max(1,min(n,int(r*SR)));e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
def add(b,x,t,g=1.,p=0.):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n<=0:return
    a=(p+1)*pi/4;b[i:i+n,0]+=x[:n]*g*np.cos(a)*1.414;b[i:i+n,1]+=x[:n]*g*np.sin(a)*1.414
T=lambda l:np.arange(int(l*SR))/SR
W=lambda l:rng.normal(size=int(l*SR))
hz=lambda m:440*2**((m-69)/12)
def hush(a,b,g=.05):i,j=int(a*SR),int(b*SR);sil[i:j]=np.minimum(sil[i:j],g)
def slow(l,per,lo=0,hi=1):n=int(l*SR);k=int(l/per)+3;return np.interp(np.arange(n)/SR/per,np.arange(k),lo+(hi-lo)*rng.random(k))
# ---- instruments
def saw(m,l,dt=.004,br=900):
    t=T(l);x=0
    for q in(-dt,0,dt*1.07):x=x+2*((hz(m)*(1+q)*t+rng.random())%1)-1
    return F(x,br,'low')/3
def drone(a,b,ms,g,br=380):
    l=b-a
    for i,m in enumerate(ms):
        x=saw(m,l,.003+.001*i,br)*slow(l,2.7,.45,1)+.6*np.sin(2*pi*hz(m)*T(l)+3*np.sin(.3*T(l)));add(mus,x*env(len(x),min(1.6,l/3),min(1.8,l/3)),a,g/len(ms)*1.5,(-.5,.5,0,-.7,.7)[i%5])
def choir(a,b,ms,g):   # soft voices : aah
    l=b-a
    for i,m in enumerate(ms):
        t=T(l);v=1+.006*np.sin(2*pi*(4.7+.3*i)*t+i)*np.minimum(1,t);x=2*((np.cumsum(hz(m)*v)/SR+rng.random())%1)-1
        x=F(x,[650,850],'band')+.7*F(x,[1050,1250],'band')+.25*F(x,[2500,2900],'band');add(mus,x*env(len(x),min(1.2,l/3),min(1.5,l/3)),a,g/len(ms)*2.2,(-.6,.6,0,.3)[i%4])
def strings(t,ms,l,g,trem=0,br=2600,at=.12):
    for i,m in enumerate(ms):
        x=saw(m,l,.005,br);
        if trem:x*=.55+.45*np.sin(2*pi*(trem+.4*i)*T(l))
        add(mus,x*env(len(x),at,min(.5,l/3)),t,g/len(ms)*1.7,(-.6,.6,-.2,.2,0)[i%5])
def piano(t,m,g=.3,l=3.4,p=0):q=T(l);f=hz(m);x=sum(a*np.sin(2*pi*f*k*(1+.0004*k*k)*q)*np.exp(-q*(1.0+.8*k)) for k,a in((1,1),(2,.5),(3,.26),(4,.13),(5,.06)));add(mus,x*env(len(x),.005,.3),t,g,p)
def mbox(t,m,g=.12,p=.3):q=T(2.2);f=hz(m);x=np.sin(2*pi*f*q)*np.exp(-q*2.4)+.3*np.sin(2*pi*f*3.01*q)*np.exp(-q*7);add(mus,x*env(len(x),.002,.2),t,g,p)
RHY=[64,64,67,64,67,64,60,62,64,67,64,62]          # a little counting rhyme of our own
def rhyme(t,st=.62,g=.10,dn=0,upto=12):
    for i,m in enumerate(RHY[:upto]):mbox(t+i*st*(1+.04*np.sin(i*2.3)),m+12+dn-(.35 if i%5==3 else 0),g,.4*np.sin(i))
def boom(t,g=1.,l=3.):
    q=T(l);x=np.sin(2*pi*np.cumsum(34+70*np.exp(-q*16))/SR)*np.exp(-q*1.9)+F(rng.normal(size=len(q)),160,'low')*3*np.exp(-q*4);add(fx,np.tanh(x*1.4)*env(len(q),.002,.4),t,g)
def metal(t,g=.5,f=61,l=4.):
    q=T(l);x=sum(a*np.sin(2*pi*f*r*q+rng.random()*6)*np.exp(-q*k) for r,a,k in((1,1,.9),(1.41,.7,1.1),(2.23,.6,1.5),(3.17,.5,2.),(4.7,.35,2.8),(6.3,.25,3.6)));add(fx,x*env(len(q),.003,.5),t,g*.4)
def sting(t,g=1.,l=1.7):
    strings(t,[56,57,62,63,68,69,75,81],l,.9*g,15,7000,.008);boom(t,1.1*g);metal(t,.9*g,83)
    x=W(.5);q=T(.5);add(fx,F(x,[900,7000],'band')*np.exp(-q*9),t,.35*g)
def riser(a,b,g=.2):n=int((b-a)*SR);q=np.linspace(0,1,n);add(fx,F(rng.normal(size=n),[600,5000],'band')*q**2.6,a,g);x=saw(45,b-a,.01,2500)*0;f=np.cumsum(90*2**(q*1.6))/SR;add(mus,F(2*(f%1)-1,1800,'low')*q**2*.6,a,g)
def heart(t,g=.8):
    for o,k in((0,1),(.2,.7)):q=T(.35);add(fx,np.sin(2*pi*np.cumsum(42+60*np.exp(-q*40))/SR)*np.exp(-q*13),t+o,g*k)
def breath(t,l=1.2,g=.25,p=0,ins=1):q=np.linspace(0,1,int(l*SR));e=(q**1.6*(1-q)**.5 if ins else q**.4*(1-q)**1.5);x=F(rng.normal(size=len(q)),[700,3600] if ins else[400,2200],'band');add(fx,x*e/e.max(),t,g,p)
# ---- things
def click(t,g=.8,p=0):    # big old switch
    q=T(.35);x=F(rng.normal(size=len(q)),[1200,8000],'band')*np.exp(-q*160)+.9*np.sin(2*pi*190*q)*np.exp(-q*38)+.4*np.sin(2*pi*1430*q)*np.exp(-q*60);add(fx,x,t,g,p)
def clunk(t,g=.5,p=0):click(t,g,p);q=T(1.1);add(fx,(np.sin(2*pi*73*q)+.5*np.sin(2*pi*141*q))*np.exp(-q*5),t,g*.55,p)
def buzz(a,b,g=.03,p=0):
    l=b-a
    if l<.05:return
    q=T(l);x=np.tanh(3*np.sin(2*pi*50*q))*.4+.5*np.sin(2*pi*100*q)+.35*np.sin(2*pi*200*q)+.2*np.sin(2*pi*400*q)+.12*np.sin(2*pi*1200*q);add(fx,x*slow(l,.4,.75,1)*env(len(q),.02,.03),a,g,p)
def crackle(t,l=.5,g=.3,p=0):
    x=np.zeros(int(l*SR));
    for i in rng.integers(0,len(x)-900,int(26*l)):q=np.arange(900)/SR;x[i:i+900]+=F(rng.normal(size=900),3000,'high')*np.exp(-q*300)*rng.random()
    add(fx,x,t,g,p)
def die(t,g=.6,p=0):       # a lamp dies
    crackle(t-.05,.45,g*.8,p);q=T(.5);f=100*np.exp(-q*3);add(fx,np.tanh(2*np.sin(2*pi*np.cumsum(f*4)/SR))*np.exp(-q*6),t,g*.25,p);clunk(t+.27,g*.9,p)
def step(t,g=.2,p=0,k='wet'):
    q=T(.16);x=F(rng.normal(size=len(q)),{'wet':[250,3200],'stone':[120,1500],'wood':[90,900],'bare':[160,700]}[k],'band')*np.exp(-q*(26 if k!='bare' else 34))*np.minimum(1,q*400)
    x=x+.6*np.sin(2*pi*(95 if k!='wood' else 140)*q)*np.exp(-q*45);add(fx,x,t,g,p)
    if k=='wet':q=T(.12);add(fx,F(rng.normal(size=len(q)),[1500,7000],'band')*np.exp(-q*40),t+.03,g*.35,p)
def run(a,b,st=.21,g=.24,k='wet'):
    t=a;i=0
    while t<b:step(t,g*(.85+.3*rng.random()),(-.25,.25)[i%2],k);step(t+st*.47,g*.75,(.3,-.3)[i%2],k);t+=st*1.55;i+=1
def walk(a,b,st=.56,g=.14,k='wet',n=2):
    for j in range(n):
        t=a+j*.19
        while t<b:step(t,g*(.8+.4*rng.random()),-.3+.3*j,k);t+=st+.02*j
def crowdstep(t,g=.5):
    for i in range(60):step(t+rng.random()*.10,g*.10,rng.uniform(-1,1),'stone')
    q=T(.5);add(fx,np.sin(2*pi*52*q)*np.exp(-q*9),t,g*.8)
def wind(a,b,g):
    l=b-a
    for i,(f,w) in enumerate(((240,.10),(410,.06),(700,.05),(1150,.04))):x=F(W(l),[f*(1-w),f*(1+w)],'band')*slow(l,2.1+.7*i,.05,1)**2;add(fx,x*env(len(x),min(.8,l/3),min(.8,l/3)),a,g*(1,.9,.6,.35)[i]*2.2,(-.6,.6,-.3,.3)[i])
def air(a,b,g,f=300):x=F(W(b-a),f,'low');add(fx,x*env(len(x),min(.5,(b-a)/3),min(.5,(b-a)/3)),a,g)
def drops(a,b,g=.12,dens=.7):
    t=a+rng.random()
    while t<b:
        q=T(.12);f=900+rng.random()*1100;add(fx,np.sin(2*pi*np.cumsum(f*(1+q*6))/SR)*np.exp(-q*38),t,g*(.4+.6*rng.random()),rng.uniform(-.8,.8));t+=(.4+rng.random()*2)/dens
def creak(t,l=1.2,g=.2,f=150,p=0):q=T(l);ph=np.cumsum(f*(.6+.5*np.sin(pi*q/l*1.4))*(1+.35*slow(l,.05,-1,1)))/SR%1;x=F((ph<.07)*1.,[350,2600],'band');x+=.5*F((ph<.07)*1.,[180,330],'band');add(fx,x*env(len(q),.12,.3),t,g,p)
def tone(t,l,f,g,p=0):q=T(l);add(fx,np.sin(2*pi*f*q)*env(len(q),.3,.5),t,g,p)
def knock(t,g=.8,p=0,m=1):q=T(.5);x=np.sin(2*pi*105*q)*np.exp(-q*22)+.6*np.sin(2*pi*287*q)*np.exp(-q*30)+.4*m*np.sin(2*pi*533*q)*np.exp(-q*14)+F(rng.normal(size=len(q)),[300,2500],'band')*np.exp(-q*70)*.6;add(fx,x,t,g,p)
def wipe(t,g=.14):q=np.linspace(0,1,int(.5*SR));add(fx,F(rng.normal(size=len(q)),[250,1800],'band')*np.sin(pi*q)**2,t-.25,g)
def car(a,b,g=.10):q=T(b-a);x=np.tanh(2*np.sin(2*pi*np.cumsum(38+3*np.sin(.9*q))/SR)+np.sin(2*pi*np.cumsum(76+6*np.sin(.9*q))/SR));add(fx,(F(x,420,'low')+.5*F(rng.normal(size=len(q)),500,'low'))*env(len(q),.8,1.2),a,g)
def clock(a,b,g=.12):
    t=a;i=0
    while t<b:q=T(.06);add(fx,(np.sin(2*pi*(2300 if i%2 else 1800)*q)+F(rng.normal(size=len(q)),3000,'high')*.5)*np.exp(-q*95),t,g,.3);t+=1.;i+=1
def bird(t,g=.03,p=0):
    for i,(a,b) in enumerate(((2700,3500),(3300,2800),(3000,3900))):q=T(.1);add(fx,np.sin(2*pi*np.cumsum(np.linspace(a,b,len(q)))/SR)*env(len(q),.01,.04),t+i*.14,g,p)

# ==================== new things for this film
def nums():    # the same number curve as in the picture
    NC=[(7.45,1),(30.95,1),(34.85,1),(42.35,1),(164.85,1),(173.98,1),(175.82,1)];t=179.5
    CV=[[179,4009],[196,3905],[216,3400],[231,3060],[233.6,2210],[236,1960],[262,1204],[287,612],[326,88],[333,31],[342,12],[344,10]];last=4009
    while t<344:
        k=next(i for i,q in enumerate(CV) if q[0]>t);a,b=CV[k-1],CV[k];v=round(a[1]+(b[1]-a[1])*(t-a[0])/(b[0]-a[0]))
        if v!=last:NC.append((t,0));last=v
        t+=.45
    return NC+[(345.42,1),(346.15,1),(346.92,1),(361,.6),(369,.6),(378.2,1)]
def flap(t,g=.6,p=0,big=1):    # one leaf of the board falls
    n=3 if big else 1
    for i in range(n):q=T(.22);x=F(rng.normal(size=len(q)),[900,6500],'band')*np.exp(-q*120)+.8*np.sin(2*pi*230*q)*np.exp(-q*44)+.35*np.sin(2*pi*980*q)*np.exp(-q*60);add(fx,x,t+i*.055+rng.random()*.01,g*(1 if i==n-1 else .45),p)
    if big:q=T(1.4);add(fx,(np.sin(2*pi*88*q)+.4*np.sin(2*pi*176*q))*np.exp(-q*4.5),t+.12,g*.5,p)
def snow_(t,g=.2,p=0):
    q=T(.24);x=F(rng.normal(size=len(q)),[600,4200],'band')*np.exp(-((q-.05)/.05)**2)*(.35+.65*(rng.random(len(q))>.90)*2.2);x=F(x,5200,'low')+.5*np.sin(2*pi*80*q)*np.exp(-q*40);add(fx,x,t,g,p)
def wsnow(a,b,st=.55,g=.16,n=1):
    for j in range(n):
        t=a+j*.17
        while t<b:snow_(t,g*(.8+.4*rng.random()),-.3+.3*j);t+=st+.02*j
def rsnow(a,b,g=.26,st=.29,n=2):
    for j in range(n):
        t=a+j*.13;i=0
        while t<b:snow_(t,g*(.8+.4*rng.random()),(-.3,.3)[(i+j)%2]);step(t,g*.35,0,'stone');t+=st*(1+.03*j);i+=1
def bell(t,f=1650,g=.2,p=0,l=1.6):q=T(l);x=sum(a*np.sin(2*pi*f*r*q)*np.exp(-q*k) for r,a,k in((1,1,3),(2.0,.5,4),(2.76,.6,5),(5.4,.35,8)));add(fx,x*env(len(q),.002,.2),t,g,p)
def tower(t,g=.5):q=T(6.5);f=131;x=sum(a*np.sin(2*pi*f*r*q+r)*np.exp(-q*k) for r,a,k in((.5,.8,.5),(1,1,.7),(1.19,.6,1.0),(1.5,.45,1.2),(2,.6,1.5),(2.52,.35,2.2),(3.0,.3,2.6),(4.1,.2,4)));add(fx,x*env(len(q),.004,1.5),t,g*.5)
def hiss(t,l=.9,g=.3,p=0):q=np.linspace(0,1,int(l*SR));add(fx,F(rng.normal(size=len(q)),[2500,9000],'band')*np.sin(pi*q)**.5*(.8+.2*np.sin(2*pi*31*q)),t,g,p)
def yowl(t,l=1.3,g=.3,p=0,b=520):   # the cat screams
    q=T(l);u=q/l;f=b*(1+.55*np.sin(pi*u)**.7)*(1+.035*np.sin(2*pi*23*q)+.02*slow(l,.03,-1,1));ph=np.cumsum(f)/SR;x=2*(ph%1)-1;x=np.tanh(2*(F(x,[800,1500],'band')*1.6+F(x,[2300,3600],'band')*1.4+.2*x));add(fx,x*env(len(q),.08,.35),t,g*.55,p)
def purr(a,b,g=.06,p=.3):q=T(b-a);x=F(rng.normal(size=len(q)),[60,420],'band')*(.5+.5*np.sin(2*pi*25*q))*(.7+.3*np.sin(2*pi*.6*q));add(fx,x*env(len(q),.3,.4),a,g*3,p)
def gust(a,b,g=.7):
    q=np.linspace(0,1,int((b-a)*SR));e=np.sin(pi*q)**1.5
    for f,w,p in((300,.5,-.5),(700,.4,.5),(1700,.4,0),(4000,.5,.2)):add(fx,F(rng.normal(size=len(q)),[f*(1-w),f*(1+w)],'band')*e,a,g*.6,p)
def chain(a,b,g=.25):
    t=a
    while t<b:q=T(.12);add(fx,sum(np.sin(2*pi*f*q) for f in(1900+rng.random()*300,3100,4300))*np.exp(-q*50)*.4+F(rng.normal(size=len(q)),2000,'high')*np.exp(-q*70),t,g*(.6+.5*rng.random()),-.4);t+=.115
def clap(a,b,g=.05):
    for i in range(int((b-a)*42)):q=T(.05);add(fx,F(rng.normal(size=len(q)),[900,3800],'band')*np.exp(-q*120),a+rng.random()*(b-a),g*(.5+rng.random()),rng.uniform(-.9,.9))
def keysnd(t,g=.12,n=7):
    for i in range(n):q=T(.25);f=2600+rng.random()*2600;add(fx,(np.sin(2*pi*f*q)+.6*np.sin(2*pi*f*1.51*q))*np.exp(-q*24),t+rng.random()*.35,g*.6,.3)
def wood(t,g=.6,p=0):q=T(.4);add(fx,np.sin(2*pi*170*q)*np.exp(-q*28)+.5*np.sin(2*pi*410*q)*np.exp(-q*40)+.4*F(rng.normal(size=len(q)),[400,3000],'band')*np.exp(-q*90),t,g,p)
def fire_(a,b,g=.05):
    x=F(W(b-a),260,'low')*.6;add(fx,x*env(len(x),.3,.3),a,g)
    for i in range(int((b-a)*5)):q=T(.03);add(fx,F(rng.normal(size=len(q)),2500,'high')*np.exp(-q*200),a+rng.random()*(b-a),g*4*rng.random(),.4)
def potc(t,g=.8,f=690):q=T(1.6);add(fx,sum(a*np.sin(2*pi*f*r*q+r)*np.exp(-q*k) for r,a,k in((1,1,5),(1.58,.7,6),(2.41,.6,8),(3.3,.5,10),(4.9,.3,14)))+F(rng.normal(size=len(q)),1500,'high')*np.exp(-q*120),t,g*.45,-.2)
SONG=[67,72,71,69,67,64, 65,69,67,65,64,62, 64,67,72,74,72,71, 69,67,65,62,60];BT=[1,1,.5,.5,2,1, 1,1,.5,.5,2,1, 1,1,1,.5,.5,2, 1,.5,.5,1,3]
def song(t,st=.5,g=.12,upto=23,tr=0,bad=0,inst=mbox):     # Mum's song
    for i in range(upto):
        inst(t,SONG[i]+tr-(bad*.6 if i%4==3 else 0),g,.3*np.sin(i));
        if i%3==0:inst(t,SONG[i]+tr-(12 if i%2 else 15),g*.6,-.2)
        t+=BT[i]*st
    return t
def pulse(a,b,st,m,g):
    t=a;i=0
    while t<b:q=T(.26);x=saw(m+(0,0,1,0,0,3,1,0)[i%8],.26,.004,700)*np.exp(-q*8);add(mus,x,t,g*(1.2 if i%4==0 else .8),(-.2,.2)[i%2]);t+=st;i+=1
    t=a
    while t<b:heart(t,g*1.2);t+=st*4
def talkers(a,b,g=.03):    # people talk far away : no real words
    for v in range(7):
        t=a+rng.random();f0=rng.choice([110,125,190,210,230]);pn=rng.uniform(-.9,.9)
        while t<b-.4:l=.10+rng.random()*.16;q=T(l);f=f0*(1+.15*rng.uniform(-1,1));x=2*((f*q)%1)-1;c=rng.uniform(450,1500);add(fx,F(x,[c*.75,c*1.3],'band')*env(len(q),.02,.05),t,g,pn);t+=l+rng.random()*.12+(.7 if rng.random()<.12 else 0)
# ==================== the film
for t,b in nums():
    if not 179<t<344 or (194.5<t<198.2) or (231.8<t<235.4):flap(t,.75 if b else .30,rng.uniform(-.3,.3),b)
# hook
wind(0,19.8,.13);drone(0,8.2,[33,40,45],.42);boom(.05,.8,3.5);metal(.1,.4,55);creak(4.3,1.3,.12,95,.3);chain(4.6,5.0,.10);hush(6.95,7.40,.05);boom(7.5,.9);strings(7.5,[56,57,63],1.9,.30,10);drone(8.2,14.5,[28,29,40],.42)
[heart(x,.55) for x in np.arange(10.6,14.4,.92)];boom(P(3,2)-.15,.8);strings(P(3,2)-.12,[53,54,60,65],2.0,.42,11);riser(15.1,16.5,.2);boom(16.5,1.2,4);metal(16.55,.8,49);choir(16.5,19.9,[45,52,57,60],.34);song(17.0,.26,.09,8,0,1);[clunk(16.95+i*.30,.35,(-.6,.6)[i%2]) for i in range(7)]
# the day : friendly
wind(19.6,68,.05);talkers(24.4,68,.022);[choir(a,b,c,.12) for a,b,c in((19.6,24.6,[60,64,67]),(28.6,33,[57,60,64]),(38,43.6,[60,65,69]))]
def plucks(t0,ch,st=.36,g=.16):
    t=t0
    for c in ch:
        for k in(0,2,1,2,0,2,1,2):piano(t,c[k],g*(1.15 if k==0 else .8),1.6,(-.3,0,.3)[k]);t+=st
    return t
plucks(19.8,[(48,64,67),(45,60,64),(53,65,69),(55,62,67),(48,64,67),(45,60,64),(53,65,69),(55,65,71)])
plucks(43.7,[(45,60,64),(53,60,65),(48,64,67),(55,62,71),(45,60,64),(53,60,65),(48,64,67),(55,62,67)])
wsnow(28.7,31.8,.56,.14);wsnow(32.0,35.7,.55,.18);clap(39.8,42.9,.055);[bell(38.55+i*.35,1720+(i%2)*40,.20,.2) for i in range(8)]
[ (snow_(55.3+(i+.88)*.92,.34),wood(55.3+(i+.88)*.92,.10)) for i in range(5)];snow_(60.72,.45);piano(60.75,48,.2);piano(60.8,67,.15)
hush(61.6,61.75,.3);fire_(64.4,66.5,.05);clock(64.5,66.4,.12);[piano(t,m,.17) for t,m in((61.9,57),(62.9,60),(64.5,53),(65.5,52),(67.0,48),(67.7,60))]
# evening
drone(68.4,84.5,[33,45,52],.22);keysnd(69.4,.14,9);keysnd(71.6,.10,5);[piano(t,m,.18) for t,m in((68.7,57),(70.3,64),(72.0,60),(73.6,59))];wind(68,126,.06);boom(P(15,2)-.1,.55);drone(P(15,2)-.2,81.6,[28,34,40],.34);creak(79.4,1.4,.10,90)
[ (click(85.06+i*.28,.25,(.4,-.4)[i%2]),mbox(85.06+i*.28,(72,76,79,84,88,91,84,79)[i],.06)) for i in range(8)]
song(87.0,.50,.11,23);choir(85,103,[60,64,67],.08);drone(85,118,[36,43,48],.14);wsnow(84.8,87.2,.56,.13);talkers(84.8,96,.02);fire_(87.4,95.6,.04);q=T(.4);[add(fx,F(rng.normal(size=int(.09*SR)),[1500,6000],'band')*env(int(.09*SR),.01,.05),92.2+i*.42,.12) for i in range(2)]
wsnow(103.5,106.4,.58,.13);hiss(106.95,1.1,.42,.2);yowl(107.0,.7,.20,.2,620);boom(106.95,.3);purr(108.5,110.4,.09);song(104.2,.5,.07,12,0,0)
[tower(110.6+i*.95,.42 if i<4 else .30) for i in range(10)];creak(114.3,.8,.10,120);creak(116.2,.8,.10,110);drone(110.4,120,[36,43,48],.18);[piano(t,m,.15) for t,m in((112,60),(114.4,64),(116.8,67),(118.2,65))]
chain(120.0,122.2,.30);creak(120.0,2.2,.22,70,-.2);boom(122.2,.6);metal(122.2,.4,70,2.5);clunk(123.72,.5,.1);clunk(124.57,.6,.1);keysnd(124.7,.08,4);drone(119.8,125.4,[33,40,45],.25)
# the man
fire_(125.1,128.6,.05);hush(125.0,125.5,.4);[knock(126.35+i*.38,.95,.5) for i in range(3)];boom(126.35,.4);drone(126.4,146.9,[28,33,34],.40);wind(128.5,163,.12);wsnow(128.8,131.0,.58,.15);tone(133.4,5.5,1480,.006);[heart(x,.38) for x in np.arange(133.6,146,1.05)]
boom(S(26)-.15,.5);strings(P(26,1)-.05,[45,46],1.9,.16,6,800);boom(P(28,1)-.05,.4);strings(147.4,[56,57,63],3.6,.24,7,1800,2.2);choir(147.2,151.3,[44,45,51],.26);hush(151.2,151.7,.15);drone(151.6,157.0,[33,34],.22);song(152.2,.62,.055,5,-3,1);hush(154.85,155.0,.2);piano(155.1,45,.30);piano(155.12,57,.16);boom(155.1,.45)
gust(156.9,160.3,1.0);riser(156.7,158.1,.14);boom(158.15,.7);wind(160,163.6,.16);drone(160,163.5,[28,40],.26);hush(163.35,164.75,.12);boom(164.95,.9);strings(164.95,[56,57,62,63],2.2,.38,12);metal(164.95,.4,61);drone(165.4,173.4,[28,29,40],.42);boom(166.45,.6)
[chain(169.4+i*.3,169.5+i*.3,.35) for i in range(3)];metal(169.4,.12,140,1.2);[add(fx,F(rng.normal(size=int(.22*SR)),[1800,7000],'band')*env(int(.22*SR),.05,.1),t,.10) for t in(171.0,171.7,172.3)];boom(173.98,.5);boom(175.82,.6);riser(175.9,177.0,.12)
pulse(176.95,179.7,.2,33,.55);rsnow(176.95,179.5,.26,.30,1);breath(178.4,.6,.14,0,0);[knock(179.62+i*.16,.6,.3) for i in range(4)];creak(180.3,.9,.18,115,.4);hush(181.95,182.3,.3);fire_(180.3,224.5,.03)
drone(182.2,199.4,[33,40,41],.30);boom(P(40,1)-.1,.6);strings(P(40,1)-.05,[56,57],1.6,.2,9);boom(P(41,1)-.12,.7);choir(195.4,198,[44,51,56],.28);drone(199.4,208.3,[28,29,40],.36);choir(199.6,208.2,[45,46,52],.20);song(199.8,.5,.05,14,-3,1);[add(fx,F(rng.normal(size=int(.4*SR)),[1200,5000],'band')*env(int(.4*SR),.15,.2),t,.09,-.3) for t in(202.5,203.2)];boom(P(43,3)-.1,.4);strings(P(43,4)+.4,[62,63,69],1.6,.18,10)
drone(208.3,216,[33,40,45],.26);choir(212.6,216,[57,61,64,69],.26);boom(215.95,.8);[clunk(216.1+i*.28,.4,(-.5,.5)[i%2]) for i in range(10)];drone(216,219.4,[27,28],.45);[piano(t,m,.22) for t,m in((219.6,57),(220.8,60),(222.0,52),(223.2,51),(225.3,57),(226.4,56))];drone(219.4,229,[33,45],.26);tone(226.8,2.2,1245,.007)
# the clues
pulse(229.0,235.4,.2,33,.55);rsnow(229.0,232.0,.24,.30,1);riser(232.0,233.9,.12);boom(233.9,.7);wind(229,295,.10)
hush(235.2,235.6,.1);[tower(235.7+i*.70,.60) for i in range(12)];drone(235.5,244.4,[28,33,40],.34);boom(239.0,.5);strings(239.05,[56,57,63],2.4,.30,8);strings(P(50-0,0)-.05,[57,58,64],2.0,.2,11)
hush(243.9,244.4,.3);drone(244.3,254.7,[33,34,45],.32);fire_(244.3,255,.03);song(244.8,.55,.055,8,-3,1);tone(250.4,4,1480,.008);boom(P(53,1)-.05,.35);boom(P(53,2)-.05,.6);strings(255.2,[44,45,56,57,63],4.6,.38,9,3600,2.8);choir(255.4,260,[44,45,51],.30);riser(258.2,260.0,.2);boom(260.0,1.0);pulse(260.0,263.0,.18,34,.6);rsnow(260.0,262.9,.26,.29,1);breath(262.4,.6,.16,0,0)
drone(262.9,275,[28,29,40],.40);tone(263.2,5,988,.006);boom(P(56,1)-.05,.6);strings(P(56,1)-.05,[62,63,68],2.4,.26,10);boom(P(57,0)+.1,.4);choir(269.2,278.6,[45,46,52,57],.28);creak(274.6,1.0,.2,100,.4);strings(276.4,[56,57],2,.18,8)
[knock(279.2+a,.55,-.3) for a in(.17,.52,.87,1.77,2.12,2.47)];[knock(t,.5,-.2) for t in(284.0,284.3)];drone(278.8,286.6,[33,34,40],.34);strings(284.4,[57,58,63],2.0,.26,10);hush(286.3,286.6,.2);hiss(286.7,1.6,.40,-.1);yowl(287.0,1.5,.34,-.1);yowl(289.0,1.0,.28,.2,600);yowl(290.4,1.9,.42,0,560);boom(286.6,.7);drone(286.6,293,[28,29],.4);hush(292.6,293.0,.1);boom(293.0,.6);heart(293.9,.8);heart(294.6,.7)
# Timo
air(294.9,326,.06);creak(295.0,.9,.16,140,-.3);[step(t,.16,.1,'wood') for t in(296.2,297.0,297.7,298.5)];drone(294.9,306.5,[33,40,41],.22);clock(295.2,313.8,.07);[creak(t,.7,.09,f) for t,f in((297.7,95),(300.9,120))];fire_(295,322,.03);wood(301.55,.4,.2);[piano(t,m,.17) for t,m in((301.8,57),(303.2,64),(304.6,63),(307.0,57),(309.3,60),(310.3,64))]
choir(311.0,314.2,[57,60,64],.18);song(311.2,.5,.09,5);x=314.25+.42;potc(x,1.2);potc(x+.28,.9,720);potc(x+.52,.6,705);potc(x+.70,.45,730);[potc(x+.9+i*.12,.25-.02*i,690+i*8) for i in range(8)];boom(x,.5);hush(316.3,316.6,.3)
[piano(t,m,.17) for t,m in((316.9,57),(318.2,60),(319.2,65),(320.2,64))];[add(fx,F(rng.normal(size=int(.35*SR)),[900,4200],'band')*env(int(.35*SR),.1,.2),t,.08) for t in(318.0,318.5)]
hush(321.6,322.0,.1);[knock(322.35+i*.42,1.0,0) for i in range(3)];boom(322.3,.5);drone(322.4,329,[28,29],.42);boom(P(70,1)-.05,.7);strings(P(70,1),[56,57,62],1.6,.26,11);[knock(326.0+a,.8,.1) for a in(.2,.98)];strings(326.9,[44,45,57,58,63],2.0,.42,13);riser(327.2,328.9,.3)
# the street
boom(328.9,1.0);pulse(328.9,338.4,.175,33,.70);rsnow(328.9,332.7,.30,.27);[creak(330.0+i*.05,.9,.13,90+i*7,(-.8,.8)[i%2]) for i in range(9)];boom(330.4,1.0);metal(330.4,.5,73);sting(330.38,.45,1.2);breath(331.8,.6,.16,0,0);wind(329,380,.12)
drone(332.7,343,[27,28,39],.44);choir(332.8,343,[44,45,51,52],.34);[crowdstep(t,.45) for t in(333.0,333.6,334.2)];rsnow(338.4,342.7,.12,.27,1);strings(338.4,[56,57,63,64],4.4,.30,9,3000,1.5);[boom(P(73,i)-.05,.45) for i in(1,2,3)]
riser(343.0,344.8,.22);hush(344.6,345.3,.2);[boom(t,.8) for t in(345.42,346.15,346.92)];pulse(347.6,353.0,.19,34,.62);rsnow(349.6,351.6,.28,.27);knock(358.0,1.1,.2);metal(358.0,.4,90,2);chain(358.25,358.55,.25);drone(352.6,358.3,[33,34],.32)
hush(358.6,358.9,.4);[piano(t,m,.23) for t,m in((359.0,57),(360.2,60),(361.4,64),(362.4,62),(363.5,60),(364.6,57),(366.2,53),(367.4,60),(368.7,65),(369.8,64))];choir(359,370.4,[57,60,64],.18);drone(358.8,370.6,[33,40,45],.28);hush(370.4,371.0,.0);wind(370.6,374,.14);tone(371,3,1175,.008)
drone(373.9,378.1,[33,41,45],.30);[piano(t,m,.22) for t,m in((374.3,57),(375.6,56),(376.9,53))];strings(376.4,[53,56,60],1.8,.2,0,1600,.8);boom(378.25,1.1);strings(378.25,[44,45,56,57,63],2.4,.44,12);hush(379.6,380.0,.0);boom(380.05,1.0,4)
# one
air(380,429,.07);fire_(380,429,.045);clock(382.4,425,.14);drone(382.2,398,[28,33,34],.32);boom(P(83,1)-.05,.4);[piano(t,m,.18) for t,m in((383.0,45),(387.0,46),(389.4,57),(391.0,56),(392.6,52))];tone(391.9,3,1245,.007);[heart(x,.5) for x in np.arange(389,397.6,.95)];strings(P(85,2)-.05,[56,57,63],2.4,.22,8)
hush(397.4,398.1,.05);boom(398.0,.8);drone(398,409.4,[27,28,39],.42);strings(399.6,[45,46],2.0,.22,6,900);choir(401.4,409.2,[44,45,51,52],.32);strings(405.6,[56,57,62,63],3.4,.26,9,2400,2);hush(409.2,409.6,.2)
drone(409.6,423,[33,40],.20);tone(414,2.6,1480,.005);song(416.2,.62,.085,3,0,1);hush(418.4,418.9,.1);boom(P(92,1)-.05,.55);strings(P(92,1),[57,58],2.2,.18,8,1200);[piano(t,m,.18) for t,m in((420.4,45),(421.4,44))]
[heart(x,.5+.03*i) for i,x in enumerate(np.arange(423.2,429,.72))];riser(424.5,429.1,.28);strings(424.6,[45,52,57,58],4.5,.30,8,2600,3.5);clunk(428.9,.6)
# morning
hush(429.0,429.25,.1);[tower(429.3+i*1.25,.5-.03*i) for i in range(7)];choir(429.2,438.2,[57,61,64,69],.36);strings(429.4,[45,57,61,64],6,.26,0,3600,2.5);boom(434.4,.5);hush(434.35,434.7,.2);[bird(t,.028,p) for t,p in((431.2,-.6),(436.4,.5),(440.6,-.2),(444.1,.7),(452.8,-.5),(456.1,.3))];wind(429,484,.04)
plucks(438.2,[(48,64,67),(45,60,64),(53,65,69),(55,62,67),(48,64,67),(45,60,64)],.33);talkers(436,457.2,.03);snow_(439.4,.2);snow_(440.4,.2);yowl(442.6,.35,.10,.2,700);purr(443.1,445.2,.10)
[flap(446.1+i*.13,.30,rng.uniform(-.3,.3),0) for i in range(24)];[flap(449.3+i*.62,.55,0,1) for i in range(13)];riser(446,449.2,.14);choir(445.3,457.2,[60,64,67,72],.30);strings(449.1,[48,60,64,67],7.6,.30,0,4200,1.2);boom(449.15,.7);[wood(450.75+i*.21,.35,.2) for i in range(4)];clap(454.4,457.0,.05);[bell(454.6+i*.33,1720,.10,-.3) for i in range(7)];song(450.0,.42,.10,16,0,0,piano)
flap(457.45,.9,0,1);hush(457.75,458.0,.0);boom(458.55,.5);drone(458.6,466.4,[33,34,45],.34);boom(S(102)-.1,.7);strings(S(102),[56,57],2.0,.20,9);fire_(462.4,483,.03);drone(466.3,479.9,[28,33,40],.34);clock(466.6,478.8,.10);[heart(x,.45) for x in np.arange(468.4,477,.95)];tone(469.9,3,1245,.007);[piano(t,m,.20) for t,m in((466.8,57),(469.6,56),(472.6,52),(474.2,51))]
hush(476.6,477.4,.05);drone(477.4,480,[33,34],.30);boom(479.2,.8);riser(478.2,480.6,.24);strings(479.5,[44,45,56,57,63,64],4.0,.50,11,4200,1.4);choir(479.6,483.6,[44,45,51,57],.40);boom(480.7,1.0,3.5);metal(480.7,.45,49);hush(483.3,483.6,.0)
# end
song(483.8,.56,.10,16,-3,1);drone(483.6,493,[33,40,46],.24);wind(484,493,.05);talkers(484,488,.012);boom(P(109,1)-.1,.5);boom(P(109,2)-.05,.45);hush(492.6,493.0,.1);wind(492.9,497,.16);drone(492.9,496.4,[28,29,40],.42);[knock(493.05+i*.16,.8,0) for i in range(2)];hush(496.25,496.5,.0);boom(496.6,1.2,3.4);metal(496.6,.4,49,3);mbox(497.2,79,.10);mbox(497.75,84,.08);mbox(498.3,82.4,.08)
# ==================== rooms, voices, mix
fx=np.nan_to_num(fx)
sil=np.convolve(sil,np.ones(1900)/1900,'same')
def ir(l,k,lo):
    o=[]
    for c in(0,1):x=F(rng.normal(size=int(l*SR))*np.exp(-T(l)*k),lo,'low');x[:int(.012*SR)]=0;o.append(x/np.sqrt((x**2).sum()))
    return o
def rev(x,l,k,lo,w):
    h=ir(l,k,lo);return x+w*np.stack([fftconvolve(x[:,c],h[c])[:N] for c in(0,1)],1)
fx*=(.0+sil[:,None]);mus*=sil[:,None];mus=rev(mus,2.4,2.4,4200,.35);fx=rev(fx,1.6,3.6,5000,.20)
a=np.abs(mus).max(1)>1e-3;mus*=.075/np.sqrt((mus[a]**2).mean())
vo=np.zeros((N,2));dry=[];VG={'Mara':1.,'Ivo':1.,'Timo':1.0,'Bruno':1.,'Adele':1.,'Lena':1.,'Man':1.12}
for i,l in enumerate(L):
    x,sr=sf.read(l['f']);x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,SR,sr) if sr!=SR else x
    x=F(x,75,'high');a=np.abs(x)>.03*np.abs(x).max();x=x/np.sqrt((x[a]**2).mean())*.13*VG[l['who']];x=np.tanh(x*2.2)/2.2*1.05
    if l['who']=='Man':    # deep, close, with a cold shadow voice under it
        lo=np.interp(np.arange(0,len(x),.985),np.arange(len(x)),x)[:len(x)];lo=np.pad(lo,(0,len(x)-len(lo)));o=F(x,240,'low');y=np.zeros((len(x)+3*SR,2));y[:len(x)]=(x+.35*o)[:,None];sub=np.tanh(3*F(x,900,'low'))*np.sin(2*pi*52*T(len(x)/SR+.01)[:len(x)]);y[:len(x)]+=.30*sub[:,None];h=ir(2.0,2.8,3400);y=y*.95+.30*np.stack([fftconvolve(y[:,c],h[c])[:len(y)] for c in(0,1)],1)
    else:
        y=np.zeros((len(x)+int(1.2*SR),2));y[:len(x)]=x[:,None];s=l['s'];inn=294<s<326 or 380<s<425 or 462<s<477
        if l['who'] in('Bruno','Adele','Lena') and s>240:y[:len(x)]+=.16*(np.interp(np.arange(0,len(x),.80),np.arange(len(x)),x)[:len(x)])[:,None]     # a second voice under them : something is wrong
        if l['who']!='Mara' or inn:h=ir(.8 if inn else 1.1,6 if inn else 4.5,4200);y+=(.12 if inn else .10)*np.stack([fftconvolve(y[:,c],h[c])[:len(y)] for c in(0,1)],1)
    j=int(l['s']*SR);n=min(len(y),N-j);vo[j:j+n]+=y[:n]
m=vo.mean(1);e=np.sqrt(np.convolve(m**2,np.ones(4800)/4800,'same'));sm=lambda x,n:np.convolve(x,np.ones(n)/n,'same')
dm=sm(1-.60*np.clip(e/.05,0,1),9600)[:,None];df=sm(1-.64*np.clip(e/.05,0,1),7200)[:,None]
bed=mus*dm*1.0+np.tanh(fx*df*.62);mix=vo*1.0+bed;mix=mix[:int(D*SR)];mix[-int(.4*SR):]*=np.linspace(1,0,int(.4*SR))[:,None]
bp=lambda x:F(x,[300,4000],'band');vb,bb=bp(m),bp(bed.mean(1));rt=[(20*np.log10(np.sqrt((vb[int(l['s']*SR):int(l['e']*SR)]**2).mean())/np.sqrt((bb[int(l['s']*SR):int(l['e']*SR)]**2).mean()+1e-12)),i) for i,l in enumerate(L)]
print('voice over bed: min',sorted(rt)[:14],'median',np.median([r[0] for r in rt]));print('peak',np.abs(mix).max())
sf.write('raw.wav',mix.astype(np.float32),SR,subtype='FLOAT')
# the last step (loudness -14.3, scares stay loud) : volume + limiter, see README
import re
o=subprocess.run(['ffmpeg','-hide_banner','-i','raw.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-14.3-float(re.findall(r'I:\s+(-[\d.]+) LUFS',o)[-1])
subprocess.run(['ffmpeg','-y','-v','error','-i','raw.wav','-af','volume=%.2fdB,aresample=192000,alimiter=limit=0.82:attack=3:release=90:level=0,aresample=48000'%g,'-c:a','pcm_s16le','mix2.wav'],check=True)
