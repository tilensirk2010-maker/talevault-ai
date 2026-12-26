# original music + effects, all synthesised; voice on top
import numpy as np,json,subprocess
from scipy.signal import butter,sosfilt,fftconvolve
SC='/tmp/claude-0/s/190609863419/scratchpad/dad/';SR=48000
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
B=60/104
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
Em=(52,59,64,67);Cc=(48,55,60,64);Gg=(55,59,62,67);Dd=(50,57,62,66);Am=(45,57,60,64)
info=json.load(open(SC+'shots.json'));T=lambda k,f=0:next(s for kk,ff,s,e in info if kk==k and ff==f)
def lazy(a,b,g=1):   # sleepy, bouncy sofa tune
    t=a;i=0;TT=[67,None,71,74,None,71,72,None,69,None,72,76,None,74,71,None]
    while t<b-.1:
        c=CH[(i//4)%4];add(mus,lute(c[0]-12,.6) if i%2==0 else sum(lute(x,.3) for x in c[1:]),t,(.5 if i%2==0 else .16)*g)
        add(mus,tabor(.7 if i%2==0 else .4),t,.22*g);add(mus,tick(),t+B/2*1.08,.13*g)
        n=TT[i%16]
        if n and t<b-.3:add(mus,pipe(n+12,B*.8),t,.17*g)
        t+=B;i+=1
lazy(0,S('q0')-.1);bass(S('q0'),E('q0')-.1,.8);lazy(S('q1')-.05,S('q4')-.15,.95)
lazy(S('q4')-.05,S('q5')-.1,.7);lazy(S('q6')-.05,E('q7')+.45,.95)
chords(S('s0')-.1,S('s3')-.1,[Em,Cc,Am],1.1);slow(S('s0')+.2,S('s3')-.4,[76,71,67,72,67,64],.7,.62)
drums(S('u0'),S('db0')-.1,1.,1);bass(S('u0'),S('db0')-.1,.95,.5,-3);drums(S('db0'),E('db1'),.5,1,0)
chords(S('v0')-.1,D-.6,[Gg,Em,Cc,Dd,Gg],1.3);slow(S('v0')+.3,S('dc0')-.3,[79,83,86,83,81,78,79,74],.85,.6)
for i,q in enumerate([67,71,74,79,83]):add(mus,bell(q,2),S('dc1')+.5+i*.1,.3)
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
    if (k,f) in(('p1',0),('p4',.58),('q0',0),('q1',0),('q3',0),('q6',0),('s0',0),('u0',.42),('v0',0)):add(fx,whoosh(),s-.12,.15)
def snore(t,g=1,l=1.15):
    n=int(l*SR);tt=np.arange(n)/SR;f=62+10*np.sin(np.pi*tt/l);ph=np.cumsum(f)/SR;am=np.clip(np.sin(2*np.pi*ph),0,1)**3
    x=filt(filt(rng.normal(size=n),[180,1100],'band')*am,[200,1600],'band')*2.6+np.sin(2*np.pi*ph)*.18;add(fx,x*np.sin(np.pi*tt/l)**.8,t,.34*g)
    n=int(.7*SR);tt=np.arange(n)/SR;add(fx,(chirp(900,560,.7)*.10+filt(rng.normal(size=n),[1500,4500],'band')*.14)*np.sin(np.pi*tt/.7)[:n],t+l+.12,.4*g)
snore(.35,.5);snore(T('p3')-.1,.55);snore(S('p4')+.45,1.5,1.3);snore(E('p4')-1.45,.35,.9)
snore(S('q3')+.1,.45);snore(E('q5')-.2,1.0,1.0);snore(E('q7')+.05,1.0,.9);snore(E('dc1')+.12,1.15,1.05)
def step2(a,b,r):steps(a,b,r,.13,0)
step2(T('p4',.58),E('p4'),.24)
def meow(t,g=.16):
    n=int(.5*SR);tt=np.arange(n)/SR;f=520+300*np.sin(np.pi*tt/.5);x=sum(np.sin(q*2*np.pi*np.cumsum(f)/SR)/q for q in(1,2,3,4));add(fx,filt(x,[500,3500],'band')*env(n,.08,.2),t,g)
meow(E('p4')+.03)
add(fx,clk(),E('q0')-.35,.5);add(fx,thud(),S('da0')-.02,.9)
def sizzle(a,b):n=int((b-a)*SR);add(fx,filt(rng.normal(size=n),5000,'high')*env(n,.05,.1)*(.5+.5*(rng.random(n)>.9)),a,.05)
sizzle(T('q1'),T('q3'))
for q in range(9):
    t=T('q4')+.12+q*.3
    if t>T('q5')+.3:break
    n=int(.8*SR);tt=np.arange(n)/SR;far=.28 if t<T('q4',.5) else .4;add(fx,filt(rng.normal(size=n),[70,1300],'band')*np.exp(-tt*8),t,far);add(fx,filt(rng.normal(size=n),4000,'high')*np.exp(-tt*5)*(rng.random(n)>.985)*3,t+.1,.12)
a,b=T('q6'),T('q7')
for q in range(11):add(fx,clk(q%2),a+.12+q*(b-a-.2)/11,.3)
add(fx,clk(0),T('q7')+1.35,.3)
for t in(T('s0')+.62,):add(fx,thud(),t,.8);add(fx,whoosh(),t-.12,.3)
for t in(S('s1')+.05,S('s1')+.4,S('s2')+.05,S('s2')+.4):add(fx,thud(.6),t,.35)   # heart
add(fx,whoosh(),S('u0')-.06,.7);add(fx,thud(),S('u0'),.7)
steps(S('u0')+.1,T('u0',.42),.09,.3,0);add(fx,thud(),T('u0',.42)+.02,1.3);add(fx,thud(),T('u0',.42)+.2,.6)
add(fx,whoosh(),S('db1')+.0,.3);add(fx,whoosh(),S('db1')+.4,.3)
add(fx,thud(.7),T('v1')+.85,.5)
sil=np.ones(N)
def hush(a,b,g=.12):
    i,j=int(a*SR),int(b*SR);r=int(.05*SR);sil[i:j]=np.minimum(sil[i:j],g)
hush(E('q5')-.15,S('q6')-.15,.05);hush(E('q0')-.1,S('q1')-.15,.05);hush(E('s2')+.05,S('u0')-.03,.04)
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
