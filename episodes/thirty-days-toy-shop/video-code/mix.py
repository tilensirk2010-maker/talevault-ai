# sound for "30 Days in a Toy Shop": all music and effects are made here with numbers   (python mix.py A|B)
import json,sys,re,numpy as np,subprocess,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve,resample_poly
M=sys.argv[1];INK=M=='A';SR=48000;d=json.load(open(f'tl{M}.json'));L=d['L'];D=d['dur'];N=int(D*SR)+SR*3;rng=np.random.default_rng(9);pi=np.pi
ID={l['i']:l for l in L};ALT=lambda i:i if i in ID else i+'x'
has=lambda i:ALT(i) in ID;S=lambda i:ID[ALT(i)]['s'];E=lambda i:ID[ALT(i)]['e']
def P(i,w,n=0):   # moment a word is spoken
    l=ID[ALT(i)];k=[j for j,x in enumerate(l['t'].lower().split()) if x.startswith(w)];return l['s']+l['ws'][k[n]]
nxt=lambda i:next((L[k+1]['s'] for k,l in enumerate(L[:-1]) if l['i']==ALT(i)),D)
fx=np.zeros((N,2),np.float32);mus=np.zeros((N,2),np.float32);sil=np.ones(N,np.float32)
def F(x,f,k):return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def env(n,a,r):e=np.ones(n);a=max(1,min(n,int(a*SR)));r=max(1,min(n,int(r*SR)));e[:a]=np.linspace(0,1,a);e[-r:]*=np.linspace(1,0,r);return e
def add(b,x,t,g=1.,p=0.):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    n=min(len(x),N-i)
    if n<=0:return
    a=(p+1)*pi/4;b[i:i+n,0]+=x[:n]*g*np.cos(a)*1.414;b[i:i+n,1]+=x[:n]*g*np.sin(a)*1.414
T=lambda l:np.arange(int(l*SR))/SR
W=lambda l:rng.normal(size=int(l*SR))
hz=lambda m:440*2**((m-69)/12)
def hush(a,b,g=.05):i,j=int(a*SR),int(b*SR);sil[i:j]=np.minimum(sil[i:j],g)
# ---- instruments
_c={}
def once(k,f):
    if k not in _c:_c[k]=f()
    return _c[k]
def mbox(t,m,g=.12,p=.2):
    def f():q=T(2.);h=hz(m);x=np.sin(2*pi*h*q)*np.exp(-q*2.6)+.3*np.sin(2*pi*h*3.01*q)*np.exp(-q*7)+.1*np.sin(2*pi*h*5.4*q)*np.exp(-q*14);return x*env(len(x),.002,.2)
    add(mus,once(('b',m),f),t,g,p)
def pizz(t,m,g=.2,p=0):
    def f():q=T(.7);h=hz(m);x=sum(a*np.sin(2*pi*h*k*q)*np.exp(-q*(6+3*k)) for k,a in((1,1),(2,.55),(3,.3),(4,.18)));return x*env(len(x),.003,.1)
    add(mus,once(('z',m),f),t,g,p)
def piano(t,m,g=.2,p=0,l=3.):
    def f():q=T(l);h=hz(m);x=sum(a*np.sin(2*pi*h*k*(1+.0004*k*k)*q)*np.exp(-q*(1.0+.8*k)) for k,a in((1,1),(2,.5),(3,.26),(4,.13)));return x*env(len(x),.005,.4)
    add(mus,once(('p',m,l),f),t,g,p)
def saw(m,l,dt,br):
    t=T(l);x=0
    for q in(-dt,0,dt*1.07):x=x+2*((hz(m)*(1+q)*t+rng.random())%1)-1
    return F(x,br,'low')/3
def pad(a,b,ms,g,br=700,at=.9,trem=0):
    l=b-a
    if l<.2:return
    for i,m in enumerate(ms):
        x=saw(m,l,.004,br)
        if trem:x=x*(.55+.45*np.sin(2*pi*(trem+.4*i)*T(l)))
        add(mus,x*env(len(x),min(at,l/2),min(1.2,l/2)),a,g/len(ms)*1.6,(-.6,.6,-.2,.3,0)[i%5])
def choir(a,b,ms,g):
    l=b-a
    for i,m in enumerate(ms):
        t=T(l);v=1+.006*np.sin(2*pi*(4.7+.3*i)*t+i)*np.minimum(1,t);x=2*((np.cumsum(hz(m)*v)/SR+rng.random())%1)-1
        x=F(x,[650,850],'band')+.7*F(x,[1050,1250],'band')+.25*F(x,[2500,2900],'band');add(mus,x*env(len(x),min(1.2,l/3),min(1.5,l/3)),a,g/len(ms)*1.25,(-.6,.6,0,.3)[i%4])
