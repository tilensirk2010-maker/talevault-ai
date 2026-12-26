# sound for "Who Turns On The Lights?" - everything is made here with numbers, no bought sounds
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
# ==================== the film
# hook
wind(0,20.5,.16);drone(0,12.4,[28,40,43],.5);tone(.3,4,1760,.006);drops(.5,12,.05)
click(P(1,0)+2.55,.7);buzz(P(1,0)+2.6,12.3,.022);[clunk(P(1,0)+2.55+i*.33,.34-.05*i,(-.5,.5)[i%2]) for i in range(1,5)];piano(S(2)-.1,45,.22);piano(S(2)+.9,51,.14)
hush(E(2)+.25,S(3)-.05,.15);drone(S(3)-.2,15.6,[29,30,41],.45);boom(P(3,1)-.12,.7);strings(P(3,1)-.12,[53,54,60,65],2.0,.35,9)
riser(15.2,16.55,.16);boom(16.6,1.1,4);metal(16.6,.8,55);choir(16.6,20.2,[45,52,57,60],.32);rhyme(16.9,.27,.09,0,11)
# the grey road, the sign, the empty town
wind(20,31.5,.12);car(20.1,24.6,.10);drone(20,31.7,[33,40,45],.32);[piano(t,m,.2) for t,m in((20.3,57),(21.9,60),(23.4,59),(25.0,52),(27.3,57),(29.4,53),(30.6,52))];wipe(S(5)-.15)
# grandma's rooms : warm, a clock, the rhyme
air(31.4,50.2,.05);clock(31.6,50,.10);buzz(31.5,45.4,.010);drone(31.4,45.6,[33,45,48],.2);rhyme(32.2,.72,.075);rhyme(41.4,.8,.06,0,5);click(P(6,2)+.72,.4);[click(P(7,1)+.35+i*.45,.35,(-.4,-.6,.6)[i]) for i in range(3)]
die(S(8)+1.35,.35,-.5);hush(E(8)-3.1,E(8)-2.8,.3);drone(47.3,56,[31,38,46],.3);metal(S(9)+.1,.12,440,2);[piano(t,m,.18) for t,m in((47.6,50),(50.8,53),(53.0,57),(54.6,51))]
# the trip
wind(55.8,64.6,.13);air(55.8,64.6,.05);drone(61.1,65.8,[33,36,41],.36);boom(P(11,1)-.1,.4);car(64.2,68.0,.12)
# evening city : beautiful but wrong
wind(66,84,.09);[choir(a,a+4.8,c,.16) for a,c in((65.9,[57,60,64]),(70.2,[53,57,60]),(74.2,[52,57,59]))];[piano(t,m,.2) for t,m in((66.0,69),(67.4,64),(68.9,65),(70.4,60),(72.1,64))];walk(70.2,74.4,.58,.13)
hush(P(13,2)-.2,P(13,4)-.1,.12);hush(P(13,2)-.2,P(13,2)+.1,.0);drops(75,77.8,.10,1.4);creak(78.2,1.5,.05,90,.5)
walk(80.4,83.9,.58,.12);rhyme(83.5,.42,.075,0,6);drone(83.8,86.5,[30,31,42],.35);tone(84,2.2,1480,.008)
drone(86.2,92.8,[28,35,40],.38);[creak(t,1.3,.13,f,.4) for t,f in((86.7,120),(88.5,105),(90.0,112),(91.5,98))];wind(86,91,.08);hush(S(16)-.1,E(16)+.2,.35);choir(92.9,96,[52,55],.14)
walk(96.2,98.8,.58,.12);riser(99.1,100.55,.14);boom(100.6,.8);metal(100.6,.5,49);choir(100.5,107.3,[45,46,52,57],.32);drone(100.5,107.4,[33,34,45],.4)
drone(107.4,114,[32,33],.35);strings(P(21,1)-.1,[68,69,74],2.6,.24,11);rhyme(P(21,1)+.1,.33,.10,-3,7)
# the flat
air(114.2,163.8,.07);wind(114.3,116.9,.1);creak(P(22,1)-.4,1.,.20,170,-.3);click(P(22,1)-.6,.35);walk(117.8,120.6,.6,.12,'wood')
drone(118.6,132,[33,40,48],.22);[piano(t,m,.17) for t,m in((119.0,57),(120.8,60),(121.7,64),(122.9,63),(125.1,57),(127.2,60),(128.9,64),(131.0,65),(133.7,57),(135.6,53),(137.3,52),(139.2,51))];clock(114.9,140,.05)
drone(140.6,164,[28,29,40],.42);hush(S(27)-.35,S(27)-.05,.1);boom(E(27)-.35,.4);creak(143.9,1.1,.09,130,.6);strings(S(29)-.05,[56,57,63],2.0,.28,9);boom(S(29)-.1,.5)
[step(P(30,0)+i*.42,.16,.5,'bare') for i in range(4)];strings(P(30,2),[44,45,51],4.6,.24,7,900);riser(S(31)-1.2,S(31)-.1,.09);boom(S(31)-.05,.6);rhyme(162.0,.5,.05,-5,4)
# 8:59
hush(163.6,164.4,.1);air(163.8,186,.08);t=S(33)-.15
clock(S(33)-.15,177.6,.22);drone(166.8,178,[28,33,34],.42);wind(170,174.4,.12);boom(P(34,1)-.1,.35);strings(P(34,2),[45,46],3.,.22,6,700);boom(P(34,3)-.05,.6)
hush(P(34,3)+1.0,S(36)-.1,.0);breath(S(35)+1.7,1.5,.55,.35);strings(S(36)-.1,[44,45,56,57],2.0,.42,13);boom(S(36)-.12,.9)
[heart(x,.7) for x in np.arange(184.7,186.1,.62)];hush(185.7,187.2,.0)
# click : the lights
k=P(37,0)+.62;clunk(k,1.1);buzz(k,195.6,.035,-.4);metal(k,.25,98);clunk(P(38,0)+.2,.0);clunk(P(38,1)+.35,.9,.5);buzz(P(38,1)+.35,195.6,.03,.5)
for i in range(8):clunk(P(38,2)-.05+i*.21,.8-.05*i,(-.7,.7)[i%2])
for i in range(16):clunk(P(38,3)+i*.085,.5-.02*i,rng.uniform(-1,1))
drone(187.6,196,[33,40,45],.4);riser(192.2,194.4,.15);choir(193.1,196,[45,52,57,61],.36);boom(P(38,3)+.1,.8)
hush(S(39)-.3,S(39),.1);drone(195.6,202,[29,30,41],.36);strings(S(40)+1.5,[57,58,63],1.3,.3,12);boom(P(40,1)-.05,.5)
# the stairs
run(202.3,208.6,.21,.22,'stone')
def pulse(a,b,st,m,g):
    t=a;i=0
    while t<b:q=T(.24);x=saw(m+(0,0,1,0,0,3,1,0)[i%8],.24,.004,700)*np.exp(-q*9);add(mus,x,t,g*(1.2 if i%4==0 else .8),(-.2,.2)[i%2]);t+=st;i+=1
    t=a
    while t<b:heart(t,g*1.4);t+=st*4
