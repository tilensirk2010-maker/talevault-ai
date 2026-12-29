# sound for "30 Days in a Toy Shop": all music and effects are made here with numbers   (python mix.py A|B)
import json,sys,re,numpy as np,subprocess,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
M='';INK=False;SR=48000;d=json.load(open(f'tl{M}.json'));L=d['L'];D=d['dur'];N=int(D*SR)+SR*3;rng=np.random.default_rng(9);pi=np.pi
ID={l['i']:l for l in L};ALT=lambda i:i if i in ID else i+'x'
has=lambda i:ALT(i) in ID;S=lambda i:ID[ALT(i)]['s'];E=lambda i:ID[ALT(i)]['e']
def P(i,w,n=0):   # moment a word is spoken
    l=ID[ALT(i)];k=[j for j,x in enumerate(l['t'].lower().split()) if x.startswith(w)];return l['s']+l['ws'][k[n]]
nxt=lambda i:next((L[k+1]['s'] for k,l in enumerate(L[:-1]) if l['i']==ALT(i)),D)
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
# ---- instruments
_c={}
def once(k,f):
    if k not in _c:_c[k]=f()
    return _c[k]
def mbox(t,m,g=.12,p=.2):
    def f():q=T(2.);h=hz(m);x=np.sin(2*pi*h*q)*np.exp(-q*2.6)+.3*np.sin(2*pi*h*3.01*q)*np.exp(-q*7)+.1*np.sin(2*pi*h*5.4*q)*np.exp(-q*14);return x*env(len(x),.002,.2)
    add(mus,once(('b',m),f),t,g,p)
def pizz(t,m,g=.2,p=0):
    def f():q=T(.7);h=hz(m);x=sum(a*np.sin(2*pi*h*k*q)*np.exp(-q*(6+3*k)) for k,a in((1,1),(2,.55),(3,.3),(4,.18)));return x*env(len(x),.003,.1)
    add(mus,once(('z',m),f),t,g,p)
def piano(t,m,g=.2,p=0,l=3.):
    def f():q=T(l);h=hz(m);x=sum(a*np.sin(2*pi*h*k*(1+.0004*k*k)*q)*np.exp(-q*(1.0+.8*k)) for k,a in((1,1),(2,.5),(3,.26),(4,.13)));return x*env(len(x),.005,.4)
    add(mus,once(('p',m,l),f),t,g,p)
def saw(m,l,dt,br):
    t=T(l);x=0
    for q in(-dt,0,dt*1.07):x=x+2*((hz(m)*(1+q)*t+rng.random())%1)-1
    return F(x,br,'low')/3
def pad(a,b,ms,g,br=700,at=.9,trem=0):
    l=b-a
    if l<.2:return
    for i,m in enumerate(ms):
        x=saw(m,l,.004,br)
        if trem:x=x*(.55+.45*np.sin(2*pi*(trem+.4*i)*T(l)))
        add(mus,x*env(len(x),min(at,l/2),min(1.2,l/2)),a,g/len(ms)*1.6,(-.6,.6,-.2,.3,0)[i%5])
def choir(a,b,ms,g):
    l=b-a
    for i,m in enumerate(ms):
        t=T(l);v=1+.006*np.sin(2*pi*(4.7+.3*i)*t+i)*np.minimum(1,t);x=2*((np.cumsum(hz(m)*v)/SR+rng.random())%1)-1
        x=F(x,[650,850],'band')+.7*F(x,[1050,1250],'band')+.25*F(x,[2500,2900],'band');add(mus,x*env(len(x),min(1.2,l/3),min(1.5,l/3)),a,g/len(ms)*1.25,(-.6,.6,0,.3)[i%4])