# our own little toy-shop waltz : 8 bars, 3 beats
CH=[(45,60,64),(41,60,65),(48,64,67),(43,59,62),(45,60,64),(41,57,65),(38,57,62),(40,56,62)]
ME=[(76,0,72),(77,76,0),(79,0,76),(74,0,0),(76,72,69),(72,0,69),(74,77,74),(71,0,0)]
CM=[(48,64,67),(45,60,64),(53,65,69),(55,62,67),(48,64,67),(45,60,64),(53,57,65),(55,59,65)]
MM=[(79,0,76),(76,74,72),(77,0,81),(79,0,0),(84,79,76),(76,0,72),(77,74,72),(74,0,0)]
def waltz(a,b,beat=.42,g=.10,major=0,kind='box',tr=0,bass=1,mel=1):
    ch,me=(CM,MM) if major else (CH,ME);t=a;k=0
    while t<b-.1:
        c,m=ch[k%8],me[k%8]
        for q in range(3):
            tt=t+q*beat
            if tt>b-.2:break
            f=min(1,(b-tt)/1.2)
            if bass:
                if q==0:pizz(tt,c[0]+tr-(12 if c[0]>50 else 0)+0,g*1.7*f,-.2)
                else:[pizz(tt,n+tr,g*.62*f,.25) for n in c[1:]]
            if mel and m[q]:(mbox if kind=='box' else piano)(tt,m[q]+tr+(12 if kind=='box' and m[q]<76 else 0),g*(1. if kind=='box' else 1.5)*f,.15*np.sin(k+q))
        t+=3*beat;k+=1
def sneak(a,b,beat=.3,g=.12,root=45):   # tip-toe
    pat=[0,None,3,None,7,6,3,None,0,None,1,None,-2,None,-4,None];t=a;k=0
    while t<b-.1:
        n=pat[k%16]
        if n is not None:pizz(t,root+n,g*1.4*min(1,(b-t)/1.),-.1);pizz(t,root+12+n,g*.5,.3)
        t+=beat;k+=1
def tick(a,b,per=.5,g=.10):
    t=a;k=0
    while t<b:
        q=T(.05);f=(2300,1750)[k%2];add(fx,(np.sin(2*pi*f*q)*.6+rng.normal(size=len(q))*.25)*np.exp(-q*130),t,g,(-.15,.15)[k%2]);t+=per;k+=1
# ---- effects
def boom(t,g=1.,l=2.4):
    q=T(l);x=np.sin(2*pi*np.cumsum(36+70*np.exp(-q*16))/SR)*np.exp(-q*2.2)+F(rng.normal(size=len(q)),160,'low')*2.4*np.exp(-q*5);add(fx,np.tanh(x*1.4)*env(len(q),.002,.4),t,g)
def riser(a,b,g=.2):n=int((b-a)*SR);q=np.linspace(0,1,n);add(fx,F(rng.normal(size=n),[600,5000],'band')*q**2.6,a,g)
def whoosh(t,l=.3,g=.12,p=0):n=int(l*SR);q=np.linspace(0,1,n);x=F(rng.normal(size=n),[500,4200],'band')*np.sin(pi*q)**2;add(fx,x,t-l*.5,g,p)
def bell(t,g=.3,f=1900,p=0):q=T(1.6);x=sum(a*np.sin(2*pi*f*r*q)*np.exp(-q*k) for r,a,k in((1,1,3.2),(1.5,.5,4.5),(2.42,.35,6),(3.1,.2,9)));add(fx,x,t,g,p)
def shopbell(t,g=.28):[bell(t+i*.13,g*(1-.13*i),1850+(i%2)*170,-.2) for i in range(5)]
def ding(t,g=.35):bell(t,g,2350);thud(t,.25,190);q=T(.12);add(fx,F(rng.normal(size=len(q)),[2000,7000],'band')*np.exp(-q*50),t,g*.5)
def coin(t,g=.22,p=0,f=4100):q=T(.7);x=sum(a*np.sin(2*pi*f*r*q)*np.exp(-q*k) for r,a,k in((1,1,9),(1.34,.7,11),(1.92,.5,15),(2.6,.3,22)));add(fx,x,t,g*.55,p)
def thud(t,g=.4,f=80,p=0):q=T(.4);add(fx,np.sin(2*pi*np.cumsum(f*(.6+.6*np.exp(-q*30)))/SR)*np.exp(-q*14)+F(rng.normal(size=len(q)),700,'low')*np.exp(-q*40)*1.5,t,g,p)
def wood(t,g=.4,f=620,p=0):q=T(.25);add(fx,sum(a*np.sin(2*pi*f*r*q)*np.exp(-q*k) for r,a,k in((1,1,28),(2.3,.5,45),(3.9,.3,70)))+F(rng.normal(size=len(q)),[800,4000],'band')*np.exp(-q*160),t,g,p)
def step(t,g=.16,p=0,k='wood'):
    q=T(.16);x=F(rng.normal(size=len(q)),{'snow':[500,5200],'wood':[90,900],'tall':[60,400]}[k],'band')*np.exp(-q*(22 if k=='snow' else 28))*np.minimum(1,q*400)
    if k!='snow':x=x+.7*np.sin(2*pi*(130 if k=='wood' else 62)*q)*np.exp(-q*(40 if k=='wood' else 18))
    add(fx,x,t,g*(1.6 if k=='tall' else 1),p)
