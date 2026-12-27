import numpy as np,json,subprocess,sys
from scipy.signal import butter,sosfilt,fftconvolve
NM=sys.argv[1];SR=48000
d=json.load(open(NM+'/tl.json'));[l.update(k='l%02d'%l['i'],clip=l['i'],file=l['f']) for l in d['L']];K={l['k']:l for l in d['L']};N=int(d['dur']*SR)+SR;D=d['dur']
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
info=[];T=lambda k,f=0:K[k]['s']-.08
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


def la(m,l,g=.5,bad=0,f=(760,1220,2700)):   # a made up singing voice: "laaa"
    n=int(l*SR);q=np.arange(n)/SR;v=1+.012*np.sin(2*np.pi*5.4*q)*np.minimum(1,q*3)+bad*(.035*np.sin(2*np.pi*1.7*q+1)+.02*np.sin(2*np.pi*3.1*q));ph=(np.cumsum(hz(m)*v)/SR)%1
    src=(2*ph-1)+.06*rng.normal(size=n);x=sum(a*filt(src,[c*.88,c*1.12],'band') for a,c in zip((1,.75,.35),f));return np.tanh(x*2.4)*env(n,.05,.09)*g
def rumble(a,b,g=.5):n=int((b-a)*SR);x=filt(rng.normal(size=n),[28,110],'band');add(fx,x/np.abs(x).max()*env(n,.25,min(.6,(b-a)/3)),a,g)
def breath(a,b,g=.10):   # the giant breathes with the ground
    n=int((b-a)*SR);t=a+np.arange(n)/SR;e=(.5-.5*np.cos(t*1.15))**2;add(fx,filt(rng.normal(size=n),[90,420],'band')*e*env(n,.2,.2),a,g)
def slide(a,l,f0,f1,g=.12):add(fx,chirp(f0,f1,l),a,g)
def roar(a,l,g=.8,f=62):
    n=int(l*SR);q=np.arange(n)/SR;fr=f*(1+.5*np.sin(np.pi*q/l))*(1+.05*np.sin(2*np.pi*27*q));ph=(np.cumsum(fr)/SR)%1;x=(2*ph-1)+.8*rng.normal(size=n)
    x=filt(x,[70,420],'band')+.5*filt(x,[500,1400],'band')*(.6+.4*np.sin(2*np.pi*31*q));add(fx,np.tanh(x*2.6)*env(n,.18,l*.45),a,g)
def thunder(a,l=2.2,g=.7):
    n=int(l*SR);q=np.arange(n)/SR;x=filt(rng.normal(size=n),[30,240],'band');c=filt(rng.normal(size=n),[300,3000],'band')*np.exp(-q*14);m=np.interp(q,np.linspace(0,l,24),.4+.6*rng.random(24));add(fx,(x/np.abs(x).max()*m*np.exp(-q*1.7)+c*.5)*env(n,.004,.3),a,g)
def drumhit(a,g=1):add(fx,tabor(1,1),a,g);add(fx,kick(1.2),a,g);thunder(a,1.6,.5*g)
def rainfx(a,b,g=.07):n=int((b-a)*SR);x=filt(rng.normal(size=n),[1800,9000],'band')*(1+.25*filt(rng.normal(size=n),6,'low')*20);add(fx,x*env(n,.08,.03),a,g)
def windfx(a,b,g=.3):
    n=int((b-a)*SR);q=np.linspace(0,1,n);x=filt(rng.normal(size=n),[300,900],'band')+.6*filt(rng.normal(size=n),[900,2600],'band')*np.sin(np.pi*q)**2;add(fx,x*np.sin(np.pi*q**.7)**1.2,a,g)
def crunch_():n=int(.09*SR);return filt(rng.normal(size=n),[300,2600],'band')*np.exp(-np.arange(n)/SR*45)
clamp=lambda x:min(1,max(0,x))

