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
def giant():
    # my own lullaby in F: music box, soft plucked bass, warm strings
    tune=[(0,77),(1,81),(1.5,79),(2,77),(3,72),(4,74),(5,77),(5.5,76),(6,74),(8,70),(9,74),(9.5,77),(10,79),(11,76),(12,77),(13,72),(14,69)]
    ch=((53,57,60),(50,57,62),(46,58,62),(48,55,64))
    def lull(a,b,q=.52,g=.5,oc=0,st=.13,bx=1):
        i=0;L=16*q
        while a+i*L<b-.2:
            for bt,m in tune:
                t=a+i*L+bt*q
                if t<b-.15:add(mus,bell(m+oc,1.5,.7) if bx else piano(m+oc,2),t,g)
            for j,c in enumerate(ch):
                t=a+i*L+j*4*q
                if t<b-.4:
                    add(mus,strings(c,min(4*q+.5,b-t),st,1500),t)
                    for k in range(4):
                        if t+k*q<b-.15:add(mus,pluck((c+(c[1],))[k]-(12 if k==0 else 0),.6),t+k*q,.32)
            i+=1
    lull(0,S('a1')-.1);
    lull(S('a1'),T('a6')+1.0,.42,.42)           # tiptoe version, quicker
    for i in range(8):add(fx,tick(),T('a1')+.2+i*.23,.05)
    for i in range(6):add(fx,bup(300,240,.05),T('a4')+.1+i*.27,.13)  # soft slippers
    slide(T('a2')+.4,.9,260,620,.10);[add(fx,clk(0),T('a3')+.55+i*.2,.25) for i in range(4)];slide(T('a3')+.5,.8,900,250,.10);add(fx,thud(),W('a3:5') if len(K['a3']['w'])>5 else E('a3')-.4,.5)
    add(fx,tick(),T('a6')+1.0,.5)
    lull(S('b0'),T('b0')+1.6,.45,.4);add(fx,brass((60,64),.5,.6),T('b0')+1.68,.5)
    hush(T('b1'),T('b2')-.05,.03);honk(T('b1')+.5,1.25,190,.95);honk(T('b1')+.56,.6,260,.8);rumble(T('b1')+.55,T('b1')+1.7,.5)
    lull(S('b2')-.05,T('b3')-.1,.5,.42);ding(T('b2')+2.75,.25)
    # total silence before the eye
    hush(T('b3'),T('b5')+1.0,.0);breath(0,T('b1'),.09);breath(T('b2'),T('b3')+1.2,.10);breath(T('b3')+1.2,T('b5')+.9,.16);bird(T('b3')+.5,.05);add(fx,tick(),T('b4')+.5,.12);cricket(T('b4')+.2,T('b4')+2.9,.022)
    e=T('b5')+1.0;rumble(e-.05,e+1.9,.75);add(fx,boing(80,.9),e,.55);add(fx,gong(38,3.5),e,.8);add(mus,strings((41,44,48,53),2.4,.3,1800,9),e)
    # chase: low strings and running drums
    a,b=S('c0')-.05,T('c7')
    t=a;i=0;q=.29
    while t<b-.1:
        add(mus,strings(((41,),(41,),(44,),(43,))[i//2%4],q*.8,.34,1700),t);add(mus,tabor(1,i%4==0),t,.6 if i%2==0 else .3)
        if i%8==0:add(mus,strings(((53,56,60),(51,56,60),(49,53,56),(52,55,60))[i//8%4],q*8,.16,1900,7),t)
        t+=q;i+=1
    rumble(T('c1'),T('c2'),.5);slide(T('c1')+.2,.8,420,900,.09);slide(T('c2')+.1,1.7,700,330,.12);honk(T('c3')+.5,.06,520,1.2);[add(fx,whoosh(),T('c4')+.35+i*.03,.18) for i in range(3)]
    steps(T('c6'),T('c7'),.17,.2,0)
    for i in range(4):add(mus,bell((60,63,67,68)[i],2,.4),T('c8')+i*.35,.3)
    crunch(T('c9')+.15,.4);crunch(T('c9')+.4,.35);add(fx,whoosh(),T('c9')+.25,.4)
    add(fx,gong(45,3.5),T('d0'),.55);add(mus,strings((53,57,60,65),2.8,.24,1900),T('d0'));[add(mus,bell(m,2.5),T('d0')+.5+i*.3,.35) for i,m in enumerate((77,81,79,84))]
    add(fx,filt(rng.normal(size=int(.9*SR)),[900,5000],'band')*env(int(.9*SR),.6,.1),T('d2')+.15,.10)
    # Milo sings: terribly, then the whole town makes it beautiful
    hush(T('d2')+.9,T('d3')+.02,.05);s=T('d3')
    song=[(0,.42,65),(.45,.42,69),(.9,.95,72)]
    for t,l,m in song:add(fx,la(m,l,.8,1),s+.02+t)
    r_=T('d4')+.05
    for i,(m,l) in enumerate(((70,.3),(66,.4),(73,.55))):add(fx,la(m,l,.42,1.3),r_+i*.42)
    ln=[(0,65),(1,69),(1.5,67),(2,65),(3,60),(4,62),(5,65),(5.5,64),(6,62),(8,58),(9,62),(9.5,65),(10,67),(11,64),(12,65)];q=.46;s=T('d5')
    for i,(bt,m) in enumerate(ln):
        t=s+bt*q;l=((ln[i+1][0] if i+1<len(ln) else bt+4)-bt)*q
        if t<D-.4:
            k=clamp((t-s)/3.2);add(fx,la(m,min(l,1.6)*.96,.30,.9*(1-k)),t)
            add(mus,bell(m+12,1.8,.7),t,.5)
            if t>T('d7')-.1:[add(fx,la(m+o,min(l,1.8)*.98,g_,0,f_),t+dt) for o,g_,f_,dt in((0,.16,(700,1150,2500),.01),(-12,.2,(620,1050,2300),.02),(4 if m in(65,60,67) else 3,.12,(800,1300,2800),.03))]
    for j in range(4):
        t=s+j*4*q
        if t<D-.3:c=ch[j];add(mus,strings(c+(c[0]-12,),min(4*q+.6,D-t),.34,2100),t);[add(mus,pluck((c+(c[1],))[k],.7),t+k*q,.4) for k in range(4)]
    rumble(T('d6')+.2,T('d6')+1.7,.16);breath(T('d6'),D,.15);CUT(.05,('b3','b4','b5','c0'))
def roar(a,l,g=.8,f=62):
    n=int(l*SR);q=np.arange(n)/SR;fr=f*(1+.5*np.sin(np.pi*q/l))*(1+.05*np.sin(2*np.pi*27*q));ph=(np.cumsum(fr)/SR)%1;x=(2*ph-1)+.8*rng.normal(size=n)
    x=filt(x,[70,420],'band')+.5*filt(x,[500,1400],'band')*(.6+.4*np.sin(2*np.pi*31*q));add(fx,np.tanh(x*2.6)*env(n,.18,l*.45),a,g)
def thunder(a,l=2.2,g=.7):
    n=int(l*SR);q=np.arange(n)/SR;x=filt(rng.normal(size=n),[30,240],'band');c=filt(rng.normal(size=n),[300,3000],'band')*np.exp(-q*14);m=np.interp(q,np.linspace(0,l,24),.4+.6*rng.random(24));add(fx,(x/np.abs(x).max()*m*np.exp(-q*1.7)+c*.5)*env(n,.004,.3),a,g)
def drumhit(a,g=1):add(fx,tabor(1,1),a,g);add(fx,kick(1.2),a,g);thunder(a,1.6,.5*g)
def rainfx(a,b,g=.07):n=int((b-a)*SR);x=filt(rng.normal(size=n),[1800,9000],'band')*(1+.25*filt(rng.normal(size=n),6,'low')*20);add(fx,x*env(n,.08,.03),a,g)
def windfx(a,b,g=.3):
    n=int((b-a)*SR);q=np.linspace(0,1,n);x=filt(rng.normal(size=n),[300,900],'band')+.6*filt(rng.normal(size=n),[900,2600],'band')*np.sin(np.pi*q)**2;add(fx,x*np.sin(np.pi*q**.7)**1.2,a,g)
def storm():
    # a sneaky night march of my own in D minor: plucked bass, marimba, little brass
    mel=((62,0),(65,1),(69,2),(67,3),(65,4),(64,5),(62,6),(57,7),(58,8),(62,9),(65,10),(64,11),(61,12),(64,13),(69,14))
    ch=((38,57,62,65),(43,58,62,67),(45,57,61,64),(38,57,62,65))
    def march(a,b,q=.24,g=.5,br=0,up=0,dr=1):
        i=0
        while a+i*q<b-.08:
            t=a+i*q;c=ch[(i//8)%4]
            if i%4==0:add(mus,tuba(c[0]+(7 if i%8==4 else 0),q*1.6,.42),t)
            if i%4==2:add(mus,pluck(c[1]+up,.4)+pluck(c[2]+up,.4)+pluck(c[3]+up,.4),t,.28)
            for m,k in mel:
                if k==i%16:add(mus,marimba(m+12+up),t,g);br and add(mus,brass((m+up,),q*.9,.2),t)
            if dr:add(mus,tick(),t,.10 if i%2 else .18)
            i+=1
    march(0,T('b0')-.05)
    for t in(.28,1.5,2.6):thunder(t+.05,1.8,.42)
    rainfx(0,T('a1'),.05);thunder(T('a1')+.4,1.6,.4);[add(fx,clk(0),T('a1')+.5+i*.07,.10) for i in range(18)]
    rainfx(T('a3'),T('a4'),.09);[add(fx,whoosh(),T('a3')+i*.28,.10) for i in range(4)]
    ding(T('a4')+.62,.32);thunder(T('a4')+.66,1.2,.35);windfx(T('a6')+.2,T('a6')+1.75,.42);slide(T('a6')+.5,.8,900,320,.08)
    drumhit(T('a8')+.72,.4);[add(fx,thud(),T('a9')+i*.4,.3) for i in range(5)];add(fx,gong(50,2),T('a10')+.2,.25)
    # the dragons come: low strings
    a,b=T('b0'),T('b2')
    i=0;t=a
    while t<b-.05:add(mus,strings((38 if i%8<4 else 39,),.2,.4,1500),t);add(mus,tabor(1,i%4==0),t,.5 if i%2==0 else .22);t+=.215;i+=1
    add(mus,strings((57,62,65),b-a,.16,1700,8),a);roar(a+.3,1.2,.18,90);steps(T('b1'),T('b2'),.15,.25,0)
    hush(T('b2')+.05,T('b4'),.02);slide(T('b2')+.12,.28,1500,2600,.16);slide(T('b2')+.4,.6,700,1500,.10)
    slide(T('b3')+.1,.9,1300,420,.12);drumhit(T('b3')+1.0,1.0);drumhit(T('b3')+1.52,.45)
    for i in range(9):add(fx,thud(),T('b4')+i*.18,.32-.02*i)
    crunch(T('b4')+.85,.4);riser(T('b4'),T('b4')+.9,.08)
    slide(T('b5'),T('b6')+1.7-T('b5'),1700,300,.12);windfx(T('b5'),T('b6')+1.6,.18)
    hit=T('b6')+1.72;drumhit(hit,1.15);add(fx,boing(150,.8),hit+.03,.7);honk(hit+.05,.25,240,.3)
    # silence after the hit
    hush(T('b7')-.1,T('d2'),.0);slide(T('b7')+.7,.3,500,250,.05);add(fx,tick(),T('b8')+.95,.2);slide(T('b9')+.75,.25,420,200,.10);cricket(T('b10'),T('d1')-.05,.03)
    x=T('d1')+.62;[add(fx,crunch_(),T('d1')+.1+i*.13,.25) for i in range(4)];pop_(x,.8);slide(x+.05,1.0,900,180,.14);drumhit(x+1.1,.5)
    # inside: small, funny, honest music
    def duo(a,b,q=.33,g=.5):
        i=0
        while a+i*q<b-.1:
            c=((50,62,65,69),(46,62,65,70),(41,60,65,69),(48,60,64,67))[(i//4)%4];add(mus,pluck(c[0],.6),a+i*q,.6) if i%2==0 else add(mus,pluck(c[1],.4)+pluck(c[2],.4)+pluck(c[3],.4),a+i*q,.24)
            if i%4 in(1,2):add(mus,marimba(c[1+i%3]+12),a+i*q,g)
            i+=1
    duo(T('d2'),T('d4')-.1);ding(T('d2')+.3,.5);ding(T('d2')+.55,.4);[add(fx,clk(1),T('d2')+i*.06,.05) for i in range(12)];crowd(T('d3')+.2,T('c1'),.07)
    # morning: the same march, happy now (major)
    a=T('d4');b=T('d7')+.55;mj=((65,0),(69,1),(72,2),(70,3),(69,4),(67,5),(65,6),(60,7),(62,8),(65,9),(70,10),(69,11),(67,12),(64,13),(65,14));cj=((41,57,60,65),(46,58,62,65),(48,58,60,64),(41,57,60,65))
    i=0;q=.21
    while a+i*q<b-.05:
        t=a+i*q;c=cj[(i//8)%4]
        if i%4==0:add(mus,tuba(c[0],q*1.6,.42),t);add(mus,strings(c[1:],q*4,.18,2400),t)
        if i%4==2:add(mus,clap(.35),t);add(mus,pluck(c[1],.4)+pluck(c[2],.4)+pluck(c[3],.4),t,.26)
        for m,k in mj:
            if k==i%16:add(mus,marimba(m+12),t,.5);add(mus,bell(m+12,1,.6),t,.22);add(mus,brass((m,),q*.9,.18),t)
        i+=1
    crowd(T('d5')+.2,T('d7')+.5,.10,.4)
    for i in range(16):add(fx,la(60+rng.integers(0,9),.11,.10,0,(620,1150,2500)),T('d6')+.1+i*.1)
    hush(T('d7')+.55,D,.0);s=T('d7')+.6;add(fx,gong(33,4),s,.6);roar(T('d7')+1.35,1.9,.85);rumble(s,T('d8')+.4,.4)
    n0=T('d8')+.3
    for i in range(20):
        t=n0+i*.24
        if t<T('c3'):add(fx,tabor(1,1),t,.10+.01*i if i%2==0 else .05)
    e=T('c3')+.42;add(fx,gong(31,4),e,1.0);roar(e+.4,1.7,1.25,52);rumble(e,D,.7);CUT(.06,('b7','b8','b9','b10','c0','d8','d9','d10','c3'))
def crunch_():n=int(.09*SR);return filt(rng.normal(size=n),[300,2600],'band')*np.exp(-np.arange(n)/SR*45)
_Q=None
q=.30;bass=(38,41,45,44,43,46,50,49,45,49,52,50,38,45,41,37);mel=((1,74),(1.66,77),(2.5,76),(4,73),(5.66,74),(6.5,69),(9,72),(9.66,74),(10.5,70),(12,69),(13,68),(13.66,69))
def sneak(a,b,top=1,sn=1):
    i=0
    while a+i*q<b-.05:
        t=a+i*q;k=i%16;add(mus,pluck(bass[k],.42),t,.75);add(mus,tuba(bass[k],.12,.12),t)
        if k%4==3:add(mus,pluck(bass[k]+12,.16),t+q*.66,.3)
        if sn and i%2:add(mus,clap(.8),t,.16);add(fx,clk(1),t,.05)
        add(mus,tick(),t+q*.66,.05)
        if top:
            for bt,n in mel:
                if int(bt)==k:add(mus,bell(n,1.1,.6),t+(bt%1)*q,.34)
        i+=1
def crown():
    # my own sneaky detective tune in D minor: walking bass, finger snaps, soft bells
    w=lambda k,i:next(l for l in d['L'] if l['k']==k)['w'][i][1]
    add(fx,gong(38,2.5),0,.35);sneak(0,T('a4')-.05);ding(T('a1')+.35,.18)
    for i in range(4):add(mus,brass((50+i*2,57+i*2),.35,.34),w('a2',i)-.03);add(fx,whoosh(),w('a2',i)-.12,.25)
    for i in range(3):add(fx,clk(i%2),T('a4')-.05+i*.12,.35)
    [add(fx,gong(50,1.6),T('a4')+.35+i*.62,.5) for i in range(2)];sneak(T('a5'),T('a7')+.55,1,1)
    x=T('a5')+.7;add(fx,clk(1),x,.9);add(fx,clk(0),x+.09,.9);add(fx,thud(),x+.05,.3);steps(T('a5'),T('a6'),.24,.10,0)
    # lights out: nothing but small steps
    u=T('a7')+.95;add(fx,clk(0),u,1.0);add(fx,thud(),u,.6);hush(u+.02,T('b0')+.1,.0);[add(fx,thud(),u+.35+i*.27,.22) for i in range(3)];add(fx,bell(98,.5,.5),u+.98,.35);add(fx,whoosh(),u+1.0,.2)
    add(fx,clk(1),T('b0')+.12,.9);add(fx,gong(38,2.6),T('b1')+.5,.7);add(mus,brass((50,53,56,59),1.1,.5),T('b1')+.5);[add(fx,thud(),T('b2')+.15+i*.16,.6) for i in range(3)]
    n=int(1.2*SR);add(mus,strings((50,56),1.6,.16,1400,1),T('b2')+.2)
    sneak(T('b3'),T('b7')-.02,1,1);steps(T('b3'),T('b4'),.3,.10,0)
    for k,n_ in(('b4',4),('b6',4),('b8',5)):
        for i in range(n_):add(fx,bup(700+i*90,1000+i*110,.06),T(k)+.1+i*.13,.35)
    ding(T('b5')+.15,.25);u=T('b7');hush(u-.02,T('b8')-.02,.0);add(fx,slide_(),u+.80,.16)
    add(fx,whoosh(),T('b8')-.1,.4);add(fx,gong(41,2),T('b8')+.6,.7);add(mus,strings((50,56,62),1.9,.2,1800,1),T('b8'))
    sneak(T('b9'),T('b10'),0,0);add(mus,bell(80,1.2),T('b9')+.7,.4)
    for i in range(6):add(mus,pluck((62,61,62,65,64,61)[i],.12),T('b10')+.15+i*.27,.6);add(fx,crunch_(),T('b10')+.15+i*.27,.10)
    sneak(T('b11'),T('b12'),0,1);riser(T('b11')+.4,T('b12')+.1,.08);add(fx,gong(38,2.6),T('b12')+.5,.8);add(mus,brass((50,57,62,65),1.2,.55),T('b12')+.5)
    sneak(T('b13')-.05,T('b14')+.1);add(fx,chirp(1400,300,.9),T('b14')+.25,.10);add(fx,chirp(300,1500,.8),D-1.1,.10);[add(fx,clk(i%2),T('b14')+.2+i*.09,.18) for i in range(16)];add(mus,brass((50,57,62),.7,.4),D-1.35);CUT(.05,('a4','a7','b1','b7','b8','b12'))
def answer():
    add(fx,gong(38,2.5),0,.35);sneak(0,T('a4')-.05);add(mus,brass((50,56,62),.7,.4),T('a0')+.42)
    for i in range(5):add(fx,bup(700+i*90,1000+i*110,.06),T('a1')+.08+i*.09,.3)
    add(fx,whoosh(),T('a1')+.8,.35);ding(T('a3')+.35,.35);add(mus,brass((53,57,62),.8,.45),T('a3')+.35)
    u=T('a4')+.42;add(fx,clk(1),u,.8);n=int(.8*SR);add(fx,filt(rng.normal(size=n),[250,2600],'band')*env(n,.04,.5),u+.05,.55);[add(fx,bup(260+i*35,120,.08),u+.1+i*.07,.25) for i in range(8)]
    sneak(T('a4')+1.0,T('a6')+.32,0,1);add(fx,boing(260,.5),T('a5')+1.05,.35)
    u=T('a6')+.35;add(fx,clk(0),u,1.0);add(fx,thud(),u,.6);hush(u+.02,T('a7')+.05,.0);add(fx,bell(98,.5,.5),T('a6')+.95,.4);add(fx,whoosh(),T('a6')+1.0,.25)
    sneak(T('a7'),T('a10')-.32,1,1);steps(T('a7')+.4,T('a7')+1.2,.22,.12,0)
    for i in range(7):add(fx,crunch_(),T('a8')+.1+i*.27,.12)
    n=int(.62*SR);add(fx,filt(rng.normal(size=n),[300,2500],'band')*np.linspace(0,1,n)**1.6*env(n,.05,.02),T('a10')-.62,.3)
    add(fx,gong(38,2.6),T('a10')+.05,.7);add(mus,brass((50,57,62,66),1.1,.6),T('a10'));add(fx,thud(),T('a10'),.7)
    sneak(T('a11'),T('a13')+.6,1,1);whine(T('a11')+.8,.5,.08)
    u=T('a13')+.78;hush(u-.2,u-.02,.0);pop_(u,.7);slide(u,.4,400,1200,.10);[add(mus,bell(m_,2.2,.9),u+.22+i*.06,.45) for i,m_ in enumerate((74,78,81,86))];add(mus,brass((50,57,62,66),1.5,.6),u+.2);add(mus,kick(),u+.2,.8);crowd(u+.2,D-.1,.10,.3);CUT(.05,('a4','a6','a10','a11'))
def slide_():return chirp(700,240,.45)
def snow():
    # my own winter waltz in G: bells and piano; sad part slow in E minor; at the end everybody together
    mel=((0,79),(1,83),(2,86),(3,84),(5,81),(6,83),(7,79),(8,76),(9,74),(11,79),(12,81),(13,83),(14,84),(15,86),(17,83),(18,81),(19,78),(20,74),(21,79))
    ch=((43,59,62,67),(48,60,64,67),(52,59,64,67),(50,57,62,66),(48,60,64,67),(43,59,62,67),(50,57,60,66),(43,59,62,67))
    def waltz(a,b,q=.33,g=.5,bells=1,st=.0,pc=1,tr=0):
        i=0
        while a+i*q<b-.06:
            t=a+i*q;c=ch[(i//3)%8];k=i%24
            if i%3==0:pc and add(mus,piano(c[0]+tr,1.4),t,.42);st and add(mus,strings([x+tr for x in c[1:]],min(q*3+.5,b-t),st,2200),t)
            elif pc:[add(mus,piano(x+tr,.8),t,.17) for x in c[1:]]
            for bt,n in mel:
                if bt==k:add(mus,bell(n+tr,1.7,.8) if bells else piano(n+tr,2.2),t,g)
            i+=1
    waltz(0,T('b2')-.05);[add(fx,bell(91,.5,.5),i*.33+.1,.05) for i in range(int(T('a1')/.33))]
    [add(fx,filt(rng.normal(size=int(.13*SR)),[1200,7000],'band')*env(int(.13*SR),.02,.06),T('a1')+i*.5,.35) for i in range(5)];pop_(T('a2')+.5,.2);ding(T('a3')+.45,.3)
    for i in range(3):
        t=T('a4')+.42+i*.714;add(fx,bup(900,1700,.05),t,.3)
    add(fx,thud(),T('a5')+.15,.6);add(fx,gong(57,1.2),T('a5')+.15,.35);honk(T('a5')+.55,.12,420,.25)
    x=T('a6',.62);[add(fx,filt(rng.normal(size=int(.9*SR)),[2500,9000],'band')*env(int(.9*SR),.2,.4),x+.35,.10)];honk(x+.95,.22,330,.5);steps(x+.95,x+1.5,.12,.2)
    # the question: everything gets quiet
    waltz(T('b1')+.9,T('b1')+1.0);hush(T('b2'),T('b3')+.25,.0);n=int(2.6*SR);add(fx,filt(rng.normal(size=n),[300,900],'band')*env(n,.8,.8),T('b2')+.2,.05)
    u=T('b3')+.3;add(fx,gong(48,2.5),u,.6);slide(T('b3')+.05,.6,300,900,.12);add(mus,brass((60,64,67),1.0,.4),u);[bird(u+.4+i*.5,.05) for i in range(2)]
    # silly emergency polka
    a,b=T('b4'),T('b8')+.3;i=0;q=.19;ph=((43,59,62,67),(48,60,64,67),(50,57,60,66),(43,59,62,67))
    pm=(79,0,83,79,86,0,83,0,84,0,81,84,88,0,84,0,86,84,81,78,74,0,78,81,79,83,79,74,79,0,0,0)
    while a+i*q<b:
        t=a+i*q;c=ph[(i//8)%4]
        if i%4==0:add(mus,tuba(c[0]-(12 if i%8==4 and c[0]>47 else 0),q*1.6,.45),t)
        if i%4==2:add(mus,pluck(c[1],.3)+pluck(c[2],.3)+pluck(c[3],.3),t,.32);add(mus,clap(.22),t)
        if pm[i%32]:add(mus,marimba(pm[i%32]),t,.5);add(mus,piano(pm[i%32]-12,.4),t,.18)
        i+=1
    add(fx,whoosh(),T('b4')+.1,.5);add(fx,thud(),T('b4')+.45,.5);windfx(T('b5'),T('b6'),.5);n=int((T('b6')-T('b5'))*SR);add(fx,np.sin(2*np.pi*98*np.arange(n)/SR)*(.6+.4*np.sin(2*np.pi*23*np.arange(n)/SR))*env(n,.2,.1),T('b5'),.09)
    crunch(T('b6')+.72,.6);slide(T('b6')+.75,.95,800,220,.14);drumhit(T('b6')+1.7,.45);pop_(T('b7')+.95,.8);slide(T('b7')+1.0,.95,1100,260,.16);drumhit(T('b7')+2.0,.5)
    [add(fx,la(74-i*2,.16,.16,1.5),T('b7')+1.1+i*.16) for i in range(6)]
    [add(fx,bup(900,1500,.04),t,.08) for t in np.arange(T('b4'),T('b8'),.23)]
    n=int(.6*SR);add(fx,filt(rng.normal(size=n)*.2+((np.cumsum(np.linspace(38,62,n))/SR)%1<.08)*1.,[250,1800],'band')*env(n,.05,.1),T('b8')+.55,.7);[bird(T('b8')+1.4+i*.7,.06) for i in range(3)]
    # he melts: slow piano and strings
    sad=((0,71),(1.5,76),(3,79),(4,78),(6,74),(7.5,71),(9,72),(10,71),(12,67),(13.5,71),(15,69),(16,66),(18,64));sc=((40,59,64,67),(47,59,62,66),(48,60,64,67),(45,57,60,64),(47,59,63,66),(40,59,64,67),(40,59,64,67))
    a=T('c0');b=T('c4')+.6;q=.56
    for bt,n in sad:
        if a+bt*q<b:add(mus,piano(n,2.8),a+bt*q,.75)
    for i,c in enumerate(sc):
        t=a+i*3*q
        if t<b-.4:add(mus,strings(c[1:],min(3*q+.7,b-t+.4),.24,1500),t);add(mus,piano(c[0],2.6),t,.5)
    for i in range(6):whine(T('c2')+.1+i*.2,.35,.05)
    hush(T('c3')-.02,T('c4')+.1,.12);pop_(T('c4')+.35,.3)
    # hope
    waltz(T('c4')+1.6,T('c6'),.42,.40,1,.10,0);waltz(T('c6'),T('c10')-.03,.33,.46,1,.20,1)
    wn=int((T('c10')-T('c5'))*SR);add(fx,filt(rng.normal(size=wn),[250,800],'band')*env(wn,.6,.6),T('c5'),.03);steps(T('c7'),T('c8')+2.2,.13,.16);[add(fx,filt(rng.normal(size=int(.1*SR)),[300,1600],'band')*env(int(.1*SR),.01,.07),T('c8',.5)+i*.16,.4) for i in range(9)]
    crowd(T('c9')+.3,T('c10'),.05)
    e=T('c10');add(fx,gong(43,3),e,.5);waltz(e,D-.9,.31,.5,1,.34,1);waltz(e,D-.9,.31,.22,0,0,0)
    i=0
    while e+i*.31<D-1.0:
        c=ch[(i//3)%8]
        if i%3==0:add(mus,kick(.7),e+i*.31,.6);add(mus,brass(c[1:],.8,.22),e+i*.31)
        else:add(mus,clap(.25),e+i*.31)
        for bt,n in mel:
            if bt==i%24:[add(fx,la(n-12+o,.42,g_,0,(640,1100,2500)),e+i*.31+dt) for o,g_,dt in((0,.10,0),(-12,.11,.02))]
        i+=1
    crowd(e,T('c11')+1.4,.14,.4);[add(mus,bell(n,2.6),D-1.0+j*.05,.4) for j,n in enumerate((67,71,74,79))];ding(T('c11')+1.7,.35);CUT(.045,('b2','c0','c1','c3','c4','c5'))
clamp=lambda x:min(1,max(0,x))
{'giant':giant,'storm':storm,'snow':snow,'crown':crown,'answer':answer}[NM]()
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
mus_=mus*duck*.42;fx_=fx*.6*(1-.72*np.clip(e/.05,0,1));fx_=fx_[:len(vo)];mix=vo+mus_+fx_
low=[]
for l in d['L']:
    i,j=int(l['s']*SR),int(l['e']*SR);v,o=[np.sqrt((filt(q[i:j],[250,5000],'band')**2).mean()) for q in(vo,mus_+fx_)];low.append((round(20*np.log10(v/o),1),l['k']))
print('voice above the rest, dB:',sorted(low)[:8])
mix=mix[:int(d['dur']*SR)];mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))
print(NM,'peak',abs(mix).max(),'voice rms',np.sqrt((vo**2).mean()),'music rms',np.sqrt(((mus*duck*.42)**2).mean()))
mix=np.tanh(mix*1.1);out=np.stack([mix,mix],1).astype(np.float32)
p=subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',NM+'/mix.wav'],input=out.tobytes());print(p.returncode)