def steps(a,b,st=.3,g=.15,k='wood',p=0):
    t=a;i=0
    while t<b:step(t,g*(.85+.3*rng.random()),p+(-.12,.12)[i%2],k);t+=st;i+=1
def click(t,g=.5):q=T(.3);add(fx,F(rng.normal(size=len(q)),[1200,8000],'band')*np.exp(-q*160)+.9*np.sin(2*pi*190*q)*np.exp(-q*38),t,g)
def lock(t,g=.5):click(t,g);click(t+.16,g*1.2);thud(t+.17,g,95)
def creak(t,l=1.,g=.12,f=210):n=int(l*SR);q=np.arange(n)/SR;fr=f*(1+.35*np.sin(2*pi*.7*q+1)+.05*np.sign(np.sin(2*pi*13*q)));x=np.sign(np.sin(2*pi*np.cumsum(fr)/SR))*(.5+.5*np.sin(2*pi*17*q));add(fx,F(x,[400,2600],'band')*env(n,.15,.3),t,g)
def wind(a,b,g=.06):
    l=b-a;x=F(W(l),[180,900],'band');k=int(l/1.4)+3;x*=np.interp(np.arange(len(x))/SR/1.4,np.arange(k),.35+.65*rng.random(k));add(fx,x*env(len(x),min(1.,l/3),min(1.,l/3)),a,g)
def scribble(a,b,g=.09):
    t=a
    while t<b:n=int(.07*SR);add(fx,F(rng.normal(size=n),[2500,8000],'band')*np.sin(pi*np.linspace(0,1,n)),t,g*(.6+.6*rng.random()),.2);t+=.095+.03*rng.random()
def buzz(a,b,g=.03):l=b-a;q=T(l);add(fx,(np.tanh(3*np.sin(2*pi*50*q))*.4+.5*np.sin(2*pi*100*q)+.3*np.sin(2*pi*200*q))*env(len(q),.03,.05),a,g)
def ring(t,n=2,g=.08):
    for k in range(n):q=T(.42);add(fx,(np.sin(2*pi*880*q)+np.sin(2*pi*1108*q))*(np.sin(2*pi*20*q)>0)*env(len(q),.01,.05),t+k*.62,g)
def heart(t,g=.6):
    for o,k in((0,1),(.2,.7)):q=T(.35);add(fx,np.sin(2*pi*np.cumsum(42+60*np.exp(-q*40))/SR)*np.exp(-q*13),t+o,g*k)
