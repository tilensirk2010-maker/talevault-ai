# sound for "two dads" : everything made here, voices from v/
import numpy as np,json
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve,resample_poly,lfilter
SR=48000;TL=json.load(open('tl.json'));D=TL['dur'];N=int(D*SR);M=np.zeros((N,2));rng=np.random.default_rng(4)
bp=lambda x,a,b,o=2:sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,f,o=2:sosfilt(butter(o,f,'low',fs=SR,output='sos'),x);hp=lambda x,f,o=2:sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def add(x,t,g=1,pan=0):
    i=int(t*SR);x=np.asarray(x);n=min(len(x),N-i)
    if n<=0:return
    M[i:i+n,0]+=x[:n]*g*np.sqrt((1-pan)/2)*1.2;M[i:i+n,1]+=x[:n]*g*np.sqrt((1+pan)/2)*1.2
def rev(x,sec,f,wet,seed):
    r=np.random.default_rng(seed);n=int(sec*SR);h=lp(r.standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/sec),f);h[:int(.012*SR)]=0;h/=np.sqrt((h**2).sum());y=np.concatenate([x,np.zeros(n)]);return y+wet*fftconvolve(y,h)[:len(y)]
rms=lambda x:np.sqrt((x[abs(x)>.02*abs(x).max()]**2).mean())
def whisper(x,k):
    # keep the shape of the speech, swap part of the tone for breath
    n=1024;h=256;w=np.hanning(n);y=np.zeros(len(x)+n);r=np.random.default_rng(8)
    for i in range(0,len(x)-n,h):
        S=np.fft.rfft(x[i:i+n]*w);A=abs(S);c=np.fft.irfft(np.where(np.arange(len(A))<26,0,np.fft.fft(A).real*0+0)) if 0 else None
        E=np.convolve(A,np.ones(9)/9,'same');P=np.exp(1j*r.uniform(0,2*np.pi,len(A)));tilt=np.clip(np.arange(len(A))*SR/n/900,.15,1.6);y[i:i+n]+=np.fft.irfft(E*P*tilt)*w*h/n*2.4
    y=y[:len(x)];return (1-k)*x+k*y*rms(x)/max(1e-9,rms(y))
B={'O':.145,'S':.150,'K':.135}
for l in TL['L']:
    sr,a=wavfile.read(l['f']);a=a.astype(float);a/=abs(a).max();k=l['k'];a=resample_poly(a,SR,sr)
    if k=='K':a=resample_poly(a,100,113);a=hp(a,140)
    if k=='O':a=lp(a,3400)+.5*hp(a,2500);a=a+.2*bp(a,150,420);a=rev(a,.45,2200,.10,3);pan=.12
    if k=='S':a=whisper(a,.55);a=a+.5*bp(a,2500,6500);a=rev(a,.18,3500,.14,5);pan=-.38
    if k=='K':a=rev(a,.18,3500,.12,6);pan=.05
    g=B[k]/rms(a)*(1.12 if l['i']>10 else 1)
    add(np.clip(a*g,-.95,.95),l['s'],1,pan)
VO=M.copy();M[:]=0;t=np.arange(N)/SR;env=lambda p:np.interp(t,[a for a,_ in p],[b for _,b in p])
# crickets : stop one after another
for j,(f,rate,stop,pan) in enumerate([(4300,2.1,10.3,-.7),(4750,2.6,17.6,.6),(3950,1.7,20.2,.2)]):
    c=np.sin(2*np.pi*f*t)*(np.sin(2*np.pi*rate*t+j)>.1)*np.clip(np.sin(2*np.pi*31*t),0,1)**1.5
    c=lp(c,6000)*(t<stop)*np.interp(t,[0,.02,stop-.02,stop],[1,1,1,0])*.011;add(c,0,1,pan)
wind=lp(rng.standard_normal(N),420);wind=bp(wind,90,420)*(.6+.4*np.sin(t*.7)*np.sin(t*.31+1));add(wind,0,.085,0);M+=np.stack([lp(rng.standard_normal(N),260)*env([(0,1),(20,.8),(30.2,.2),(47,.1)])*.05 for _ in(0,1)],1)
# dark bed : low tones that slowly climb
f0=env([(0,41),(24,41),(33,43.6),(41,49),(42.3,52),(47,52)]);ph=2*np.pi*np.cumsum(f0)/SR
bed=(np.sin(ph)+.6*np.sin(1.5*ph+.4*np.sin(t*.9))+.35*np.sin(2.997*ph)+.25*np.sin(4.24*ph))*env([(0,.05),(4,.05),(8,.07),(20,.075),(25,.08),(30.6,.09),(31,.03),(34.9,.05),(36.5,.12),(42.3,.24),(42.38,0),(47,0)]);add(bed,0,.55)
st=sum(np.sin(2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*(4.7+i*.3)*t+i)))/SR) for i,f in enumerate([622,659,698,932]));st=bp(st,400,2500)*env([(0,0),(28.3,0),(30.6,.011),(30.75,0),(35.3,0),(36.8,.006),(42.3,.038),(42.36,0),(47,0)]);add(rev(st,1.4,3000,.6,9)[:N],0,1)
# heart
def beat(a):
    n=int(.22*SR);q=np.arange(n)/SR;return np.sin(2*np.pi*(52*q+9*(1-np.exp(-q*30))/30*6))*np.exp(-q*19)*a
x=13.
while x<42.2:
    v=np.interp(x,[13,20,30,36,42],[.05,.10,.16,.24,.42]);add(beat(1),x,v);add(beat(1),x+.17,v*.65);x+=np.interp(x,[13,30,36,42],[1.0,.86,.70,.50])
