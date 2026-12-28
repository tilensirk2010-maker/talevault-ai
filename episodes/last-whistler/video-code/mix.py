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
E=lambda i:L[i]['e']
def nz(d,a,b,s=0):n=int(d*SR);return flt(np.random.default_rng(s).standard_normal(n),a,b)
bump=lambda n:np.sin(np.pi*np.linspace(0,1,n))
# ---- a human whistle : one clean tone, a little breath, a slide into every note
def whis(notes,seed=0,bad=0,br=.05):
    r=np.random.default_rng(seed);F=[];A=[]
    for k,(a,b,d) in enumerate(notes):
        n=int(d*SR);u=np.linspace(0,1,n);f=a+(b-a)*(3*u*u-2*u**3);f=f-1.6*np.exp(-u*n/SR/.022)
        F.append(f);e=np.minimum(1,u*n/SR/.03)*np.minimum(1,(1-u)*n/SR/.05);A.append(e*(.8+.2*np.sin(np.pi*u)))
    f=np.concatenate(F);a=np.concatenate(A);n=len(f);q=np.arange(n)/SR
    f=f+.10*np.sin(2*np.pi*5.3*q)*np.minimum(1,q/.3)
    if bad:
        w=np.interp(q,np.arange(0,q[-1]+.2,.05),np.cumsum(r.normal(0,.55,len(np.arange(0,q[-1]+.2,.05))))*.6);f=f+bad*(w-w.mean())+bad*.6*np.sin(2*np.pi*7.3*q);a=a*np.clip(np.interp(q,np.arange(0,q[-1]+.2,.06),r.uniform(.25,1.2,len(np.arange(0,q[-1]+.2,.06)))),0,1);br=.35
    hz=440*2**((f-69)/12);ph=2*np.pi*np.cumsum(hz)/SR;y=np.sin(ph)+.05*np.sin(2*ph)+.015*np.sin(3*ph)
    z=r.standard_normal(n);z=sosfilt(butter(2,[max(500,hz.mean()*.7),hz.mean()*1.5],'band',fs=SR,output='sos'),z);z/=abs(z).max()
    return (y+br*4*z)*a*.5
P0=[(83,83,.22),(83,88,.24),(88,87,.50)]            # one whistle : good evening
CALL=[(81,90,.34)]                                    # three of them : help
def far(x,dly=.42,g=.4,n=3,f=3500,sd=1):
    y=np.zeros(len(x)+int(SR*(dly*n+2.2)));y[:len(x)]+=x
    for k in range(1,n+1):i=int(k*dly*SR);z=lp(x,f/k**.5);y[i:i+len(x)]+=z*g**k
    return y+.35*fftconvolve(y,ir(1.8,3200,sd))[:len(y)]
SOLO=np.zeros((N,2))
def W(x,t,g,pan=0):add(SOLO,x,t,g,pan)
tr=lambda ns,k:[(a+k,b+k,d) for a,b,d in ns]
# ---- music : soft strings, the tune is the whistle itself
band(.1,S(2)-.3,84,'soft',.9)
band(S(2)-.2,S(6)-.3,120,'play',.75)
band(S(6)-.2,S(7)-.3,72,'soft',.45);band(S(7)-.25,E(7)+.1,84,'soft',.85);band(S(9)-.3,S(11)-.5,76,'soft',.8)
band(S(16)+1.2,S(17)-.35,76,'soft',.5);band(S(17)-.3,S(18)-.1,120,'play',.75);band(S(18)-.1,S(19)-.4,84,'soft',1.0)
band(S(19)-.35,E(19)+.1,84,'soft',1.0);band(S(20)+.35,D+1,116,'play',.85)
def drone(a,b,ns,g):
    q=np.arange(int((b-a)*SR))/SR;e=np.minimum(1,q/.8)*np.minimum(1,(q[-1]-q)/.6)
    for j,m in enumerate(ns):f=440*2**((m-69)/12);[add(MU,np.sin(2*np.pi*f*(1+d)*q+j)*e*(.8+.2*np.sin(2*np.pi*.23*q+j)),a,g,p) for d,p in((.0015,-.6),(-.0015,.6))]
