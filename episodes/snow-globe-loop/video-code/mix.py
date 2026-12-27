# all sound of the loop. everything is written round a circle, so the end runs into the start
import numpy as np,json
from scipy.signal import butter,sosfilt,resample_poly
from scipy.io import wavfile
SR=48000;J=json.load(open('tl.json'));D=J['dur'];N=int(round(D*SR));K={l['k']:l for l in J['L']};w=lambda k,i:K[k]['w'][i][1]
rng=np.random.default_rng(4);hz=lambda m:440*2**((m-69)/12)
def add(b,x,t,g=1.):
    i=int(round(t*SR))%N;x=np.asarray(x)*g
    while len(x):n=min(len(x),N-i);b[i:i+n]+=x[:n];x=x[n:];i=0
def filt(x,f,k):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def env(n,a,r):e=np.ones(n);a=max(1,int(a*SR));r=max(1,int(r*SR));e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
def loopnoise(f0,f1):  # noise that has no start and no end
    F=np.fft.rfftfreq(N,1/SR);A=np.exp(-.5*(np.log((F+1)/np.sqrt(f0*f1))/np.log(f1/f0)*2)**2);X=A*np.exp(2j*np.pi*rng.random(len(F)));x=np.fft.irfft(X,N);return x/x.std()
T=np.arange(N)/SR;P=lambda k,p=0:np.sin(2*np.pi*(k*T/D)+p)
def curve(pts):  # smooth volume line round the circle
    t=[p[0] for p in pts];v=[p[1] for p in pts];return np.interp(T,t,v,period=D)
nz=lambda l:rng.normal(size=int(l*SR))
# --- voice
vo=np.zeros(N)
def wav(f):
    sr,a=wavfile.read(f);a=(a if a.dtype!=np.int16 else a/32768.).astype(float);return resample_poly(a,2,1) if sr==24000 else a
for l in J['L'][1:]:
    x=wav(l['f']);add(vo,x,l['s'])
vo=filt(vo,75,'high');vo/=np.sqrt(np.mean(vo[abs(vo)>.02]**2));vo*=.16
r=np.zeros(N);
for d,g in((.031,.10),(.047,.08),(.071,.06),(.113,.035)):r+=np.roll(vo,int(d*SR))*g
vo=vo+filt(r,3500,'low')
# --- times
tS=w('l3',1);tH=w('l4',5)-.45;tE=w('l5',1)+.12;tU=w('l6',2)-.1;tG=w('l7',6)-.12;tO=w('l8',3);s9=K['l9']['s'];tw=K['l0']['e']+1.35;td=s9+1.8
mus=np.zeros(N);fx=np.zeros(N)
# --- music box : 16 bars of three beats fit exactly in one round
bt=D/48
def box(m,l=2.4,g=1):
    n=int(l*SR);t=np.arange(n)/SR;f=hz(m);x=np.sin(2*np.pi*f*t)*np.exp(-t*2.4)+.42*np.sin(2*np.pi*f*2.01*t)*np.exp(-t*4.5)+.22*np.sin(2*np.pi*f*5.43*t)*np.exp(-t*13);x[:240]+=filt(rng.normal(size=240),3000,'high')*.12;return x*env(n,.002,.2)*g
def pad(ms,l,g):
    n=int(l*SR);t=np.arange(n)/SR;x=sum(np.sin(2*np.pi*hz(m)*(1+q)*t+rng.random()*6) for m in ms for q in(-.0025,.0025));return filt(x,1500,'low')*env(n,.7,.9)*g/len(ms)
C=dict(Am=(57,60,64),F=(53,57,60),C=(55,60,64),Dm=(57,62,65),E=(56,59,64),G=(55,59,62))
ch='Am Am F E Am C Dm E Am F Dm E F C Dm E'.split()
mel=[(76,72,69),(72,None,71),(69,72,77),(76,None,74),(72,76,81),(79,76,None),(77,74,69),(71,None,74),(72,71,69),(65,69,72),(74,None,77),(76,74,71),(69,72,77),(76,None,72),(74,77,74),(71,74,68)]
for i,c in enumerate(ch):
    b=i*3*bt;add(mus,pad(C[c],3*bt+.9,.30),b-.25);add(mus,box(C[c][0]-12,2.6,.34),b)
    for q in(1,2):add(mus,box(C[c][q],1.8,.20),b+q*bt)
    for q,m in enumerate(mel[i]):
        if m:add(mus,box(m,2.6,.44),b+q*bt+rng.uniform(-.006,.006))