# our own little toy-shop waltz : 8 bars, 3 beats
CH=[(45,60,64),(41,60,65),(48,64,67),(43,59,62),(45,60,64),(41,57,65),(38,57,62),(40,56,62)]
ME=[(76,0,72),(77,76,0),(79,0,76),(74,0,0),(76,72,69),(72,0,69),(74,77,74),(71,0,0)]
CM=[(48,64,67),(45,60,64),(53,65,69),(55,62,67),(48,64,67),(45,60,64),(53,57,65),(55,59,65)]
MM=[(79,0,76),(76,74,72),(77,0,81),(79,0,0),(84,79,76),(76,0,72),(77,74,72),(74,0,0)]
def waltz(a,b,beat=.42,g=.10,major=0,kind='box',tr=0,bass=1,mel=1):
    ch,me=(CM,MM) if major else (CH,ME);t=a;k=0
    while t<b-.1:
        c,m=ch[k%8],me[k%8]
        for q in range(3):
            tt=t+q*beat
            if tt>b-.2:break
            f=min(1,(b-tt)/1.2)
            if bass:
                if q==0:pizz(tt,c[0]+tr-(12 if c[0]>50 else 0)+0,g*1.7*f,-.2)
                else:[pizz(tt,n+tr,g*.62*f,.25) for n in c[1:]]
            if mel and m[q]:(mbox if kind=='box' else piano)(tt,m[q]+tr+(12 if kind=='box' and m[q]<76 else 0),g*(1. if kind=='box' else 1.5)*f,.15*np.sin(k+q))
        t+=3*beat;k+=1
def sneak(a,b,beat=.3,g=.12,root=45):   # tip-toe
    pat=[0,None,3,None,7,6,3,None,0,None,1,None,-2,None,-4,None];t=a;k=0
    while t<b-.1:
        n=pat[k%16]
        if n is not None:pizz(t,root+n,g*1.4*min(1,(b-t)/1.),-.1);pizz(t,root+12+n,g*.5,.3)
        t+=beat;k+=1
def tick(a,b,per=.5,g=.10):
    t=a;k=0
    while t<b:
        q=T(.05);f=(2300,1750)[k%2];add(fx,(np.sin(2*pi*f*q)*.6+rng.normal(size=len(q))*.25)*np.exp(-q*130),t,g,(-.15,.15)[k%2]);t+=per;k+=1
# ---- effects
def boom(t,g=1.,l=2.4):
    q=T(l);x=np.sin(2*pi*np.cumsum(36+70*np.exp(-q*16))/SR)*np.exp(-q*2.2)+F(rng.normal(size=len(q)),160,'low')*2.4*np.exp(-q*5);add(fx,np.tanh(x*1.4)*env(len(q),.002,.4),t,g)
def riser(a,b,g=.2):n=int((b-a)*SR);q=np.linspace(0,1,n);add(fx,F(rng.normal(size=n),[600,5000],'band')*q**2.6,a,g)
def whoosh(t,l=.3,g=.12,p=0):n=int(l*SR);q=np.linspace(0,1,n);x=F(rng.normal(size=n),[500,4200],'band')*np.sin(pi*q)**2;add(fx,x,t-l*.5,g,p)
def bell(t,g=.3,f=1900,p=0):q=T(1.6);x=sum(a*np.sin(2*pi*f*r*q)*np.exp(-q*k) for r,a,k in((1,1,3.2),(1.5,.5,4.5),(2.42,.35,6),(3.1,.2,9)));add(fx,x,t,g,p)
def shopbell(t,g=.28):[bell(t+i*.13,g*(1-.13*i),1850+(i%2)*170,-.2) for i in range(5)]
def ding(t,g=.35):bell(t,g,2350);thud(t,.25,190);q=T(.12);add(fx,F(rng.normal(size=len(q)),[2000,7000],'band')*np.exp(-q*50),t,g*.5)
def coin(t,g=.22,p=0,f=4100):q=T(.7);x=sum(a*np.sin(2*pi*f*r*q)*np.exp(-q*k) for r,a,k in((1,1,9),(1.34,.7,11),(1.92,.5,15),(2.6,.3,22)));add(fx,x,t,g*.55,p)
def thud(t,g=.4,f=80,p=0):q=T(.4);add(fx,np.sin(2*pi*np.cumsum(f*(.6+.6*np.exp(-q*30)))/SR)*np.exp(-q*14)+F(rng.normal(size=len(q)),700,'low')*np.exp(-q*40)*1.5,t,g,p)
def wood(t,g=.4,f=620,p=0):q=T(.25);add(fx,sum(a*np.sin(2*pi*f*r*q)*np.exp(-q*k) for r,a,k in((1,1,28),(2.3,.5,45),(3.9,.3,70)))+F(rng.normal(size=len(q)),[800,4000],'band')*np.exp(-q*160),t,g,p)
def step(t,g=.16,p=0,k='wood'):
    q=T(.16);x=F(rng.normal(size=len(q)),{'snow':[500,5200],'wood':[90,900],'tall':[60,400]}[k],'band')*np.exp(-q*(22 if k=='snow' else 28))*np.minimum(1,q*400)
    if k!='snow':x=x+.7*np.sin(2*pi*(130 if k=='wood' else 62)*q)*np.exp(-q*(40 if k=='wood' else 18))
    add(fx,x,t,g*(1.6 if k=='tall' else 1),p)
