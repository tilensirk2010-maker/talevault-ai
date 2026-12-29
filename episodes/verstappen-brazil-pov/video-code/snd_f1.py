import numpy as np,json
from scipy.signal import butter,sosfilt,sosfiltfilt
from scipy.io import wavfile
from scipy.ndimage import gaussian_filter1d as gf
SR=48000;DUR=54.5;n=int(SR*DUR);rng=np.random.default_rng(4);t=np.arange(n)/SR
D=json.load(open('track.json'));M=D['M'];V=np.array(D['v']);dt=1/240;q=-150.;Q=[]
for i in range(int(DUR/dt)+2):
    Q.append(q);m=q%M;i0=int(m);f=m-i0;q+=(V[i0]*(1-f)+V[(i0+1)%M]*f)*dt
Q=np.array(Q);v=np.gradient(Q,dt);acc=gf(np.gradient(v,dt),10);T0=np.arange(len(Q))*dt;fin=float(T0[np.argmax(Q>=M)]);print('finish',round(fin,2))
# gears with a little hysteresis; rpm drops on every upshift
top=[0,24,32,40,49,58,68,78,90];g=8;G=[]
for a in v:
    while g<8 and a>top[g]*.985:g+=1
    while g>2 and a<top[g-1]*.90:g-=1
    G.append(g)
G=np.array(G);rpm=np.array([12000*a/top[k] for a,k in zip(v,G)]);sh=np.where(np.diff(G)!=0)[0];print('shifts',len(sh),'rpm',int(rpm.min()),int(rpm.max()))
rpm=gf(rpm,4);thr=np.clip(.55+acc/16,.0,1);thr=gf(thr,8);br=np.clip(-acc/40,0,1)
up=lambda a:np.interp(t,T0,a)
R=up(rpm);TH=up(thr);BR=up(br);SP=up(v)/82
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,a,o=2:sosfilt(butter(o,a,'low',fs=SR,output='sos'),x);hp=lambda x,a,o=2:sosfilt(butter(o,a,'high',fs=SR,output='sos'),x)
def engine(R,TH,seed=1):
    r=np.random.default_rng(seed);jit=lp(r.standard_normal(len(R)),30);jit/=jit.std();ph=2*np.pi*np.cumsum(R/60*(1+.0025*jit))/SR
    y=np.zeros(len(R))
    for o,a in [(.5,.20),(1,.30),(1.5,.55),(2,.22),(3,1.),(4.5,.45),(6,.62),(7.5,.22),(9,.36),(12,.22),(15,.13),(18,.08)]:
        y+=a*np.sin(o*ph+r.uniform(0,6.28))*(1 if o<=3 else .45+.55*TH)
    y=np.tanh(1.5*y*(.55+.45*TH));y+=.25*bp(r.standard_normal(len(R)),300,3000)*(1+np.sin(3*ph))*TH*.6
    return y
e=engine(R,TH);e=lp(hp(e,70),5200);e=e+.5*bp(e,380,1100)
tb=np.sin(2*np.pi*np.cumsum(R*.42)/SR)*.035*TH
cut=np.ones(n)
crack=np.zeros(n);nz=rng.standard_normal(n)
for i in sh:
    a=int(T0[i]*SR);L=int(.035*SR);cut[a:a+L]*=.25
    d=np.exp(-np.arange(int(.09*SR))/(.018*SR));k=a+L
    if k+len(d)<n:crack[k:k+len(d)]+=d*(1. if G[i+1]>G[i] else .7)
cut=np.convolve(cut,np.ones(240)/240,'same');crack=bp(nz*crack,120,1500)*1.0
own=e*cut*(.42+.58*TH)*.34+tb*cut+crack*.45
# lift-off pops
pops=np.zeros(n);
for a in range(0,n,int(.045*SR)):
    if BR[a]>.25 and rng.random()<.35:
        d=np.exp(-np.arange(int(.05*SR))/(.009*SR));k=min(len(d),n-a);pops[a:a+k]+=d[:k]*rng.uniform(.4,1)
own+=bp(rng.standard_normal(n)*pops,90,1200)*.35
PT=[1.7,4.6,7.3,9.6,12.3,13.9,17.0,20.0,22.6,25.4,28.6,31.4,34.6,37.9,41.4,45.6];SD=[-1,1,1,-1,1,-1,1,1,-1,1,-1,1,-1,1,-1,-1]
PT=[p-min(1,4.6/(.155*float(np.interp(p-.5,T0,v))))+.45 for p in PT];print([round(p,2) for p in PT])
out=np.stack([own,own],1)
# weather in three layers: spray, rain on the helmet, wind
wa=bp(rng.standard_normal((n,2)).T,500,4500).T;out+=wa*(.035+.075*SP**1.5)[:,None]
wl=np.stack([lp(rng.standard_normal(n),260) for _ in range(2)],1);out+=wl*(.10+.55*SP**2)[:,None]*.6
tk=np.zeros((n,2));
for _ in range(int(DUR*34)):
    a=rng.integers(0,n-900);f=rng.uniform(1400,4200);L=700;x=np.sin(2*np.pi*f*np.arange(L)/SR)*np.exp(-np.arange(L)/rng.uniform(60,170))*rng.uniform(.02,.07);p=rng.random();tk[a:a+L,0]+=x*p;tk[a:a+L,1]+=x*(1-p)
out+=tk
# rivals: engine that swells, bends down in pitch and moves to one side, plus their wall of spray
for i,(p,s) in enumerate(zip(PT,SD)):
    a=int(max(0,p-2.3)*SR);b=int(min(DUR,p+1.5)*SR);tt=t[a:b]-(p-.35);amp=1/(1+(tt/.42)**2)
    dop=1-.045*np.tanh(tt/.25);r=engine(R[a:b]*(.93+.02*(i%3))*dop,TH[a:b]*.7+.2,10+i);r=lp(hp(r,110),3600)*amp*.27
    w=bp(rng.standard_normal(b-a),350,5200)*amp*.24
    pan=.5+.42*s*-1*np.clip(.5+tt*.7+.4,0,1);x=r+w;out[a:b,0]+=x*(1-pan)*1.4;out[a:b,1]+=x*pan*1.4
# finish: crowd rises, one low hit
c0=int((fin-1.2)*SR);L=n-c0;env=np.clip(np.arange(L)/(1.6*SR),0,1)**1.5
cr=sum(bp(rng.standard_normal((L,2)).T,f,f*1.7).T*a for f,a in [(420,.5),(800,.7),(1500,.45)]);md=1+.35*lp(rng.standard_normal(L),5)/lp(rng.standard_normal(L),5).std()
out[c0:]+=cr*(env*md)[:,None]*.26
k=int((fin+.9)*SR)
for kk,f0 in((k,62),(k+int(.9*SR),82)):
    L=min(int(1.1*SR),n-kk);x=np.arange(L)/SR;h=np.sin(2*np.pi*(f0*x+18*(1-np.exp(-x*18))/18))*np.exp(-x*4)*.5;out[kk:kk+L]+=h[:,None]
duck=np.interp(t,[0,fin+.6,fin+1.6,DUR],[1,1,.5,.42]);out[:,0]*=1;eng=duck[:,None];out=out*eng+0*out
out[:int(.05*SR)]*=np.linspace(0,1,int(.05*SR))[:,None];out[-int(.25*SR):]*=np.linspace(1,0,int(.25*SR))[:,None]
out/=np.abs(out).max();wavfile.write('raw.wav',SR,(np.tanh(out*1.2)/np.tanh(1.2)*.8*32767).astype(np.int16))
