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
def env(n,a,r):e=np.ones(n);a=min(n,int(a*SR));r=max(1,min(n,int(r*SR)));e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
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


def rainy(a,b,g):n=int((b-a)*SR);x=filt(rng.normal(size=n),[900,9000],'band')*.5+filt(rng.normal(size=n),[200,900],'band')*.7;add(fx,x*env(n,.12,.12),a,g)
def drops(a,b,g):
    for t in np.arange(a,b,.055):
        if rng.random()<.7:add(fx,bup(900+rng.random()*1500,1800+rng.random()*1500,.03),t+rng.random()*.05,g*rng.random())
def wind(a,b,g):
    n=int((b-a)*SR);q=np.arange(n)/SR;o=np.zeros(n)
    for f0,p in((320,0),(520,2),(820,4)):o+=filt(rng.normal(size=n),[f0*.93,f0*1.07],'band')*(.5+.5*np.sin(2*np.pi*q/3.7+p))**2
    add(fx,o*env(n,.25,.3),a,g)
def thunder(t,g=1,l=2.6):
    n=int(l*SR);q=np.arange(n)/SR;x=filt(rng.normal(size=n),190,'low')*7;m=np.interp(q,np.arange(0,l+.2,.09),rng.random(len(np.arange(0,l+.2,.09))));x*=(.35+m)*np.exp(-q*1.5)
    c=filt(rng.normal(size=n),[500,5000],'band')*np.exp(-q*13)*.9;add(fx,np.tanh((x+c)*env(n,.004,.5)),t,g)