pulse(202.2,211.0,.2,33,.6);buzz(202.4,211.1,.022);die(E(42)-.55,.8);hush(E(42)-.3,S(43)-.1,.0);boom(S(43)-.12,.8);strings(S(43)-.1,[45,46,57,58],1.6,.36,13);breath(E(43)+.05,.8,.18,-.4,0)
pulse(214.9,220.4,.19,34,.62);run(214.9,218.4,.2,.22,'stone');buzz(215,220.6,.022);die(E(45)-.5,.8);hush(E(45)-.25,S(46)-.1,.0);boom(S(46)-.12,.9);strings(S(46)-.1,[46,47,58,59],1.6,.4,14);breath(E(46)+.05,.8,.22,.4,0)
drone(224.4,236,[28,29],.35);run(224.4,226.4,.22,.18,'stone')
[step(P(47,1)+.1+i*.40,.30,(-.35,.35)[i%2],'stone') for i in range(6)];hush(P(47,1)-.1,S(48)+.0,.3);[step(P(47,2)+.55,.4,-.4,'stone'),step(P(47,3)+.75,.4,.4,'stone')]
[step(S(48)+.55*i,.55,0,'bare') for i in range(6)];boom(S(48)-.1,.7);strings(S(48)-.05,[44,45,51,57],3.6,.36,10);riser(234.6,236.0,.2)
# the street : they run, lamps die
wind(236,293.5,.15);run(236,238.8,.21,.24);sting(236.0,.35,.8);pulse(236.0,238.8,.19,33,.6);drone(238.6,241.4,[28,33],.4);hush(P(49,1)+1.2,S(50)-.2,.3);buzz(241.2,251,.02)
pulse(241.1,251.2,.19,33,.6);run(241.2,246.4,.205,.22);choir(243.6,247,[45,52,53],.26);boom(P(50,1)+.1,.5);run(246.5,251.2,.2,.24)
for i in range(7):die(S(51)+i*.62,.75-.03*i,(-.6,.6)[i%2])
for j in range(3):
    t=P(52,j);die(t-.32,.95,(-.5,.5,0)[j]);boom(t-.05,.85+.1*j);strings(t-.05,[44+j,45+j,56+j,57+j],1.4,.36+.04*j,12+j);hush(t-.3,t-.1,.15)