drone(S(8)-.4,S(9)-.4,(57,64,67),.035);drone(S(11)-.4,S(16)+1.0,(45,52,57,60),.05)
MU=np.stack([MU[:,i]+.16*fftconvolve(MU[:,i],ir(1.1,4500,4+i))[:N] for i in(0,1)],1)
# ---- whistles, at the same times as the rings in the picture
W0=E(0)-.42;W3=E(3)-.02;W4=E(4)+.02;W5=E(5)-.05;W7=E(7)+.12;W13=E(13)+.12;W15=E(15)+.06;W16=E(16)+.15;W19=E(19)+.12
W(far(whis(P0,1)),W0+.12,.42)
for k,(a,p,tt) in enumerate(((0,-.4,S(2)),(3,.4,S(2)+.35),(-4,0,S(2)+.6))):W(far(whis(tr(P0[1:],a),k+3)),tt,.05,p)
c1=wd(2,'the')-.15
for i in range(6):W(far(whis(tr([(83,86,.18),(86,85,.22)],(0,4,-3,7,2,-5)[i]),20+i)),c1-.1+i*.17,.045,(-.8,.7,-.3,.4,-.6,.8)[i])
W(whis([(83,87,.22),(87,86,.34)],9),W3,.40,-.3)
for k in(0,.45):W(whis([(85,89,.26)],10),W4+k,.40,.3)
for k in range(3):W(far(whis([(82,90,.27)],11),.3,.3),W5+k*.36,.32,.2)
W(far(whis(P0,1)),W7,.32,0)
for k in range(3):W(far(whis(CALL,12),.38,.3),W13+k*.52,.30,.1);W(far(whis(CALL,12),.38,.3),W15+k*.52,.33,0)
def bad(t,g,f=None,sd=40,pan=0,e=1):
    for k,(d,ns) in enumerate(((0,[(80,86,.30)]),(.42,[(79,87,.34)]),(.98,[(78,85,.45)]))):
        x=whis(ns,sd+k,1.0);x=lp(x,f) if f else x;W(far(x,.4,.35) if e else x,t+d,g,pan)
bad(S(16)-.35,.028,1700,40,-.6)
bad(W16-.15,.10,2400,40,-.4)
s17=S(17)-.3;c2=wd(18,'he')-.15;c3=wd(18,'and')-.15;k=0
while s17+k*1.25<c2-.6:W(whis([(80,86,.26),(85,84,.42)],50+k,.9),s17+k*1.25+.05,.13 if s17+k*1.25>S(17)-.1 else .20,0);k+=1
W(far(whis(P0,1)),c2,.10,.3);k=0
while c3+k*.62<E(18)+.05:W(whis([(79+k,88-k,.36)],60+k,1.3,.4),c3+k*.62,.11,-.1);k+=1
W(far(whis(P0,1)),W19,.33,0)
T0=S(20)-.25;W(far(whis(P0,7)),T0,.17,-.5);c1b=wd(20,'town')-.25;r=np.random.default_rng(5)
for i in range(34):
    tt=c1b+.1+i*.105+r.uniform(0,.08);
    if tt>S(21)-.5:break
    n=[P0,tr(P0,-5),tr(P0,-12),tr(P0,4),tr(P0,-8)][i%5];quiet=S(20)-.1<tt<E(20)
    W(far(whis(n,100+i,(0,0,0,.25)[i%4]),.33,.3),tt,.06 if quiet else .095,r.uniform(-.9,.9))
bad(E(20)+1.5,.07,None,44,.5)
k=0
while S(21)-.4+k*1.3<wd(21,'yes')-.4:W(whis([(83,88,.26),(88,86,.40)],80+k,.35),S(21)-.4+k*1.3+.02,.10,0);k+=1
# ---- sounds
whoosh=lambda d,s=1,a=300,b=2500:nz(d,a,b,s)*bump(int(d*SR))**2
pop=lambda f=420:(lambda q:np.sin(2*np.pi*(f*q+900*q*q))*np.exp(-q*32))(np.arange(int(.14*SR))/SR)
def birds(a,b,g,sd):
    r=np.random.default_rng(sd);t_=a
    while t_<b-.3:
        f=r.uniform(3200,4800)
        for k in range(r.integers(2,5)):q=np.arange(int(.07*SR))/SR;add(FX,np.sin(2*np.pi*(f*q+r.uniform(-9000,9000)*q*q))*bump(len(q)),t_+k*.1,g,r.uniform(-.8,.8))
        t_+=r.uniform(.5,1.2)
birds(S(2)-.2,S(6)-.4,.05,1);birds(S(19)-.3,D,.05,2);birds(.1,S(2)-.4,.025,3)
def crick(a,b,g):
    q=np.arange(int((b-a)*SR))/SR;add(FX,np.sin(2*np.pi*4300*q)*np.clip(np.sin(2*np.pi*24*q),0,1)*np.clip(np.sin(2*np.pi*1.1*q)*3,0,1)*np.minimum(1,q/.4)*np.minimum(1,(q[-1]-q)/.4),a,g,.4)
crick(S(8)-.3,S(9)-.3,.022);crick(S(7),S(8)-.3,.012)
def wind(a,b,g,sd):
    n=int((b-a)*SR);r=np.random.default_rng(sd);x=r.standard_normal(n);q=np.arange(n)/SR;o=np.zeros(n)
    for f,p in((380,1.3),(620,2.1),(900,3.4)):o+=flt(x,f*.85,f*1.15)*(.5+.5*np.sin(2*np.pi*q/(2.1+p)+p))**1.5
    o+=.5*flt(x,120,400);add(FX,o*np.minimum(1,q/.5)*np.minimum(1,(q[-1]-q)/.4),a,g)
