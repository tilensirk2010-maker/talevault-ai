# original music + effects, all synthesised; voice on top
import numpy as np,json,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SC='/tmp/claude-0/s/190609863419/scratchpad/toys/';SR=48000
d=json.load(open(SC+'web/tl.json'));K={l['k']:l for l in d['L']};N=int(d['dur']*SR)+SR
rng=np.random.default_rng(4);S=lambda k:K[k]['s'];E=lambda k:K[k]['e']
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
B=60/126
mus=np.zeros(N);fx=np.zeros(N);D=d['dur']
# own music box tune, G major, 4/4
TA=[(79,.5),(83,.5),(86,1),(83,.5),(86,.5),(88,.5),(86,.5),(83,1),(79,1),(81,.5),(83,.5),(81,1),(74,1),(79,.5),(83,.5),(86,1),(83,.5),(86,.5),(91,.5),(88,.5),(86,1),(84,.5),(83,.5),(81,.5),(78,.5),(79,1)]
CH=[(55,59,62),(52,55,59),(48,52,55),(50,54,57)]
def tune(a,b,g=1,tr=0,half=1,br=1):
    t=a;i=0
    while t<b-.1:
        m_,l=TA[i%len(TA)];add(mus,bell(m_+tr,min(1.6,max(.3,b-t)),br),t,.26*g);t+=l*B*half;i+=1
def bass(a,b,g=1,half=1,tr=0):
    t=a;i=0
    while t<b-.1:
        c=CH[(i//4)%4];add(mus,lute(c[0]-12+tr,.7) if i%2==0 else sum(lute(x+tr,.35) for x in c[1:]),t,(.42 if i%2==0 else .13)*g);t+=B*half;i+=1
def drums(a,b,g=1,deep=0,busy=1):
    t=a;i=0
    while t<b-.05:
        add(mus,tabor(1 if i%2==0 else .6,deep),t,.42*g)
        if busy:add(mus,tick(),t+B/2,.2*g)
        t+=B;i+=1
def party(a,b,g=1):tune(a,b,g);bass(a,b,g);drums(a,b,g)
def slow(a,b,notes,g=1,st=.62):
    t=a;i=0
    while t<b-.2:add(mus,bell(notes[i%len(notes)],2.4,.4),t,.24*g);t+=st;i+=1
def chords(a,b,cs,g=1):
    L=(b-a)/len(cs)
    for i,c in enumerate(cs):add(mus,pad(list(c),L+.7),a+i*L,g)
Em=(52,59,64,67);Cc=(48,55,60,64);Gg=(55,59,62,67);Dd=(50,57,62,66);Am=(45,57,60,64);Bm=(47,54,59,62)
info=json.load(open(SC+'shots.json'))
T=lambda k,f=0:next(s for kk,ff,s,e in info if kk==k and ff==f)
party(0,S('hook1')-.12,1);slow(S('hook1'),S('a0')-.2,[67,71,76,74],.9,.5);chords(S('hook1'),S('a0'),[Em,Cc],.8)
tune(S('a0'),S('a2')+.98,.8);bass(S('a0'),S('a2')+.98,.7);FZ=T('a2')+(T('a3')-T('a2'))*.62
bass(S('a4'),S('b0')-.1,.85);tune(S('a4'),S('b0')-.1,.55,-12)
bass(S('b0'),S('b1')-.1,.8,1,-3);drums(S('b0'),S('b1')-.1,.55,1);tune(S('b1'),S('b3')+1.1,.7);bass(S('b1'),S('b3')+1.1,.85)
tune(S('c0'),S('c3')-.2,.7,0,1.5,.5);chords(S('c0'),S('c3')-.1,[Gg,Em,Cc,Dd],.75)
party(S('c7'),E('c7')+.05,1.05);slow(S('c8'),S('d0')-.2,[67,64],.8);chords(S('c8'),S('d0'),[Em],.8)
bass(S('d0'),S('kid0')-.1,.7,1,-3);slow(S('d3'),S('e0')-.3,[76,74,71,67,64],.85,.55);chords(S('d3'),S('e0'),[Em,Am],1)
drums(S('e0'),S('e3')-.1,.6,1,0);bass(S('e0'),S('e3')-.1,.8,1,-3);party(S('e4'),E('e5')+.1,1.1);tune(S('e6'),E('e7')+.1,.75);bass(S('e6'),E('e7')+.1,.8)
chords(S('x0'),S('gr2')-.2,[Em,Cc,Am,Bm],.9);slow(S('x4'),S('gr2')-.4,[71,67,64],.7,.8)
tune(S('gr2'),S('gr5')-.05,.95,0,1,.6);bass(S('gr2'),S('gr5')-.05,.6)
chords(S('gr5'),S('f0')-.1,[Em,Cc,Am,Bm,Em],1.15);slow(S('gr7'),S('f0')-.3,[76,71,67,74,71,66,72,67,64],.85,.6)
chords(S('f0'),S('g0')-.05,[Cc,Gg,Am,Em,Cc,Dd],1.25);slow(S('f1'),S('g0')-.5,[79,76,74,71,72,76,79,78],1.,.52)
# chase
drums(S('g0'),S('h0'),1.1,1);bass(S('g0'),S('h0'),1.05,.5,-3);chords(S('g0'),S('h0'),[Em,Cc,Am,Bm],.8)
chords(S('h0'),S('h4'),[Am,Cc,Dd],1.);chords(S('h4'),S('h6'),[Cc,Dd],1.3)
for i,q in enumerate([67,71,74,79,83,86,91]):add(mus,bell(q,2.6),S('h6')+.25+i*.07,.35)
chords(S('h6')+.2,S('i0')+.1,[Gg],1.8)
chords(S('i0')+.1,S('i2'),[Gg,Cc,Dd],1.3);slow(S('i0')+.5,S('i2')-.3,[86,83,79,88,86,83],.8,.6)
tune(S('i2'),D-1.6,1.,0,1.25);bass(S('i2'),D-1.6,.8,1.25);chords(S('i2'),D-.9,[Gg,Em,Cc,Dd,Gg],1)
for i,q in enumerate([67,74,79,83,91]):add(mus,bell(q,2),D-1.75+i*.09,.32)
# effects
def thud(g=1):return tabor(1,1)*g
def whoosh():n=int(.28*SR);x=filt(rng.normal(size=n),[500,3500],'band');return x*np.sin(np.linspace(0,np.pi,n))**2
def clk(hi=1):n=int(.07*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*(2100 if hi else 1500)*t)*np.exp(-t*90)+filt(rng.normal(size=n),3000,'high')*np.exp(-t*150)*.6)
def chirp(f0,f1,l=.12):n=int(l*SR);return np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,n))/SR)*env(n,.01,.04)
def steps(a,b,r=.2,g=.22,snow=1):
    t=a
    while t<b:n=int(.1*SR);x=filt(rng.normal(size=n),[600 if snow else 200,3800 if snow else 1200],'band')*np.sin(np.linspace(0,np.pi,n));add(fx,x,t,g);t+=r