pulse(257.2,270.2,.175,34,.68);run(257.3,267.0,.195,.24);[die(257.8+i*1.0,.5,(-.5,.5)[i%2]) for i in range(6)];[crowdstep(260.6+i*1.0,.5) for i in range(3)];[breath(t,.5,.14,.2,0) for t in(259.7,263.8,266.9)]
hush(S(55)-.15,S(56)-.35,.05);[heart(x,.9) for x in np.arange(267.6,270.4,.68)];sting(S(56)-.25,.75,2.2)
drone(270.6,284.6,[27,28,39,40],.5);choir(270.7,284.4,[44,45,51,52],.30);tone(276.9,7,932,.007);strings(S(57)-.05,[56,57,63],3.,.26,8);rhyme(P(57,1)+.1,.36,.085,-4,8);[breath(t,1.3,.08,p,1) for t,p in((272.5,-.6),(275.5,.5),(279.6,-.3),(282.8,.4))]
die(P(58,0)+.9,1.1);hush(P(58,0)+1.25,P(58,1)-.05,.0);[crowdstep(x,.8) for x in(286.15,286.5)];k=P(58,1)+1.35;clunk(k-.9,.6);strings(P(58,1),[50,51],1.4,.2,9);sting(k,1.05,1.7);run(290.7,293.6,.18,.26);pulse(290.6,293.6,.165,35,.7)
# the red door
[knock(291.6+i*.2,.8) for i in range(6)];creak(S(59)-.1,1.4,.30,85);boom(P(59,1)+.3,.8);knock(E(59)+.15,1.3);metal(E(59)+.15,.7,70);hush(E(59)+.4,S(60)+.1,.1);breath(S(60)-.25,.6,.2,-.3,0)
air(297,404.9,.09);drone(297.2,330,[33,40,41],.26);buzz(302.8,329.5,.010);[click(P(61,2)+.8*i,.25,.4) for i in range(1,4)];[piano(t,m,.15) for t,m in((303.0,57),(305.9,52),(309.4,53),(313.1,57),(314.7,56),(316.3,52),(329.7,51))]
choir(316.1,320.6,[44,45,52],.28);wind(316,320.6,.1);hush(320.4,322.9,.5);boom(P(64,1)-.1,.6);rhyme(P(64,1)+.2,.31,.09,-2,7);choir(323,325.2,[44,45,51],.26);[click(P(64,2)+.4+i*.75,.4,-.4) for i in range(4)]
hush(S(65)-.1,S(66)-.1,.45);drone(332,340.4,[28,29,40],.45);boom(P(66,1)-.1,.7);strings(P(66,1)-.05,[56,57,62,63],2.4,.32,12);boom(P(66,2)-.05,.7);boom(P(66,3)-.05,.9);choir(P(66,2),340.5,[44,45,51,56],.34);[crowdstep(338.2+i*.55,.6) for i in range(4)]
# the photo : sad and warm
[piano(t,m,.24) for t,m in((340.6,57),(341.5,64),(342.5,60),(343.4,65),(344.4,53),(345.4,60),(346.5,57),(348.2,52),(349.0,59),(350.7,57),(351.9,64),(352.9,60),(353.9,69),(355.2,65),(356.6,53),(358.2,60),(359.6,57))];choir(340.5,360,[57,60,64],.16);drone(340.4,361,[33,45],.22);strings(352.7,[57,60,64,69],4,.2,0,1800,.8)
[creak(t,.7,.14,110,.4) for t in(361.2,363.0,364.8)];breath(364.0,.9,.16,.4,0);drone(360.4,370,[28,31,40],.36);[clunk(P(72,0)+i*.45,.35,(-.5,.5)[i%2]) for i in range(5)];wind(366.2,369.2,.1)
# the candle dies
x=E(73)-.25;breath(x-.1,.5,.3,0,0);hush(x,S(74)-.12,.0)
t=372.2;i=0
while t<402:
    if not(389.9<t<391.0 or t>401.4):heart(t,.5+.012*i)
    t+=max(.42,.85-.011*i);i+=1
