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

def crane():
    # my own curious tune in C: plucked bass, marimba and claps. Every "but" stops it, every "so" starts it a step higher
    bass=(36,43,40,43,41,48,45,48,38,45,41,45,43,47,50,47);chd=((60,64,67),(60,65,69),(62,65,69),(59,65,67))
    mel=((0,76),(1.5,79),(3,72),(4,77),(5.5,81),(7,79),(8,74),(9.5,77),(11,81),(12,79),(13,77),(14,74),(15,71))
    def go(a,b,tr=0,q=.235,g=.5,full=1,br=0):
        i=0
        while a+i*q<b-.06:
            t=a+i*q;k=i%16;c=chd[k//4]
            add(mus,pluck(bass[k]+tr+(12 if bass[k]+tr<38 else 0),.4),t,.6)
            if k%4==2:add(mus,pluck(c[0]+tr,.3)+pluck(c[1]+tr,.3)+pluck(c[2]+tr,.3),t,.24)
            if full:
                if i%4==0:add(mus,kick(),t,.45)
                if i%4==2:add(mus,clap(.5),t,.5)
            add(mus,tick(),t+q*.5,.09)
            for bt,n in mel:
                if int(bt)==k:add(mus,marimba(n+tr),t+(bt%1)*q,g);br and add(mus,bell(n+tr+12,1,.5),t+(bt%1)*q,.2)
            if br and k%4==0:add(mus,brass([x+tr for x in c],q*3,.22),t)
            i+=1
    def but(t):add(mus,tuba(39,.5,.7),t);add(mus,brass((51,54,57),.55,.45),t);add(fx,thud(),t,.4)
    go(0,T('l02')-.05);city(0,T('l04'),.05);windfx(0,1.8,.25);metal(.05,.35,50);motor(T('l01')+.3,T('l01')+2.1,58,.12,.3);metal(T('l01')+1.6,.3,64)
    but(T('l02')+.05);[add(fx,bup(280+i*40,420+i*50,.07),T('l02')+.35+i*.11,.28) for i in range(10)]
    go(T('l03'),T('l04')-.05,1);motor(T('l03')+.1,T('l03')+1.0,90,.12,.5);metal(T('l03')+1.05,.5,57);add(fx,thud(),T('l03')+1.05,.6)
    go(T('l04'),T('l05')-.05,1)
    for i in range(4):
        a=T('l04')+.5+i*.95;motor(a,a+.5,50,.16,.8);metal(a+.52,.25,60+i*2)
    go(T('l05'),T('l06')-.05,2,br=1);slide(T('l05')+.1,1.2,260,900,.06);ding(E('l05')-.35,.35)
    but(T('l06')+.05);hush(T('l06')+.75,T('l06')+1.1,.05);windfx(T('l06')+.3,T('l07')+.1,.4);[add(fx,clk(0),T('l06')+1.2+i*.3,.15) for i in range(2)]
    go(T('l07'),T('l08')-.05,0,.28,.35,0);honk(T('l07')+.5,.14,330,.3);honk(T('l07')+.9,.10,300,.25)
    rotor(T('l08'),T('l09')+.1,.55);add(mus,strings((48,51,54),2.1,.2,1700,8),T('l08'));motor(T('l08')+.8,T('l08')+2.0,120,.10,.6);add(fx,boing(190,.6),E('l08')-.35,.5)
    go(T('l09'),T('l12')-.05,3);motor(T('l10')+.1,T('l10')+1.4,64,.12,.4);metal(T('l10')+1.4,.4,62);add(fx,thud(),T('l10')+1.4,.4)
    for i in range(6):a=T('l11')+.7+i*.68;metal(a,.35,66-i*2);slide(a+.05,.45,700-i*50,350-i*30,.06)
    but(T('l12')+.05);hush(T('l12')+.75,T('l12')+1.15,.05);windfx(T('l12')+.4,T('l13')+.1,.35);add(fx,boing(260,.45),T('l12')+1.5,.4)
    go(T('l13'),T('l15')-.05,5);motor(T('l13')+.2,T('l13')+1.8,92,.11,.5);metal(T('l13')+1.85,.35,70);[metal(T('l14')+.3+i*.42,.28,72-i*2) for i in range(4)]
    but(T('l15')+.05);hush(T('l15')+.75,T('l15')+1.25,.03);windfx(T('l15')+.4,T('l16')+.1,.3);bird(T('l15')+.9,.08)
    go(T('l16'),T('l18')+.0,5,.2,.5);[metal(T('l16')+.15+i*.21,.20,76+(i%3)*2) for i in range(9)];steps(T('l17'),T('l18'),.17,.16,0)
    u=W('l18:3') if len(K['l18']['w'])>3 else E('l18')-.4;hush(T('l18'),T('l19')-.02,.0);add(fx,clk(1),u+.1,.7);ding(u+.35,.45);motor(u+.4,T('l19')-.15,75,.07,-.4)
    e=T('l19');ding(e-.12,.5);go(e,D-.95,7,.21,.5,1,1);crowd(e,e+2.2,.10,.2);[add(fx,clap(.4),e+.2+i*.1+rng.random()*.05,.25) for i in range(16)];[slide(e+.1+i*.35,.3,500,1500+i*200,.05) for i in range(3)]
    for i in range(3):add(fx,bup(520+i*160,800+i*200,.08),(T('l20')+.25,T('l20')+.75,T('l20')+1.35)[i],.4)
    windfx(T('l21'),T('l21')+1.9,.25);[add(mus,marimba(n,1.3)+bell(n+12,1.3,.6),D-.95+i*.11,.5) for i,n in enumerate((67,71,74,79))];add(mus,brass((55,59,62),.6,.35),D-.52);CUT(.06,('l02','l06','l12','l15'))

def egg():
    # my own little town tune in G: lute, pipe and drum. At night only a music box; then low strings; at the end everybody
    mel=((0,79),(1,83),(1.5,81),(2,79),(3,74),(4,76),(5,79),(5.5,78),(6,76),(7,74),(8,72),(9,76),(9.5,79),(10,83),(11,81),(12,79),(12.5,78),(13,76),(14,74),(15,78))
    ch=((43,55,59,62),(48,55,60,64),(45,57,60,64),(50,54,57,62))
    def town(a,b,q=.29,g=.42,p=1,l=1,dr=1,st=0,tr=0):
        i=0
        while a+i*q/2<b-.08:
            t=a+i*q/2;bt=(i/2)%16;c=ch[int(bt//4)]
            if i%2==0:
                j=int(bt)%4
                if l:add(mus,lute(c[0]+tr,1.0),t,.5) if j%2==0 else [add(mus,lute(x+tr,.6),t+k*.012,.24) for k,x in enumerate(c[1:])]
                if dr:add(mus,tabor(1,j==0),t,.42 if j%2==0 else .2)
                if st and j==0:add(mus,strings([x+tr for x in c[1:]],min(4*q+.4,b-t),st,2100),t)
            for m,n in mel:
                if m==bt:
                    if p:add(mus,pipe(n+tr,q*.9),t,g)
                    else:add(mus,bell(n+tr,1.4,.7),t,g)
            i+=1
    town(0,T('l01')-.03);creak=lambda t,g=.14:slide(t,.35,240,330,g);creak(.5);creak(1.5)
    slide(T('l01')+.1,1.9,1500,300,.12);[add(fx,la(76-i,.2,.10,1.5),T('l01')+.5+i*.13) for i in range(9)];add(mus,strings((50,53,56),2.4,.2,1800,9),T('l01'))
    town(T('l02')-.02,T('l05')-.03);ding(W('l02:4'),.25)
    [creak(T('l03')+i*.74,.16) for i in range(3)];[add(fx,boing(150,.5),T('l03')+.1+i*.74,.3) for i in range(2)]
    [add(fx,bup(600+i*120,900+i*150,.07),T('l04')+.35+i*.32,.35) for i in range(3)]
    town(T('l05'),T('l06')-.05,.42,.4,0,1,0);[add(fx,filt(rng.normal(size=int(.8*SR)),[120,600],'band')*env(int(.8*SR),.4,.3),T('l05')+i*1.15,.35) for i in range(2)];cricket(T('l05'),T('l06'),.03)
    town(T('l06'),T('l07')-.05);[pop_(T('l06')+.2+i*.17,.12) for i in range(12)]
    town(T('l07'),T('l08')-.05,.34,.3,0,1,0);add(fx,clk(0),T('l07')+1.2,.2)
    town(T('l08'),T('l09')-.05);[creak(T('l08')+i*.5,.12) for i in range(4)];x=T('l08',.62);[add(fx,bell(n,2.2),x+.1+i*.22,.4) for i,n in enumerate((79,74,76,71,79,74))]
    town(T('l09'),T('l10')-.05,.36,.3,1,0,0);[add(fx,filt(rng.normal(size=int(.3*SR)),[200,900],'band')*env(int(.3*SR),.1,.1),T('l09')+.2+i*.55,.5) for i in range(5)];pop_(E('l09')-.1,.4)
    town(T('l10'),T('l11')-.05);[add(fx,bup(700,1300,.06),T('l10')+.7+i*.2,.25) for i in range(2)]
    town(T('l11'),T('l12')-.05,.40,.3,0,0,0);windfx(T('l11'),T('l12'),.2)
    # night
    hush(T('l12')-.05,T('l14')-.02,.0);cricket(T('l12')+.1,T('l13')-.1,.035);n=int(1.8*SR);add(fx,filt(rng.normal(size=n),[250,700],'band')*env(n,.6,.6),T('l12'),.05)
    for i in range(3):knock(W('l13:%d'%i)+.02,(.8,1.0,1.25)[i],1)
    town(T('l14')-.03,T('l15'),.29,.35);town(T('l15'),T('l16')-.05,.36,.3,0,1,1);[add(mus,tuba(n,.3,.4),T('l15')+i*.72) for i,n in enumerate((43,38,43,38))]
    town(T('l16'),T('l17')-.05,.27,.42,1,1,1,.12);[add(fx,clk(i%2),T('l16')+.05+i*.11,.10) for i in range(12)]
    # the crack
    u=T('l17')+.75;hush(u-.05,T('l18')-.08,.0);add(mus,strings((43,50),.8,.2,1500),T('l17'));cr(u,1.0);cr(u+.2,.6);cr(u+.42,.5);add(fx,gong(38,2.4),u+.02,.5)
    a,b=T('l18')-.05,T('l19')-.03
    [add(mus,brass((n,n+7),.26,.5),a+t) for t,n in((.05,55),(.3,55),(.42,55),(.55,59),(.85,62),(1.2,59),(1.45,62),(1.7,67))];t=a
    while t<b:[add(fx,clk(0),t+k,.35) for k in(0,.09,.16)];add(mus,tabor(1,1),t,.5);t+=.3
    town(T('l19'),T('l20')-.05,.36,.3,0,1,0);crunch(T('l19')+.4,.35);crunch(T('l19')+.95,.35);slide(T('l19')+1.2,.3,700,400,.06)
    for k,m in(('l20',0),('l21',1)):
        a,b=T(k),T('l21' if k=='l20' else 'l22');u=W(k+':6')-.05;t=a;i=0
        while t<b-.06:add(mus,strings(((43,),(44,))[i//4%2],.2,.4,1600),t);add(mus,tabor(1,i%4==0),t,.4 if i%2==0 else .2);t+=.2;i+=1
        [add(fx,filt(rng.normal(size=int(.12*SR)),[1500,8000],'band')*env(int(.12*SR),.03,.03),a+.1+i*.2,.35) for i in range(5)] if not m else [add(fx,bup(300,140,.12),a+.15+i*.16,.3) for i in range(6)]
        cr(u,.9+.3*m);cr(u+.15,.7);add(fx,thud(),u,.7)
    t=T('l22');i=0
    while t<T('l25')-.1:add(mus,strings(((43,),(43,),(46,),(45,))[i//2%4],.17,.28,1700),t);add(mus,tabor(1,i%4==0),t,.55 if i%2==0 else .28);t+=.205;i+=1
    add(mus,strings((55,58,62),T('l25')-T('l22')-.1,.15,1900,8),T('l22'));twang(T('l22')+.3,.9);[twang(W('l23:%d'%i)+.24,.55+.08*i) for i in range(3)];rumble(T('l23'),T('l24'),.35)
    crowd(T('l24')-.1,T('l25'),.28,.1);[add(fx,la(70+rng.integers(0,10),.35,.12,2),T('l24')+i*.12) for i in range(6)];steps(T('l24'),T('l25'),.07,.25,0)
    # he hears it
    hush(T('l25')-.05,T('l27')-.05,.0);windfx(T('l25'),T('l26'),.3)
    for i in range(3):knock(W('l26:%d'%i)+.02,(1.0,1.2,1.45)[i],1);cr(W('l26:%d'%i)+.06,.25)
    [add(mus,bell(n,2.4,.6),T('l27')+.15+i*.13,.45) for i,n in enumerate((74,79,83))]
    a,b=T('l28'),T('l31')+.0
    for i,c in enumerate(((55,59,62),(52,55,59),(48,55,60),(50,57,62))):
        t=a+i*(b-a)/4;add(mus,strings(c,(b-a)/4+.5,.26,1700),t);add(mus,piano(c[0]-12,2.2),t,.5)
        for k,n in enumerate(((79,83),(78,74),(76,79),(81,86))[i]):add(mus,bell(n,2,.7),t+k*(b-a)/8,.45)
    add(fx,gong(55,2.5),T('l29')+.1,.25);cheep(T('l29')+.85,.14,.8);[creak(T('l30')+.1+i*.25,.10) for i in range(5)]
    # knock back
    h=W('l31:2');hush(T('l31'),h+1.32,.0)
    for i in range(3):knock(h+.02+i*.32,.75)
    X=h+.64+.75;cr(X-.45,.6);cr(X-.25,.8);cr(X-.1,1.1);riser(X-.5,X,.25);add(fx,gong(43,4),X,.9);add(fx,thud(),X,1.2);cr(X,1.4);cr(X+.08,1.2);windfx(X,X+1.2,.5);[cheep(X+.35+i*.3,.4,.62) for i in range(3)]
    [add(fx,bell(88+rng.integers(0,9),.4,1),X+.4+rng.random()*1.0,.08) for i in range(14)]
    town(X+.05,T('l37')-.05,.27,.42,1,1,1,.26);[cheep(T('l32')+.8+i*.3,.22,.62) for i in range(3)];crowd(X+.2,T('l33'),.06)
    [add(fx,clk(0),T('l33')+.3+i*.41,.2) for i in range(8)];slide(T('l33')+2.9,.5,500,250,.07)
    [(add(fx,thud(),T('l34')+.12+i*.449,.55),cheep(T('l34')+.2+i*.449,.18,.62)) for i in range(5)];crowd(T('l34'),T('l35'),.09)
    add(fx,boing(200,.6),T('l35')+1.2,.5);[cheep(T('l36')+.62+i*.22,.35,.62) for i in range(2)];[add(fx,thud(),T('l36')+i*.42,.5) for i in range(4)]
    town(T('l37'),T('l38')-.05,.36,.3,0,1,0,.12);cheep(T('l37')+1.7,.25,.62)
    u=T('l38');town(u,u+1.0,.29,.4,0,1,0);hush(u+1.0,T('l39')-.02,.0);add(fx,thud(),u+1.2,.9);rumble(u+1.1,u+1.8,.4);add(fx,boing(90,.8),u+1.25,.5)
    u=T('l39');hush(u-.02,T('l40')-.05,.0);[add(fx,whoosh(),u+.25+i*.14,.35) for i in range(4)];pop_(u+.5,.9);cheep(u+1.0,.3,.62)
    town(T('l40'),T('l41')-.05,.27,.42,1,1,1,.22);k0=W('l41:3');hush(T('l41')-.02,T('l42')-.03,.0);[knock(k0+.02+i*.26,.9+.15*i,1) for i in range(3)]
    town(T('l42'),D-.75,.27,.45,1,1,1,.28);[add(mus,lute(n,1.4)+bell(n+12,1.4,.6),D-.75+i*.03,.4) for i,n in enumerate((55,59,62,67))];add(fx,thud(),D-.75,.6);CUT(.05,('l12','l13','l17','l25','l26','l31','l38','l39','l41'))
{'crane':crane,'egg':egg}[NM]()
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