def steps(a,b,st=.3,g=.15,k='wood',p=0):
    t=a;i=0
    while t<b:step(t,g*(.85+.3*rng.random()),p+(-.12,.12)[i%2],k);t+=st;i+=1
def click(t,g=.5):q=T(.3);add(fx,F(rng.normal(size=len(q)),[1200,8000],'band')*np.exp(-q*160)+.9*np.sin(2*pi*190*q)*np.exp(-q*38),t,g)
def lock(t,g=.5):click(t,g);click(t+.16,g*1.2);thud(t+.17,g,95)
def creak(t,l=1.,g=.12,f=210):n=int(l*SR);q=np.arange(n)/SR;fr=f*(1+.35*np.sin(2*pi*.7*q+1)+.05*np.sign(np.sin(2*pi*13*q)));x=np.sign(np.sin(2*pi*np.cumsum(fr)/SR))*(.5+.5*np.sin(2*pi*17*q));add(fx,F(x,[400,2600],'band')*env(n,.15,.3),t,g)
def wind(a,b,g=.06):
    l=b-a;x=F(W(l),[180,900],'band');k=int(l/1.4)+3;x*=np.interp(np.arange(len(x))/SR/1.4,np.arange(k),.35+.65*rng.random(k));add(fx,x*env(len(x),min(1.,l/3),min(1.,l/3)),a,g)
def scribble(a,b,g=.09):
    t=a
    while t<b:n=int(.07*SR);add(fx,F(rng.normal(size=n),[2500,8000],'band')*np.sin(pi*np.linspace(0,1,n)),t,g*(.6+.6*rng.random()),.2);t+=.095+.03*rng.random()
def buzz(a,b,g=.03):l=b-a;q=T(l);add(fx,(np.tanh(3*np.sin(2*pi*50*q))*.4+.5*np.sin(2*pi*100*q)+.3*np.sin(2*pi*200*q))*env(len(q),.03,.05),a,g)
def ring(t,n=2,g=.08):
    for k in range(n):q=T(.42);add(fx,(np.sin(2*pi*880*q)+np.sin(2*pi*1108*q))*(np.sin(2*pi*20*q)>0)*env(len(q),.01,.05),t+k*.62,g)
def heart(t,g=.6):
    for o,k in((0,1),(.2,.7)):q=T(.35);add(fx,np.sin(2*pi*np.cumsum(42+60*np.exp(-q*40))/SR)*np.exp(-q*13),t+o,g*k)
