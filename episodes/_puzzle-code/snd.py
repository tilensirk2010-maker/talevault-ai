import numpy as np,json
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly,lfilter
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000
def flt(x,a,b=None,k='band'):return sosfilt(butter(2,[a,b] if k=='band' else a,k,fs=SR,output='sos'),x)
lp=lambda x,f:flt(x,f,k='low');hp=lambda x,f:flt(x,f,k='high')
hz=lambda m:440*2**((m-69)/12)
class Mix:
    def __init__(s,D):s.D=D;s.N=int(D*SR);s.vo,s.mu,s.fx=[np.zeros((s.N,2)) for _ in range(3)];s.sp=[]
    def add(s,B,x,t,g=1,pan=0):
        i=int(t*SR)
        if i<0 or i>=s.N:return
        n=min(len(x),s.N-i);B[i:i+n,0]+=x[:n]*g*np.sqrt((1-pan)/2)*1.414;B[i:i+n,1]+=x[:n]*g*np.sqrt((1+pan)/2)*1.414
    def voice(s,f,t):
        sr,a=wavfile.read(f);a=a.astype(float);a/=abs(a).max();a=resample_poly(a,SR,sr);a=hp(a,90);a=a+.25*flt(a,2500,7000);a*=.16/np.sqrt((a[abs(a)>.03*abs(a).max()]**2).mean());a=np.tanh(a*1.3)/1.3;s.add(s.vo,a,t);s.sp.append((t,t+len(a)/SR))
    def out(s,f,mu,fx,lufs,duck=.5,tail=.25):
        import subprocess,re
        t=np.arange(s.N)/SR;du=np.ones(s.N)
        for a,b in s.sp:du=np.minimum(du,np.interp(t,[a-.12,a,b,b+.25],[1,duck,duck,1]))
        MU=np.stack([s.mu[:,i]+.14*fftconvolve(s.mu[:,i],ir(1.0,4500,4+i))[:s.N] for i in(0,1)],1)
        BG=(MU*mu+s.fx*fx)*du[:,None];G=1.2
        for _ in range(3):
            M=s.vo+BG;M=hp(M.T,35).T*np.interp(t,[0,.005,s.D-tail,s.D],[0,1,1,0])[:,None]*G;pk=maximum_filter1d(abs(M).max(1),481);M=M*uniform_filter1d(np.minimum(1,.85/np.maximum(pk,1e-9)),240)[:,None];wavfile.write(f,SR,(np.clip(M,-1,1)*32767).astype(np.int16))
            o=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr;L=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1]);p=re.findall(r'Peak:\s+(-?[\d.]+)',o)[-1]
            if abs(L-lufs)<.3:break
            G*=10**((lufs-L)/20)
        b=lambda x:flt(x.mean(1),300,3400);db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);v,q=b(s.vo),b(BG);print(f,L,'LUFS peak',p,'voice over the rest',[round(db(v[int(a*SR):int(c*SR)])-db(q[int(a*SR):int(c*SR)])) for a,c in s.sp])
def ir(sec,f,seed):n=int(sec*SR);h=lp(np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/sec),f);return h/np.sqrt((h**2).sum())
q_=lambda d:np.arange(int(d*SR))/SR
def pluck(m,sec=.8,br=.5):
    f=hz(m);p=int(round(SR/f));r=np.random.default_rng(int(m*7));e=np.zeros(int(sec*SR));b=lp(r.uniform(-1,1,p*3),900+5000*br)[p:2*p];e[:p]=b-b.mean();y=lfilter([1],np.r_[1,np.zeros(p-1),-.4975,-.4975],e);y*=np.exp(-q_(sec)[:len(y)]*2)*np.minimum(1,(len(y)-np.arange(len(y)))/1500);return y/abs(y).max()
def bell(m,sec=1.4):f=hz(m);q=q_(sec);return (np.sin(2*np.pi*f*q)+.35*np.sin(6*np.pi*f*q)*np.exp(-q*6)+.15*np.sin(2*np.pi*f*5.4*q)*np.exp(-q*12))*np.exp(-q*4)*np.minimum(1,q/.003)
def marimba(m,sec=.5):f=hz(m);q=q_(sec);return (np.sin(2*np.pi*f*q)*np.exp(-q*9)+.3*np.sin(2*np.pi*3.93*f*q)*np.exp(-q*28))*np.minimum(1,q/.002)
def kick():q=q_(.28);return np.sin(2*np.pi*np.cumsum(48+110*np.exp(-q*34))/SR)*np.exp(-q*13)
def nz(d,a,b,s=0):return flt(np.random.default_rng(s).standard_normal(int(d*SR)),a,b)
def hat(s=0,d=.05):q=q_(d);return hp(np.random.default_rng(s).standard_normal(len(q)),7000)*np.exp(-q*90)
def clap(s=0):q=q_(.16);return nz(.16,900,5000,s)[:len(q)]*np.exp(-q*30)
bump=lambda n:np.sin(np.pi*np.linspace(0,1,n))
def whoosh(d,a=300,b=2500,s=1):n=int(d*SR);return nz(d,a,b,s)*bump(n)**1.6
def thud():q=q_(.2);return lp(np.random.default_rng(4).standard_normal(len(q)),500)*np.exp(-q*30)+.7*np.sin(2*np.pi*95*q)*np.exp(-q*28)
def tick(f=2000):q=q_(.04);return np.sin(2*np.pi*f*q)*np.exp(-q*140)
def pop(f=420):q=q_(.14);return np.sin(2*np.pi*(f*q+900*q*q))*np.exp(-q*32)
