import numpy as np,json,sys
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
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
    sr,a=wavfile.read(l['f']);a=a.astype(float);a/=abs(a).max();a=resample_poly(a,SR,sr);a=hp(a,80);a=a+.18*flt(a,2500,7000);a*=.15/rms(a);a=np.tanh(a*1.3)/1.3;add(VO,a,l['s'])
cl=lambda w:''.join(c for c in w.lower() if c.isalpha())
wd=lambda i,w,n=0:[x[1] for x in L[i]['w'] if cl(x[0])==w][n]
S=lambda i:L[i]['s']
KC={}
def piano(m,sec=1.8,v=.6):
    k=(m,sec,v)
    if k in KC:return KC[k]
    f=440*2**((m-69)/12);q=np.arange(int(sec*SR))/SR;y=0
    for h in range(1,11):
        fh=f*h*np.sqrt(1+.0004*h*h)
        if fh>9000:break
        a=(.9+v*.5)**-h/h**(1.25-.4*v)
        y=y+a*(np.sin(2*np.pi*fh*q)+.6*np.sin(2*np.pi*fh*1.0011*q+h))*np.exp(-q*(1.3+.55*h+f/500))
    n=int(.012*SR);y[:n]+=lp(np.random.default_rng(m).standard_normal(n),1800)*np.linspace(1,0,n)*.18;y*=np.minimum(1,q/.003)*np.minimum(1,(sec-q)/.08);y/=abs(y).max();KC[k]=y;return y
def bass(m,sec=.7):f=440*2**((m-69)/12);q=np.arange(int(sec*SR))/SR;return (np.sin(2*np.pi*f*q)+.4*np.sin(4*np.pi*f*q)*np.exp(-q*4)+.12*np.sin(6*np.pi*f*q)*np.exp(-q*9))*np.exp(-q*3)*np.minimum(1,q/.008)*np.minimum(1,(sec-q)/.05)
def nz(d,a,b,s=0):n=int(d*SR);return flt(np.random.default_rng(s).standard_normal(n),a,b)
bump=lambda n:np.sin(np.pi*np.linspace(0,1,n))
def brush(d=.16):n=int(d*SR);return nz(d,2500,9000,5)*np.exp(-np.arange(n)/SR*22)*np.minimum(1,np.arange(n)/300)
def clap(s):n=int(.12*SR);return nz(.12,900,4500,s)*np.exp(-np.arange(n)/SR*45)
def kick():q=np.arange(int(.2*SR))/SR;return np.sin(2*np.pi*(50*q+16*(1-np.exp(-q*30))/3))*np.exp(-q*18)

def strings(m,sec,v=1):
    f=440*2**((m-69)/12);q=np.arange(int(sec*SR))/SR;y=0
    for k,dt in enumerate((-.004,.0,.0045)):
        ph=2*np.pi*f*(1+dt)*q+.004*f/6*np.sin(2*np.pi*(5.1+.3*k)*q)*np.minimum(1,q/.6)
        for h in range(1,9):
            if f*h<9000:y=y+np.sin(h*ph+k)/h**1.35
    return y/4*np.minimum(1,q/.18)*np.minimum(1,(sec-q)/.25)*v
def tom(f=70):q=np.arange(int(.5*SR))/SR;return np.sin(2*np.pi*(f*q+f*.5*(1-np.exp(-q*22))/22))*np.exp(-q*7)+.15*nz(.5,200,1500,4)*np.exp(-q*40)
def gtr(m,sec=1.4):
    f=440*2**((m-69)/12);p=int(round(SR/f));from scipy.signal import lfilter
    r=np.random.default_rng(int(m));e=np.zeros(int(sec*SR));b=lp(r.uniform(-1,1,p*3),4200)[p:2*p];e[:p]=b-b.mean();y=lfilter([1],np.r_[1,np.zeros(p-1),-.498,-.498],e);y*=np.minimum(1,(len(y)-np.arange(len(y)))/2000);return y/abs(y).max()
