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
# gospel piano : F  Bb  Dm  C , and a small sad place in D minor
MAJ=[(41,[57,60,65,69]),(46,[58,62,65,70]),(38,[57,62,65,69]),(36,[58,60,64,67])];MIN=[(38,[57,62,65]),(43,[58,62,67]),(41,[57,60,65]),(33,[57,61,64])]
MEL=[72,74,77,None,77,74,72,69,70,72,74,None,77,79,77,74]
def band(a,b,bpm,mode,g):
    B=60/bpm;t=a;n=0
    while t<b-.05:
        bar=n//8;s=n%8;r,c=(MIN if mode=='sad' else MAJ)[bar%4];sw=B/2*(.30 if s%2 and mode in('gos','run') else 0)*.6;T=t+sw
        if mode=='sad':
            if s==0:add(MU,piano(r,3,.2),T,.42*g);[add(MU,piano(x,3,.25),T+.02*i,.20*g,(-.3,0,.3)[i]) for i,x in enumerate(c)]
            if s in(3,6):add(MU,piano(c[(bar+s)%3]+12,2.2,.2),T,.17*g,.3)
        if mode=='soft':
            if s==0:add(MU,piano(r,3,.25),T,.40*g)
            add(MU,piano([c[0],c[1],c[2],c[3],c[2]+0,c[3],c[2],c[1]][s],2.2,.3),T,.20*g,(-.25,.25)[s%2])
            m=MEL[(bar*4+s//2)%16]
            if s%2==0 and m and bar%2==0:add(MU,piano(m,2,.4),T,.21*g,.2)
        if mode in('gos','run'):
            if s in(0,4):add(MU,bass(r+(7 if s==4 else 0)),T,.62*g);add(MU,kick(),T,.38*g)
            if s in(6,) or (mode=='run' and s%2==0 and s!=0):add(MU,bass(r+[0,0,4,0,7,0,9][s]),T,.42*g)
            if s in(1,3,5,7) if mode=='gos' else s%2 or s in(2,6):[add(MU,piano(x,.5,.7),T+.004*i,.135*g,-.3+.2*i) for i,x in enumerate(c)]
            if s in(2,6):add(MU,clap(n),T,.30*g,-.2);add(MU,clap(n+9),T+.012,.24*g,.3)
            if s%2==0 or mode=='run':add(MU,brush(),T,.10*g,.2)
            m=MEL[(bar*4+s//2)%16]
            if s%2==0 and m and bar%4>1:add(MU,piano(m+0,1.2,.8),T,.24*g,.15)
        t+=B/2;n+=1
band(.05,S(1)-.2,84,'sad',1);band(S(1)-.1,S(2)-.2,104,'gos',.9);band(S(2)-.1,S(4)-.35,80,'sad',.95);band(S(4)-.15,S(5)-.2,88,'soft',1.1);band(S(5)-.1,S(6)-.2,84,'soft',.85);band(S(6)-.15,S(8)-.2,100,'gos',.8);band(S(8)-.1,S(9)-.15,76,'sad',.8)
band(wd(9,'she')-.0,S(12)-.15,112,'gos',1);band(S(12)-.1,S(13)-.2,92,'soft',1);band(S(13)-.15,wd(15,'she')-.12,132,'run',.72);band(S(16)-.1,S(18)-.25,138,'run',.8);band(S(18)-.2,wd(18,'but')-.05,108,'gos',.9);band(wd(18,'but')+.05,S(19)-.15,72,'sad',.9);band(S(20)-.15,S(21)-.3,112,'gos',1.12);band(S(21)-.25,S(24)-.45,76,'soft',.9);band(S(24)-.35,D+.5,84,'soft',1.2)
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
for l in L[1:]:add(FX,paper(l['i'],.3),l['s']-.27,.20,(-.4,.4)[l['i']%2])   # the page turns
stamp(wd(0,'never'));stamp(wd(0,'remember')-.05);stamp(wd(1,'twentytwo'))
for i in range(22):add(FX,pop_(),S(1)-.05+i*.045,.16,-.7+i*.063)
add(FX,ding(84,.9),wd(1,'she')+.02,.10);stamp(wd(1,'number'),.8);stamp(wd(3,'never'),1.2);stamp(wd(4,'you'),.9);add(FX,ding(81,1.4),wd(4,'you'),.13);add(FX,ding(88,1.4),wd(4,'will'),.11)
for i in range(3):add(FX,pop_(),S(5)+.2+i*.12,.25)
for t in(wd(5,'no'),wd(5,'no')+.3):add(FX,thud(),t+.25,.25)
for i in range(16):add(FX,pop_(),wd(5,'the')+i*.13,.13,-.3+.04*i)
stamp(wd(5,'fifty'))
# bus
d=S(7)-S(6)+.1;q=np.arange(int(d*SR))/SR;b=np.tanh(2*sum(np.sin(2*np.pi*f*q+i) for i,f in enumerate((43,64.5,86,129))))*(.75+.25*np.sin(2*np.pi*10.7*q));add(FX,lp(b,420)*np.minimum(1,np.minimum(q/.25,(d-q)/.3)),S(6)-.15,.13);h=np.arange(int(.3*SR))/SR
for t in(.05,.4):add(FX,(np.sin(2*np.pi*349*h)+np.sin(2*np.pi*440*h)+.4*np.sin(2*np.pi*698*h))*bump(len(h))**.3,S(6)+t,.045)
for i in range(4):add(FX,paper(60+i,.16),wd(6,'for')-.05+i*.3,.25)
def step(t,g,s=0):add(FX,lp(nz(.09,120,1800,s),1200)*np.exp(-np.arange(int(.09*SR))/SR*50),t,g)
def clank():q=np.arange(int(.35*SR))/SR;return sum(a*np.sin(2*np.pi*f*q)*np.exp(-q*k) for f,a,k in((930,.5,16),(2210,.4,22),(3480,.25,30)))
for i in range(3):step(S(8)+.1+i*1.2/2*1.0,.5,i);add(FX,clank(),S(8)+.1+i*.6,.06)
add(FX,clank(),wd(9,'she')+.42,.22);add(FX,clank(),wd(9,'she')+.60,.09)
for i in range(6):step(S(9)+.3+i*.48,.35,i)
for i in range(4):add(FX,thud(),wd(10,'then')+.05+i*.24,.22)
sw=nz(.35,2500,8000,8)*bump(int(.35*SR));add(FX,sw,wd(10,'basketball')+.95,.22)
def runs(a,b,g,r=4.14):
    t=a;i=0
    while t<b:step(t,g,i);t+=1/r;i+=1
runs(wd(10,'then',1),S(11)-.2,.45);stamp(wd(11,'sixteen'),.8);add(FX,ding(77),wd(11,'bronze')+.1,.20);stamp(wd(12,'twenty'),.8);stamp(wd(12,'rome'))
def cheer(t,d,g,s):
    g*=.6;x=crowd(d,s);n=len(x);k=np.arange(n)/SR;add(FX,x*np.minimum(1,k/.25)*np.minimum(1,(d-k)/(.45*d)),t,g,-.2);x=crowd(d,s+50);add(FX,x*np.minimum(1,k/.25)*np.minimum(1,(d-k)/(.45*d)),t,g,.2)
def pistol():n=int(.4*SR);return nz(.4,200,6000,77)*np.exp(-np.arange(n)/SR*18)
x=crowd(S(18)-S(13),90);k=np.arange(len(x))/SR;add(FX,x*np.minimum(1,k/.3)*np.minimum(1,(k[-1]-k)/.8),S(13)-.15,.085)
for i,(j,m) in enumerate(((13,81),(14,83))):add(FX,pistol(),S(j)-.05,.22);runs(S(j),S(j+1)-.2,.38);t=wd(j,'gold');cheer(t-.05,1.3,.20,100+i);add(FX,ding(m),t+.08,.24);add(FX,ding(m+4),t+.13,.12)
runs(S(15),wd(15,'she')-.1,.38);t=wd(15,'she');add(FX,nz(.5,300,1400,6)*bump(int(.5*SR)),t,.12)
q=np.arange(int(1.25*SR))/SR
for b0 in(0,.42,.84):add(FX,kick(),t+b0,.7);add(FX,kick(),t+b0+.13,.45)
add(FX,np.sin(2*np.pi*(260*q+90*np.sin(2*np.pi*q/1.25*.5)))*bump(len(q)),t,.05);add(FX,clap(4),wd(15,'she',1)-.05,.5);runs(wd(15,'she',1),S(17)-.2,.45,4.3);cheer(S(16)+.1,S(18)-S(16)-.1,.28,140)
for i in range(3):add(FX,ding((81,83,86)[i],2.2),S(17)+.12+i*.28,.14)
cheer(S(18),2.0,.10,150);add(FX,thud(),wd(18,'but')+.05,1.3);add(FX,lp(thud(),200),wd(18,'but')+.08,1.6);stamp(wd(19,'not'),1.2)
add(FX,nz(.7,60,500,9)*bump(int(.7*SR))**2,S(20)-.1,.4);add(FX,thud(),S(20)+.45,.9);cheer(S(20)+.1,S(21)-S(20)-.1,.26,160)
for i in range(26):add(FX,clap(200+i),S(20)+.5+i*.1+rng.uniform(-.03,.03),.10,rng.uniform(-.7,.7))
stamp(wd(21,'wilma'),.8);stamp(wd(21,'rudolph'),.8);n=int(.5*SR);tr=paper(300,.5)*2;add(FX,tr,S(23)-.0,.5)
for i,m in enumerate((77,81,84,89)):add(FX,ding(m,2.4),wd(24,'mother')+.25+i*.11,.07)
for i in range(3):stamp(S(25)-.25+i*.25,.6)
k=int(.02*SR);ENV=uniform_filter1d(maximum_filter1d(abs(VO).max(1),k*4),k*6);du=1-.62*np.clip(ENV/.12,0,1);t=np.arange(N)/SR
G=float(sys.argv[1]);bg=MU*.40*du[:,None]+FX*.46*(.12+.88*du)[:,None];M=VO+bg;M*=np.interp(t,[0,.01,D-.7,D],[0,1,1,0])[:,None];M=hp(M.T,35).T*G
pk=maximum_filter1d(abs(M).max(1),481);M*=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-9)),240)[:,None];wavfile.write('mix.wav',SR,(np.clip(M,-1,1)*32767).astype(np.int16))
VQ,bg=hp(lp(VO.mean(1),5000),300),hp(lp(bg.mean(1),5000),300);VO=VQ
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);print(' '.join(f"{l['i']}:{db(VO[int(l['s']*SR):int(l['e']*SR)])-db(bg[int(l['s']*SR):int(l['e']*SR)]):.0f}" for l in L))