mv=curve([(0,1),(tS,1),(tH,.55),(tE,.45),(tE+.25,.12),(tU,.18),(tU+1.2,.62),(tG-.05,.35),(tG+.2,.25),(tO,.45),(s9,.75),(td,.95),(D-.01,1)])
mus*=mv
# --- weather, room
out=curve([(0,1),(tw-.9,1),(tw+.5,.22),(td+.4,.22),(td+1.2,.9),(D-.01,1)])
fx+=loopnoise(260,900)*(.75+.35*P(3)+.2*P(7,1))*out*.030+loopnoise(900,3000)*(.6+.5*P(4,2)+.2*P(9))*out*.010
for i in range(48):  # clock in the room, on the beat
    t=i*bt
    if tw<t<td+.9 and not(tH<t<tE+.4):
        n=int(.05*SR);q=np.arange(n)/SR;add(fx,(np.sin(2*np.pi*(1750 if i%2 else 1350)*q)*np.exp(-q*130)+filt(rng.normal(size=n),2500,'high')*np.exp(-q*220)*.5),t,.075)
def whoosh(t,l,f0,f1,g,pk=.6):
    n=int(l*SR);q=np.linspace(0,1,n);x=rng.normal(size=n);o=np.zeros(n);B=24
    for b in range(B):
        c=f0*(f1/f0)**((b+.5)/B);y=filt(x,[c*.7,min(c*1.45,22000)],'band');o+=y*np.clip(1-abs(q*B-b-.5),0,1)
    add(fx,o*(np.where(q<pk,q/pk,(1-q)/(1-pk)))**1.6,t,g)
whoosh(tw-1.0,1.5,300,1800,.34);whoosh(K['l3']['s']-1.1,1.4,350,1200,.16);whoosh(s9+.2,1.5,300,1000,.16)
# the dive into the glass : wind that climbs, and little bells
whoosh(td-.1,D-td+.55,250,4200,.55,.74)
def bell(m,l=1.8):n=int(l*SR);t=np.arange(n)/SR;f=hz(m);return(np.sin(2*np.pi*f*t)*np.exp(-t*3)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+.25*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*12))*env(n,.002,.2)
for i,m in enumerate((81,84,88,93,96)):add(fx,bell(m,1.6),td+.35+i*.17,.05+.006*i)
add(fx,bell(100,2.2),td+1.12,.07)
# shaking the globe : water and flakes
for i in range(9):
    t=tS+.05+i*.2;
    if t>tH:break
    n=int(.2*SR);q=np.arange(n)/SR;add(fx,filt(rng.normal(size=n),[500,2600],'band')*np.sin(np.pi*q/.2)**2,t,.20*(1 if i%2 else .8))
    for z in range(3):add(fx,bell(rng.choice([93,96,98,100,105]),.7),t+rng.random()*.18,.022)
# the house shakes
n=int((tE-tH+.35)*SR);q=np.arange(n)/SR;L=n/SR;e=env(n,.25,.35);x=filt(rng.normal(size=n),[28,120],'band');x/=x.std();add(fx,np.tanh(x*(.8+.4*np.sin(2*np.pi*8.7*q)))*e,tH,.30)
x=filt(rng.normal(size=n),[180,700],'band');x/=x.std();add(fx,x*e*(np.sin(2*np.pi*9.7*q)>.1),tH,.055)
t=tH+.1
while t<tE:  # wood and cups rattle
    m=int(.05*SR);a=np.arange(m)/SR;f=rng.choice([420,560,900,1500,2300]);add(fx,np.sin(2*np.pi*f*a)*np.exp(-a*90)+filt(rng.normal(size=m),1500,'high')*np.exp(-a*160)*.4,t,rng.uniform(.05,.13));t+=rng.uniform(.035,.075)
