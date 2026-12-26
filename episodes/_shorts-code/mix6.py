import numpy as np,json,subprocess,sys
from scipy.signal import butter,sosfilt,fftconvolve
NM=sys.argv[1];SR=48000
d=json.load(open(NM+'/tl.json'));K={l['k']:l for l in d['L']};N=int(d['dur']*SR)+SR;D=d['dur']
rng=np.random.default_rng(len(NM)*7);S=lambda k:K[k]['s'];E=lambda k:K[k]['e']
def filt(x,f,kind):return sosfilt(butter(2,f,kind,fs=SR,output='sos'),x)
def add(b,x,t,g=1.):
    i=int(t*SR);
    if i<0 or i>=len(b):return
    n=min(len(x),len(b)-i);b[i:i+n]+=x[:n]*g
def env(n,a,r):e=np.ones(n);a=int(a*SR);r=int(r*SR);e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
def tabor(p=1,deep=0):
    n=int(.4*SR);t=np.arange(n)/SR;f=(78 if deep else 118)*(1+.9*np.exp(-t*45));x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*(9 if deep else 15));return (x+filt(rng.normal(size=n),[900,4000],'band')*np.exp(-t*55)*.5)*p
def tick():
    n=int(.09*SR);t=np.arange(n)/SR;return filt(rng.normal(size=n),5500,'high')*np.exp(-t*60)
hz=lambda m:440*2**((m-69)/12)
def pipe(m,l):
    n=int(l*SR);t=np.arange(n)/SR;v=1+.006*np.sin(2*np.pi*5.6*t)*np.minimum(1,t*5);ph=2*np.pi*hz(m)*np.cumsum(v)/SR
    x=sum(a*np.sin(k*ph) for k,a in[(1,1),(2,.55),(3,.6),(4,.25),(5,.22),(6,.1)]);return x*env(n,.015,.05)*.35
def lute(m,l=1.3):
    n=int(l*SR);P=int(SR/hz(m));b=filt(rng.uniform(-1,1,P),5000,'low');o=np.zeros(n)
    for i in range(0,n,P):
        k=min(P,n-i);o[i:i+k]=b[:k];b=.4975*(b+np.roll(b,1))
    return o*env(n,.002,.1)*1.4
def pad(ms,l,g=.12):
    n=int(l*SR);t=np.arange(n)/SR;x=sum(np.sin(2*np.pi*hz(m)*t*(1+q))/(1) for m in ms for q in(-.002,.0021));return filt(x,1400,'low')*env(n,min(.8,l/3),min(1,l/3))*g/len(ms)*2

def bell(m,l=1.6,b=1):
    n=int(l*SR);t=np.arange(n)/SR;f=hz(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*2.6)+.45*np.sin(2*np.pi*f*3.0*t)*np.exp(-t*7)*b+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*16)*b)*env(n,.002,.1)*.5
mus=np.zeros(N);fx=np.zeros(N);sil=np.ones(N)
info=json.load(open(NM+'/shots.json'));T=lambda k,f=0:next(s for kk,ff,s,e in info if kk==k and ff==f)
def thud(g=1):return tabor(1,1)*g
def whoosh():n=int(.28*SR);x=filt(rng.normal(size=n),[500,3500],'band');return x*np.sin(np.linspace(0,np.pi,n))**2
def clk(hi=1):n=int(.07*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*(2100 if hi else 1500)*t)*np.exp(-t*90)+filt(rng.normal(size=n),3000,'high')*np.exp(-t*150)*.6)
def chirp(f0,f1,l=.12):n=int(l*SR);return np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,n))/SR)*env(n,.01,.04)
def steps(a,b,r=.2,g=.22,snow=1):
    t=a
    while t<b:n=int(.1*SR);x=filt(rng.normal(size=n),[600 if snow else 200,3800 if snow else 1200],'band')*np.sin(np.linspace(0,np.pi,n));add(fx,x,t,g);t+=r
def gong(m,l=4):
    n=int(l*SR);t=np.arange(n)/SR;f=hz(m);return sum(a*np.sin(2*np.pi*f*r_*t)*np.exp(-t*dk) for r_,a,dk in((.5,.6,.7),(1,1,.9),(1.19,.6,1.2),(1.5,.35,1.6),(2,.6,2),(2.74,.3,3)))*env(n,.003,.3)*.35
