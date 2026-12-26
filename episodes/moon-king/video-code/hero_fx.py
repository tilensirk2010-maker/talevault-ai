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
for i in(0,1,3,4):boom(T(i),.55)
boom(T(2),.3);whoosh(T(4),.6,.7);whoosh(T(7),.5,.5);[pop(T(7)+k*b/6,.3) for k in range(4)]
zap(T(8),.8);boom(T(8),.6);boom(T(9),.9);clang(T(10)+.15,.6);whoosh(T(10),.3,.5);whoosh(T(11),.6,.7)
for k in range(4):whoosh(T(12)+k*b/2,.25,.6);boom(T(12)+k*b/2,.4)
whoosh(T(14),.5,.6);whoosh(T(15.5),.4,.6)
boom(T(16),1.1);zap(T(16),.8);whoosh(T(17),.3,.5);boom(T(17.45),1.1);whoosh(T(18),.4,.5);clang(T(18.5),.7);boom(T(18.5),.9);whoosh(T(19),.6,.9);whoosh(T(19.5),.4,.6)
boom(T(20),.9);boom(T(21),1.0);whoosh(T(21),.7,.7);[pop(T(22)+k*.08,.3) for k in range(4)];boom(T(22)+.42,.9);n=ns(b);add(fl(n,[200,3000],'band')*np.linspace(0,1,len(n))**1.5,T(23),.6);boom(T(24),1.4)
[ding(T(25)+k*b/4,88-k*3,.12) for k in range(4)];ding(T(28)+.4,79,.25);ding(T(28)+.55,83,.25);whoosh(T(29),.6,.3);[ding(T(31)+k*.07,m,.22) for k,m in enumerate((67,71,74,79))]
x=np.tanh(out[:N]*.5);x[-9600:]*=np.linspace(1,0,9600);x*=.7/abs(x).max()
subprocess.run(['ffmpeg','-y','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-ac','2','hero/mix.wav'],input=x.astype(np.float32).tobytes())