def knock(t,g=1.,in_=0):
    n=int(.35*SR);q=np.arange(n)/SR;f=150 if not in_ else 95
    x=np.sin(2*np.pi*f*(1+.5*np.exp(-q*60))*q)*np.exp(-q*22)+.5*np.sin(2*np.pi*f*2.7*q)*np.exp(-q*45)+filt(rng.normal(size=n),[700,3200],'band')*np.exp(-q*120)*.8;add(fx,x,t,g);add(fx,thud(),t,.35*g)
def motor(a,b,f=70,g=.12,up=0):
    n=int((b-a)*SR);q=np.linspace(0,1,n);ph=(np.cumsum(f*(1+up*q))/SR)%1;x=filt((2*ph-1)+.3*rng.normal(size=n),[90,1500],'band');add(fx,x*(.75+.25*np.sin(2*np.pi*11*np.arange(n)/SR))*env(n,.12,.15),a,g)
def metal(t,g=.4,m=62):
    n=int(1.0*SR);q=np.arange(n)/SR;f=hz(m);add(fx,sum(a*np.sin(2*np.pi*f*r*q)*np.exp(-q*k) for r,a,k in((1,1,5),(2.32,.7,8),(3.87,.5,11),(5.9,.35,17)))*env(n,.001,.1)*.5+filt(rng.normal(size=n),3000,'high')*np.exp(-q*70)*.35,t,g)
def rotor(a,b,g=.4):
    n=int((b-a)*SR);t=np.arange(n)/SR;e=np.maximum(0,np.sin(2*np.pi*12*t))**6;add(fx,(filt(rng.normal(size=n),[60,700],'band')*e*2.2+.3*np.sin(2*np.pi*62*t)*e)*env(n,.35,.35),a,g)
def city(a,b,g=.05):n=int((b-a)*SR);add(fx,filt(rng.normal(size=n),[120,900],'band')*env(n,.3,.3),a,g)
def cr(t,g=.5):   # eggshell cracks
    for q in(0,.05,.09,.17):n=int(.05*SR);add(fx,filt(rng.normal(size=n),[1800,9000],'band')*np.exp(-np.arange(n)/SR*90),t+q,g*(1-q*2))
def cheep(t,g=.3,k=1.):
    n=int(.2*SR);q=np.linspace(0,1,n);f=(1500+900*np.sin(np.pi*q**.7))*k;ph=2*np.pi*np.cumsum(f)/SR;add(fx,(np.sin(ph)+.35*np.sin(2*ph))*env(n,.02,.08),t,g)
def twang(t,g=.6):
    n=int(.7*SR);q=np.arange(n)/SR;x=lute(43,.7)[:n]*(1+.5*np.sin(2*np.pi*17*q)*np.exp(-q*6));add(fx,x,t,g);add(fx,filt(rng.normal(size=n),2500,'high')*np.exp(-q*70),t,.5*g);slide(t,.3,1400,300,.10)

def wd(k,w,n=0):return [x[1] for x in K[k]['w'] if x[0].lower().strip('.,!?:')==w][n]
def bub_(t,g=.25,n=6):[add(fx,bup(300+rng.random()*300,700+rng.random()*600,.06),t+i*.09+rng.random()*.03,g) for i in range(n)]
def drip(t,g=.5):add(fx,bup(900,1700,.05),t,g)
def flow(a,b,g=.10):
    n=int((b-a)*SR);x=filt(rng.normal(size=n),[250,1100],'band');add(fx,x*(.6+.4*np.sin(np.arange(n)/SR*9))*env(n,.15,.2),a,g)
    t=a+.1
    while t<b-.1:add(fx,bup(350+rng.random()*300,700+rng.random()*500,.05),t,.10);t+=.16+rng.random()*.12
