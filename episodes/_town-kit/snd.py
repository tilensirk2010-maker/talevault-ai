# shared sound kit: import with F=film
import numpy as np,json,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly,lfilter
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000;pi=np.pi
class Mix:
    def __init__(s,film):
        s.film=film;T=json.load(open(film+'/tl.json'));s.L=T['L'];s.D=T['dur'];s.N=int(s.D*SR);s.VO,s.MU,s.FX=[np.zeros((s.N,2)) for _ in range(3)]
    def S(s,i):return s.L[i]['s']
    def E(s,i):return s.L[i]['e']
    def wd(s,i,w,n=0):return [x[1] for x in s.L[i]['w'] if x[0].lower().strip('.,!?:')==w][n]
    def add(s,B,x,t,g=1,pan=0):
        i=int(t*SR)
        if i<0:x=x[-i:];i=0
        if i>=s.N:return
        n=min(len(x),s.N-i);B[i:i+n,0]+=x[:n]*g*np.sqrt((1-pan)/2)*1.414;B[i:i+n,1]+=x[:n]*g*np.sqrt((1+pan)/2)*1.414
    def voice(s,col=None):
        for l in s.L:
            sr,a=wavfile.read(l['f']);a=a.astype(float);a/=abs(a).max();a=resample_poly(a,SR,sr);a=hp(a,90);a=a+.25*flt(a,2500,7000);a*=.15/rms(a);a=np.tanh(a*1.3)/1.3
            if col and l['o'] in col:a=col[l['o']](a)
            s.add(s.VO,a,l['s'])
    def out(s,G,mg=.42,fg=.62,rev=(1.1,4500,.16),dk=.45):
        s.MU=np.stack([s.MU[:,i]+rev[2]*fftconvolve(s.MU[:,i],ir(rev[0],rev[1],4+i))[:s.N] for i in(0,1)],1)
        t=np.arange(s.N)/SR;du=np.ones(s.N)
        for l in s.L:du=np.minimum(du,np.interp(t,[l['s']-.15,l['s'],l['e'],l['e']+.3],[1,dk,dk,1]))
        bg=s.MU*mg*du[:,None]+s.FX*fg*(.45+.55*du)[:,None];M=(s.VO+bg)*np.interp(t,[0,.01,s.D-.4,s.D],[0,1,1,0])[:,None];M=hp(M.T,32).T*G
        pk=maximum_filter1d(abs(M).max(1),481);M*=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-9)),240)[:,None];wavfile.write(s.film+'/mix.wav',SR,(np.clip(M,-1,1)*32767).astype(np.int16))
        db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);c=lambda l:slice(int(l['s']*SR),int(l['e']*SR))
        print(s.film,'voice over sound:',' '.join(f"{l['i']}:{db(s.VO[c(l)])-db(bg[c(l)]):.0f}" for l in s.L))
def flt(x,a,b=None,k='band'):return sosfilt(butter(2,[a,b] if k=='band' else a,k,fs=SR,output='sos'),x)
lp=lambda x,f:flt(x,f,k='low');hp=lambda x,f:flt(x,f,k='high')
rms=lambda x:np.sqrt((x[abs(x)>.03*abs(x).max()]**2).mean())
def ir(sec,f,seed):n=int(sec*SR);h=lp(np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/sec),f);return h/np.sqrt((h**2).sum())
q_=lambda d:np.arange(int(d*SR))/SR
hz=lambda m:440*2**((m-69)/12)
KC={}
def pluck(m,sec=1.6,br=.5,dc=1.6):
    k=(m,sec,br,dc)
    if k in KC:return KC[k]
    f=hz(m);p=int(round(SR/f));r=np.random.default_rng(int(m*7));e=np.zeros(int(sec*SR));b=lp(r.uniform(-1,1,p*3),900+5000*br)[p:2*p];e[:p]=b-b.mean();c=.996-.0009*max(0,m-60)/12;y=lfilter([1],np.r_[1,np.zeros(p-1),-c*.5,-c*.5],e);y*=np.exp(-np.arange(len(y))/SR*dc);y*=np.minimum(1,(len(y)-np.arange(len(y)))/2000);y/=abs(y).max();KC[k]=y;return y
def bell(m,sec=1.2):f=hz(m);q=q_(sec);return (np.sin(2*pi*f*q)+.35*np.sin(2*pi*f*3.0*q)*np.exp(-q*6)+.15*np.sin(2*pi*f*5.4*q)*np.exp(-q*12))*np.exp(-q*4.5)*np.minimum(1,q/.003)
def nz(d,a,b,s=0):return flt(np.random.default_rng(s).standard_normal(int(d*SR)),a,b)
bump=lambda n:np.sin(pi*np.linspace(0,1,n))
whoosh=lambda d,s=1,a=300,b=2500:nz(d,a,b,s)*bump(int(d*SR))**2
def pop(f=420):q=q_(.14);return np.sin(2*pi*(f*q+900*q*q))*np.exp(-q*32)
def coin():q=q_(.35);return np.where(q<.07,np.sin(2*pi*988*q),np.sin(2*pi*1319*q))*np.exp(-q*9)
def knock(s=1,f=700):return lp(np.random.default_rng(s).standard_normal(5000)*np.exp(-np.arange(5000)/500),f)
def boom(f=58,d=1.4):q=q_(d);return np.sin(2*pi*(f*q+f*.5*(1-np.exp(-q*14))/14*6))*np.exp(-q*3.2)*np.minimum(1,q/.004)
def bub(d,s):
    r=np.random.default_rng(s);y=np.zeros(int(d*SR)+8000)
    return y
def tick(f=1700,a=70):q=q_(.09);return np.sin(2*pi*f*q)*np.exp(-q*a)
def stab(ms,sec=.5):q=q_(sec);return sum(sum(np.sin(2*pi*hz(m)*h*q)/h for h in range(1,8)) for m in ms)*np.exp(-q*6)*np.minimum(1,q/.006)/len(ms)
def clar(m,d):q=q_(d);v=2*pi*hz(m)*q+.05*np.sin(2*pi*5*q)*np.minimum(1,q/.3)*4;return (np.sin(v)+.4*np.sin(3*v)+.18*np.sin(5*v))*np.minimum(1,q/.03)*np.minimum(1,(d-q)/.05)
