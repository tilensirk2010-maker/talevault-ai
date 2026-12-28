import numpy as np
from scipy.signal import lfilter,butter
from scipy.io import wavfile
SR=48000;N=int(4.8*SR);o=np.zeros((N*3,2));rng=np.random.default_rng(3)
def put(t,x,g=1,pan=0):
    x=np.asarray(x)
    i=int((t%4.8)*SR)
    for r in range(3):
        a=i+r*N;b=min(a+len(x),len(o))
        if a<len(o):o[a:b,0]+=x[:b-a]*g*(1-max(0,pan)*.6);o[a:b,1]+=x[:b-a]*g*(1+min(0,pan)*.6)
T=lambda d:np.arange(int(d*SR))/SR
nt=lambda m:440*2**((m-69)/12)
def pluck(m,d=.35):
    t=T(d);f=nt(m);return (np.sin(2*np.pi*f*t)+.4*np.sin(4*np.pi*f*t)+.15*np.sin(6*np.pi*f*t))*np.exp(-t*11)*np.minimum(1,t/.003)
def bass(m,d=.3):
    t=T(d);f=nt(m);return np.tanh(1.8*np.sin(2*np.pi*f*t))*np.exp(-t*7)*np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02)
def bell(m,d=1.1):
    t=T(d);f=nt(m);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*q) for k,a,q in[(1,1,4),(2.76,.45,7),(5.4,.2,11)])*np.minimum(1,t/.002)
kick=lambda:(lambda t:np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*28))/1))*np.exp(-t*13))(T(.28))
hp=butter(2,7000/(SR/2),'high')
hat=lambda d=.05:lfilter(*hp,rng.normal(size=int(d*SR)))*np.exp(-T(d)*70)
def whoosh(d=.7):
    n=rng.normal(size=int(d*SR));t=T(d);e=np.sin(np.pi*t/d)**3
    a=lfilter(*butter(2,[500/(SR/2),2600/(SR/2)],'band'),n);return a*e
off=17/30
B=[45,45,43,43,41,41,43,43,45,45,40,40];Mel=[69,72,76,72,67,71,74,71,65,69,72,76,67,71,74,79,69,72,76,81,64,68,71,76]
for i in range(12):
    put(i*.4,kick(),.55 if i%2==0 else .3);put(i*.4,bass(B[i]),.22);put(i*.4+.2,bass(B[i]+12,.16),.10)
    put(i*.4+.2,hat(),.10)
for i,m in enumerate(Mel):put(i*.2,pluck(m),.13,.5 if i%2 else -.5)
for p in range(3):
    c=(p*48+24.5)/30-off
    put(c-.35,whoosh(),.55,[-.5,.5,0][p])
    for k,m in enumerate((88,93)):put(c+k*.05,bell(m),.20)
x=o[N:2*N];x=x-x.mean(0);np.save('/dev/null',x) if 0 else None
x=np.tanh(x*1.2);x*=.82/np.abs(x).max();wavfile.write('mix_pause.wav',SR,(x*32767).astype(np.int16))
print('edge',np.abs(x[0]-x[-1]).max())