def cloth(d,f=1800,s=0):
    r=np.random.default_rng(s);n=int(d*SR);q=np.linspace(0,1,n);e=np.convolve(np.repeat(r.uniform(.1,1,n//700+2),700)[:n],np.hanning(900)/450,'same');return bp(r.standard_normal(n),500,f*3)*e*np.sin(np.pi*q)**.6
for i,(tt,d,g,p) in enumerate([(3.35,1.0,.10,.1),(6.9,.8,.06,-.2),(9.6,.7,.09,.1),(12.2,.8,.08,-.1),(15.0,.7,.08,.1),(19.9,.8,.09,-.1),(24.6,1.2,.09,.1),(28.6,1.2,.07,.1),(36.2,.6,.08,0),(38.1,.5,.09,0),(38.5,2.0,.30,-.5),(40.6,1.4,.20,-.5)]):add(cloth(d,1800,i),tt,g,p)
click=lambda f:np.sin(2*np.pi*f*np.arange(900)/SR)*np.exp(-np.arange(900)/70)
add(click(2300),3.18,.35,.2);add(click(1500),3.24,.25,.2)
for tt in(30.75,30.92,38.45,40.05,41.95,42.12):add(bp(rng.standard_normal(2600),2500,9000)*np.exp(-np.arange(2600)/500),tt,.10,.2)
# steps in the grass, hand on the cloth
def step(s):
    r=np.random.default_rng(s);n=int(.38*SR);q=np.arange(n)/SR;return bp(r.standard_normal(n),250,2600)*np.exp(-((q-.12)/.07)**2)*(.6+.4*r.random(n))+.7*np.sin(2*np.pi*62*q)*np.exp(-((q-.1)/.04)**2)
for i,(tt,p) in enumerate([(9.75,.3),(10.25,.2),(17.2,.12),(17.75,.08),(35.1,.05),(35.75,0),(36.3,0)]):add(lp(step(i),1800),tt,.36,p)
add(cloth(1.1,900,50),16.95,.30,.3);add(lp(cloth(.9,700,51),900),19.9,.2,.3)
def zipp(d,f0_,f1,s):
    n=int(d*SR);q=np.arange(n)/SR;fr=np.interp(q/d,[0,.5,1],[f0_,f1,f0_*.8]);p=np.cumsum(fr)/SR;tick=np.exp(-(p%1)*9);r=np.random.default_rng(s);z=bp(r.standard_normal(n)*tick,1500,8500)+.4*np.sin(2*np.pi*(700+5*fr)*q)*tick*.2;return z*np.clip(np.minimum(q/.03,(d-q)/.05),0,1)
for i,(a,b,g) in enumerate([(36.75,37.35,.30),(37.6,38.4,.26),(38.45,40.0,.15),(40.4,41.9,.34)]):add(zipp(b-a,42,85,i),a,g,.1)
# breath of the child, faster near the end
x=20.
while x<42:
    p=np.interp(x,[20,35,42],[2.6,1.7,.9]);n=int(p*.36*SR);e=np.sin(np.pi*np.linspace(0,1,n))**1.6;busy=any(l['s']-.2<x<l['e'] for l in TL['L']);g=(0 if busy and x<41 else 1)*np.interp(x,[20,42],[.022,.075]);add(bp(rng.standard_normal(n),900,3400)*e,x,g,0);add(bp(rng.standard_normal(n),500,2300)*e,x+p*.45,g*.8,0);x+=p
# riser and the end
n=int(3.2*SR);q=np.arange(n)/SR;ri=bp(rng.standard_normal(n),300,5000)*(q/3.2)**3*.32;add(ri,39.15,.7)
i=int(42.35*SR);M[i:i+int(.45*SR)]*=np.linspace(1,0,int(.45*SR))[:,None]*0+.03
n=int(3*SR);q=np.arange(n)/SR;add(np.sin(2*np.pi*(38*q+30*(1-np.exp(-q*9))/9))*np.exp(-q*1.9),42.86,.55);add(rev(bp(rng.standard_normal(4000),120,900)*np.exp(-np.arange(4000)/700),1.6,1500,.7,12),42.86,.5)
for tt,f in((43.2,392),(43.5,370)):q=np.arange(int(1.2*SR))/SR;add(rev((np.sin(2*np.pi*f*q)+.3*np.sin(2*np.pi*f*2.76*q))*np.exp(-q*5),1.2,3000,.4,2),tt,.10)
du=np.ones(N)
for l in TL['L']:du=np.minimum(du,np.interp(t,[l['s']-.25,l['s'],l['e'],l['e']+.35],[1,.42,.42,1]))
M=M*du[:,None]+VO
M=hp(M.T,28).T*np.interp(t,[0,.03,D-.5,D],[0,1,1,0])[:,None]
import sys;G=float(sys.argv[1]) if len(sys.argv)>1 else 1;M*=G
# limiter
pk=np.abs(M).max(1);w_=240;from scipy.ndimage import maximum_filter1d,uniform_filter1d
m=maximum_filter1d(pk,w_*2+1);gg=np.minimum(1,.86/np.maximum(m,1e-9));M*=uniform_filter1d(gg,w_)[:,None];wavfile.write('mix.wav',SR,(np.clip(M,-1,1)*32767).astype(np.int16))
for l in TL['L']:
    a,b=int(l['s']*SR),int(l['e']*SR);print(l['i'],l['k'],round(20*np.log10(np.sqrt((M[a:b]**2).mean())),1),end=' | ')