def sting(t,g=.5):pad(t,t+1.6,[56,57,62,63],g,5000,.01,13);boom(t,g*1.2)
def pop(t,g=.25,f=500):q=T(.12);add(fx,np.sin(2*pi*np.cumsum(f*(1+2.2*q/.12))/SR)*np.exp(-q*26),t,g)
def slide(t,l,g=.10):n=int(l*SR);add(fx,F(rng.normal(size=n),[200,1500],'band')*env(n,.1,.2)*(.7+.3*np.sin(2*pi*22*np.arange(n)/SR)),t,g)
def rollc(a,b,g=.10):n=int((b-a)*SR);q=np.linspace(0,1,n);w=np.sin(2*pi*np.cumsum(30-20*q)/SR);add(fx,F(rng.normal(size=n),[1800,6000],'band')*(.5+.5*w)*(1-.5*q),a,g)
def glass(t,g=.4):[bell(t+rng.random()*.06,g*.3,f,rng.uniform(-.4,.4)) for f in(900,1310,1777)];thud(t,g,120)
G1=1. if not INK else .8
sec=lambda a,b:(S(a)-.1,S(b)-.15)
# ==================== the film
# hook
boom(.02,.7);pad(0,S('a5'),[33,45,52],.22,500);tick(.9,S('a4'),.5,.09);mbox(.5,88,.09);mbox(1.0,84,.07);whoosh(S('a2'),.3,.12);boom(S('a3')-.05,.4);lock(P('a4','locked')-.05,.7);hush(P('a4','locked')+.6,P('a4','locked')+.95,.15)
wind(S('a5')-.3,S('a11'),.07);waltz(S('a5'),S('a7'),.46,.075);shopbell(P('a5','only')-.1,.14);steps(P('a6','girl'),P('a6','past')+.6,.17,.16,'snow',.2);piano(S('a8')-.2,57,.2);piano(S('a8')+.5,64,.18);pad(S('a7'),S('a11'),[45,52,57,60],.2,800)
coin(S('a9')+.35,.3);coin(P('a10','coin'),.3);[mbox(P('a10','coin')+i*.16,m,.09) for i,m in enumerate((81,84,88))];pad(S('a11'),S('b1'),[33,40,45],.2,500);scribble(S('a12'),E('a12'),.07);boom(P('a13','thirty'),.35);boom(P('a13','four'),.35);boom(P('a13','door'),.5);riser(E('a13')-.6,E('a13')+1.2,.15);thud(E('a13')+1.25,.5)
# day1
sneak(S('b1'),S('b9'),.29,.13*G1);[creak(P('b2','pull')+.1,.4,.10)];thud(P('b2','kick'),.6,90);thud(P('b2','kick')+.33,.5,100);whoosh(P('b2','window')-.3,.6,.2,-.4);glass(S('b3')-.05,.7);thud(S('b3')+.45,.6,70,-.4);ding(S('b3')+.47,.2);ding(P('b4','ding')-.05,.4);slide(P('b4','slides'),1.6,.13);click(E('b4')+.05,.4)
scribble(S('b6'),E('b6'),.07);coin(P('b7','coin'),.25);pop(P('b7','spits'),.35,380);coin(P('b7','spits')+.55,.3);scribble(S('b8'),E('b8'),.07);waltz(S('b9'),S('b10'),.4,.085,1);coin(P('b9','inside'),.18)
ring(P('b10','call'),2,.07);click(P('b10','picks'),.3);pad(S('b11'),S('b13'),[48,55,60,64],.18,1200);hush(S('b13')-.25,S('b13')-.02,.05);pad(S('b13'),S('c1')-.1,[45,48,57],.22,600);piano(S('b13')+1.6,57,.2);piano(S('b13')+2.2,52,.18);scribble(S('b14'),E('b14'),.06)
# midnight
[bell(S('c1')-.35+i*.8,.16,520,.2) for i in range(3)];click(P('c1','out')-.05,.7);boom(P('c1','out'),.8);hush(P('c1','out')+.5,P('c1','out')+.9,.1);pad(S('c2'),S('c7'),[28,33,40],.36,360,1.5);creak(S('c2'),1.4,.15,150);steps(S('c2')+1.,S('c4'),.62,.34,'tall');buzz(S('c3'),S('c7'),.02);pad(S('c4'),E('c4'),[56,57],.10,1800,1.,7);scribble(E('c4')-.4,E('c4')+.2,.08);tick(S('c5'),S('c7'),.42,.1)
[thud(P('c6','straight')-.4+i*.05,.10,300,rng.uniform(-.6,.6)) for i in range(8)];hush(S('c7')-.25,S('c7'),.1);pad(S('c7'),S('c12'),[33,40,46],.28,480,.8);[wood(P('c8','tap')+i*.42,.45,500,-.3) for i in range(2)];[thud(P('c8','pats')+i*.28,.2,170,-.2) for i in range(3)]
steps(S('c9'),P('c9','climb'),.14,.24);[wood(P('c9','climb')+i*.13,.22,380+i*30) for i in range(5)];thud(P('c9','sit'),.4,110);hush(P('c9','breathe')+.1,S('c10')-.1,.0);[heart(x,.55) for x in np.arange(S('c10'),S('c11'),.8)];steps(S('c10')-.3,S('c10')+1.,.55,.3,'tall');buzz(S('c10'),S('c12'),.03);boom(S('c11')-.05,.35);scribble(P('c12','writes'),P('c12','down')+.5,.12);steps(P('c12','second'),S('d1') if not has('c13') else S('c13'),.6,.2,'tall',.4);pad(S('c12'),nxt('c12'),[33,45,52],.22,500)
if has('c13'):sneak(S('c13'),S('c16'),.31,.10);pop(S('c14')-.05,.2,600);waltz(S('c16'),S('d1')-.2,.42,.07,1)
# day2
waltz(S('d1'),S('d3')+2,.4,.09*G1,1);pop(P('d1','twenty')-.05,.3);[wood(S('d2')+.2+i*.11,.18,700+i*40) for i in range(6)];hush(P('d3','not.')-.02,P('d3','not.')+.45,.1);boom(P('d3','because'),.4);pad(P('d3','because'),S('d6') if not has('d5a') else S('d5a'),[33,40,48],.26,550);bell(P('d4','reflection'),.18,1400);pad(P('d4','reflection'),P('d4','reflection')+1.6,[68,69],.10,3000,.02,9);[step(P('d5','shadow')+i*.16,.12,-.2+i*.15) for i in range(6)];whoosh(P('d5','shadow'),.5,.12)
if has('d5a'):sneak(S('d5a'),S('d6')-.2,.28,.11);creak(S('d5e'),.9,.08,300)
waltz(S('d6'),S('d8'),.34,.09,1);shopbell(P('d7','bell'));steps(P('d7','run'),E('d7'),.15,.2);hush(S('d8')+.55,P('d8','and')+.1,.0);sting(P('d8','stop.')-.05,.30);[wood(P('d8',w),.4,440-60*i) for i,w in enumerate(('arms','legs','mouth'))];pad(S('d8')+1.,S('d12'),[33,40,46],.2,500);scribble(S('d9'),E('d9'),.06);whoosh(S('d10')+.3,.4,.1);thud(S('d12')+.3,.35,130);steps(S('d12')+1.2,E('d12'),.4,.12,'wood',.5);sneak(S('d12'),S('e1')-.2,.3,.12)
# food
waltz(S('e1'),S('e3') ,.38,.09*G1,0);[bell(P('e1','jars')+i*.09,.06,1500+i*60,-.3+.06*i) for i in range(11)];piano(S('e3'),45,.24);piano(S('e3')+1.2,52,.2);pad(S('e3'),S('f1')-.2,[33,45,48],.2,500);[wood(E('e4')-.15+i*.3,.75,430) for i in range(3)];hush(E('e4')+.85,S('e5')-.05,.05);boom(P('e5','door'),.5)
# girl
[bell(S('f1')+.1+i*.7,.12,660,.3) for i in range(2)];waltz(S('f1'),S('g1')-.3,.46,.095,0,'box' if not INK else 'piano');wind(S('f1'),S('g1'),.045);steps(S('f1')+2,E('f1'),.42,.10,'snow',.3);[coin(P('f2','counts')+i*.24,.12,.3) for i in range(4)];steps(E('f2')-1,E('f2')+.5,.45,.09,'snow',-.3)
# day11
sneak(S('g1'),S('g2'),.3,.12);ding(E('g1')-.3,.22);shopbell(P('g2','bell'));hush(S('g3')-.3,S('g3'),.2);x=F(W(.4),[1500,7000],'band')*np.linspace(1,0,int(.4*SR))**.5;add(fx,x,P('g3','rips')-.05,.35);[mbox(P('g3','real')+i*.09,m,.10) for i,m in enumerate((72,76,79,84,88,91))];waltz(P('g3','real')+.6,S('g5')-.1,.36,.10,1);choir(P('g3','real'),E('g4'),[60,64,67],.18)
pad(S('g5')-.1,S('g10')-.1,[28,33,40],.34,380,1.);buzz(S('g5'),S('g10'),.025);steps(S('g5')+.8,P('g5','stops'),.6,.32,'tall');tick(S('g7'),S('g8'),.2,.12);riser(S('g7'),S('g8'),.12);sting(S('g8')-.1,.35);steps(S('g9'),P('g9','door'),.8,.34,'tall');creak(P('g9','opens'),1.4,.16,160);wind(P('g9','opens'),S('g10'),.14);hush(S('g10')-.3,S('g10')-.05,.1)
piano(S('g10'),57,.2);piano(S('g10')+.9,60,.18);piano(S('g10')+1.8,64,.18);pad(S('g10'),S('g12'),[45,52,60],.2,700);[whoosh(P('g11','letters')+i*.2,.2,.07,rng.uniform(-.5,.5)) for i in range(4)];boom(S('g12')-.1,.5);scribble(S('g12'),E('g12'),.06);pad(S('g13'),S('h1')-.2,[45,48,57,64],.24,900);[piano(P('g13',w),m,.2) for w,m in(('understand',69),('out',67),('walked',64),('sorry',57))]
# day14
sneak(S('h1'),S('h3'),.27,.13);pop(P('h1','swap'),.3);pop(P('h1','swap')+.25,.3,700);pad(S('h3'),S('i1')-.1,[33,45,52],.2,600);mbox(P('h3','tag'),81,.1);mbox(P('h3','tag')+.2,88,.09)
# day16
[bell(S('i1')+.1+i*.7,.12,660,.3) for i in range(2)];shopbell(P('i1','door'),.3);waltz(S('i2'),S('i4'),.36,.10,1);[coin(P('i2','sixteen')+i*.13,.18,-.2+i*.03) for i in range(16)];choir(S('i3'),E('i3')+.4,[60,64,67,72],.26);hush(S('i4')-.3,S('i4')-.02,.05);pad(S('i4'),S('i7'),[33,34,45],.28,600,.4,6);boom(P('i4','brother'),.6);buzz(S('i5'),S('i7'),.03);boom(S('i5')-.05,.6);[heart(x,.6) for x in np.arange(S('i6'),S('i9'),.62)]
tick(S('i7'),S('i9'),.33,.16);pad(S('i7'),S('i9'),[40,41,52],.24,1200,.5,10);[coin(P('i7','count')+i*.2,.12,.3) for i in range(5)];riser(S('i8'),S('i9'),.22);hush(S('i9')-.12,S('i9')-.02,.0);pop(S('i9')+.05,.4);pop(S('i9')+.3,.4,700);thud(S('i9')+.35,.5);whoosh(S('i9')+.1,.4,.2);hush(E('i9')+.3,S('i10')-.02,.0)
pad(S('i10'),S('i13'),[45,52,57,60],.24,800,1.2);[piano(x,m,.2) for x,m in((S('i10')+.1,64),(P('i10','tag'),62),(P('i10','looks',2),57),(P('i11','board'),60),(P('i11','brother'),57),(P('i12','hand'),64),(P('i12','gone'),52))];steps(P('i12','and'),E('i12')+.6,.3,.13,'wood',-.4);shopbell(E('i12')+.1,.14);waltz(S('i13'),S('j1')-.3,.5,.11,1,'piano');pad(S('i13'),S('j1')-.2,[48,55,60,64],.22,1100)
# day18
pad(S('j1'),S('j4'),[28,33,35],.36,340,1.5);tick(S('j1'),S('j2'),.6,.08);steps(P('j1','follow'),S('j2'),.6,.24,'tall',.5);creak(P('j1','down')-.4,1.2,.12,140);choir(S('j2'),E('j2')+.3,[45,46,52],.16);boom(P('j2','facing'),.6);wind(S('j2'),S('k1')-.2,.05);[step(S('j3')+i*.5,.10) for i in range(6)];boom(S('j4')-.05,.55);[mbox(S('j4')+.7+i*.4,m,.10) for i,m in enumerate((76,75,71,69))];pad(S('j5')-.2,S('k1')-.3,[33,40,41],.30,500);scribble(S('j6'),E('j6'),.06);boom(E('j6')+.3,.5)
# day20
waltz(S('k1'),S('m1')-.3,.52,.085,0,'piano');pad(S('k1'),S('k3'),[45,52,57],.18,600);bell(P('k1','name'),.16,1200);[mbox(P('k3','label')+i*.15,m,.10) for i,m in enumerate((72,76,79))];pad(S('k4'),S('m1')-.2,[48,55,64,67],.26,1200,1.2)
# day23
sneak(S('m1'),S('m3'),.26,.12);pop(P('m1','smile'),.3);scribble(S('m2'),E('m2'),.06);waltz(S('m3'),S('m5')-.1,.34,.10,1);[pop(P('m3',w),.25,500+90*i) for i,w in enumerate(('one','thirty','girl'))];hush(S('m5')-.3,S('m5')-.05,.1);pad(S('m5'),S('n1')-.2,[33,40,45],.24,600);boom(P('m5','nothing'),.6)
# day24
wind(S('n1'),S('o1')-.2,.04);sneak(S('n1'),S('n2'),.28,.12);waltz(S('n2'),S('n4'),.33,.11,1);scribble(S('n2')+1.5,E('n3'),.10);pad(S('n2'),S('n4'),[45,52,57,64],.18,1100);[bell(S('n4')+.1+i*.7,.12,660,.3) for i in range(2)];hush(P('n4','reads')-.05,S('n5')-.1,.25);[pizz(P('n5','counts')+i*.13,60+i%8,.13) for i in range(12)];[coin(P('n5','opens')+.3+i*.16,.14,.2) for i in range(8)];choir(S('n6')-.1,S('o1')-.4,[60,64,67,72],.30);waltz(S('n6'),S('o1')-.3,.38,.10,1)
# day28
pad(S('o1'),S('p1')-.3,[33,45,48,52],.26,520,1.5);[piano(S('o1')+.3+i*1.6,m,.20) for i,m in enumerate((57,60,59,52,57,64,60,57,55,52)) if S('o1')+.3+i*1.6<S('p1')-1];wood(P('o1','legs'),.3,300)
# day30
wind(S('p1'),S('p7'),.09);tick(S('p1'),S('p4'),.5,.10);pad(S('p1'),S('p4'),[33,40,45,48],.26,600,1.2);[bell(x,.12,660,.3) for x in(S('p2'),S('p2')+.7,S('p3'),S('p3')+.5)];piano(P('p2','she'),57,.2);piano(P('p2','she')+.6,53,.2);creak(P('p4','basement'),1.4,.16,140);pad(S('p4'),S('p7')-.1,[28,34,40,45],.38,450,.8);steps(P('p4','it'),S('p6'),.62,.36,'tall');thud(P('p5','box'),.6,60);boom(P('p5','box'),.5);tick(S('p6'),S('p7'),.25,.16);riser(S('p6'),S('p7')-.05,.25);[heart(x,.6) for x in np.arange(S('p6'),S('p7'),.62)];hush(S('p7')-.15,S('p7')+.02,.0);shopbell(P("p7","bell")-.1,.30);choir(P('p7','bell'),S('p9'),[57,60,64,69],.30);wind(S('p7'),S('p9'),.12)
[coin(P('p9','coins')+i*.055,.20,rng.uniform(-.4,.4),rng.uniform(3700,4500)) for i in range(29)];pad(P('p9','counter'),S('p11'),[33,40,45],.24,600);buzz(S('p10'),S('p13'),.025);[coin(P('p11',w),.25) for w in('one','two','three')];pad(S('p11'),S('p13')-.05,[45,52,57,60],.22,1000,.8,5);a,b=E('p11')+.02,S('p12');[coin(a+(b-a)*i/7,.16) for i in range(7)];coin(P('p12','twenty'),.25);coin(P('p12','twenty',1),.25);hush(S('p13')-.35,S('p13')-.03,.0);boom(S('p13'),.7);pad(S('p13'),S('p16'),[33,34,40],.28,480);coin(P('p13','hole')+.4,.14,.3);wind(P('p13','one'),E('p13'),.10);boom(S('p14')-.05,.7);buzz(S('p14'),S('p15'),.04);tick(S('p15'),S('p17'),.5,.14);[heart(x,.5) for x in np.arange(S('p15'),S('p17'),.8)]
hush(S('p16')-.5,S('p16')-.05,.1);mbox(E('p16')+.1,76,.12);mbox(E('p16')+.4,81,.12);pad(S('p17'),S('p19')-.05,[45,52,57],.24,900,1.);sneak(S('p17'),S('p18'),.3,.12);[mbox(P('p17',w),m,.12) for w,m in(('arm',72),('hat',76),('coin',81))];riser(S('p18')+1,S('p19'),.16);scribble(S('p18'),P('p18','but')-.3,.05)
hush(S('p19')-.1,P('p19','falls'),.05);coin(P('p19','falls')+.35,.45);coin(P('p19','falls')+.62,.25);rollc(P('p19','rolls'),S('p20')+.6,.12);tick(P('p19','rolls'),S('p20'),.42,.10);pad(P('p19','rolls'),S('p20')+.4,[40,45,52,57],.24,1000,1.5,6);coin(P('p20','stops'),.3);thud(P('p20','shoe'),.2,200);hush(P('p20','shoe')+.6,S('p21')-.05,.05)
waltz(S('p21'),S('p22')-.1,.46,.11,1);pad(S('p21'),S('p22')-.1,[48,55,60,64],.24,1200,1.2);hush(S('p22')-.3,S('p22')-.05,.0);coin(S('p22')-.05,.35);boom(S('p22')-.05,.8);choir(S('p22'),S('p23')+.2,[57,64,69,72],.40);buzz(S('p23'),E('p23'),.05);[coin(P('p23','counts')+i*.05,.09,0) for i in range(40) if P('p23','counts')+i*.05<S('p24')-.4];hush(S('p24')-.25,S('p24')-.03,.0)
e=nxt('p24');[bell(P('p24','rings')+i*(max(.05,(e-P('p24','rings')-.1)/30)),.16,1750+(i%3)*160,(-1)**i*.4) for i in range(30)];choir(P('p24','bell'),e+1,[60,64,67,72,76],.55);pad(P('p24','bell'),e+1,[48,55,60,64,67],.40,2600,.4);boom(P('p24','rings')-.05,.8);waltz(P('p24','rings'),e,.3,.12,1)
if has('p25'):ding(P('p25','ding')-.05,.45);hush(P('p25','ding')+.4,S('q1')-.1,.2)
# end
waltz(S('q1'),S('q3')-.1,.32,.12,1);pad(S('q1'),S('q3')-.1,[48,55,60,64],.26,1600,1.);wind(S('q1'),S('q6'),.03);[pop(S('q1')+.2+i*.23,.05,300+rng.random()*300) for i in range(9)];ring(S('q3')-.2,3,.08);pad(S('q4'),S('q6')-.2,[53,57,60,64],.26,1400,.8);[piano(P('q5',w),m,.22) for w,m in(('she',65),('name',69),('best',72),('ever',76))];choir(P('q5','name'),S('q6')-.3,[60,65,69],.24)
pad(S('q6'),S('q9')-.3,[28,33,40],.34,400,1.2);scribble(E('q7')-.6,E('q7')+.1,.08);buzz(S('q7'),S('q8')+.8,.04);click(P('q8','out'),.7);boom(P('q8','out'),.6);hush(P('q8','out')+.5,S('q9')-.15,.0);wind(S('q9')-.2,D-.5,.06);waltz(S('q9'),S('q10'),.5,.09,0,'piano');scribble(S('q10'),E('q10'),.05);boom(P('q10','downstairs'),.5);pad(S('q10'),S('q12'),[33,34,40,45],.30,480,1.);choir(S('q11'),S('q12')-.2,[45,46,52],.18)
piano(S('q12'),60,.2);piano(P('q12','hand'),64,.2);coin(P('q12','one'),.4);[mbox(P('q12','one')+.15+i*.16,m,.12) for i,m in enumerate((81,84,88))];hush(S('q13')-.3,S('q13')-.05,.1);boom(E('q13')-.1,.7);waltz(S('q14'),D-.4,.42,.12,0);pad(S('q14'),D-.3,[33,45,52,57],.26,800,.8);shopbell(E('q14')+.9,.3);lock(E('q14')+2.2,.6)
# small air on every cut
for a,z in[(x[1],x[2]) for x in json.load(open(f'sh_{M}.json'))][1:]:whoosh(a,.16,.030)
# ==================== voices + mix
sil=np.convolve(sil,np.ones(1900)/1900,'same')
def ir(l,k,lo):
    o=[]
    for c in(0,1):x=F(rng.normal(size=int(l*SR))*np.exp(-T(l)*k),lo,'low');x[:int(.012*SR)]=0;o.append(x/np.sqrt((x**2).sum()))
    return o