PR=[(45,[57,60,64]),(41,[57,60,65]),(48,[55,60,64]),(43,[55,59,62])]
MEL=[76,None,74,72,72,None,69,72,79,None,76,74,74,None,71,74]
def band(a,b,bpm,mode,g):
    B=60/bpm;t=a;n=0
    while t<b-.05:
        bar=n//8;s=n%8;r,c=PR[bar%4];rem=min(b-t,B*4)
        if mode=='isle':
            if s==0:add(MU,bass(r),t,.45*g)
            x=[c[0],c[1]+12,c[2],c[1],c[0]+12,c[2],c[1]+12,c[2]][s];add(MU,gtr(x),t,.30*g,(-.3,.3)[s%2])
            if s%2:add(MU,brush(),t,.06*g)
            m=MEL[(bar*4+s//2)%16]
            if s%2==0 and m and bar%2==0:add(MU,gtr(m,1.0),t,.26*g,.1)
        if mode=='sad':
            if s==0:add(MU,piano(r,3,.2),t,.34*g);[add(MU,strings(x,rem+.3),t,.10*g,-.3+.3*i) for i,x in enumerate(c)]
            if s in(0,3,6):add(MU,piano(c[(s//3+bar)%3]+12,2.2,.25),t,.20*g,.2)
        if mode in('epic','win'):
            if s==0:[add(MU,strings(x,rem+.2),t,.12*g,-.3+.3*i) for i,x in enumerate(c)];add(MU,strings(r,rem+.2),t,.16*g)
            add(MU,strings(c[[0,1,2,1][s%4]]+12,B*.42),t,.10*g,(-.4,.4)[s%2])
            if s in(0,3,6) or (mode=='win' and s in(2,)):add(MU,tom(62 if s==0 else 88),t,.60*g)
            if mode=='win':
                if s in(2,6):add(MU,clap(n),t,.35*g)
                m=MEL[(bar*4+s//2)%16]
                if s%2==0 and m:add(MU,strings(m,B*.95),t,.16*g,.1)
        t+=B/2;n+=1
CR=wd(0,'because')-.1
band(.05,CR-.05,112,'isle',.9);band(CR,S(1)-.25,72,'sad',.9);band(S(1)-.2,S(5)-.25,108,'isle',1);band(S(5)-.2,S(8)-.2,74,'sad',1);band(S(8)-.2,S(9)-.2,120,'epic',1)
band(S(9)-.1,S(12)-.2,70,'sad',.8);band(S(12)-.15,S(13)-.3,118,'isle',1);h=wd(15,'hits');band(S(13)-.2,h,122,'epic',1);band(h+.6,S(17)-.3,66,'sad',1.05);band(S(17)-.2,wd(20,'goal')-.6,126,'epic',1)
band(wd(20,'goal')-.02,S(21)-.2,128,'win',1.05);band(S(21)-.2,wd(21,'this')-.15,80,'sad',1);band(wd(21,'this')-.12,S(22)-.35,128,'win',.85);band(S(22)-.3,D+.5,96,'isle',1.15)
MU=np.stack([MU[:,i]+.20*fftconvolve(MU[:,i],ir(1.5,4200,4+i))[:N] for i in(0,1)],1)
# sounds of paper and people
def paper(s=0,d=.22):n=int(d*SR);r=np.random.default_rng(s);e=np.repeat(r.random(n//160+2)**2.5,160)[:n];return nz(d,1500,8500,s)*np.convolve(e,np.hanning(160)/80,'same')*bump(n)**.5
def thud():q=np.arange(int(.25*SR))/SR;return np.sin(2*np.pi*(85*q+10*(1-np.exp(-q*40))/4))*np.exp(-q*20)+.35*nz(.25,500,2500,2)*np.exp(-q*55)
def pop_():q=np.arange(int(.09*SR))/SR;return np.sin(2*np.pi*(380*q+2200*q*q))*np.exp(-q*38)*np.minimum(1,q/.003)
def ding(m,sec=1.8):f=440*2**((m-69)/12);q=np.arange(int(sec*SR))/SR;return (np.sin(2*np.pi*f*q)+.45*np.sin(2*np.pi*f*2.76*q)*np.exp(-q*4)+.25*np.sin(2*np.pi*f*5.4*q)*np.exp(-q*9))*np.exp(-q*3)*np.minimum(1,q/.002)
def crowd(d,s,lo=350,hi=2600):
    n=int(d*SR);x=np.zeros(n);r=np.random.default_rng(s)
    for i in range(16):
        c=r.uniform(lo,hi);e=np.interp(np.arange(n),np.linspace(0,n,9),r.uniform(.3,1,9));x+=flt(r.standard_normal(n),c*.85,c*1.15)*e
    return x/abs(x).max()
def stamp(t,g=1):add(FX,thud(),t,.55*g);add(FX,paper(int(t*10)),t-.06,.22*g)
def step(t,g,s=0):add(FX,lp(nz(.09,120,1800,s),1200)*np.exp(-np.arange(int(.09*SR))/SR*50),t,g)
def clank():q=np.arange(int(.35*SR))/SR;return sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,a,k in((930,.5,16),(2210,.4,22),(3480,.25,30)))
def runs(a,b,g,r=4.14):
    t=a;i=0
    while t<b:step(t,g,i);t+=1/r;i+=1
def cheer(t,d,g,s):
    g*=.6;x=crowd(d,s);n=len(x);k=np.arange(n)/SR;add(FX,x*np.minimum(1,k/.25)*np.minimum(1,(d-k)/(.45*d)),t,g,-.2);x=crowd(d,s+50);add(FX,x*np.minimum(1,k/.25)*np.minimum(1,(d-k)/(.45*d)),t,g,.2)

sw=lambda d=.35:nz(d,900,6000,8)*bump(int(d*SR))**1.5
for l in L[1:]:add(FX,sw(.28),l['s']-.24,.10)
def hit(t,g=1):add(FX,thud(),t,.55*g);add(FX,sw(.2),t-.15,.12*g)
def kid(d,s):return crowd(d,s,700,3600)
def lau(t,d,g,s):x=kid(d,s);k=np.arange(len(x))/SR;add(FX,x*(.25+.75*np.maximum(0,np.sin(2*np.pi*5.5*k)))*np.minimum(1,k/.1)*np.minimum(1,(d-k)/.4),t,g)
lau(.1,4.4,.12,1);hit(wd(0,'nickname'));x=nz(4.3,300,1400,11);k=np.arange(len(x))/SR
def sea(t,d,g):x=nz(d,250,1800,31);k=np.arange(len(x))/SR;add(FX,x*(.6+.4*np.sin(2*np.pi*.35*k))*np.minimum(1,k/.2)*np.minimum(1,(d-k)/.3),t,g)
def gull(t):q=np.arange(int(.28*SR))/SR;add(FX,np.sin(2*np.pi*(1500*q-900*q*q)+2*np.sin(2*np.pi*30*q))*bump(len(q)),t,.045,.4)
def drop(t,g=.12):q=np.arange(int(.12*SR))/SR;add(FX,np.sin(2*np.pi*(700*q+3200*q*q))*np.exp(-q*30),t,g)
for i in range(4):drop(CR+.35+i*.42)
sea(S(1)-.2,S(2)-S(1),.20);gull(S(1)+.2);gull(S(1)+.75);sea(S(5)-.2,1.4,.10)
b=nz(1.2,300,1400,41);r=np.random.default_rng(4);add(FX,b*bump(len(b))*.6,S(2),.10)
for i in range(9):drop(S(2)+.05+i*.11+r.uniform(0,.04),.05)
for i in range(3):add(FX,nz(.3,1500,6000,50+i)*bump(int(.3*SR)),wd(2,'cleans')-.05+i*.48,.13)
w=nz(1.5,2500,9000,43);add(FX,w*bump(len(w))**.4,S(3),.09)
for i in range(5):add(FX,pop_(),wd(3,'and')+i*.17,.20)
def ballk(t,g=.6):add(FX,tom(110)[:int(.2*SR)]*np.linspace(1,0,int(.2*SR))+.4*nz(.2,300,2500,3)*np.exp(-np.arange(int(.2*SR))/SR*60),t,g)
s0=S(4)-.15
for i in range(5):
    t=s0+(i-.35)/.95
    if t>s0 and t<wd(4,'that')-.1:ballk(t)
    if s0<t+.5/.95<wd(4,'that')-.1:ballk(t+.5/.95,.35)
d=wd(5,'alone')-S(5)+.1;j=nz(d,120,900,61);k=np.arange(len(j))/SR;add(FX,j*np.minimum(1,k/.4)*np.minimum(1,(d-k)/.35),S(5)-.15,.30,.1);hit(wd(5,'twelve'),.8)
for i in range(4):step(wd(5,'alone')+i*.42,.35,i)
lau(S(6)-.1,2.2,.16,5);[add(FX,pop_(),S(6)+.2+i*.18,.2) for i in range(3)]
for i in range(4):drop(S(7)+.2+i*.4,.11)
q=np.arange(int(.35*SR))/SR
runs(S(8)-.15,S(9)-.25,.45);ballk(S(8)+.3,.4)
hit(wd(9,'fifteen'),.8);t=S(9)
while t<S(10)-.2:add(FX,tom(52),t,.60);add(FX,tom(46),t+.14,.38);q=np.arange(int(.07*SR))/SR;add(FX,np.sin(2*np.pi*990*q)*bump(len(q)),t,.035);t+=.36
def flat():q=np.arange(int(.7*SR))/SR;return nz(.7,800,4000,71)*np.exp(-q*4)
add(FX,flat(),wd(10,'stop'),.10);hit(wd(11,'operate'),.7);x=nz(1.6,90,500,72);add(FX,x*bump(len(x))**.4,S(11),.18);add(FX,thud(),S(11)+1.0,.35);hit(wd(11,'evening')-.25,.7)
for i in range(6):step(wd(11,'he')+i*.3,.22,i)
runs(S(12)-.1,S(13)-.3,.45);[ballk(S(12)+i*.45,.35) for i in range(4)]
# the stadium
def roar(a,b,g,s):
    d=b-a;x=crowd(d,s);y=crowd(d,s+9);k=np.arange(len(x))/SR;e=np.minimum(1,k/.35)*np.minimum(1,np.maximum(0,(d-k)/.35));add(FX,x*e,a,g,-.3);add(FX,y*e,a,g,.3)
roar(S(13)-.25,h,.16,200);hit(wd(13,'twenty'));hit(wd(13,'final'));add(FX,ding(86,2.4),S(14)+.3,.12)
runs(S(15)-.1,h-.05,.4);add(FX,thud(),h,1.5);add(FX,nz(.3,200,3000,80)*np.exp(-np.arange(int(.3*SR))/SR*14),h,.45);roar(h+.05,h+1.6,.13,220)
def whistle(d):q=np.arange(int(d*SR))/SR;return np.sin(2*np.pi*2350*q+3*np.sin(2*np.pi*38*q))*np.minimum(1,q/.01)*np.minimum(1,(d-q)/.03)
add(FX,whistle(.45),h+.35,.06);roar(wd(15,'he'),S(17)-.2,.045,240)
for i in range(6):drop(wd(15,'he',1)+.2+i*.6,.10)
roar(S(17)-.2,wd(20,'goal')-.05,.15,260);cheer(S(17),1.6,.28,270);hit(wd(17,'back'));
for i in range(3):add(FX,thud(),wd(18,'he',1)+.45+i*.5 if i<1 else -1,.6)
def bark(d,s,f=175):
    q=np.arange(int(d*SR))/SR;v=sum(np.sin(2*np.pi*f*n*(q+.02*np.sin(2*np.pi*q/d*.5)))/n**.6 for n in range(1,18));v=flt(v,500,1100)+.7*flt(v,1300,2600)+.25*nz(d,900,3000,s);return v/abs(v).max()*bump(len(q))**.4
for i,(t,f) in enumerate(((wd(18,'he',2)+.05,180),(wd(18,'he',2)+.45,205),(S(19)+.1,185),(S(19)+.6,200),(S(19)+1.3,190))):add(FX,bark(.3,300+i,f),t,.085)
hit(wd(20,'hundred'));runs(S(20)-.1,wd(20,'goal')-.6,.4);gl=wd(20,'goal');ballk(gl-.53,1.0);add(FX,sw(.4),gl-.45,.25);add(FX,nz(.35,2000,8000,90)*np.exp(-np.arange(int(.35*SR))/SR*12),gl-.0,.3)
add(FX,thud(),gl,1.0);roar(gl-.05,S(22)-.1,.24,280);cheer(gl,2.6,.6,290);cheer(wd(21,'this')-.1,2.2,.42,300)
for i,m in enumerate((81,85,88,93)):add(FX,ding(m-0,2),gl+.05+i*.06,.09)
for i in range(4):drop(S(21)+.2+i*.45,.09)
hit(wd(23,'stop'),.8);hit(wd(23,'stay'),.8);sea(S(22)-.2,D-S(22),.05)
k=int(.02*SR);ENV=uniform_filter1d(maximum_filter1d(abs(VO).max(1),k*4),k*6);du=1-.62*np.clip(ENV/.12,0,1);t=np.arange(N)/SR
G=float(sys.argv[1]);bg=MU*.40*du[:,None]+FX*.46*(.12+.88*du)[:,None];M=VO+bg;M*=np.interp(t,[0,.01,D-.7,D],[0,1,1,0])[:,None];M=hp(M.T,35).T*G
pk=maximum_filter1d(abs(M).max(1),481);M*=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-9)),240)[:,None];wavfile.write('mix.wav',SR,(np.clip(M,-1,1)*32767).astype(np.int16))
VQ,bg=hp(lp(VO.mean(1),5000),300),hp(lp(bg.mean(1),5000),300);VO=VQ
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print(' '.join(f"{l['i']}:{db(VO[int(l['s']*SR):int(l['e']*SR)])-db(bg[int(l['s']*SR):int(l['e']*SR)]):.0f}" for l in L))