def gong(m,l=4):
    n=int(l*SR);t=np.arange(n)/SR;f=hz(m);return sum(a*np.sin(2*np.pi*f*r_*t)*np.exp(-t*dk) for r_,a,dk in((.5,.6,.7),(1,1,.9),(1.19,.6,1.2),(1.5,.35,1.6),(2,.6,2),(2.74,.3,3)))*env(n,.003,.3)*.35
for k,f,s,e in info:
    if (k,f) in(('hook0',.56),('hook1',0),('a4',0),('b1',0),('c0',0),('d0',0),('e0',0),('e6',0),('gr2',0),('g0',0),('g4',0),('i2',0),('b0',0)):add(fx,whoosh(),s-.12,.15)
def ticks(a,b,r=.5,g=.3):
    t=a;i=0
    while t<b:add(fx,clk(i%2),t,g);t+=r;i+=1
ticks(T('hook2',.5),S('a0')-.1);ticks(T('a1'),T('a1',.4),.4);ticks(S('c3'),S('c7')-.1,.5,.3);ticks(S('e3'),S('e4')-.05,.4);ticks(S('g1'),S('g2'),.25,.35);ticks(S('h0'),E('h6'),.5,.4)
add(fx,gong(67,2.2),T('a1')+.02,.5);add(fx,gong(67,2),S('c3'),.35);add(fx,gong(67,2),S('e3'),.4)
for j in range(6):add(fx,chirp(700+j*110,1100+j*110,.09),T('a1',.4)+.2+j*.12,.12)          # eyes pop open
for j in range(3):add(fx,chirp(700+j*150,1200+j*150,.1),T('hook0',.56)+.12+j*.1,.12)
def frz(t,g=.5):
    n=int(.7*SR);tt=np.arange(n)/SR;x=filt(rng.normal(size=n),6000,'high')*np.exp(-tt*9)*.4+sum(np.sin(2*np.pi*f*tt)*np.exp(-tt*8) for f in(2637,3136,3951))*.25;add(fx,x,t,g)