def rev(x,l,k,lo,w):h=ir(l,k,lo);return x+w*np.stack([fftconvolve(x[:,c],h[c])[:N] for c in(0,1)],1)
fx*=sil[:,None];mus*=sil[:,None];mus=rev(mus,1.8,2.8,4600,.30);fx=rev(fx,1.3,4.2,5000,.16)
a=np.abs(mus).max(1)>1e-3;mus*=.066/np.sqrt((mus[a]**2).mean())
vo=np.zeros((N,2));VG=dict(L=1.,G=1.,Y=1.,M=.9,C=1.08,B=1.1,P=1.,N=1.)
for l in L:
    x,sr=sf.read(f"v/{l['i']}.wav");x=x if x.ndim==1 else x.mean(1);x=resample_poly(x,SR,sr) if sr!=SR else x
    x=F(x,75,'high');a=np.abs(x)>.03*np.abs(x).max();x=x/np.sqrt((x[a]**2).mean())*.13*VG[l['w']];x=np.tanh(x*2.2)/2.2*1.05
    y=np.zeros((len(x)+int(1.6*SR),2));y[:len(x)]=x[:,None]
    if l['w']!='L':k=(1.5,3.2,3800,.24) if l['w']=='C' else(.8,6,4600,.09);h=ir(*k[:3]);y+=k[3]*np.stack([fftconvolve(y[:,c],h[c])[:len(y)] for c in(0,1)],1)
    j=int(l['s']*SR);n=min(len(y),N-j);vo[j:j+n]+=y[:n]
