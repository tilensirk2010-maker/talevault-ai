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
def house():
    w=lambda k:S(k)+.02
    rainy(0,w('a1'),.085);wind(0,w('a1'),.35);thunder(.55,.95,2.0);drone(0,w('a1')+.1,[33,45,48],.45);mbox(.05,w('a1'),.22,.3)
    hush(w('a1')+.0,w('a1')+.05,.3);wipe(w('a1')-.04,84);happy(w('a1')+.02,w('a2')-.05);[bird(w('a1')+x,.06) for x in(.2,.9)]
    st=w('a2');wipe(st,69);wipe(w('a4'),72);wipe(w('b0'),76);wipe(w('b2'),77);wipe(w('c0'),80);wipe(w('c3'),81)
    # every step adds one more layer
    q=0
    while st+q*.5<w('b2')-.1:t=st+q*.5;add(mus,pluck((45,45,41,43)[(q//4)%4]-(0 if q%2 else 12),.5),t,.5);add(fx,clk(q%2),t,.10);q+=1
    [pop_(W('a3:%d'%i)-.02,.22) for i in(0,2,3)];creak(W('a3:3')+.3,.16)
    q=0;cs=[(45,52,57),(41,48,53),(43,50,55),(40,47,56)]
    while w('a4')+q*2.<w('b2')-.1:t=w('a4')+q*2.;add(mus,strings(cs[q%4],min(2.4,w('b2')-t+.1),.24,1100),t);q+=1
    creak(S('a5')+.1,.3,.8,150);creak(S('a6')+.05,.3,.5,310);creak(S('a7')+.9,.22,.9,170);wind(w('a4'),w('b0'),.2)
    b0=w('b0');rainy(b0,w('c0')+1.3,.10);drops(b0,w('b2'),.10);thunder(S('b0')+.75,.55);wind(b0,w('c0'),.25)
    drone(w('b2'),w('c0')+.1,[33,40,45,48],.5);LN=W('b3:2')+.05;hush(w('b2')+.1,LN,.35)
    for x in(0,.14,.3):add(fx,clk(1),LN+x,.8)
    n=int((w('c1')-LN)*SR);qq=np.arange(n)/SR;add(fx,(np.sin(2*np.pi*100*qq)+.5*np.sin(2*np.pi*200*qq))*env(n,.05,.1),LN,.035);mbox(LN+.45,w('c1')-.1,.26,.34);thunder(S('b4')+.35,.6)
    c1=S('c1')-.08;hush(c1-.05,S('c2')-.1,.0);rainy(w('c0')+1.3,w('c3'),.028);add(fx,whoosh(),c1-.05,.7);[heart(c1+.1+i*.72,1.) for i in range(3)]
    add(mus,strings([44,45,56,57,69],1.5,.42,2300,11),S('c2')-.02);add(mus,strings([81,82],1.6,.10,6000,13),S('c2'));add(fx,gong(33,2.),S('c2')-.02,.8)
    c3=w('c3');hush(c3-.06,c3,.4);rainy(c3,w('d3')+.35,.085);wind(c3,w('d3')+.3,.3);drone(c3,w('d0'),[33,45,52,57],.5);thunder(S('c4')-.05,.55);[heart(S('c4')+.5+i*.7,.6) for i in range(2)]
    cs=[(33,45,52,60),(29,41,53,57),(31,43,50,58)];a=S('d0')-.12;l=(S('d3')+.4-a)/3
    for i,c in enumerate(cs):add(mus,strings(c,l+.3,.36,1500),a+i*l)
    mbox(a,S('d2')+.9,.26,.34);thunder(S('d1')+.35,.9);thunder(S('d2')+.95,.7,2.);hush(S('d2')+.95,S('d3')-.1,.25)
    v=S('d3')+.55;wipe(v,84);happy(v+.02,S('d4')+.55,7);bird(v+.3,.05);add(fx,whoosh(),S('d4')-.1,.8);add(mus,strings([33,34],D-S('d4'),.4,500),S('d4')-.05)
    for i in range(3):heart(S('d4')+.2+i*.62,.8)
    e=D-.42;creak(D-1.05,.35,.55,120);hush(e-.12,e-.01,.0);add(mus,strings([56,57,62,63,68,69,75],.6,.9,6000,17),e);add(fx,gong(28,1.),e,1.2);add(fx,thud(),e,1.2)
house()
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
fd=1-.6*np.clip(e/.04,0,1);fd=np.convolve(fd,np.ones(6000)/6000,'same');fx=fx*fd
mix=vo*1.08+mus*duck*.42+fx*.6
bed=mus*duck*.42+fx*.6
bp=lambda x:filt(x,[300,4000],'band')
vb,bb=bp(vo),bp(bed);print('RATIO dB',' '.join('%s:%.0f'%(l['k'],20*np.log10(np.sqrt((vb[int(l['s']*SR):int(l['e']*SR)]**2).mean())/np.sqrt((bb[int(l['s']*SR):int(l['e']*SR)]**2).mean()))) for l in d['L']))
mix=mix[:int(d['dur']*SR)];mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))
print(NM,'peak',abs(mix).max(),'voice rms',np.sqrt((vo**2).mean()),'music rms',np.sqrt(((mus*duck*.42)**2).mean()))
mix=np.tanh(mix*1.1);out=np.stack([mix,mix],1).astype(np.float32)
p=subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',NM+'/mix.wav'],input=out.tobytes());print(p.returncode)
