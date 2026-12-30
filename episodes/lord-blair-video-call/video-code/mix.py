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

SH=json.load(open('sh.json'));cut=lambda i,k=0:[x for x in SH if x[0]==i][k][1]
PRESS=E('b8')+.42;ZERO=PRESS+.9
def blip(t,ms,g=.16,l=.1):
    for i,m in enumerate(ms):q=T(.3);add(fx,(np.sin(2*pi*hz(m)*q)+.3*np.sin(4*pi*hz(m)*q))*np.exp(-q*13)*env(len(q),.004,.05),t+i*l,g)
def organ(t,ms,l=.9,g=.16):
    for i,m in enumerate(ms):q=T(l);x=sum(a*np.sin(2*pi*hz(m)*k*(1+.0015*np.sin(2*pi*6*q))*q) for k,a in((.5,.5),(1,1),(2,.6),(3,.35),(4,.25),(6,.12)));add(mus,x*env(len(q),.012,.3),t,g/len(ms)*1.5,(-.4,.4,0,.2)[i%4])
def crunch(t,g=.4):
    for i in range(5):q=T(.06);add(fx,F(rng.normal(size=len(q)),[900,6500],'band')*np.exp(-q*70),t+i*.045+rng.random()*.015,g*(1-.13*i))
def spring(t,g=.3):q=T(.7);add(fx,np.sin(2*pi*np.cumsum(190+80*np.sin(2*pi*12*q)*np.exp(-q*4))/SR)*np.exp(-q*5.5),t,g)
def squeak(t,g=.2):q=T(.16);add(fx,np.sin(2*pi*np.cumsum(900+1500*np.sin(pi*q/.16))/SR)*env(len(q),.01,.04),t,g)
def slideup(t,l=.5,g=.14,a=500,b=1500):q=T(l);add(fx,np.sin(2*pi*np.cumsum(a*(b/a)**(q/l))/SR)*env(len(q),.02,.05),t,g)
CM_=[60,63,67,72];
blip(.0,[72,79],.2);town(.35,S('b1')-.1,122,.09)
hush(S('b1')-.14,S('b1')-.03,.05);blip(S('b1')-.02,[67,74],.15);whoosh(S('b1')+.2,.5,.2);organ(P('b1','there')-.03,[48,51,55,60],1.0,.20);boom(P('b1','there'),.3,1.4)
sneak(S('s2')-.1,S('s3')-.1,.2,.12,48);blip(S('g1')-.08,[76],.1)
tick(S('s3'),P('s3','so')-.1,.25,.05);wind(cut('s3',1),cut('s3',2),.22);riser(cut('s3',1),cut('s3',2),.22);thud(cut('s3',2),.6,70);town(P('s3','so')-.1,S('b2')-.1,122,.09)
organ(P('b2','chair')-.03,[48,51,55,60],.8,.19);[squeak(cut('b2',1)+.15+i*.26,.07) for i in range(4)];whoosh(cut('b2',1)+.6,1.0,.22)
town(S('s4')-.06,S('b3')-.08,122,.09)
organ(P('b3','bear')-.03,[50,53,57,62],.8,.19);pop(P('b3','bear')-.08,.26,420);squeak(P('b3','bear')+.05,.18)
[glock(S('l1')+i*.11,m,.12) for i,m in enumerate((72,76,79,84,88))];town(S('l1')+.2,S('s5')-.05,122,.09,3);[thud(S('s5')+.1+i*.35,.35,150) for i in range(3)]
sneak(S('b4')-.05,P('b4','underwear')-.05,.17,.13,46);organ(P('b4','underwear')-.05,[48,51,54,60],.9,.28);slideup(P('b4','underwear')-.1,.3,.12);spring(P('b4','underwear')+.22,.34)
[foop(S('l2')+.45+i*.0,2,.0) for i in range(1)];squeak(P('l2','ducks')+.35,.13);squeak(P('l2','ducks')+.52,.13)
town(S('s7')-.05,S('n1')-.1,132,.10,0);hush(S('n1')-.12,S('n1'),.05);[mbox(S('n1')+i*.36,m,.07) for i,m in enumerate((76,72,67,64))];tick(S('n1'),S('b5')-.1,.5,.06);pizz(E('s8')+.05,48,.2)
sneak(S('b5')-.05,S('b6')-.1,.19,.13,45);crunch(P('b5','ate')+.02,.38);organ(P('b5','pear')-.03,[45,48,52,57],.9,.24);pizz(S('s9'),40,.3)
steps(S('b6')-.05,E('b6')+.3,.36,.42,'tall');creak(P('b6','stairs')-.1,.5,.10,170);organ(P('b6','stairs')-.03,[45,48,51,57],1.0,.26)
pad(S('l3')-.1,S('b7')-.25,[33,45,48,51],.30,700,.8,5);tick(S('l3'),S('b7')-.3,.5,.08);sneak(S('l3')+.1,S('s10')-.1,.22,.1,45)
creak(cut('s10',1)+.65,1.2,.13,130);steps(cut('g2',1)+.1,S('s11')-.2,.5,.40,'tall')
t=S('s10');k=.85
while t<S('b7')-.35:heart(t,.55);t+=k;k=max(.42,k*.93)
hush(S('b7')-.32,S('b7')-.02,.0);sting(P('b7','there')+.02,.3);organ(S('b7')+.03,[42,48,51,57],1.1,.17)
sting(S('s12')-.02,.22);whoosh(E('s12')-.05,.4,.4);thud(E('s12')+.1,.7,70);blip(E('s12')+.14,[74,67,60],.2,.12)
organ(S('b8')-.02,[48,51,55,60],1.,.18);tick(S('b8'),PRESS,.25,.10);riser(PRESS-1.3,PRESS,.3);hush(PRESS-.1,PRESS-.01,.1);click(PRESS,.9);thud(PRESS,.9,90);slideup(PRESS+.08,.75,.12,300,2200)
boom(ZERO,1.3,2.2);[bpop(ZERO+.05+i*.09,.3,rng.uniform(-.6,.6)) for i in range(9)];[glock(ZERO+.1+i*.07,m,.12) for i,m in enumerate((72,76,79,84,88,91,96))];choir(ZERO+.1,S('b9')-.1,[60,64,67,72],.13)
pad(S('b9')-.05,S('s13')-.1,[41,48,57,60,64],.10,1100,.4);[piano(S('b9')+i*.3,m,.10) for i,m in enumerate((65,69,72,76,0,72,69,65,72)) if m];pop(cut('b9',1)+.1,.18,420);squeak(P('b9','care')+.05,.07);[glock(P('b9','care')+i*.09,m,.05) for i,m in enumerate((77,81,84))]
sneak(S('s13')-.05,S('b10')-.15,.21,.11,48);hush(S('b10')-.15,S('b10')-.03,.0);organ(P('b10','share')-.03,[48,51,55,60],.8,.28)
thud(P('b10','share')+.55,.8,110);thud(P('b10','share')+.75,.8,90);bell(P('b10','share')+1.0,.14,2600);town(P('b10','share')+.75,D-.05,132,.11);[squeak(cut('b10',1)+.5+i*.28,.05) for i in range(4)]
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
vo=np.zeros((N,2));VG=dict(S=1.03,B=1.08,L=1.,G=1.03,N=.55)
for l in L:
    x,sr=sf.read(f"v/{l['i']}.wav");x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,SR,sr) if sr!=SR else x
    x=F(x,75,'high');a=np.abs(x)>.03*np.abs(x).max();x=x/np.sqrt((x[a]**2).mean())*.13*VG[l['w']];x=np.tanh(x*2.2)/2.2*1.05
    y=np.zeros((len(x)+int(1.6*SR),2));y[:len(x)]=x[:,None]
    if l['w']=='B':k=(1.5,3.2,3800,.24) if l['w']=='C' else(.8,6,4600,.09);h=ir(*k[:3]);y+=k[3]*np.stack([fftconvolve(y[:,c],h[c])[:len(y)] for c in(0,1)],1)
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
subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',f'raw{M}.wav','-af','volume=%.2fdB,aresample=192000,alimiter=limit=0.74:attack=3:release=90:level=0,aresample=48000'%g,'-c:a','pcm_s16le',f'mix{M}.wav'],check=True);print('gain',g)
