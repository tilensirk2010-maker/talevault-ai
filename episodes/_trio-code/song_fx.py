# only sound effects on the beat, no music (the user adds the song)
import numpy as np,subprocess
from scipy.signal import butter,sosfilt
SR=48000;D=28.8;N=int(D*SR);out=np.zeros(N+SR*4);rng=np.random.default_rng(3);B=.65;b=60/68.75;T=lambda i:B+i*b
fl=lambda x,f,k:sosfilt(butter(2,f,k,fs=SR,output='sos'),x);ns=lambda l:rng.normal(size=int(l*SR));tt=lambda l:np.arange(int(l*SR))/SR
def add(x,t,g):
    i=max(0,int(t*SR));out[i:i+len(x)]+=x*g
def boom(t,g=1):q=tt(1.1);add(np.sin(2*np.pi*np.cumsum(38+90*np.exp(-q*22))/SR)*np.exp(-q*4.5)+fl(ns(1.1),[60,900],'band')*np.exp(-q*7)*.9,t,g)
def whoosh(t,l=.35,g=.5):n=ns(l);add(fl(n,[500,4500],'band')*np.sin(np.linspace(0,np.pi,len(n)))**2,t-l*.6,g)
def zap(t,g=.5):q=tt(.4);add(fl(ns(.4),[1500,9000],'band')*np.exp(-q*9)*(np.sin(2*np.pi*47*q)>0)+.4*np.sign(np.sin(2*np.pi*110*q))*np.exp(-q*12),t,g)
def clang(t,g=.4):q=tt(1.3);add(sum(np.sin(2*np.pi*f*q)*np.exp(-q*d) for f,d in((310,4),(742,5),(1190,7),(1930,9)))/3,t,g)
def pop(t,g=.4):q=tt(.09);add(np.sin(2*np.pi*np.cumsum(np.linspace(400,1000,len(q)))/SR)*np.sin(np.linspace(0,np.pi,len(q))),t,g)
def ding(t,m,g=.3):q=tt(1.4);f=440*2**((m-69)/12);add((np.sin(2*np.pi*f*q)+.4*np.sin(2*np.pi*f*2.76*q))*np.exp(-q*4),t,g)
def tk(t,g=.2):q=tt(.05);add(np.sin(2*np.pi*1700*q)*np.exp(-q*120)+fl(ns(.05),4000,'high')*np.exp(-q*160)*.5,t,g)
# 1 heart machine: gears tick on every half beat, a heart beat on every beat
for i in range(14):tk(T(i/2),.28 if i%2 else .4)
for i in range(2,7):boom(T(i),.45);boom(T(i)+.18,.25)
for i in(0,1,4,4.5,5):pop(T(i),.35);ding(T(i),84,.10)
whoosh(T(7),.6,.7)
# 2 water: soft drops, the tear lands on beat 14
whoosh(7.9,.5,.4)
for i in range(8,14):ding(T(i),(76,79,83,81,79,76)[i-8],.13)
for i in(8,9,11):pop(T(i),.4)
whoosh(T(14),.8,.35);boom(T(14),.9);[ding(T(14)+k*.07,m,.16) for k,m in enumerate((88,83,79,76))]
# 3 planet: two big hits, cracks, explosion
whoosh(13.9,.5,.6);boom(T(16),1.1);whoosh(T(18),.4,.7);boom(T(18),1.2)
for i in(17,19):boom(T(i),.4)
for i in range(4):zap(T(20+i/2),.35+.1*i);boom(T(20+i/2),.35)
n=ns(b);add(fl(n,[200,3000],'band')*np.linspace(0,1,len(n))**1.5,T(21),.6);boom(T(22),1.5);zap(T(22),.5)
# 4 stage
for i in range(24,31):tk(T(i),.3);tk(T(i+.5),.2)
for i in(23.4,25,27):pop(T(i),.4);ding(T(i),79,.14)
clang(T(27),.4);boom(T(27),.8);whoosh(T(28.3),.6,.6)
for i in(29,30,31):boom(T(i),.45);boom(T(i)+.18,.25)
[ding(T(29)+k*.09,m,.2) for k,m in enumerate((67,71,74,79,83))]
x=np.tanh(out[:N]*.5);x[-9600:]*=np.linspace(1,0,9600);x*=.7/abs(x).max()
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-ac','2','song/mix.wav'],input=x.astype(np.float32).tobytes())