drone(372.2,383.2,[26,27],.5);[ (boom(P(a,b)-.08,.8),strings(P(a,b)-.05,[44+c,45+c,56+c],1.4,.34,12)) for a,b,c in((74,0,0),(74,1,1),(76,0,2),(78,0,3),(78,1,4))];breath(374.0,.5,.12,-.5,0);breath(373.6,1.,.10,.5,1)
hush(S(75)-.2,S(76)-.15,.15);kn=S(75)+0;[knock(kn+a,.75,-.3) for a in(.55,.85,1.15)]
for i in range(190):t=S(77)+.85+(rng.random()**.8)*5.6;knock(t,.08+.30*min(1,(t-S(77))/3)*rng.random(),rng.uniform(-1,1))
for i in range(12):boom(S(77)+1.+i*.44,.45,1.)
hush(389.9,391.1,.0);creak(S(79)+.1,2.2,.42,62,-.3);strings(P(79,2)-.05,[56,57,63,64,70],2.4,.5,14,5000);boom(P(79,2)-.05,.9);drone(391.0,396.2,[27,28],.45)
pulse(395.9,401.3,.16,35,.8);run(395.95,397.1,.18,.26,'stone');[creak(t,.8,.24,90,.4) for t in(398.4,399.5,400.5)];riser(398.2,401.6,.34);breath(399.0,.6,.2,0,0);boom(S(81)-.1,1.1);strings(S(81)-.1,[50,51,62,63,69],1.9,.55,16,6000)
x=402.9;clunk(E(81)+.72,1.3);hush(E(81)+.80,E(81)+1.0,.0);b=S(82)-.25;boom(b,1.5,4.5);metal(b,.55,110,5);choir(b,409.8,[57,64,69,73,76],.42);strings(b,[45,57,64,69,73],4.4,.36,0,5000,.02);[clunk(b+.1+i*.07,.5,rng.uniform(-1,1)) for i in range(14)];buzz(b,408.6,.03)
# morning
wind(408.8,441.5,.05);[bird(t,.028,p) for t,p in((410.4,-.6),(412.1,.5),(414.6,-.2),(417.3,.7),(420.4,-.5),(424.0,.3))];walk(415.6,421,.6,.12,'wet',3)
[piano(t,m,.24) for t,m in((410.0,57),(411.0,61),(411.9,64),(413.0,69),(414.0,66),(415.0,62),(416.1,57),(417.1,64),(418.2,61),(419.3,59),(421.1,57),(423.3,62),(425.0,60),(427.0,57),(428.5,53),(430.5,52),(431.6,51))];choir(410,421,[57,61,64],.18);drone(410,424.5,[33,45,52],.22);drone(424.4,433,[33,40,48],.26)
hush(S(88)-.3,S(88)-.05,.2);boom(S(88)-.1,.7);drone(432.7,441.7,[28,29,40],.4);choir(P(88,1),439.4,[44,45,52],.26);[piano(t,m,.24) for t,m in((437.2,57),(438.3,60),(439.3,64),(440.2,68))]
# who
air(441.5,472,.06);boom(441.5,.6);drone(441.5,460.6,[33,40,45],.3);buzz(441.6,460,.012);car(444.6,447.2,.10);rhyme(447.0,.62,.07,0,6);clock(446.9,451,.08)
k=S(91)+2.9;creak(k-.7,.7,.22,95);clunk(k,1.1);[clunk(P(91,1)-.1+i*.17,.6-.03*i,(-.7,.7)[i%2]) for i in range(16)];buzz(k,480.9,.022);choir(P(91,1),460.4,[45,52,57],.26);walk(458.1,460.6,.62,.14,'wet',1)
wind(460.4,481,.13);drone(460.6,476,[28,33,34],.36);die(P(92,0)+1.35,.6,-.3);hush(P(92,2)-.1,S(93)-.2,.2);crackle(P(92,2)+.1,.7,.4);clunk(P(92,2)+.95,.6)
run(466.9,468.1,.2,.24);breath(468.3,.7,.14,0,0);hush(P(93,2)-.2,S(94)-.15,.12);boom(S(94)-.15,.7);strings(S(94)-.1,[44,45,50,51],3.4,.3,8,1500);breath(475.0,1.1,.2,.2,1)
drone(476.,480.95,[27,28,39,40],.5);riser(477.4,480.9,.30);strings(477.6,[56,57,63,64,69],3.3,.42,13,4200,2.6);crackle(E(95)-.2,1.9,.4);[heart(x,.8) for x in np.arange(476.1,480.6,.55)];x=E(95)+2.05;sting(x-.35,1.25,.6);hush(x+.1,S(96)-.4,.0)
# your room
air(482.9,491.2,.06);clock(483.2,491,.12);buzz(483.1,490.9,.014);drone(483.2,491,[33,34],.22);rhyme(485.4,.7,.055,0,4)
x=E(97)+.75;die(x,.7);hush(x+.42,S(98)-.25,.0);sting(S(98)-.62,1.2,1.1);boom(S(98)-.1,1.2,4);mbox(495.9,76,.10);mbox(496.5,72,.08);metal(495.7,.25,55,2)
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
vo=np.zeros((N,2));dry=[];VG={'Leo':1.,'Ana':1.,'Tomas':1.05,'Them':1.12}
for i,l in enumerate(L):
    x,sr=sf.read('v/%03d.wav'%i);x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,SR,sr) if sr!=SR else x
    x=F(x,75,'high');a=np.abs(x)>.03*np.abs(x).max();x=x/np.sqrt((x[a]**2).mean())*.13*VG[l['who']];x=np.tanh(x*2.2)/2.2*1.05
    if l['who']=='Them':       # many voices that count together, more and more of them
        k=(i-36)/62;nv=1+int(2+10*k);tmp=np.zeros((len(x)+4*SR,2));tmp[:len(x)]+=x[:,None]*1.0
        for v in range(nv):
            r=1+rng.uniform(-.16,.13);q=np.interp(np.arange(0,len(x),r),np.arange(len(x)),x);o=int((.01+rng.random()*.09)*SR);pn=rng.uniform(0,1);tmp[o:o+len(q)]+=q[:,None]*np.array([[1-pn,pn]])*.6/np.sqrt(nv)*1.5
        lowv=np.interp(np.arange(0,len(x),.70),np.arange(len(x)),x);n=min(len(lowv),len(tmp));tmp[:n]+=lowv[:n,None]*(.25+.35*k)
        h=ir(2.2,2.6,3800);wet=np.stack([fftconvolve(tmp[:,c],h[c])[:len(tmp)] for c in(0,1)],1);y=tmp*.92+wet*.40
    else:
        room=(23<=i<=40)or(60<=i<=81);st=(41<=i<=48);y=np.zeros((len(x)+int(1.2*SR),2));y[:len(x)]=x[:,None]
        if (st or room) and l['who']!='Leo' or (st and i>=43):
            h=ir(1.0,5.5,4200);y+=(.16 if not st else .20)*np.stack([fftconvolve(y[:,c],h[c])[:len(y)] for c in(0,1)],1)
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
