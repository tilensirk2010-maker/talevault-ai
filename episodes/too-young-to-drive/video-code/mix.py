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

def saw(m,sec,cut=1400):
    f=440*2**((m-69)/12);q=np.arange(int(sec*SR))/SR;y=0
    for h in range(1,18):
        if f*h<7000:y=y+np.sin(2*np.pi*f*h*q+h)/h
    return lp(y,cut)*np.minimum(1,q/.006)*np.minimum(1,(sec-q)/.04)*np.exp(-q*1.2)
def hat(d=.06):n=int(d*SR);return nz(d,6000,14000,5)*np.exp(-np.arange(n)/SR*70)
PR=[(40,[59,64,67]),(36,[60,64,67]),(43,[59,62,67]),(38,[57,62,66])]
MEL=[76,None,79,78,76,None,74,71,74,None,79,None,78,76,74,71]
def band(a,b,bpm,mode,g):
    B=60/bpm;t=a;n=0
    while t<b-.05:
        bar=n//8;s=n%8;r,c=PR[bar%4];rem=min(b-t,B*4);m=MEL[(bar*4+s//2)%16]
        if mode=='toy':
            if s in(0,4):add(MU,bass(r+(7 if s==4 else 0)),t,.45*g)
            add(MU,gtr(c[[0,1,2,1][s%4]]+12,.7),t,.26*g,(-.3,.3)[s%2])
            if s in(2,6):add(MU,brush(),t,.12*g)
            if s%2==0 and m:add(MU,ding2(m+12),t,.10*g,.2)
        if mode=='sad':
            if s==0:add(MU,piano(r,3,.2),t,.34*g);[add(MU,strings(x,rem+.3),t,.09*g,-.3+.3*i) for i,x in enumerate(c)]
            if s in(0,3,6):add(MU,piano(c[(s//3+bar)%3]+12,2.2,.25),t,.20*g,.2)
        if mode in('race','win'):
            for z in(0,.5):add(MU,saw(r+(12 if (s+int(z*2))%4==3 else 0),B/4*.95),t+z*B/2,.13*g)
            if s%2==0:add(MU,kick(),t,.62*g)
            if s in(2,6):add(MU,clap(n),t,.40*g)
            add(MU,hat(),t+B/4,.12*g,.3)
            if mode=='win':
                if s==0:[add(MU,strings(x+12,rem+.1),t,.10*g,-.3+.3*i) for i,x in enumerate(c)]
                if s%2==0 and m:add(MU,saw(m,B*.9,3200),t,.12*g,.15)
        t+=B/2;n+=1
def ding2(m):f=440*2**((m-69)/12);q=np.arange(int(.6*SR))/SR;return np.sin(2*np.pi*f*q)*np.exp(-q*9)
bf=wd(0,'before');cr=wd(8,'crashes');bm=wd(16,'crash')
band(.05,bf-.1,140,'race',.9);band(bf-.05,S(3)-.2,112,'toy',1);band(S(3)-.1,wd(3,'no')-.1,112,'toy',1);band(wd(3,'no')+.4,S(5)-.2,76,'sad',.95);band(S(5)-.1,S(7)-.25,118,'toy',1.1)
band(S(7)-.15,cr-.05,136,'race',.85);band(S(9)-.2,S(11)-.4,66,'sad',1);band(S(11)-.2,S(12)-.3,132,'win',.75);band(S(12)-.15,wd(12,'people')-.1,112,'toy',.9);band(wd(12,'people')+.1,S(13)-.2,76,'sad',.9)
band(S(13)-.15,S(14)-.2,144,'race',.72);band(S(14)-.1,S(15)-.2,116,'toy',1.05);band(S(15)-.1,bm-.05,140,'race',.85);band(S(17)-.15,S(18)-.35,140,'win',.68);band(S(18)-.2,wd(18,'he')-.1,146,'race',.9);band(S(19)-.05,S(20)-.25,146,'win',.68);band(S(20)-.1,S(21)-.2,112,'toy',.9);band(S(21)-.12,S(22)-.3,140,'win',.72);band(S(22)-.2,S(23)-.45,112,'toy',.9);band(S(23)-.35,D+.5,92,'toy',1.15)
MU=np.stack([MU[:,i]+.16*fftconvolve(MU[:,i],ir(1.2,4200,4+i))[:N] for i in(0,1)],1)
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
def cheer(t,d,g,s):
    g*=.6;x=crowd(d,s);n=len(x);k=np.arange(n)/SR;add(FX,x*np.minimum(1,k/.25)*np.minimum(1,(d-k)/(.45*d)),t,g,-.2);x=crowd(d,s+50);add(FX,x*np.minimum(1,k/.25)*np.minimum(1,(d-k)/(.45*d)),t,g,.2)

for l in L[1:]:add(FX,paper(l['i'],.3),l['s']-.27,.18,(-.4,.4)[l['i']%2])
# engines : a tone that glides, not a recording
def eng(d,f0,f1,kart=False,seed=0):
    n=int(d*SR);q=np.arange(n)/SR;f=np.interp(q,np.linspace(0,d,len(f0)),f0)*(1+.006*np.sin(2*np.pi*7*q+seed));ph=2*np.pi*np.cumsum(f)/SR
    y=sum(np.sin(ph*h+h*seed)/h**.9 for h in range(1,9 if kart else 12));y=np.tanh(y*1.2)+.18*nz(d,400,3000,seed);y=flt(y,120,2600 if kart else 3600);return y/abs(y).max()*np.minimum(1,q/.12)*np.minimum(1,(d-q)/.2)
def race(a,b,g,fs,kart=False,seed=1):add(FX,eng(b-a,fs,0,kart,seed),a,g,-.15);add(FX,eng(b-a,[x*1.03 for x in fs],0,kart,seed+5),a,g*.7,.35)
def pas(t,g,f=420,d=1.1,p=1):add(FX,eng(d,[f*1.12,f*1.1,f*.88,f*.82],0,False,9)*bump(int(d*SR))**2,t-d/2,g,.3*p);add(FX,nz(d,500,5000,12)*bump(int(d*SR))**4,t-d/2,g*.9,-.3*p)
def low(t,g):add(FX,thud(),t,g);add(FX,lp(nz(.7,50,900,31),700)*np.exp(-np.arange(int(.7*SR))/SR*7),t,g*.8)
def crash(t,g=1):
    low(t,1.1*g)
    for i,(f,k) in enumerate(((410,9),(930,14),(1710,16),(2680,20))):q=np.arange(int(.6*SR))/SR;add(FX,np.sin(2*np.pi*f*q+i)*np.exp(-q*k),t+.015*i,.12*g)
    n=int(1.1*SR);add(FX,nz(1.1,1200,7000,33)*np.exp(-np.arange(n)/SR*4),t+.05,.24*g)
def screech(t,d,g):q=np.arange(int(d*SR))/SR;add(FX,flt(np.random.default_rng(3).standard_normal(len(q)),900,1500)*bump(len(q))**.4,t,g*1.5)
race(.02,bf-.05,.13,[260,330,420,500,390,470]);pas(.75,.22);low(bf-.05,.5);stamp(wd(0,'allowed')-.05)
c=wd(1,'and');race(S(1)+.4,c,.09,[150,190,215,190],True);race(c,S(2)-.2,.075,[120,150,165,170],True,3);stamp(wd(1,'four'),.6);stamp(wd(1,'younger'),.8)
q=np.arange(int(.38*SR))/SR;rg=(np.sin(2*np.pi*440*q)+np.sin(2*np.pi*480*q))*bump(len(q))**.2
for t in(S(2)-.1,S(2)+.45):add(FX,rg,t,.06)
add(FX,pop_(),wd(2,'can')-.05,.45);stamp(wd(3,'no'),1.1);stamp(wd(3,'until'),.7)
def drop(t,g=.12):q=np.arange(int(.12*SR))/SR;add(FX,np.sin(2*np.pi*(700*q+3200*q*q))*np.exp(-q*30),t,g)
t=S(4)-.1
while t<wd(4,'and')-.1:drop(t,.10);t+=.23
for i in range(6):add(FX,paper(60+i,.16),wd(4,'for')-.05+i*.19,.28)
g_=wd(5,'gets')-.1;add(FX,paper(80,.5),g_,.6);[add(FX,ding(m),g_+.12+i*.08,.12) for i,m in enumerate((79,83,86,91))];race(g_+.75,S(6)-.1,.10,[110,150,210],True)
for i in range(10):add(FX,ding(76+[0,2,3,7,10,12,14,15,19,22][i]*1,.7),S(6)-.02+i*.12+.1,.085,-.5+.1*i)
cheer(S(6)+.3,1.2,.16,20)
stamp(wd(7,'fourteen'),.7);stamp(wd(7,'world'),.8);stamp(wd(7,'championship'),.7);h=wd(7,'he')-.02;q=np.arange(int(.13*SR))/SR
race(S(7)-.1,h,.06,[95,110,98,120,100],True)
for i in range(4):add(FX,np.sin(2*np.pi*660*q)*bump(len(q))**.3,h+i*.16,.10)
race(h,cr-.02,.11,[120,150,170,210,235,225,250],True,2);screech(cr-.35,.45,.10);crash(cr,1)
for i in range(3):add(FX,thud(),cr+.45+i*.28,.4-.1*i)
# night, van, crickets
d=S(10)-S(9);q=np.arange(int(d*SR))/SR;add(FX,np.sin(2*np.pi*4300*q)*(np.sin(2*np.pi*17*q)>.2)*(np.sin(2*np.pi*1.3*q)>0)*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.3),S(9)-.1,.012)
race(S(9)-.15,S(9)+1.9,.07,[70,62,48,34],True,4);screech(S(9)+1.6,.25,.03);tt=wd(9,'they');low(tt,.4)
for i in range(6):add(FX,thud(),tt+.1+i*.17,.30)
s0=wd(10,'for')
for i in range(7):t=s0+(L[10]['e']-.15-s0)*i/6;add(FX,paper(120+i,.10),t,.30);add(FX,thud(),t,.22)
q=np.arange(int(.03*SR))/SR;t=S(10)
while t<S(11)-.3:add(FX,np.sin(2*np.pi*1900*q)*np.exp(-q*160),t,.10);t+=.5
stamp(wd(11,'fifteen'),.7);stamp(wd(11,'world'));stamp(wd(11,'champion'));cheer(wd(11,'and'),2.0,.42,40)
stamp(wd(12,'seventeen'),.7)
for t in(S(12)+.2,S(12)+.9,S(12)+1.6):
    if t<wd(12,'people')-.4:add(FX,rg,t,.07)
for i in range(3):stamp(wd(12,'too')-.05+i*.18,.8)
race(S(13)-.15,S(14)-.15,.13,[300,380,460,340,430,520,400]);pas(S(13)+.6,.2);pas(S(13)+1.7,.18,380,1.0,-1);stamp(wd(13,'he',1));stamp(wd(13,'youngest'));cheer(wd(13,'youngest'),1.6,.32,50)
stamp(wd(14,'eighteenth'),.7);race(S(14)-.1,S(15)-.2,.05,[70,82,78,86],True,6);p=wd(14,'passes');add(FX,paper(140,.3),p-.1,.5);stamp(p+.32,1.1);[add(FX,ding(m),p+.4+i*.09,.10) for i,m in enumerate((79,83,86))]
f=wd(15,'faster')-.15;add(FX,paper(150,.5),f,.7);low(f+.1,.5);add(FX,eng(1.2,[90,240,130,300,150],0,False,3),f+.25,.13);[add(FX,ding(m),f+.2+i*.07,.07) for i,m in enumerate((88,91,95))]
race(S(16)-.15,bm-.05,.12,[300,380,460,500]);screech(bm-.3,.5,.10);crash(bm,1.1);cheer(bm+.1,1.4,.25,60);pas(bm+.7,.24,440,1.2)
race(S(17)-.2,wd(17,'eighteen')-.1,.11,[380,470,500,430]);stamp(wd(17,'wins'),1);cheer(wd(17,'wins')-.05,4.0,.30,70);stamp(wd(17,'eighteen'));stamp(wd(17,'youngest'),.8)
race(S(18)-.2,S(19)-.05,.12,[320,420,500,360,440,520,380,470]);stamp(wd(18,'twenty'));stamp(wd(18,'the'),.8);stamp(wd(18,'the',1),1);stamp(wd(18,'he'),.7)
mx=wd(19,'max');race(S(19)-.05,mx,.13,[470,540,600]);pas(S(19)+.45,.26,520,.9);stamp(mx,1.1);stamp(wd(19,'verstappen'),1);cheer(mx-.1,3.0,.36,80)
for i in range(5):t=mx+.1+i*.42;add(FX,nz(.5,150,2500,200+i)*np.exp(-np.arange(int(.5*SR))/SR*12),t,.22,rng.uniform(-.6,.6))
x=crowd(S(21)-S(20)-.1,90,250,1500);k=np.arange(len(x))/SR;add(FX,x*(.5+.5*np.sin(2*np.pi*3.7*k)**2)*np.minimum(1,k/.1)*np.minimum(1,(k[-1]-k)/.2),S(20)-.1,.24);stamp(S(20)+.2,.6);stamp(S(20)+.65,.6)
for i,t in enumerate((S(21)-.1,wd(21,'title'),wd(21,'and'),wd(21,'and',1))):add(FX,thud(),t+.12,.7);add(FX,ding(79+[0,4,7,12][i],2),t+.14,.16)
cheer(wd(21,'title'),2.6,.30,90)
nb=wd(22,'nobody')-.1
for i in range(9):
    t=nb+(i+.55)/1.6
    if t<wd(22,'because')-.2:add(FX,thud(),t,.8);q=np.arange(int(.4*SR))/SR;add(FX,(np.sin(2*np.pi*1240*q)+.5*np.sin(2*np.pi*2870*q))*np.exp(-q*14),t,.13)
race(wd(22,'because')-.1,wd(22,'because')+1.5,.06,[140,120,90,50],True,5);r_=wd(22,'rule')-.15;screech(r_-.1,.2,.02);low(r_+.2,.6);stamp(wd(22,'you'),1.1)
stamp(wd(23,'too'),.7);stamp(wd(23,'dream'),.7);add(FX,ding(84),wd(23,'yes'),.13);add(FX,ding(79),wd(23,'no'),.13);[add(FX,ding(m,2.2),L[-1]['e']+.25+i*.12,.07) for i,m in enumerate((76,79,83,88))]
k=int(.02*SR);ENV=uniform_filter1d(maximum_filter1d(abs(VO).max(1),k*4),k*6);du=1-.62*np.clip(ENV/.12,0,1);t=np.arange(N)/SR
G=float(sys.argv[1]);bg=MU*.40*du[:,None]+FX*.46*(.12+.88*du)[:,None];M=VO+bg;M*=np.interp(t,[0,.01,D-.7,D],[0,1,1,0])[:,None];M=hp(M.T,35).T*G
pk=maximum_filter1d(abs(M).max(1),481);M*=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-9)),240)[:,None];wavfile.write('mix.wav',SR,(np.clip(M,-1,1)*32767).astype(np.int16))
VQ,bg=hp(lp(VO.mean(1),5000),300),hp(lp(bg.mean(1),5000),300);VO=VQ
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print(' '.join(f"{l['i']}:{db(VO[int(l['s']*SR):int(l['e']*SR)])-db(bg[int(l['s']*SR):int(l['e']*SR)]):.0f}" for l in L))