frz(FZ,.6);add(fx,thud(),FZ,.7)
for q in range(8):add(fx,clk(q%2),T('a5')+.1+q*.17,.12)                    # stirring
t=S('b0')
while t<T('b0',.42):add(fx,thud(.5),t,.45);t+=B/1.5
add(fx,thud(),T('b1')+.05,.6)
n=int(1.45*SR);tt=np.arange(n)/SR;f=1050+260*np.sin(2*np.pi*7*tt)*np.exp(-tt*.5)+200*np.exp(-tt*10);x=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.5+filt(rng.normal(size=n),[1200,4000],'band')*.5   # duck scream
add(fx,filt(x,[700,4200],'band')*env(n,.03,.2),T('b3',.6)+.12,.34)
for k in('c4','c6'):add(fx,thud(),S(k),.5)
steps(T('d3'),T('d3',.52),.42,.16);steps(S('e0'),E('e0'),.36,.16,0);add(fx,thud(),S('e1')+.9,.7);add(fx,thud(),S('e2'),.5)
n=int(1.6*SR);tt=np.arange(n)/SR;x=filt(np.sign(np.sin(2*np.pi*np.cumsum(190+70*np.sin(tt*9))/SR)),[200,1500],'band')*env(n,.1,.4);add(fx,x,S('e5'),.09)
for q in range(8):add(fx,clk(0),S('e5')+.15+q*.17,.22)
for q in range(2):add(fx,bell(98-q*3,1),S('e6')+1.0+q*.12,.25)
for q in range(4):add(fx,chirp(260,420,.09),T('e7',.5)+.1+q*.2,.16);add(fx,chirp(260,420,.09),S('g3')+.1+q*.2,.16)
steps(S('gr3'),E('gr3'),.11,.14,0);[add(fx,chirp(500,900,.1),S('gr4')+q*.39,.13) for q in range(3)]
n=int(1.0*SR);tt=np.arange(n)/SR;f=780+120*np.sin(2*np.pi*9*tt);x=sum(np.sin(k_*2*np.pi*np.cumsum(f)/SR)/k_ for k_ in(1,2,3,4));add(fx,filt(x,[600,4000],'band')*env(n,.04,.4),S('gr5')+.1,.09)
for t in(S('f1'),S('f1')+.32,S('f2'),S('f2')+.32,T('f3',.52),T('f3',.52)+.32,S('f4')+.2,S('f4')+.52):add(fx,thud(.8),t,.5)   # heart
steps(S('g2'),E('g2'),.15,.24,0);add(fx,thud(),S('g4')+.3,.9);steps(S('g6'),E('g6'),.33,.16);steps(S('g7'),E('g8')-1,.17,.26)
n=int(16*SR);w=filt(rng.normal(size=n),[250,900],'band')*(.6+.4*np.sin(np.arange(n)/SR*1.7))*env(n,.6,2);add(fx,w[:int((S('h6')+1-S('g4'))*SR)],S('g4')+.3,.045)
add(fx,bell(96,1.4),S('h4')+.62,.4);add(fx,bell(103,1.4),S('h4')+.82,.35);add(fx,whoosh(),S('h6')+.05,.5);add(fx,thud(),S('h6')+.55,.9)
add(fx,gong(55,5),S('i0')-.05,1.0);add(fx,gong(55,5),S('i0')+1.7,.7);frz(S('i0')+.02,.5)
for q in range(9):   # fireworks
    t=S('i0')+.15+q*.36;n=int(.9*SR);tt=np.arange(n)/SR;add(fx,filt(rng.normal(size=n),[80,1400],'band')*np.exp(-tt*7),t,.3 if q<5 else .15);add(fx,filt(rng.normal(size=n),4000,'high')*np.exp(-tt*5)*(rng.random(n)>.985)*3,t+.12,.15)
add(fx,bell(98,1.2),T('i3',.52)+.6,.3)
sil=np.ones(N)   # hold the music at the freeze and just before midnight
def hush(a,b,g=.12):
    i,j=int(a*SR),int(b*SR);r=int(.05*SR);sil[i:j]=np.minimum(sil[i:j],g)
hush(FZ,S('a4')-.1,.15);hush(E('b3')+.55,S('c0')-.1,.1);hush(E('h5')+.02,S('h6')+.18,.05);hush(E('gr1'),S('gr2')-.1,.3)
sil=np.convolve(sil,np.ones(2400)/2400,'same');mus*=sil
# room
ir=rng.normal(size=int(.9*SR))*np.exp(-np.arange(int(.9*SR))/SR*6);ir=filt(ir,3500,'low');ir/=np.sqrt((ir**2).sum());mus+=.16*fftconvolve(mus,ir)[:N];fx+=.12*fftconvolve(fx,ir)[:N]
# voice
vo=np.zeros(N);C={}
for l in d['L']:
    c=l['clip']
    if c not in C:
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',SC+f'voice/{c}.mp3','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).astype(float)
        a=np.abs(x)>.02*np.abs(x).max();C[c]=x/np.sqrt((x[a]**2).mean())*.13
    x=C[c];i,j=max(0,int((l['a']-.03)*SR)),int((l['b']+.07)*SR);y=x[i:j].copy();f=int(.02*SR);y[:f]*=np.linspace(0,1,f);y[-f*2:]*=np.linspace(1,0,f*2);add(vo,y,l['s']-.03)
vo=filt(vo,80,'high')
e=np.sqrt(np.convolve(vo**2,np.ones(4800)/4800,'same'));duck=1-.58*np.clip(e/.05,0,1);duck=np.convolve(duck,np.ones(7200)/7200,'same')
mix=vo+mus*duck*.42+fx*.6
mix=mix[:int(d['dur']*SR)];mix[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))
print('peak',abs(mix).max(),'voice rms',np.sqrt((vo**2).mean()),'music rms',np.sqrt(((mus*duck*.42)**2).mean()))
mix=np.tanh(mix*1.1);out=np.stack([mix,mix],1).astype(np.float32)
p=subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000',SC+'mix.wav'],input=out.tobytes());print(p.returncode)