def meow(t,g=.16):
    n=int(.5*SR);tt=np.arange(n)/SR;f=520+300*np.sin(np.pi*tt/.5);x=sum(np.sin(q*2*np.pi*np.cumsum(f)/SR)/q for q in(1,2,3,4));add(fx,filt(x,[500,3500],'band')*env(n,.08,.2),t,g)
def hush(a,b,g=.12):
    i,j=int(a*SR),int(b*SR);r=int(.05*SR);sil[i:j]=np.minimum(sil[i:j],g)

# ---- more instruments
def chords(a,b,cs,g=1):
    L=(b-a)/len(cs)
    for i,c in enumerate(cs):add(mus,pad(list(c),L+.7),a+i*L,g)
def W(t):  # exact time of a spoken word: W('a1:3')
    k,i=t.split(':');return K[k]['w'][int(i)][1]
def pluck(m,l=.5,g=1):n=int(l*SR);t=np.arange(n)/SR;f=hz(m);return (np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)*np.exp(-t*8)+.2*np.sin(6*np.pi*f*t)*np.exp(-t*14))*np.exp(-t*9)*env(n,.002,.05)*.6*g
def marimba(m,l=.9):n=int(l*SR);t=np.arange(n)/SR;f=hz(m);return (np.sin(2*np.pi*f*t)*np.exp(-t*6)+.35*np.sin(2*np.pi*f*3.93*t)*np.exp(-t*22))*env(n,.002,.05)*.6
def piano(m,l=2.2):n=int(l*SR);t=np.arange(n)/SR;f=hz(m);return sum(a*np.sin(2*np.pi*f*q*(1+.0004*q*q)*t)*np.exp(-t*(1.3+.9*q)) for q,a in((1,1),(2,.5),(3,.28),(4,.14),(5,.07)))*env(n,.004,.15)*.5
def strings(ms,l,g=.2,br=2600,trem=0):
    n=int(l*SR);t=np.arange(n)/SR;x=0
    for m in ms:
        for q in(-.004,0,.0042):ph=(hz(m)*(1+q)*t+rng.random())%1;x=x+2*ph-1
    x=filt(x,br,'low')*env(n,min(.12,l/4),min(.35,l/3));
    if trem:x*=.6+.4*np.sin(2*np.pi*trem*t)
    return x*g/len(ms)
def brass(ms,l,g=.3):
    n=int(l*SR);t=np.arange(n)/SR;x=0
    for m in ms:
        v=1+.004*np.sin(2*np.pi*5*t);ph=(np.cumsum(hz(m)*v)/SR)%1;x=x+(2*ph-1)
    return np.tanh(filt(x,3200,'low')*1.2)*env(n,.02,.08)*g/len(ms)*1.6