m=vo.mean(1);sm=lambda x,n:np.convolve(x,np.ones(n)/n,'same')
cs=np.cumsum(np.r_[0,m**2]);e=np.sqrt(np.maximum(0,(cs[4800:]-cs[:-4800]))/4800);e=np.r_[np.zeros(2400),e,np.zeros(N)][:N]
def smf(x,n):c=np.cumsum(np.r_[np.full(n,x[0]),x,np.full(n,x[-1])]);y=(c[n:]-c[:-n])/n;return y[n//2:n//2+len(x)]
dm=smf(1-.58*np.clip(e/.05,0,1),9600)[:,None];df=smf(1-.60*np.clip(e/.05,0,1),7200)[:,None]
bed=mus*dm+np.tanh(fx*df*.62);mix=(vo+bed)[:int(D*SR)];mix[-int(.5*SR):]*=np.linspace(1,0,int(.5*SR))[:,None]
bp=lambda x:F(x,[300,4000],'band');vb,bb=bp(m),bp(bed.mean(1));rt=[(20*np.log10(np.sqrt((vb[int(l['s']*SR):int(l['e']*SR)]**2).mean())/np.sqrt((bb[int(l['s']*SR):int(l['e']*SR)]**2).mean()+1e-12)),l['i']) for l in L]
print('voice over bed min',[(round(a,1),b) for a,b in sorted(rt)[:12]],'median',np.median([r[0] for r in rt]));print('peak',np.abs(mix).max(),'nan',np.isnan(mix).any())
r=np.abs(bed[:int(D*SR)]).max(1);q=r[:len(r)//SR*SR].reshape(-1,SR).max(1);print('silent seconds (no bed)',np.where(q<.002)[0][:40])
sf.write(f'raw{M}.wav',mix.astype(np.float32),SR,subtype='FLOAT')
o=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i',f'raw{M}.wav','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr;g=-14.2-float(re.findall(r'I:\s+(-[\d.]+) LUFS',o)[-1])
subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-i',f'raw{M}.wav','-af','volume=%.2fdB,aresample=192000,alimiter=limit=0.82:attack=3:release=90:level=0,aresample=48000'%g,'-c:a','pcm_s16le',f'mix{M}.wav'],check=True);print('gain',g)