def sting(t,g=.5):pad(t,t+1.6,[56,57,62,63],g,5000,.01,13);boom(t,g*1.2)
def pop(t,g=.25,f=500):q=T(.12);add(fx,np.sin(2*pi*np.cumsum(f*(1+2.2*q/.12))/SR)*np.exp(-q*26),t,g)
def slide(t,l,g=.10):n=int(l*SR);add(fx,F(rng.normal(size=n),[200,1500],'band')*env(n,.1,.2)*(.7+.3*np.sin(2*pi*22*np.arange(n)/SR)),t,g)
def rollc(a,b,g=.10):n=int((b-a)*SR);q=np.linspace(0,1,n);w=np.sin(2*pi*np.cumsum(30-20*q)/SR);add(fx,F(rng.normal(size=n),[1800,6000],'band')*(.5+.5*w)*(1-.5*q),a,g)
def glass(t,g=.4):[bell(t+rng.random()*.06,g*.3,f,rng.uniform(-.4,.4)) for f in(900,1310,1777)];thud(t,g,120)
G1=1. if not INK else .8
sec=lambda a,b:(S(a)-.1,S(b)-.15)

EV=json.load(open('ev.json'))
def foop(t,k=0,g=.30):   # a balloon fills
    n=int(.36*SR);q=np.arange(n)/SR;u=q/.36;f=(170+26*k)*(1+1.9*u**1.4);x=np.sin(2*pi*np.cumsum(f)/SR)*np.sin(pi*np.minimum(1,u*1.02))**.7+.25*np.sin(4*pi*np.cumsum(f)/SR)*u;x+=F(rng.normal(size=n),[700,3800],'band')*.35*(1-u)*np.minimum(1,u*8);add(fx,x*env(n,.01,.04),t,g);q=T(.09);add(fx,np.sin(2*pi*(900+60*k)*q*(1+q*2))*np.exp(-q*45),t+.33,g*.8)
def bpop(t,g=.55,p=0):
    q=T(.16);x=rng.normal(size=len(q))*np.exp(-q*70)*1.1+np.sin(2*pi*np.cumsum(420*np.exp(-q*22))/SR)*np.exp(-q*24)*.8;add(fx,np.tanh(x*1.6),t,g,p)
def glock(t,m,g=.1,p=.2):
    def f():q=T(1.1);h=hz(m);return (np.sin(2*pi*h*q)*np.exp(-q*5)+.35*np.sin(2*pi*2.76*h*q)*np.exp(-q*12))*env(len(q),.002,.1)
    add(mus,once(('g',m),f),t,g,p)
def uke(t,ms,g=.12,up=0):
    for i,m in enumerate(ms[::-1] if up else ms):pizz(t+i*.014,m,g*(.8 if up else 1),-.25+.1*i)