def thud(t,g,f=70):n=int(.35*SR);a=np.arange(n)/SR;add(fx,np.sin(2*np.pi*np.cumsum(f*(1+1.4*np.exp(-a*40)))/SR)*np.exp(-a*13)+filt(rng.normal(size=n),[250,1800],'band')*np.exp(-a*45)*.6,t,g)
for o in range(5):thud(tH+.25+o*.24+.88,.34,75+o*6)
thud(tE+.02,.55,46)
# lamp squeaks while it swings, chair turns
for i in range(5):n=int(.22*SR);a=np.arange(n)/SR;add(fx,filt(np.sign(np.sin(2*np.pi*np.cumsum(620+130*np.sin(np.pi*a/.22)+20*(i%2)*3)/SR)),[500,2400],'band')*np.sin(np.pi*a/.22)**2,tE+.35+i*.60,.030*.75**i)
n=int(1.0*SR);a=np.arange(n)/SR;add(fx,filt(((np.cumsum(70+45*np.sin(np.pi*a))/SR)%1<.12)*1.-.12,[300,1800],'band')*np.sin(np.pi*a)**1.2,tU,.12)
# the eye
n=int((s9-tU+1.2)*SR);a=np.arange(n)/SR;x=sum(np.sin(2*np.pi*hz(m)*a*(1+d)) for m in(33,40,45,46) for d in(-.003,.004));add(fx,filt(x,500,'low')*env(n,2.2,1.6),tU,.030)
n=int(1.0*SR);x=filt(rng.normal(size=n),[200,2500],'band')*np.linspace(0,1,n)**3;add(fx,x,tG-1.0,.17)
n=int(2.4*SR);a=np.arange(n)/SR;add(fx,np.tanh(1.6*np.sin(2*np.pi*np.cumsum(41+70*np.exp(-a*14))/SR))*np.exp(-a*2.1),tG,.52)
for m in(57,60,63,68):n=int(2.2*SR);a=np.arange(n)/SR;ph=(hz(m)*a)%1;add(fx,filt(2*ph-1,1800,'low')*env(n,.02,1.9)*np.exp(-a*1.1),tG,.045)
def wet(t,g):
    n=int(.13*SR);a=np.arange(n)/SR;add(fx,np.sin(2*np.pi*np.cumsum(260+900*(a/.13)**2)/SR)*np.sin(np.pi*a/.13)+.4*filt(rng.normal(size=n),[900,4000],'band')*np.sin(np.pi*a/.13)**2,t,g)
wet(tG,.12);wet(tG+1.5,.09);wet(tO+.48,.10);wet(tO+.58,.08)
n=int(.30*SR);a=np.linspace(0,1,n);add(fx,filt(rng.normal(size=n),[900,4200],'band')*np.sin(np.pi*a**.6)**2,tO-.12,.10) # he gasps
def hop(t,g):n=int(.2*SR);a=np.arange(n)/SR;add(fx,np.sin(2*np.pi*np.cumsum(230+1300*a)/SR)*env(n,.01,.1),t,g)
hop(tO-.08,.10);thud(tO+.32,.18,85)
# --- together
e=np.sqrt(np.convolve(np.r_[vo[-4800:],vo,vo[:4800]]**2,np.ones(4800)/4800,'same')[4800:-4800]);duck=1-.42*np.clip(e/.09,0,1)
echo=np.zeros(N)
for d,g in((.09,.25),(.17,.20),(.29,.15),(.43,.10)):echo+=np.roll(mus,int(d*SR))*g
A=vo+(mus*.115+echo*.05)*duck+fx*(1-.30*np.clip(e/.09,0,1))*.95
S=np.stack([A+np.roll(echo,260)*.028+np.roll(fx,170)*.05,A+np.roll(echo,-310)*.028+np.roll(fx,-190)*.05],1)
g=float(__import__('os').environ.get('G','1'));S*=g
# limiter round the circle
lim=.80;pk=abs(S).max(1);M=240;q=np.r_[pk[-4*M:],pk,pk[:4*M]];from scipy.ndimage import maximum_filter1d,uniform_filter1d
gn=np.minimum(1,lim/np.maximum(maximum_filter1d(q,2*M+1),1e-6));gn=uniform_filter1d(gn,2*M)[4*M:-4*M];S*=gn[:,None]
wavfile.write('mix.wav',SR,(np.clip(S,-1,1)*32767).astype(np.int16));print('len',N/SR,'jump at the loop',abs(S[0]-S[-1]).max(),'normal step',np.abs(np.diff(S[:,0])).mean(),'voice rms',.16,'limit min',gn.min())
for n_,b in(('vo',vo),('mus',(mus*.115+echo*.05)*duck),('fx',fx)):print(n_,[round(20*np.log10(b[int(t*SR):int((t+1.5)*SR)].std()+1e-6),0) for t in np.arange(0,D-1.5,1.5)])