def drone(a,b,ms,g):add(mus,strings(ms,b-a,g,420),a);add(mus,pad(ms,b-a,g*.6),a)
def creak(t,g=.2,l=.7,f=190):n=int(l*SR);q=np.arange(n)/SR;ph=np.cumsum(f*(.7+.5*np.sin(2*np.pi*q/l*.8))*(1+.05*rng.normal(size=n)))/SR%1;add(fx,filt((ph<.08)*1.,[400,2400],'band')*env(n,.1,.2),t,g)
def wipe(t,m):add(fx,whoosh(),t-.17,.5);riser(t-.45,t,.09);add(fx,bell(m,1.3),t,.16)
def happy(a,b,slow=0):
    t=a;i=0;ch=[(48,64,67,72),(53,65,69,72),(55,62,67,71),(48,64,67,72)];ml=[84,88,91,88,89,93,89,86,83,86,91,86,84,79,84,None]
    while t<b-.08:
        k=(t-a)/(b-a);d=-(k**1.5)*slow;q=.2*(1+ (k*1.3 if slow else 0));c=ch[(i//4)%4]
        if i%2==0:add(mus,tuba(c[0]-12+d,.16),t,.3)
        else:[add(mus,lute(x+d,.4),t,.22) for x in c[1:]]
        m=ml[i%16]
        if m:add(mus,marimba(m+d),t,.34)
        t+=q;i+=1
def heart(t,g=.9):add(fx,thud(),t,g);add(fx,thud(),t+.19,g*.7)
def mbox(a,b,g=.2,step=.36):
    t=a
    for i in range(99):
        if t>=b-.3:break
        m=(81,84,88,87,84,80,81,None,77,81,84,83,80,76,81,None)[i%16]
        if m:add(mus,bell(m,1.7,.6),t,g)
        t+=step
def knock(t,g=1):n=int(.22*SR);q=np.arange(n)/SR;add(fx,(np.sin(2*np.pi*165*q)*np.exp(-q*34)+.6*np.sin(2*np.pi*410*q)*np.exp(-q*60)+filt(rng.normal(size=n),[300,2500],'band')*np.exp(-q*70)*.7),t,g)
def splash(t,g=.3):n=int(.2*SR);q=np.arange(n)/SR;add(fx,filt(rng.normal(size=n),[350,5000],'band')*np.exp(-q*22)*np.minimum(1,q*120),t,g)
def buzz(a,b,g=.03):n=int((b-a)*SR);q=np.arange(n)/SR;add(fx,(np.sin(2*np.pi*100*q)+.5*np.sin(2*np.pi*200*q)+.3*np.sin(2*np.pi*300*q))*env(n,.05,.03),a,g)
def breath(t,g=.2,l=.7):n=int(l*SR);add(fx,filt(rng.normal(size=n),[500,2200],'band')*np.sin(np.linspace(0,np.pi,n))**2,t,g)
def sting(t,g=1,l=1.4):add(mus,strings([56,57,62,63,68,69,75],l,.55*g,6000,17),t);add(fx,gong(28,2.),t,1.0*g);add(fx,thud(),t,1.*g)
def low(t,g=1):add(fx,gong(24,3.),t,g);add(fx,thud(),t,g)
def four():
    B0=S('b0')-.2;B5=S('b5')-.18
    # outside : rain, wind, a cello drone
    rainy(0,B0+.3,.085);wind(0,B0,.32);drops(0,B0,.05);drone(0,S('a2')-.1,[33,45,48],.5);thunder(.12,.9,2.2);[splash(x,.22) for x in np.arange(.3,3.0,.29)]
    riser(S('a2')-1.0,S('a2')-.12,.12);low(S('a2')-.12,.9);add(mus,strings([44,45,56,57],1.9,.4,2300,11),S('a2')-.1);thunder(S('a2')+.55,.7)
    a3=S('a3')-.2;hush(a3-.08,a3,.2);thunder(S('a3')+.25,.9);[creak(S('a3')+x,.35,.35,f) for x,f in((.05,70),(.5,62),(.95,48))];buzz(a3,S('a3')+1.15,.05);drone(a3,S('a5'),[33,40,45],.42);mbox(S('a4')-.05,S('a5')-.2,.17,.42)
    add(fx,whoosh(),S('a5')-.1,.5);add(mus,strings([57,60,64,69],1.4,.3,1800),S('a5')-.1);drone(S('a5'),B0,[32,39,44],.5)
    for q in(0,.24,.48):knock(S('a6')+.38+q,1.3)
    hush(S('a7')-.3,S('a7')+.02,.35);thunder(S('a7')+.5,.5);creak(S('a8')+.25,.5,1.5,95);creak(S('a8')+.9,.3,.9,140);low(S('a8')+1.2,.5)
    # inside : clock, rain far away, music box a little too slow
    t=B0
    while t<S('b3')+.7:add(fx,clk(int(round((t-B0)/.5))%2),t,.22);t+=.5
    n=int((B5-B0)*SR);add(fx,filt(rng.normal(size=n),420,'low')*env(n,.4,.1),B0,.16);mbox(B0+.1,S('b3')+.3,.24,.5);drone(B0,S('b3')+.9,[33,45,52],.4);low(S('b1')-.1,.5);buzz(B0,wd('b3',4)-.1,.012)
    o=wd('b3',4)-.05;[add(fx,clk(1),o+x,.9) for x in(-.15,-.07,0)];creak(S('b3')+.1,.2,.8,240);hush(o,o+.5,.0);low(o,.8)
    # the count : heart, one flash and one low hit for every number
    t=S('d0')-.3;i=0
    while t<S('f1')-.75:heart(t,.55+.02*i);t+=.82-.018*i;i+=1
    for i,k in enumerate(('d1','e0','b4','f0')):thunder(E(k)+.06,.5,1.1);add(mus,strings([33+i,45+i],1.0,.35,900,9),S(k)-.05)
    drone(S('d0')-.3,S('f0')+.4,[32,33],.3);hush(S('f0')+.6,S('f1')-.08,.0);breath(S('f1')-.55,.22,.45)
    sting(S('f1')+.32,1.,1.1);thunder(S('f1')-.05,.8,1.4);thunder(S('f1')+.55,.7,1.)
    # run
    C0=S('c0')-.15;rainy(B5,D-.3,.085);wind(B5,D-.3,.3);thunder(B5+.13,.95);t=B5
    while t<C0-.05:splash(t,.4);splash(t+.09,.25);t+=.235
    t=B5
    while t<C0-.05:add(mus,tuba(33 if int(round((t-B5)/.47))%4<3 else 32,.2),t,.55);add(fx,thud(),t,.5);add(mus,strings([57,58],.2,.3,3000),t+.235);t+=.47
    [breath(x,.16,.4) for x in(S('b7')+.2,C0+.1,C0+.9,C0+1.7)];thunder(S('b7')+.35,.6)
    # the gate
    drone(C0,S('c3'),[33,45,48],.42);thunder(S('c1')+.05,.6);mbox(S('c1')+.3,S('c3')-.1,.18,.44)
    L=S('c3')+.75;hush(L-.4,L,.15);[add(fx,clk(1),L+x,.9) for x in(0,.14,.27)];buzz(L,S('c4')-.2,.03);low(L+.27,.7);drone(L,S('c6')-.2,[32,33,44],.5)
    add(fx,whoosh(),S('c4')-.2,.6);add(mus,strings([44,45,56,57,69],1.6,.4,2300,11),S('c4')-.1);mbox(S('c5')-.2,S('c6')-.3,.26,.46);thunder(S('c5')+.2,.4)
    e=D-2.05;hush(S('c6')-.25,S('c6')-.05,.1);[heart(x,.8) for x in np.arange(S('c6')-.05,e-.2,.75)];riser(e-1.2,e,.16);creak(e-1.0,.3,.9,80)
    hush(e-.1,e-.01,.0);sting(e,1.15,1.7);thunder(e,.9,1.8)
def wd(k,i):return K[k]['w'][i][1]
four()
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
    x=C[c];i,j=max(0,int((l['a']-.03)*SR)),int((l['b']+.07)*SR);y=x[i:j].copy();f=int(.02*SR);y[:f]*=np.linspace(0,1,f);y[-f*2:]*=np.linspace(1,0,f*2);
    if l['k']=='f1':
        q=np.interp(np.arange(0,len(y),.72),np.arange(len(y)),y);add(vo,q,l['s']-.03,.75);wet=fftconvolve(y,rng.normal(size=int(1.6*SR))*np.exp(-np.arange(int(1.6*SR))/SR*3.2))[:int(1.8*SR)];add(vo,wet/abs(wet).max()*.22,l['s'])
    add(vo,y,l['s']-.03)
vo=filt(vo,80,'high')
e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same'));duck=1-.58*np.clip(e/.05,0,1);duck=np.convolve(duck,np.ones(7200)/7200,'same')
fd=1-.6*np.clip(e/.04,0,1);fd=np.convolve(fd,np.ones(6000)/6000,'same');fx=fx*fd
mix=vo*1.08+mus*duck*.42+fx*.6
bed=mus*duck*.42+fx*.6
bp=lambda x:filt(x,[300,4000],'band')
vb,bb=bp(vo),bp(bed);print('RATIO dB',' '.join('%s:%.0f'%(l['k'],20*np.log10(np.sqrt((vb[int(l['s']*SR):int(l['e']*SR)]**2).mean())/np.sqrt((bb[int(l['s']*SR):int(l['e']*SR)]**2).mean()))) for l in d['L']))
mix=mix[:int(d['dur']*SR)];mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))
print(NM,'peak',abs(mix).max(),'voice rms',np.sqrt((vo**2).mean()),'music rms',np.sqrt(((mus*duck*.42)**2).mean()))
mix=np.tanh(mix*1.1);out=np.stack([mix,mix],1).astype(np.float32)
p=subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',NM+'/mix.wav'],input=out.tobytes());print(p.returncode)
