import numpy as np,json,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly,lfilter
from scipy.ndimage import maximum_filter1d,uniform_filter1d
SR=48000;TL=json.load(open('tl.json'));L=TL['L'];D=TL['dur'];N=int(D*SR);rng=np.random.default_rng(3)
def flt(x,a,b=None,k='band'):return sosfilt(butter(2,[a,b] if k=='band' else a,k,fs=SR,output='sos'),x)
lp=lambda x,f:flt(x,f,k='low');hp=lambda x,f:flt(x,f,k='high')
VO=np.zeros((N,2));MU=np.zeros((N,2));FX=np.zeros((N,2))
def add(B,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0 or i>=N:return
    n=min(len(x),N-i);B[i:i+n,0]+=x[:n]*g*np.sqrt((1-pan)/2)*1.414;B[i:i+n,1]+=x[:n]*g*np.sqrt((1+pan)/2)*1.414
rms=lambda x:np.sqrt((x[abs(x)>.03*abs(x).max()]**2).mean())
def ir(sec,f,seed):n=int(sec*SR);h=lp(np.random.default_rng(seed).standard_normal(n)*np.exp(-np.arange(n)/SR*6.9/sec),f);return h/np.sqrt((h**2).sum())
for l in L:
    sr,a=wavfile.read(l['f']);a=a.astype(float);a/=abs(a).max();a=resample_poly(a,SR,sr)
    a=hp(a,90);a=a+.25*flt(a,2500,7000);a*=.15/rms(a)*(.92 if l['o'] else 1);a=np.tanh(a*1.3)/1.3;add(VO,a,l['s'])
wd=lambda i,w,n=0:[x[1] for x in L[i]['w'] if x[0].lower().strip('.,!?:')==w][n]
S=lambda i:L[i]['s']
# plucked strings
KC={}
def pluck(m,sec=1.6,br=.5):
    k=(m,sec,br)
    if k in KC:return KC[k]
    f=440*2**((m-69)/12);p=int(round(SR/f));r=np.random.default_rng(int(m*7));e=np.zeros(int(sec*SR));b=lp(r.uniform(-1,1,p*3),900+5000*br)[p:2*p];e[:p]=b-b.mean();c=.996-.0009*max(0,m-60)/12;y=lfilter([1],np.r_[1,np.zeros(p-1),-c*.5,-c*.5],e);y*=np.exp(-np.arange(len(y))/SR*1.6);y*=np.minimum(1,(len(y)-np.arange(len(y)))/2000);y/=abs(y).max();KC[k]=y;return y
def bell(m,sec=1.2):f=440*2**((m-69)/12);q=np.arange(int(sec*SR))/SR;return (np.sin(2*np.pi*f*q)+.35*np.sin(2*np.pi*f*3.0*q)*np.exp(-q*6)+.15*np.sin(2*np.pi*f*5.4*q)*np.exp(-q*12))*np.exp(-q*4.5)*np.minimum(1,q/.003)
CH=[(48,[64,67,72]),(43,[62,67,71]),(45,[64,69,72]),(41,[65,69,72])]
def band(t0,t1,bpm,mode,g):
    b=60/bpm;n=0;t=t0
    mel=[76,79,81,79,76,74,72,74, 76,79,84,83,81,79,76,79]
    while t<t1-.05:
        ba=(n//8)%4;r,c=CH[ba];s=n%8;fade=1
        if mode=='play':
            if s in(0,4):add(MU,pluck(r+(7 if s==4 else 0),1.2,.2),t,.55*g)
            if s in(2,3,6,7) or s==5:[add(MU,pluck(x,.5,.75),t+.006*j,.20*g,(-.35,.0,.35)[j]) for j,x in enumerate(c)]
            if n%2==0 and (n//32)%2==1 or s in(0,3,6):add(MU,bell(mel[(n//2+ba*3)%16],.7),t,.085*g,.25)
            sh=hp(rng.standard_normal(2200),6000)*np.exp(-np.arange(2200)/420);add(MU,sh,t,(.045 if s%2 else .075)*g,-.2)
            if s in(2,6):add(MU,flt(rng.standard_normal(3500),1200,5000)*np.exp(-np.arange(3500)/500),t,.09*g)
        if mode=='soft':
            pat=[r+12,c[0],c[1],c[2],c[1]+0,c[2],c[1],c[0]];add(MU,pluck(pat[s],2.0,.35),t,(.34 if s==0 else .22)*g,(-.2,.2)[s%2])
            if s==0:add(MU,pluck(r,2.4,.15),t,.34*g)
            if s in(0,4) and (n//8)%2==0:add(MU,bell(mel[(n//4)%16]-0,1.8),t,.055*g,.3)
        t+=b/2;n+=1
one=S(12);sn=wd(14,'it')-.1;tb=wd(15,'then')-.12
band(.1,S(7)-.25,122,'play',1);band(S(7)-.1,S(8)-.3,92,'soft',1);band(S(8)-.25,S(10)-.15,132,'play',1)
band(S(14)-.2,tb,84,'soft',.9);band(tb,S(16)-.4,116,'play',.95);band(S(16)-.2,S(17)+.2,80,'soft',.75);band(S(18)-.2,S(24)-.55,80,'soft',.85);band(S(24)-.5,D+1,100,'play',.9)
# tension between ten and one
q=np.arange(int((one-S(10)+.25)*SR))/SR
for f,g in((110,.05),(164.8,.035),(233,.025)):add(MU,np.sin(2*np.pi*f*q*(1+0*q))*(.6+.4*np.sin(2*np.pi*7*q))*np.minimum(1,q/.4),S(10)-.15,g)
x=S(10)-.1
while x<one:
    k=np.arange(int(.1*SR))/SR;add(FX,np.sin(2*np.pi*1900*k)*np.exp(-k*70),x,.10);x+=.34
add(FX,fftconvolve(bell(60,2),ir(1.5,3000,2))[:3*SR],one-.05,.15)
MU=np.stack([MU[:,i]+.16*fftconvolve(MU[:,i],ir(1.1,4500,4+i))[:N] for i in(0,1)],1)
# ---- sounds
def nz(d,a,b,s=0):n=int(d*SR);return flt(np.random.default_rng(s).standard_normal(n),a,b)
bump=lambda n:np.sin(np.pi*np.linspace(0,1,n))
def rustle(d,s):n=int(d*SR);r=np.random.default_rng(s);e=np.convolve(np.repeat(r.random(n//500+2)**3,500)[:n],np.hanning(500)/250,'same');return nz(d,1800,8000,s)*e*bump(n)**.4
for i,(a,b,g) in enumerate([(0,S(1)-.2,.16),(S(2),S(3),.16),(S(3),S(6),.12),(S(8),S(10),.14),(S(7),S(8),.05)]):add(FX,rustle(b-a,20+i),a,g)
def clang(f=520):q=np.arange(int(.9*SR))/SR;return sum(a*np.sin(2*np.pi*f*m*q)*np.exp(-q*d) for m,a,d in((1,.6,6),(2.32,.5,8),(3.87,.35,12),(5.9,.2,18)))
def coin():
    q=np.arange(int(.35*SR))/SR;return np.where(q<.07,np.sin(2*np.pi*988*q),np.sin(2*np.pi*1319*q))*np.exp(-q*9)
whoosh=lambda d,s=1,a=300,b=2500:nz(d,a,b,s)*bump(int(d*SR))**2
def boing(f=170):q=np.arange(int(.5*SR))/SR;return np.sin(2*np.pi*(f*q+f*.9*q*q*1.6)+1.6*np.sin(2*np.pi*22*q)*np.exp(-q*5))*np.exp(-q*6)
pop=lambda f=420:(lambda q:np.sin(2*np.pi*(f*q+900*q*q))*np.exp(-q*32))(np.arange(int(.14*SR))/SR)
add(FX,clang(),1.85,.30);add(FX,coin(),1.93,.20);m=wd(1,'million');add(FX,whoosh(.5,3),m-.4,.35)
for j,x in enumerate((72,76,79,84,88)):add(FX,bell(x+12,1.4),m+.0+.05*j,.10,(-.4+.2*j))
for i in range(5):add(FX,coin(),S(3)-.15+.35+i*.42,.10,.3)
for i in range(4):add(FX,coin(),S(4)-.15+.25+i*.33,.09,-.3);add(FX,whoosh(.35,30+i),S(4)-.1+i*.40,.22,(-.4,.4)[i%2])
c5=wd(5,'that')-.1;n=int((c5-S(5)+.3)*SR);add(FX,nz(n/SR+.001,250,1400,50)[:n]*np.minimum(1,np.arange(n)/SR/.5)*np.minimum(1,(n-np.arange(n))/SR/.12)*(.7+.3*np.sin(np.arange(n)/SR*9)),S(5)-.15,.20)
add(FX,pop(300),wd(5,'tuesday')-.03,.35);
q=np.arange(int(.8*SR))/SR;add(FX,np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.5,.8],[400,300,220]))/SR)*np.exp(-q*2)*.5*np.sign(np.sin(2*np.pi*3*q)+1.1),wd(5,'tuesday')+.02,0)
for i in range(3):add(FX,whoosh(.25,60+i),S(6)-.1+i*.33,.2)
add(FX,clang(610),S(6)+.75,.12);add(FX,coin(),wd(6,'nine'),.16)
def bubbles(d,s):
    r=np.random.default_rng(s);y=np.zeros(int(d*SR)+8000)
    for _ in range(int(d*9)):
        i=int(r.uniform(0,d)*SR);f=r.uniform(220,520);k=np.arange(3800)/SR;y[i:i+3800]+=np.sin(2*np.pi*(f*k+900*k*k))*np.exp(-k*45)*r.uniform(.3,1)
    return y
def crackle(d,s):r=np.random.default_rng(s);n=int(d*SR);return flt((r.random(n)>.9997)*r.uniform(-1,1,n),800,6000)*6
so=wd(15,'mister')-.1
for a,b in((S(7)-.1,S(8)-.35),(so,tb)):add(FX,bubbles(b-a,int(a)),a,.09,.2);add(FX,crackle(b-a,int(a)),a,.35,.2)
knock=lambda:lp(rng.standard_normal(5000)*np.exp(-np.arange(5000)/500),700)
for x in(S(8)-.3,S(9)-.25,S(10)-.12,S(11)-.45):add(FX,knock(),x+.1,.8)
x=S(8)-.1;i=0
while x<S(9)-.4:add(FX,boing(150+40*(i%3)),x,.17,(-.3,0,.3)[i%3]);x+=1/3.15;i+=1
a=S(9)-.25;b=wd(9,'and')-.12;n=int((b-a)*SR);q=np.arange(n)/SR;add(FX,nz(n/SR+.001,60,900,70)[:n]*(.25+.75*np.clip(np.sin(2*np.pi*11*q),0,1)**2)*np.minimum(1,q/1.2+.15)*np.minimum(1,(q[-1]-q)/.05),a,.42)
r_=nz(.7,100,2500,71)*np.exp(-np.arange(int(.7*SR))/6000);add(FX,r_,b-.02,.35);add(FX,clang(240),b,.22)
q=np.arange(int(1.2*SR))/SR;add(FX,np.sin(2*np.pi*(520+60*np.sin(2*np.pi*.9*q))*q)*0,b,0)
for i in range(4):add(FX,flt(rng.standard_normal(4000),500,1500)*bump(4000),b+.35+i*.42,.10,-.3)
h2=S(11)-.45+1.25;add(FX,whoosh(1.0,80,200,1200),h2-.95,.4);add(FX,bell(84,1),h2,.16);add(FX,coin(),h2+.03,.12)
wi=lambda d,s:nz(d,200,700,s)*(.6+.4*np.sin(np.arange(int(d*SR))/SR*1.7))
d=S(14)-one;add(FX,wi(d,90)*np.minimum(1,np.arange(int(d*SR))/SR/.5),one,.13)
q=np.arange(int(.9*SR))/SR;add(FX,flt(np.sign(np.sin(2*np.pi*(38+10*np.sin(9*q))*q))*bump(len(q)),400,2200),S(13)+.55,.10)
w=wd(14,'we',1)-.1
for i in range(7):add(FX,np.sin(2*np.pi*1500*np.arange(1500)/SR)*np.exp(-np.arange(1500)/250),w+i*.14,.14);
d=S(16)-sn;add(FX,wi(d,91),sn,.09)
add(FX,whoosh(.4,95),tb-.05,.3);add(FX,knock(),tb+.38,1.1)
g2=wd(15,'then',1)-.12
for i in range(6):[add(FX,pluck(x,1.0,.9),g2+.05+i*.38+.012*j,.15,.35) for j,x in enumerate((52,59,64,68 if i%2 else 67,71))]
# night : crickets do not sing in winter, so : snoring and quiet wind
d=S(24)-S(16);add(FX,wi(d,92),S(16)-.3,.035)
for i in range(3):
    n=int(.8*SR);k=np.arange(n)/SR;add(FX,flt(np.random.default_rng(i).standard_normal(n)*(.3+.7*np.clip(np.sin(2*np.pi*27*k),0,1)),120,600)*bump(n),S(16)-.25+i*1.15,.16,(-.4,.3,-.1)[i])
for i in range(5):add(FX,flt(rng.standard_normal(3000),400,2500)*np.exp(-np.arange(3000)/500),wd(16,'and')+.1+i*.36,.13)
add(FX,bell(88,2),wd(17,'sewn')-.05,.10);add(FX,bell(83,2),wd(17,'blue'),.10);add(FX,bell(83,2),wd(18,'blue'),.10)
for j,x in enumerate((72,76,79,84)):add(FX,bell(x+12,1.6),wd(21,'million')+.06*j,.05)
add(FX,lp(rng.standard_normal(6000)*np.exp(-np.arange(6000)/700),500),S(22)+1.0,1.0)
for i in range(14):add(FX,flt(rng.standard_normal(3000),250,900)*bump(3000),wd(22,'and')-.0+rng.uniform(0,.9),.07,rng.uniform(-.7,.7))
for i,x in enumerate((S(24)-.5,S(24)-.35)):add(FX,pop(380+120*i),x,.3,(-.4,.4)[i])
t=np.arange(N)/SR;du=np.ones(N)
for l in L:du=np.minimum(du,np.interp(t,[l['s']-.15,l['s'],l['e'],l['e']+.3],[1,.45,.45,1]))
G=float(sys.argv[1]);M=VO+MU*.42*du[:,None]+FX*.62*(.45+.55*du)[:,None];M*=np.interp(t,[0,.01,D-.5,D],[0,1,1,0])[:,None];M=hp(M.T,35).T*G
pk=maximum_filter1d(abs(M).max(1),481);M*=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-9)),240)[:,None];wavfile.write('mix.wav',SR,(np.clip(M,-1,1)*32767).astype(np.int16))
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);bg=MU*.42*du[:,None]+FX*.62*(.45+.55*du)[:,None]
print(' '.join(f"{l['i']}:{db(VO[int(l['s']*SR):int(l['e']*SR)])-db(bg[int(l['s']*SR):int(l['e']*SR)]):.0f}" for l in L))