def huss():
    # a bouncy town song in G: off-beat plucks, tuba, whistle bells. Every HUSS has a jump sound
    chd=((55,59,62),(52,55,59),(48,52,55),(50,54,57));mel=((0,74),(1.5,71),(2,74),(3,79),(4,76),(5.5,74),(6,71),(8,72),(9.5,76),(10,79),(11,76),(12,78),(13.5,74),(14,69),(15,71))
    def go(a,b,tr=0,q=.2,g=.42,full=1,br=0):
        i=0
        while a+i*q<b-.06:
            t=a+i*q;k=i%16;c=chd[k//4]
            if k%4==0:add(mus,tuba(c[0]+tr-12,.24,.5),t)
            if k%4==2:add(mus,tuba(c[2]+tr-24 if c[2]>57 else c[2]+tr-12,.2,.4),t)
            if k%2:add(mus,sum(pluck(x+tr+12,.16) for x in c),t,.2)
            if full:
                if k%4==0:add(mus,kick(),t,.42)
                if k%4==2:add(mus,clap(.45),t,.45)
            for bt,n in mel:
                if int(bt)==k:add(mus,marimba(n+tr),t+(bt%1)*q,g);br and add(mus,bell(n+tr+12,.9,.5),t+(bt%1)*q,.2)
            i+=1
    def up(t,k=0,g=.16):slide(t+.1,.3,240+k*70,620+k*150,g);add(fx,thud(),t+.02,.55);add(fx,boing(230+k*30,.3),t+.12,.16)
    def dark(a,b):add(mus,strings((40,47,52,55),b-a,.17,1400),a);t=a;i=0
    H=lambda k:[x[1] for x in K[k]['w']]
    e=T('l01');go(0,e-.05);windfx(0,.6,.12);bird(.5,.08);up(H('l01')[0]);ding(T('l02')+.05,.25)
    [up(x,i) for i,x in enumerate(H('l03'))];y=wd('l04','you');go(T('l04')+.02,y-.05,2)
    [add(mus,bell(n,1.4),y+i*.24,.22) for i,n in enumerate((71,74,79,74))];s=wd('l04','so')-.05;go(s,T('l06')-.1,2);[up(x+.02,2,.10) for x in(wd('l05','husses')+.05,wd('l05','every')+.1)];slide(wd('l05','so'),1.3,300,700,.05)
    x=H('l06')[0];add(fx,thud(),x+.03,.5);slide(x+.3,.9,300,2400,.15);add(fx,whoosh(),x+.35,.6)
    go(T('l07'),wd('l07','nobody')-.1,2);windfx(wd('l07','nobody'),T('l08'),.2);[add(mus,pluck(n,.6),wd('l07','nobody')+i*.4,.4) for i,n in enumerate((55,54,53,52))]
    go(T('l08'),wd('l08','because')-.1,0,.25,.34,0);[add(mus,pluck(n,.8),wd('l08','because')+i*.3,.4) for i,n in enumerate((62,59,55,52,50))]
    r=T('l09');thunder(r+.95,2.0,.5);dark(r,T('l10'));rainfx(r,T('l15')-.1,.13);rainfx(T('l15')-.1,T('l17'),.05);[add(mus,tabor(1,1),r+i*.45,.35) for i in range(8)]
    n=int((T('l14')-T('l10'))*SR);[up(x,i,.13) for i,x in enumerate(H('l11'))];go(T('l12'),wd('l12','but')-.1,-2,.2,.3)
    dark(wd('l12','but'),T('l14'));[add(mus,pluck(m,.9),t_,.5) for m,t_ in((52,wd('l13','the')),(53,wd('l13','then')),(54,wd('l13','then',1)))];flow(T('l13'),T('l14'),.16);bub_(wd('l13','then',1),.22,8)
    riser(T('l14')+.1,T('l15')-.12,.22);n=int(.9*SR);add(fx,filt(rng.normal(size=n),[600,3200],'band')*np.linspace(0,1,n)**2,wd('l14','deep')-.3,.16)
    slide(T('l15')+.45,.25,300,350,.04);cheep(T('l15')+.62,.18,.7)
    w=T('l17');windfx(w,T('l18'),.13);[add(mus,bell(n,1.6),w+i*.3,.2) for i,n in enumerate((67,71,74,79,83,79,74))];ding(wd('l17','woke')-.03,.3);go(wd('l17','and')-.05,T('l18')-.05,2,.2,.3)
    for i,w_ in enumerate(('three','two','one')):add(mus,kick(),wd('l18',w_),.8);add(mus,brass((55+i*2,59+i*2,62+i*2),.3,.32),wd('l18',w_)+.02)
    [(up(x,i,.15),add(mus,brass((55+i,62+i,67+i),.2,.34),x)) for i,x in enumerate(H('l19'))]
    f=T('l20');go(f,T('l21')-.05,5,.16,.5,1,1);roar(f,1.0,.3) if 0 else add(fx,whoosh(),f-.05,.5);slide(f,2.4,260,1900,.07);crowd(f,f+1.6,.12,.2)
    [add(mus,bell(n,2.0),T('l21')+i*.42,.2) for i,n in enumerate((79,86,83,91))]
    go(T('l22'),T('l24')-.05,0,.25,.32,0);ding(wd('l22','hug')-.03,.35);[pop_(T('l23')+.2+i*.4,.25) for i in range(4)];slide(T('l23')+.2,1.7,700,260,.07)
    go(T('l24'),D-.9,5,.2,.4,1,1);u=wd('l24','goes');up(u,2);[add(mus,brass((n-12,n),.2 if i<2 else .6,.32),D-.85+i*.15) for i,n in enumerate((74,76,79))]
huss()

sil=np.convolve(sil,np.ones(2400)/2400,'same');mus=mus*sil
ir=rng.normal(size=int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR*6);ir=filt(ir,3500,'low');ir/=np.sqrt((ir**2).sum());mus=mus+.16*fftconvolve(mus,ir)[:N];fx=fx+.1*fftconvolve(fx,ir)[:N]
# bring the music of every video to the same level before mixing
a=np.abs(mus)>1e-3;mus=mus*(.17/np.sqrt((mus[a]**2).mean()))
# voice
vo=np.zeros(N);C={}
for l in d['L']:
    c=l['clip']
    if c not in C:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',l['file'],'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
        a=np.abs(x)>.02*np.abs(x).max();C[c]=x/np.sqrt((x[a]**2).mean())*.13
    if NM=='huss' and c==15:C[c]=C[c]*.55
    x=C[c];y=x.copy();f=int(.02*SR);y[:f]*=np.linspace(0,1,f);y[-f*2:]*=np.linspace(1,0,f*2);add(vo,y,l['s'])
vo=filt(vo,80,'high')
e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same'));duck=1-.58*np.clip(e/.05,0,1);duck=np.convolve(duck,np.ones(7200)/7200,'same')
mus_=mus*duck*.42;fx_=fx*.6*(1-.72*np.clip(e/.05,0,1));fx_=fx_[:len(vo)];mix=vo+mus_+fx_
low=[]
for l in d['L']:
    i,j=int(l['s']*SR),int(l['e']*SR);v,o=[np.sqrt((filt(q[i:j],[250,5000],'band')**2).mean()) for q in(vo,mus_+fx_)];low.append((round(20*np.log10(v/o),1),l['k']))
print('voice above the rest, dB:',sorted(low)[:8])
mix=mix[:int(d['dur']*SR)];mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))
print(NM,'peak',abs(mix).max(),'voice rms',np.sqrt((vo**2).mean()),'music rms',np.sqrt(((mus*duck*.42)**2).mean()))
mix=np.tanh(mix*1.1);out=np.stack([mix,mix],1).astype(np.float32)
p=subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11,aresample=192000,alimiter=limit=0.70:attack=2:release=60:level=false','-ar','48000',NM+'/mix.wav'],input=out.tobytes());print(p.returncode)