def kick(t,g=.3):q=T(.18);add(mus,np.sin(2*pi*np.cumsum(50+90*np.exp(-q*45))/SR)*np.exp(-q*18),t,g)
def shk(t,g=.05):q=T(.06);add(mus,F(rng.normal(size=len(q)),[5000,11000],'band')*np.exp(-q*70),t,g,.3)
def clap(t,g=.1):q=T(.12);add(mus,F(rng.normal(size=len(q)),[900,4500],'band')*np.exp(-q*38),t,g,-.1)
TC=[(48,(60,64,67)),(53,(60,65,69)),(45,(60,64,69)),(43,(59,62,67))]
TM=[(79,0,76,0,72,0,76,79),(81,0,77,0,72,0,77,0),(76,0,72,0,69,72,76,0),(74,0,71,0,67,0,71,74)]
def town(a,b,bpm=124,g=.10,tr=0,mel=1,dr=1,minor=0):   # our own little town song
    e=30/bpm;t=a;k=0
    while t<b-.08:
        ba,ch=TC[k//8%4];s=k%8;f=min(1,(b-t)/.6);mm=lambda m:m+tr-(1 if minor and (m%12) in(4,9,11) else 0)
        if s in(0,4):pizz(t,mm(ba)-(5 if s==4 else 0),g*1.9*f,0)
        if s in(2,3,5,6):uke(t,[mm(m) for m in ch],g*.62*f,s in(3,6))
        m=TM[k//8%4][s]
        if mel and m:glock(t,mm(m),g*.75*f,.2)
        if dr:
            if s in(0,4):kick(t,.26*f)
            if s in(2,6):clap(t,.10*f)
            shk(t,.035*f)
        t+=e;k+=1
def pn(a,b,seq,st,g=.2):
    t=a;k=0
    while t<b-.25:
        m=seq[k%len(seq)]
        if m:piano(t,m,g*min(1,(b-t)/1.2),.1*np.sin(k),2.6)
        t+=st;k+=1
TE=EV['theo'];c=0
for e in TE:
    if e['n']>c:foop(e['t'],e['n'])
    else:bpop(e['t'],.62 if e['n'] else .95,rng.uniform(-.3,.3))
    c=e['n']
# opening
foop(.02,0,.5);town(.3,S('j5')-.1,126,.10);foop(1.7,3,.16);[foop(S('h2')+.02+i*.16,6+i,.17) for i in range(3)];whoosh(P('h2','fly')+.15,.8,.32);riser(S('h2'),P('h2','fly')+.2,.10);x=T(.7);add(fx,np.sin(2*pi*np.cumsum(500+1500*(x/.7)**1.5)/SR)*env(len(x),.05,.3),P('h2','fly')+.05,.09)
glock(P('j1','her')-.02,84,.14);glock(P('j1','her')+.12,79,.12);[(thud(P('j2','iron')+i*.36,.75,62),bell(P('j2','iron')+i*.36,.05,520)) for i in range(3)];creak(P('j3','holding'),.7,.10,260);wind(P('j3','holding')-.1,S('j4')-.1,.10);bell(P('j3','lamp'),.10,760)
x=F(W(.25),[2200,8000],'band')*np.linspace(1,.2,int(.25*SR));add(fx,x,P('j4','opened')-.03,.30);sneak(S('j4'),S('j5')-.2,.2,.10);hush(S('j5')-.18,S('j5')-.02,.05);town(S('j5')-.02,S('a3')-.1,126,.10,0,1);[whoosh(S('j5')+.2+i*.17,.2,.07,rng.uniform(-.5,.5)) for i in range(7)]
z=[x for x in json.load(open('sh.json')) if x[0]=='j5'][1][1]+.72;thud(z,1.0,58);wood(z,.4,240);add(fx,(lambda q:np.sin(2*pi*np.cumsum(1500-1000*q/.5)/SR)*env(len(q),.05,.05))(T(.5)),z-.5,.06)
hush(P('a2','mouth')+.45,P('a2','mouth')+.6,.1)
# monday
sneak(S('a3')-.05,S('a6')-.2,.19,.13,48);steps(S('a3')+.1,S('a3')+1.4,.16,.12);hush(S('a6')-.22,S('a6')-.03,.1);pad(S('a6')-.05,S('a8'),[45,52,57,60],.26,800,.4);pn(P('a6','moving'),S('a8')-.1,[69,64,60,57,64,0],.42,.2);bpop(EV['mia_pop1'],.6,.3);sneak(S('a8'),S('b1')-.15,.21,.12,48);[glock(P('a10','see')+i*.09,m,.12) for i,m in enumerate((79,84,88))]
pad(S('b1')-.1,S('c1')-.15,[41,48,57,60],.24,900,.5);pn(S('b1'),S('c1')-.3,[65,60,57,0,64,60,55,0],.40,.19);hush(S('b2')-.18,S('b2')-.02,.05);hush(E('b2')-.02,E('b2')+.12,.2)
# tuesday to friday
town(S('c1')-.03,P('c3','lamp')-.05,132,.10,-3,1,1,1);creak(P('c3','knocked')-.1,.5,.09,330);glass(EV['lamp'],.8);thud(EV['lamp'],.6,110);hush(EV['lamp']+.45,S('c4')-.03,.05);sneak(S('c4'),S('c5')-.15,.2,.12,48);wind(P('c4','wind')-.2,E('c4')+.2,.09)
sneak(S('c5')-.04,S('c7')-.1,.17,.15,45);tick(S('c5'),S('c7'),.34,.07);[coin(P('c6','key')+i*.1,.16,-.2,3300+400*i) for i in range(3)];coin(P('c6','dog')-.35,.24,0,3000);thud(P('c6','dog')-.33,.3,240);town(S('c7')-.04,S('c8')-.05,132,.09,-3,1,1,1);coin(P('c7','found'),.14)
def bark(t,g=.4):q=T(.16);f=520-1500*q;add(fx,F(np.tanh(3*np.sin(2*pi*np.cumsum(f)/SR))+.5*rng.normal(size=len(q)),[350,2600],'band')*env(len(q),.01,.08),t,g)
bark(P('c7','dog')-.12,.22);hush(S('c8')-.12,S('c8')-.02,.1);pizz(S('c8'),48,.25);pizz(S('c8')+.22,52,.22);pizz(S('c8')+.44,55,.2);foop(EV['dog'],4,.36);bark(EV['dog']+.62,.34);bark(EV['dog']+.86,.26)
town(S('c9')-.04,S('c11')-.1,138,.10,2);wood(P('c10','ceiling')-.05,.3,300);[mbox(S('c11')+i*.31,m,.13) for i,m in enumerate((76,72,67,72,74,71,67,0)) if m];pad(S('c11'),S('d1')-.1,[48,55,64],.16,700,.5);creak(S('c11')+.2,1.,.05,150);[pop(x,.10,300) for x in(P('c11','bathtub'),P('c11','bathtub')+.4)]
# saturday
pad(S('d1')-.1,E('d5')+.2,[45,52,57,60],.24,760,.6);pn(S('d1'),S('d5')-.1,[69,0,64,60,65,0,60,57,67,0,64,60,62,0,59,55],.40,.19);bz=T(1.6);add(fx,F(rng.normal(size=len(bz))*(.6+.4*np.sign(np.sin(2*pi*21*bz))),[50,330],'band')*env(len(bz),.2,.5),P('d1','van')-.1,.40);[heart(x,.5) for x in np.arange(S('d3'),S('d5')-.1,.75)];hush(S('d5')-.28,S('d5')-.03,.02);hush(E('d5')+.06,E('d5')+.22,.0);boom(EV['theo'][9]['t']+.34,.6);riser(S('d6'),S('e1')+.1,.16);whoosh(E('d6')+.2,.7,.3)
# sky
wind(S('d6'),S('f1'),.06);choir(E('d6')+.1,S('e2')-.1,[60,64,67,72],.20);pad(E('d6')+.1,S('e2')-.1,[41,48,57,64],.22,1500,.6);pn(S('e1'),S('e2')-.2,[65,69,72,76,77,76,72,69],.24,.10)
for i in range(6):q=T(.09);add(fx,np.sin(2*pi*np.cumsum(3000+1200*np.sin(q*70+i))/SR)*env(len(q),.01,.04),P('e1','birds')+.0+i*.13,.06,rng.uniform(-.5,.5))
waltz(S('e2')-.05,S('e6')-.1,.30,.10,1);hush(S('e3')-.16,S('e3')-.03,.2);whoosh(P('e2','sorting'),.25,.08);whoosh(P('e2','letters'),.25,.08,.3);bell(S('e3')-.05,.08,1500)
pad(S('e6')-.1,S('f1'),[45,52,57,60],.26,700,.4);pn(S('e6'),S('f1')-.1,[69,64,60,57],.4,.2)
# shouting
riser(S('f1')-.1,S('f2'),.18);t=S('f2')-.02;k=0
while t<S('f5')-.15:
    kick(t,.4);k+=1
    if k%2==0:clap(t,.16)
    uke(t+.24,[(60,65,69),(62,67,71),(64,67,72),(65,69,74)][min(3,int((t-S('f2'))/1.0))],.10);t+=.24*2
for a,b,m in((S('f2'),S('f3'),[41,53,57,60]),(S('f3'),S('f4'),[43,55,59,62]),(S('f4'),S('f5'),[45,57,60,64])):pad(a-.05,b,m,.24,1500,.15)
hush(S('f5')-.1,S('f5')-.02,.2);pad(S('f5')-.05,S('f6'),[41,48,56,60],.26,700,.4);creak(S('f5')+.2,1.2,.05,420);[heart(x,.6) for x in np.arange(S('f5')+.2,S('f6'),.7)];pad(S('f6')-.05,EV['theo'][-2]['t'],[45,52,60,64,69],.12,1100,.6);choir(S('f7'),EV['theo'][-2]['t']+.1,[60,64,69,72],.15);pn(S('f6'),E('f7'),[69,72,76,72,77,76,72,69],.22,.10);riser(P('f7',"don't"),EV['theo'][-2]['t'],.2)
hush(EV['theo'][-2]['t']+.10,S('g1')-.0,.12)
q=T(EV['couch']-S('g1'));u=q/q[-1];add(fx,np.sin(2*pi*np.cumsum(1700-1250*u)/SR)*env(len(q),.05,.03),S('g1'),.10);wind(S('g1')-.1,EV['couch'],.16);riser(S('g1'),EV['couch'],.14)
thud(EV['couch'],1.1,55);q=T(.7);add(fx,np.sin(2*pi*np.cumsum(170+60*np.sin(2*pi*11*q)*np.exp(-q*4))/SR)*np.exp(-q*5.5),EV['couch']+.03,.5);creak(EV['couch']+.15,.5,.09,260);[piano(EV['couch']+.02+i*.01,m,.12) for i,m in enumerate((36,41,42,47))];hush(EV['couch']+.75,S('g3')-.05,.12)
sneak(S('g3')-.05,S('g5')-.35,.24,.11,48);hush(S('g5')-.32,S('g5')-.02,.0)
# home
pad(S('g5')-.05,S('i1')-.1,[41,48,57,60,64],.17,1000,.5);pn(S('g5'),S('g7')-.1,[65,69,72,0,64,67,72,0,62,65,69,72],.30,.12);choir(P('g6','house')-.1,S('g8'),[60,65,69,72],.13);hush(S('g7')-.22,S('g7')-.03,.15);piano(S('g7'),60,.22);piano(P('g7','where'),65,.22);bpop(EV['mia_pop2'],.9);[glock(EV['mia_pop2']+.12+i*.08,m,.12) for i,m in enumerate((77,81,84,89))];town(EV['mia_pop2']+.12,S('i2')-.05,126,.10,0)
whoosh(S('i1')+.3,.6,.15,-.3);thud(S('i1')+.7,.4,120);x=F(W(.2),[2200,8000],'band')*np.linspace(1,.2,int(.2*SR));add(fx,x,P('i1','letter')-.1,.2);hush(S('i2')-.2,S('i2')-.02,.0);t=S('i2');[pizz(t+i*.27,m,.2) for i,m in enumerate((48,52,55,60,55,58))];q=np.arange(int((E('i2')-S('i2'))*SR));add(mus,F(rng.normal(size=len(q)),[1500,6000],'band')*(.5+.5*np.sign(np.sin(2*pi*24*q/SR)))*np.linspace(.2,1,len(q)),S('i2'),.10)
bpop(EV['plum'],.95);hush(EV['plum']+.3,S('i3')-.05,.05);town(S('i3')-.04,S('i4')-.1,126,.10,0);hush(S('i4')-.1,S('i4')-.02,.2);[pizz(S('i4')+.0+i*.3,m,.18) for i,m in enumerate((60,64))];town(S('i5')-.05,D-.35,126,.11,0);[foop(S('i5')+.15+i*.13,i+2,.10) for i in range(4)];[glock(D-.5+i*.05,m,.12) for i,m in enumerate((72,76,79,84))]

# small air on every cut
for a,z in[(x[1],x[2]) for x in json.load(open('sh.json'))][1:]:whoosh(a,.16,.030)
# ==================== voices + mix
sil=np.convolve(sil,np.ones(1900)/1900,'same')
def ir(l,k,lo):
    o=[]
    for c in(0,1):x=F(rng.normal(size=int(l*SR))*np.exp(-T(l)*k),lo,'low');x[:int(.012*SR)]=0;o.append(x/np.sqrt((x**2).sum()))
    return o
def rev(x,l,k,lo,w):h=ir(l,k,lo);return x+w*np.stack([fftconvolve(x[:,c],h[c])[:N] for c in(0,1)],1)
fx*=sil[:,None];mus*=sil[:,None];mus=rev(mus,1.8,2.8,4600,.30);fx=rev(fx,1.3,4.2,5000,.16)
a=np.abs(mus).max(1)>1e-3;mus*=.066/np.sqrt((mus[a]**2).mean())
vo=np.zeros((N,2));VG=dict(L=1.,G=1.04,Y=1.05,M=.9,C=1.08,B=1.1,P=1.,N=1.)
for l in L:
    x,sr=sf.read(f"v/{l['i']}.wav");x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,SR,sr) if sr!=SR else x
    x=F(x,75,'high');a=np.abs(x)>.03*np.abs(x).max();x=x/np.sqrt((x[a]**2).mean())*.13*VG[l['w']];x=np.tanh(x*2.2)/2.2*1.05
    y=np.zeros((len(x)+int(1.6*SR),2));y[:len(x)]=x[:,None]
    if l['w'] not in'LY':k=(1.5,3.2,3800,.24) if l['w']=='C' else(.8,6,4600,.09);h=ir(*k[:3]);y+=k[3]*np.stack([fftconvolve(y[:,c],h[c])[:len(y)] for c in(0,1)],1)
    j=int(l['s']*SR);n=min(len(y),N-j);vo[j:j+n]+=y[:n]
m=vo.mean(1);sm=lambda x,n:np.convolve(x,np.ones(n)/n,'same')
cs=np.cumsum(np.r_[0,m**2]);e=np.sqrt(np.maximum(0,(cs[4800:]-cs[:-4800]))/4800);e=np.r_[np.zeros(2400),e,np.zeros(N)][:N]
def smf(x,n):c=np.cumsum(np.r_[np.full(n,x[0]),x,np.full(n,x[-1])]);y=(c[n:]-c[:-n])/n;return y[n//2:n//2+len(x)]
dm=smf(1-.58*np.clip(e/.05,0,1),9600)[:,None];df=smf(1-.60*np.clip(e/.05,0,1),7200)[:,None]
bed=mus*dm+np.tanh(fx*df*.62);mix=(vo+bed)[:int(D*SR)];mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
bp=lambda x:F(x,[300,4000],'band');vb,bb=bp(m),bp(bed.mean(1));rt=[(20*np.log10(np.sqrt((vb[int(l['s']*SR):int(l['e']*SR)]**2).mean())/np.sqrt((bb[int(l['s']*SR):int(l['e']*SR)]**2).mean()+1e-12)),l['i']) for l in L]
print('voice over bed min',[(round(a,1),b) for a,b in sorted(rt)[:12]],'median',np.median([r[0] for r in rt]));print('peak',np.abs(mix).max(),'nan',np.isnan(mix).any())
r=np.abs(bed[:int(D*SR)]).max(1);q=r[:len(r)//SR*SR].reshape(-1,SR).max(1);print('silent seconds (no bed)',np.where(q<.002)[0][:40])
sf.write(f'raw{M}.wav',mix.astype(np.float32),SR,subtype='FLOAT')
o=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i',f'raw{M}.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-14.2-float(re.findall(r'I:\s+(-[\d.]+) LUFS',o)[-1])
subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',f'raw{M}.wav','-af','volume=%.2fdB,aresample=192000,alimiter=limit=0.82:attack=3:release=90:level=0,aresample=48000'%g,'-c:a','pcm_s16le',f'mix{M}.wav'],check=True);print('gain',g)