wind(S(11)-.45,S(17)-.3,.34,1);wind(S(14)-.4,S(15)-.1,.42,2);wind(S(17)-.35,c2,.14,3);wind(E(18)+.1,S(19)-.35,.12,4)
off=wd(11,'no')-.12
for k,x in enumerate((off+.12,off+.28)):add(FX,flt(rng.standard_normal(3000),900,5000)*np.exp(-np.arange(3000)/350),x,.45)
q=np.arange(int(.9*SR))/SR;add(FX,np.sin(2*np.pi*np.cumsum(np.interp(q,[0,.9],[120,45]))/SR)*np.exp(-q*3),off+.25,.5)
buzz=lambda:(lambda q:np.sign(np.sin(2*np.pi*165*q))*bump(len(q))**.3)(np.arange(int(.22*SR))/SR)
for k in range(7):add(FX,lp(buzz(),900),S(6)-.2+k*.34,.10,(-.7,.6,-.2,.8,-.5,.3,0)[k])
def ding(m):return bell(m,.9)
for k in range(8):add(FX,ding((91,88,95,86,93,90,97,88)[k]),S(6)-.1+k*.30,.06,(.6,-.7,.2,-.3,.8,-.5,.1,.5)[k])
th=lp(rng.standard_normal(6000)*np.exp(-np.arange(6000)/600),600);add(FX,th,wd(6,'people')-.12+.75,1.0)
step=lambda s,f=1400:nz(.13,150,f,s)*np.exp(-np.arange(int(.13*SR))/1700)
for k in range(6):add(FX,step(k),S(7)-.1+k*.42,.20)
for k in range(5):add(FX,flt(rng.standard_normal(9000),500,3500)*bump(9000)**2,S(13)-.1+k*.40,.30)
for k in range(5):add(FX,flt(rng.standard_normal(7000),500,3500)*bump(7000)**2,S(12)-.2+k*.25,.20)
for k in range(5):add(FX,step(30+k),wd(19,'grandma')-.05+k*.40,.18)
for j,x in enumerate((72,76,79,84,88)):add(FX,bell(x+12,1.6),wd(1,'ninety')-.05+.07*j,.075,(-.4+.2*j))
q=np.arange(int(.35*SR))/SR
for i in range(3):pass
for i,x in enumerate((S(3),S(4),S(5))):add(FX,pop(330+60*i),wd(3+i,('good','food','need')[i])-.1,.22)
for k in range(4):add(FX,pop(500+80*(k%2)),W4+.3+k*.22,.10,-.4)
hug=E(18)+.12;add(FX,lp(rng.standard_normal(9000)*np.exp(-np.arange(9000)/1500),500),hug+.42,.9)
for j,x in enumerate((69,72,76,81,84)):add(FX,bell(x+12,2.0),hug+.40+.09*j,.07,(-.4+.2*j))
for i,w in enumerate(('yes','no')):add(FX,pop(380+120*i),wd(21,w)-.05,.3,(-.4,.4)[i])
t=np.arange(N)/SR;du=np.ones(N)
for l in L:du=np.minimum(du,np.interp(t,[l['s']-.15,l['s'],l['e'],l['e']+.3],[1,.45,.45,1]))
G=float(sys.argv[1]);sd_=(.35+.65*(du-.45)/.55)[:,None];BG=MU*.42*du[:,None]+FX*.62*(.45+.55*du)[:,None]+SOLO*.62*sd_;M=VO+BG;M*=np.interp(t,[0,.01,D-.5,D],[0,1,1,0])[:,None];M=hp(M.T,35).T*G
pk=maximum_filter1d(abs(M).max(1),481);M*=uniform_filter1d(np.minimum(1,.86/np.maximum(pk,1e-9)),240)[:,None];wavfile.write('mix.wav',SR,(np.clip(M,-1,1)*32767).astype(np.int16))
db=lambda x:20*np.log10(np.sqrt((x**2).mean())+1e-9);bg=BG
print(' '.join(f"{l['i']}:{db(VO[int(l['s']*SR):int(l['e']*SR)])-db(bg[int(l['s']*SR):int(l['e']*SR)]):.0f}" for l in L))

bp=lambda x:flt(x.mean(1),300,3400)
v,b_=bp(VO),bp(BG);print('speech band',' '.join(f"{l['i']}:{db(v[int(l['s']*SR):int(l['e']*SR)])-db(b_[int(l['s']*SR):int(l['e']*SR)]):.0f}" for l in L))
print('whistles dB',{n:round(db(BG[int(x*SR):int((x+.8)*SR)]),1) for n,x in dict(W0=W0,W3=W3,W4=W4,W5=W5,W7=W7,W13=W13,W15=W15,W16=W16,W19=W19,all=E(20)+.3,wind=S(14)+.6).items()},'voice',round(db(VO[int(S(2)*SR):int(E(2)*SR)]),1))