def tuba(m,l=.3,g=.6):n=int(l*SR);t=np.arange(n)/SR;f=hz(m);return np.tanh((np.sin(2*np.pi*f*t)+.5*np.sin(4*np.pi*f*t)+.3*np.sin(6*np.pi*f*t))*1.3)*env(n,.015,.08)*g
def clap(g=1):n=int(.16*SR);t=np.arange(n)/SR;x=filt(rng.normal(size=n),[900,3200],'band');return x*(np.exp(-t*34)+.7*np.exp(-np.abs(t-.012)*160))*g*.9
def kick(g=1):n=int(.3*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-t*38))/SR)*np.exp(-t*10)*g
def boing(f=240,l=.45):n=int(l*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*np.cumsum(f*(1+.35*np.sin(2*np.pi*13*t)*np.exp(-t*5)+.5*t))/SR)*np.exp(-t*6)*.5
def bup(a,b,l=.14):return chirp(a,b,l)
def crowd(a,b,g=.2,up=.3):
    n=int((b-a)*SR);x=filt(rng.normal(size=n),[350,2400],'band');m=np.convolve(rng.normal(size=n//2400+2),[.25]*4,'same');m=np.interp(np.arange(n)/2400,np.arange(len(m)),m)
    add(fx,x*(1+.5*m)*env(n,min(up,(b-a)/2.1),min(.5,(b-a)/2.1)),a,g)
def ding(t,g=.7):
    n=int(1.6*SR);q=np.arange(n)/SR;add(fx,sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,a,k in((1180,1,2.6),(2370,.6,4),(3560,.45,6),(5210,.25,9)))*env(n,.001,.2)*.4,t,g)
def honk(t,g=1,f0=300,l=.42):
    n=int(l*SR);q=np.arange(n)/SR;f=f0*(1+.38*np.exp(-((q-l*.35)/(l*.22))**2))*(1+.03*np.sign(np.sin(2*np.pi*31*q)));ph=(np.cumsum(f)/SR)%1;src=np.where(ph<.32,1.,-.45)+.25*rng.normal(size=n)*(ph<.3)
    x=sum(a*filt(src,b,'band') for a,b in((1,[600,1000]),(.9,[1250,1800]),(.45,[2500,3300])));x=np.tanh(x*2.2)*env(n,.012,.07);add(fx,x,t,.6*g)
def burp(t,g=.5):n=int(.5*SR);q=np.arange(n)/SR;f=95-30*q;ph=(np.cumsum(f*(1+.12*np.sin(2*np.pi*23*q)))/SR)%1;add(fx,filt((ph<.3)*1.-.3,[180,900],'band')*env(n,.03,.15),t,g)
def pop_(t,g=.4):add(fx,bup(420,980,.07),t,g)
def crunch(t,g=.3):
    for q in range(3):n=int(.07*SR);add(fx,filt(rng.normal(size=n),[700,5000],'band')*np.exp(-np.arange(n)/SR*40),t+q*.045,g)
def cricket(a,b,g=.05):
    t=a
    while t<b:
        for q in range(3):n=int(.035*SR);x=np.sin(2*np.pi*4300*np.arange(n)/SR)*env(n,.008,.01);add(fx,x,t+q*.05,g)
        t+=.55
def bird(t,g=.07):
    for q,(a,b) in enumerate(((2600,3400),(3300,2700),(2900,3800))):add(fx,chirp(a,b,.09),t+q*.13,g)
def sea(a,b,g=.12):n=int((b-a)*SR);q=np.arange(n)/SR;add(fx,filt(rng.normal(size=n),[200,1800],'band')*(.55+.45*np.sin(2*np.pi*q/3.2))*env(n,.3,.4),a,g)
def barky(t,g=.4,f=420):
    n=int(.16*SR);q=np.arange(n)/SR;ph=(np.cumsum(f*(1+.8*np.exp(-((q-.05)/.035)**2)))/SR)%1;x=(ph<.35)*1.-.35+.5*rng.normal(size=n);add(fx,filt(x,[450,2600],'band')*env(n,.008,.07),t,g)
def whine(t,l=.5,g=.12):n=int(l*SR);q=np.arange(n)/SR;f=900+260*np.sin(np.pi*q/l);add(fx,np.sin(2*np.pi*np.cumsum(f*(1+.01*np.sin(2*np.pi*9*q)))/SR)*env(n,.08,.2),t,g)
def riser(a,b,g=.2):n=int((b-a)*SR);q=np.linspace(0,1,n);add(fx,filt(rng.normal(size=n),2500,'high')*q**2.5,a,g)
def dance_beat(a,b,bpm,fn):
    q=60/bpm;t=a;i=0
    while t<b-.06:fn(t,i,q);t+=q/2;i+=1
CUT=lambda g=.09,skip=():[add(fx,whoosh(),s-.1,g) for k,f,s,e in info if s>0 and k not in skip]

def mom():
    ch=[(48,60,64,67),(55,59,62,67),(57,60,64,69),(53,60,65,69)];mel=[76,None,79,None,76,74,72,None,74,None,79,None,71,None,74,None,76,None,81,None,79,76,72,None,77,None,76,None,74,72,74,None]
    def go(g,tr=0):
        def f(t,i,q):
            c=ch[(i//8)%4]
            if i%8 in(0,3,4,6):[add(mus,lute(m+tr,.5),t+j*.012,.2*g) for j,m in enumerate(c[1:])]
            if i%4==0:add(mus,pluck(c[0]-12+tr,.5),t,.5*g);add(mus,kick(),t,.4*g)
            if i%4==2:add(mus,clap(),t,.22*g)
            add(mus,tick(),t,.1*g);m=mel[i%32]
            if m:add(mus,marimba(m+tr),t,.3*g)
        return f
    dance_beat(0,E('a4')+.05,126,go(1));dance_beat(S('b0')-.05,T('c2')-.05,126,go(.6));dance_beat(S('c5')-.05,T('c6')-.05,126,go(1));dance_beat(S('c8')-.05,S('d0')-.1,126,go(1,2))
    hush(E('a4')+.12,S('b0')-.02,.02)
    for a,b in((T('c2'),T('c4')),(T('c6'),T('c7'))):
        for q in range(int((b-a)/.125)):add(fx,clk(q%2),a+q*.125,.34)
        ding(b-.02,.3)
    add(fx,thud(),T('c2')+.02,.5);[add(fx,thud(.7),T('a2')+.1+q*.17,.3) for q in range(10)];[add(fx,boing(200+40*q,.3),T('a2')+.25+q*.33,.14) for q in range(5)];[add(fx,thud(),T('a3')+.05+q*.35,.6) for q in range(4)]
    pop_(T('a0')+.35);add(fx,boing(170),S('c7')+.1,.4);add(fx,boing(140,.6),E('d0')+.15,.35);add(fx,thud(),E('d0')+.12,.5);steps(T('c1'),T('c2'),.16,.16,0)
    chords(T('e0')-.1,S('f0')+.1,[(48,55,64,67),(57,60,64,69)],1.2);sea(T('f0',.38),T('f2',.62)+.2,.13);[bird(T('f0',.38)+q,.03) for q in(.4,1.5)]
    nts=[(57,60,64),(53,60,65),(55,59,62),(48,60,64),(53,57,60),(55,62,67),(48,64,67)];a=S('f0');L=(S('g0')-.35-a)/7
    for i,c in enumerate(nts):[add(mus,piano(m+(12 if j else 0),2.4),a+i*L+j*L/3,.3) for j,m in enumerate(c)];add(mus,strings([c[0],c[1],c[2]],L+.3,.13,1500),a+i*L)
    for q in range(8):add(fx,thud(.5),T('f1')+.05+q*.24,.3)
    dance_beat(S('g0')-.05,E('g1')+.05,126,go(.85));dance_beat(E('h0')+.55,D-.35,126,go(1));add(fx,boing(150,.5),E('h0')+.12,.4);hush(E('g1')+.1,E('h0')+.5,.03);CUT(.07,('g0','h0'))
def dog():
    Am_=(45,57,60,64);Dm=(50,57,62,65);E_=(52,56,59,64);F_=(53,57,60,65);seq=[Am_,Dm,E_,Am_,F_,Dm,E_,E_];L=1.55
    a=0;i=0;end=S('c0')-.1
    while a<end:
        c=seq[i%8];l=min(L+.25,end-a+.15);add(mus,strings(c,l,.24,1900),a);add(mus,strings([c[0]-12],l,.2,700),a);tn=[c[3]+12,c[2]+12,c[3]+12+(1 if i%2 else -1)]
        for j,m in enumerate(tn):add(mus,pipe(m,L/3*.95) if j<2 else pipe(m,L/3),a+j*L/3,.22) if a+j*L/3<end-.3 else 0
        a+=L;i+=1
    for k in('a5','a7'):add(mus,gong(45,1.8),S(k)-.02,.45);add(fx,thud(),S(k),.6)
    whine(E('a3')+.02,.4);whine(E('b7')-.1,.45,.1);whine(E('a7')+.02,.35,.08)
    for q in range(5):crunch(T('a8')+.12+q*.22,.26)
    add(fx,filt(rng.normal(size=int(1.4*SR)),[300,1500],'band')*env(int(1.4*SR),.4,.6),T('a4'),.04)
    [barky(T('b1')+.02+q*.17,.42,380+30*(q%3)) for q in range(6)];ding(T('b0')+.02,.35);ding(T('b0')+.2,.3);steps(T('b2'),T('b3'),.1,.3);add(fx,bup(1100,500,.5),T('b2')+.02,.12);add(fx,boing(150,.7),T('b5')+.02,.4)
    q=0
    while T('a3')+q*.2<T('a4')-.1:add(fx,clk(q%2),T('a3')+q*.2,.3);q+=1
    hush(S('c0')-.12,S('c2')-.12,.0);[add(fx,clk(),S('c1')+x,.5) for x in(.1,.3)];riser(S('c1'),S('c2'),.35);steps(T('c2'),T('c3'),.075,.4,0)
    ch=[(48,60,64,67),(53,60,65,69),(55,59,62,67),(48,60,64,67)];ml=[72,76,79,84,79,76,79,84,77,81,84,89,84,81,77,81,79,83,86,91,86,83,79,83,84,79,76,79,84,None,84,None]
    def f(t,i,q):
        c=ch[(i//8)%4]
        if i%2==0:add(mus,kick(),t,.5);add(mus,tuba(c[0]-12 if i%4==0 else c[0]-5,.2),t,.3)
        else:add(mus,clap(),t,.22);add(mus,brass(c[1:],.12,.3),t)
        if ml[i%32]:add(mus,bell(ml[i%32],.5),t,.3)
    dance_beat(S('c2')-.05,S('d1')-.1,152,f);[barky(S('c3')+.75+q*.22,.36,470+40*(q%2)) for q in range(4)];add(fx,thud(),T('c3')+.75,.9);hush(S('d1')-.08,S('e0')-.1,.05)
    q=0
    while S('d1')+q*.25<E('d1')+.4:add(fx,clk(q%2),S('d1')+q*.25,.3);q+=1
    for k,m in(('e0',76),('e1',64),('e2',71)):add(mus,bell(m,1.4),S(k),.35)
    a=S('e2')+.2;cs=[(48,55,64),(45,57,60),(53,57,65),(55,59,62),(48,55,64)];L=(D-.3-a)/5
    for i,c in enumerate(cs):add(mus,strings(c,L+.4,.16,1500),a+i*L);[add(mus,piano(m+12,2.6),a+i*L+j*L/3,.32) for j,m in enumerate(c)]
    CUT(.06,('c0','c1','a5','a7'))
def gran():
    r=[(45,52,57),(45,52,57),(41,48,53),(43,50,55)]
    def f(t,i,q):
        c=r[(i//16)%4] if 0 else r[(i//8)%4]
        if i%2==0:add(mus,kick(),t,.6)
        if i%4==2:add(mus,clap(),t,.42)
        add(mus,tick(),t,.13);add(mus,tuba(c[0]-12+(12 if i%4==3 else 0),.14,.5),t,.5)
        if i%8 in(0,3,6):add(mus,brass([m+12 for m in c],.2,.42),t)
        if i%16 in(12,14):add(mus,brass([c[2]+15,c[2]+19],.18,.3),t)
    for a,b in((0,S('b0')-.1),(S('c0')-.05,S('c3')+.75),(S('c4')-.05,E('c9')+.05),(S('d0')-.05,S('d2')-.05),(S('d3')-.05,S('d6')-.12),(S('d6')-.03,E('d8')+.1)):dance_beat(a,b,136,f)
    [ding(S(k)-.02+q*.2,.6) for k in('a0','c5','d0') for q in(0,1,2)];ding(D-2.1,.6)
    crowd(0,S('b0')-.1,.12);crowd(S('a2')+1.2,S('b0')-.05,.3);crowd(S('c0'),E('c9'),.09);[crowd(S(k),S(k)+1.1,.25,.1) for k in('c0','c4','c6','c8','d3')];crowd(S('g2')-.05,D-.1,.3,.15);crowd(S('d0'),S('d1'),.14)
    hush(S('b0')-.12,E('b0')+.05,.0);[add(mus,bell(m,1.2),S('b0')+.1+j*.28,.3) for j,m in enumerate((72,76,79,84))]
    for t in(S('c0')+.12,S('c6')+.12,S('c7')+.1,S('c4')+.1):add(fx,thud(),t,1.);add(fx,kick(),t,.8)
    [add(fx,thud(.6),S('c8')+q*.09,.4) for q in range(11)];[add(fx,bup(260+30*(q%2),180,.1),S('c2')+.1+q*.2,.3) for q in range(4)];hush(S('c3')+.8,S('c4')-.1,.06);add(fx,boing(150,.5),E('c10')-.4,.4);hush(E('c9')+.05,S('d0')-.1,.12)
    [pop_(S('d1')+.45+q*.71,.35) for q in range(2)];burp(S('d2')+.55,.8);hush(S('d2')+.45,S('d3')-.1,.1);add(fx,whoosh(),S('d6')-.08,.4);add(fx,thud(),S('d6')+.12,.9);steps(T('d4'),T('d5'),.12,.2,0);add(fx,thud(),S('d8')+.1,.7)
    a=S('e0')-.1;b=S('g2')-.2;cs=[(48,60,64),(43,59,62),(45,60,64),(53,60,65),(48,64,67),(55,62,65),(48,64,67)];L=(b-a)/7
    for i,c in enumerate(cs):add(mus,strings(c,L+.3,.13,1300),a+i*L);[add(mus,piano(m+(12 if j else 0),2.4),a+i*L+j*L/3,.32) for j,m in enumerate(c)]
    add(fx,filt(rng.normal(size=int(.4*SR)),2500,'high')*env(int(.4*SR),.1,.2),S('e1')+.35,.12);crunch(S('g1')+.35,.2);crunch(S('g1')+.75,.2)
    dance_beat(S('g2')-.03,D-.25,136,f);CUT(.07,('b0','c0','e0'))
def lie():
    B_=60/150;ch=[(48,60,64,67),(43,59,62,67),(48,60,64,67),(41,60,65,69),(43,59,65,67),(48,60,64,67)];ml=[76,None,79,77,76,74,72,None,76,74,None,71,69,None,72,77,None,81,79,77,74,71,74,77,76,None,72,None,None,None]
    def go(a,b,g=1,md=1):
        t=a;i=0
        while t<b-.1:
            c=ch[(i//3)%6]
            if i%3==0:add(mus,tuba(c[0]-12,.22),t,.42*g)
            else:[add(mus,pluck(m,.25),t,.22*g) for m in c[1:]]
            m=ml[i%30]
            if md and m:add(mus,pluck(m+12,.45),t,.34*g);add(mus,pipe(m,B_*.8),t,.09*g)
            t+=B_;i+=1
    h1_=S('a1')+1.05+.0;H1=T('a1')+1.05;H2=T('a2')+.35;H3=T('c2')+1.32;H4=T('d0')+.86
    go(0,H1-.05);go(S('a3')-.05,E('a4')+.1);go(S('a6')-.05,S('b0')-.12,.9);go(E('b0')+.05,S('c0')-.15,1)
    for h,g,f0 in((H1,1.1,300),(H2,1.2,250),(H3,1.15,330),(H4,1.1,370)):honk(h,g,f0)
    hush(H1-.1,S('a3')-.12,.04);bird(T('a4')+.3,.0);cricket(E('a4')+.25,E('a5')+.55,.09);hush(E('a4')+.12,S('a6')-.1,.0);q=0
    while T('a5')+q*.5<T('a6'):add(fx,clk(q%2),T('a5')+q*.5,.22);q+=1
    hush(S('b0')-.1,E('b0')+.02,.0);n=int(.3*SR);[add(fx,clap(.5),E('b0')+.12+rng.random()*.7,.25) for _ in range(16)]
    a=S('c0')-.1;b=H3-.15;cs=[(45,60,64),(41,57,60),(48,55,64),(43,59,62)];L=(b-a)/4
    for i,c in enumerate(cs):add(mus,pad(list(c),L+.5,.13),a+i*L);[add(mus,piano(m+12,2),a+i*L+j*L/3,.24) for j,m in enumerate(c)]
    hush(H3-.1,E('c3')+.1,.0);cricket(H3+.7,S('c4')-.1,.05);add(fx,filt(rng.normal(size=int(.6*SR)),[250,1200],'band')*env(int(.6*SR),.15,.2),T('c6')+.2,.1);steps(T('c6')+.1,T('c6')+1.6,.24,.14,0);add(fx,thud(),T('c6')+1.75,.5)
    a=S('c4');b=H4-.12;cs=[(45,60,64),(41,57,60),(43,59,62),(48,60,64)];L=(b-a)/4
    for i,c in enumerate(cs):add(mus,strings(c,L+.4,.13,1400),a+i*L);[add(mus,piano(m+12,2.2),a+i*L+j*L/3,.26) for j,m in enumerate(c)]
    hush(H4-.1,T('e0')-.1,.0);go(T('e0'),D-.6,1.05);[honk(T('e0')+1.75+x,.3,f0,.2) for x,f0 in((0,330),(.2,390),(.42,330),(.62,390))];[add(mus,pluck(m,1.2),D-.55,.4) for m in(60,64,67,72,84)];CUT(.06,('b0','e0'))
def slice_():
    n=N;add(mus,pad([45,52,57,60],S('a2'),.16),0);pat=[57,64,60,64,69,64,60,67]
    def kal(a,b,g=1,tr=0,st=.21):
        t=a;i=0
        while t<b-.1:
            add(mus,marimba(pat[i%8]+tr+[0,0,-4,-2][(i//8)%4]),t,.32*g)
            if i%4==0:add(mus,tabor(1,1),t,.3*g)
            if i%8 in(3,6):add(mus,tabor(.6),t,.2*g)
            t+=st;i+=1
    kal(.0,E('a1')+.1,.8);[add(mus,tabor(1,1),S(k)-.03,.9) for k in('a2','a3','a4')];[add(mus,strings([45+q,52+q,57+q],.8,.25,1500),S(k)-.05) for k,q in(('a2',0),('a3',1),('a4',3))]
    [bird(t,.06) for t in(.3,1.9,3.6)];cricket(0,E('a1'),.022);kal(S('a5'),S('b0')-.15,.8);hush(S('b0')-.12,E('b0')+.1,.12)
    add(mus,strings([44,50,56],.9,.35,1800,9),S('c0')-.05);add(fx,thud(),S('c0'),.9);kal(S('c1'),E('c1'),.7,-1);add(fx,thud(),T('c1')+1.0,.9);add(mus,strings([44,50,56],.8,.3,1800,9),T('c1')+1.0)
    [add(mus,bell(m,1.2),S('c2')+.1+j*.14,.24) for j,m in enumerate((72,76,79,84))];hush(S('d0')-.1,E('d0'),.15);add(mus,strings([45,46,52],2.6,.3,1500,7),S('e0')-.05);[add(fx,thud(.6),S('e1')+q*.32,.5) for q in range(4)]
    kal(S('e2')-.05,E('e3')+.05,.85,0);[add(fx,bup(700+60*(q%2),900,.09),T('e2')+.3+q*.45,.12) for q in range(9)]
    off=T('e4')+.62;add(fx,clk(),off-.02,1.);add(fx,thud(),off,.8);hush(off-.1,T('e5')-.02,.0);cricket(off+.5,T('e5')-.5,.04);steps(off+.75,off+1.5,.13,.12,0);crunch(off+1.62,.3)
    add(fx,clk(),T('e5'),1.);add(mus,strings([49,55,58,64],1.2,.34,2200,10),T('e5'));add(fx,boing(140,.7),S('e6')+.7,.35);kal(S('e7')-.05,E('e7')+.05,1,2,.15)
    a=S('f0')-.1;cs=[(45,52,60,64),(53,57,60,65),(48,55,60,64),(55,59,62,67),(48,55,64,72)];L=(D-.4-a)/5
    for i,c in enumerate(cs):add(mus,strings(c,L+.5,.2,2000),a+i*L);[add(mus,marimba(c[j%4]+12),a+i*L+j*L/4,.2) for j in range(4)]
    crunch(T('f1')+.3,.26);crunch(T('f1')+.75,.26);crunch(T('f1')+1.2,.24);meow(E('f1')+.12,.16);burp(T('f2')+.72,.6);bird(D-1.0,.05);CUT(.05,('e4','e5'))
def shadow():
    cs=[(45,57,60,64),(41,57,60,65),(48,55,60,64),(43,55,59,62)];L=1.9
    def harp(a,b,g=1,sd=0):
        t=a;i=0
        while t<b-.2:
            c=cs[(i+sd)%4];l=min(L,b-t);add(mus,pad(list(c),l+.7,.12*g),t)
            for j,m in enumerate((c[0],c[2],c[3],c[1]+12,c[2]+12,c[1]+12,c[3],c[2])):
                if t+j*L/8<b-.15:add(mus,lute(m+12,1.6),t+j*L/8,.2*g)
            t+=L;i+=1
    harp(0,S('a5')-.1);T2=[76,72,74,71,72,69,71,67]
    [add(mus,bell(m,1.8,.5),.3+i*.95,.2) for i,m in enumerate(T2) if .3+i*.95<S('a5')-.3]
    for k in('a2','a4','c0'):[add(mus,pluck(m,.4),S(k)+q*.19,.3) for q,m in enumerate((84,88,91,88,84,88,91)) ];[add(mus,tabor(.6),S(k)+q*.38,.25) for q in range(4)]
    hush(S('a5')+.1,S('c0')-.1,.12);add(fx,thud(),S('b0')-.02,.8);harp(S('c0')-.1,E('c2')+.2,1,2);[add(mus,clap(.4),S('c2')+rng.random()*1.2,.2) for _ in range(12)]
    add(mus,strings([45,52,57],3.2,.13,1100),S('c3'));a=S('c3');
    for i,m in enumerate((69,72,71,64,65,60,64,57)):add(mus,piano(m,2.6),a+i*.8,.36)
    add(mus,strings([41,48,57,60],3,.14,1200),S('c4')-.2);cricket(S('c4'),S('d2'),.014)
    a=S('d0')-.1;c2=[(45,57,60),(41,57,60),(48,55,64)];l=(S('d3')-.1-a)/3
    for i,c in enumerate(c2):add(mus,strings(c,l+.4,.13,1200),a+i*l);[add(mus,piano(m+(12 if j else 0),2.6),a+i*l+j*l/3,.32) for j,m in enumerate(c)]
    a=S('d3')-.1;c3=[(48,55,64,67),(43,55,62,67),(45,57,64,72),(41,57,65,69),(48,60,64,76)];l=(D-.6-a)/5
    for i,c in enumerate(c3):add(mus,strings(c,l+.7,.2,2100),a+i*l);[add(mus,piano(m+12,2.8),a+i*l+j*l/4,.3) for j,m in enumerate(c)]
    [add(mus,bell(m,2.4,.5),S('d3')+1.9+i*.12,.2) for i,m in enumerate((72,76,79,84,88))];steps(T('d2')+.1,T('d2')+1.1,.28,.1,0);CUT(.05)
{'mom':mom,'dog':dog,'gran':gran,'lie':lie,'slice':slice_,'shadow':shadow}[NM]()
sil=np.convolve(sil,np.ones(2400)/2400,'same');mus=mus*sil
ir=rng.normal(size=int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR*6);ir=filt(ir,3500,'low');ir/=np.sqrt((ir**2).sum());mus=mus+.16*fftconvolve(mus,ir)[:N];fx=fx+.1*fftconvolve(fx,ir)[:N]
# bring the music of every video to the same level before mixing
a=np.abs(mus)>1e-3;mus=mus*(.17/np.sqrt((mus[a]**2).mean()))
# voice
vo=np.zeros(N);C={}
for l in d['L']:
    c=l['clip']
    if c not in C:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','v/'+l['file']+'.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
        a=np.abs(x)>.02*np.abs(x).max();C[c]=x/np.sqrt((x[a]**2).mean())*.13
    x=C[c];i,j=max(0,int((l['a']-.03)*SR)),int((l['b']+.07)*SR);y=x[i:j].copy();f=int(.02*SR);y[:f]*=np.linspace(0,1,f);y[-f*2:]*=np.linspace(1,0,f*2);add(vo,y,l['s']-.03)
vo=filt(vo,80,'high')
e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same'));duck=1-.58*np.clip(e/.05,0,1);duck=np.convolve(duck,np.ones(7200)/7200,'same')
mix=vo+mus*duck*.42+fx*.6
mix=mix[:int(d['dur']*SR)];mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))
print(NM,'peak',abs(mix).max(),'voice rms',np.sqrt((vo**2).mean()),'music rms',np.sqrt(((mus*duck*.42)**2).mean()))
mix=np.tanh(mix*1.1);out=np.stack([mix,mix],1).astype(np.float32)
p=subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',NM+'/mix.wav'],input=out.tobytes());print(p.returncode)
