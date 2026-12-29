# sound for The Last Dragon: orchestra, dragon, fire, crowd
from snd import *
rng=np.random.default_rng(5)
class DM(Mix):
    def __init__(s,f):super().__init__(f);s.voice()
    def fx(s,x,t,g=1,p=0):s.add(s.FX,x,t,g,p)
    def mu(s,x,t,g=1,p=0):s.add(s.MU,x,t,g,p)
def env(q,d,a=.05,r=.1):return np.minimum(1,q/a)*np.minimum(1,np.maximum(0,(d-q)/r))
def drum(f=70,d=.5,k=6):q=q_(d);return (np.sin(2*pi*(f*q+f*.8*(1-np.exp(-q*30))/30))*np.exp(-q*k)+.25*lp(rng.standard_normal(len(q)),900)*np.exp(-q*40))*np.minimum(1,q/.002)
def strs(m,d,br=2600,a=.12,r=.2):
    q=q_(d);y=0
    for c in(-.07,.0,.06):
        f=hz(m+c)*(1+.004*np.sin(2*pi*5.1*q+c*50));p=2*pi*np.cumsum(f)/SR;y=y+sum(np.sin(h*p+h)/h for h in range(1,9))
    return lp(y,br)*env(q,d,a,r)/3
def brass(m,d):q=q_(d);p=2*pi*hz(m)*q;return lp(sum(np.sin(h*p)/h**.8 for h in range(1,11)),1800)*env(q,d,.03,.1)*(.6+.4*np.exp(-q*5))/2
def flute(m,d):q=q_(d);f=hz(m)*(1+.006*np.sin(2*pi*5*q)*np.minimum(1,q/.3));p=2*pi*np.cumsum(f)/SR;return (np.sin(p)+.25*np.sin(2*p)+.05*flt(rng.standard_normal(len(q)),1500,6000))*env(q,d,.06,.12)
def choir(m,d):
    q=q_(d);y=0
    for c in(-.1,-.03,.05,.11):p=2*pi*np.cumsum(hz(m+c)*(1+.005*np.sin(2*pi*4.6*q+c*60)))/SR;y=y+sum(np.sin(h*p+c*9)/h for h in range(1,12))
    return (flt(y,500,900)*1.2+.6*flt(y,900,1300)+.3*lp(y,400))*env(q,d,.3,.4)/4
def harp(m,s=1.8):return pluck(m,s,.55,1.8)
def piano(m,s=1.8):q=q_(s);f=hz(m);return sum(np.sin(2*pi*f*h*(1+.0004*h*h)*q)*np.exp(-q*(1.6+h*.9))/h**1.4 for h in range(1,7))*np.minimum(1,q/.004)
def fire(d,s=1):
    r=np.random.default_rng(s);n=int(d*SR);y=.35*lp(r.standard_normal(n),700)*(1+.5*lp(r.standard_normal(n),6)*30);k=np.zeros(n);i=r.integers(0,n,int(d*22));k[i]=r.uniform(.2,1,len(i))*r.choice([-1,1],len(i));y+=3.2*flt(np.convolve(k,np.exp(-np.arange(300)/50))[:n],900,7000);q=q_(d)[:n];return y*env(q,d,.15,.3)
def flame(d,s=1):q=q_(d);return (lp(np.random.default_rng(s).standard_normal(len(q)),1400)*1.5+.4*flt(np.random.default_rng(s+1).standard_normal(len(q)),1500,6000))*env(q,d,.12,.25)*(1+.3*np.sin(2*pi*17*q))
def roar(d=1.6,f=78,s=1,br=2600):  # deep rough throat + breath
    q=q_(d);r=np.random.default_rng(s);u=q/d;j=lp(r.standard_normal(len(q)),40);j/=abs(j).max();f0=f*(1+.55*np.sin(pi*np.minimum(1,u*1.15))**.8-.25*u)*(1+.10*j);p=2*pi*np.cumsum(f0)/SR
    y=np.tanh(2.2*(np.sin(p)+.6*np.sin(2*p+1)+.5*np.sin(3*p)+.35*np.sin(5*p)))*(.65+.35*np.sin(p/3+1.1))*(1+.5*np.sin(2*pi*31*q));n=r.standard_normal(len(q));y=.8*flt(y,90,900)+.9*flt(y,900,br)+.5*flt(n,400,3400)*(.4+.6*np.abs(np.sin(p/2)));return np.tanh(y*1.4)*env(q,d,.07,.45)
def growl(d=1.2,s=3):return lp(roar(d,46,s,1200),900)
def chirp(k=1,up=1):q=q_(.32);u=q/.32;f=(520+420*np.sin(pi*u*.9)*up)*k*(1+.05*np.sin(2*pi*38*q));p=2*pi*np.cumsum(f)/SR;return (np.sin(p)+.4*np.sin(2*p)+.2*np.sin(3*p))*np.sin(pi*u)**1.2
def purr(d):q=q_(d);return lp(np.maximum(0,np.sin(2*pi*24*q))**3*np.random.default_rng(2).standard_normal(len(q)),700)*env(q,d,.2,.3)*(.7+.3*np.sin(2*pi*.8*q))
def sneeze():a=chirp(1.1);b=nz(.28,1200,8000,4)*np.exp(-q_(.28)*16);c=chirp(1.6,-.6)*.5;y=np.zeros(int(.75*SR));y[:len(a)]+=.5*a;i=int(.34*SR);y[i:i+len(b)]+=b*1.3;y[i:i+len(c)]+=c;return y
def whine(d=.9,k=1):q=q_(d);u=q/d;f=(430-150*u)*k*(1+.03*np.sin(2*pi*6*q));p=2*pi*np.cumsum(f)/SR;return (np.sin(p)+.5*np.sin(2*p)+.25*np.sin(3*p))*np.sin(pi*u)**.8
def crack(s=1,g=6):
    r=np.random.default_rng(s);y=np.zeros(int(.5*SR))
    for i in range(g):a=int(r.uniform(0,.22)*SR);n=hp(r.standard_normal(2400),900)*np.exp(-np.arange(2400)/200)*r.uniform(.4,1);y[a:a+2400]+=n
    return y
def wood(s=1):r=np.random.default_rng(s);y=crack(s,9)*.7;y=y+lp(r.standard_normal(len(y)),420)*np.exp(-q_(.5)*12)*2.2;return y
def wing(d=.5,s=1):return nz(d,120,900,s)*bump(int(d*SR))**1.5*1.6
def steel(d=1.1,f=2100):q=q_(d);return sum(np.sin(2*pi*f*k*q)*np.exp(-q*(4+k*2)) for k in(1,1.52,2.31,3.1))/3+.5*nz(d,3000,9000,3)*np.exp(-q*30)
def draw():return nz(.5,2500,9000,6)*np.linspace(0,1,int(.5*SR))**1.5+np.pad(steel(.4,2600)*.0,(0,int(.5*SR)-int(.4*SR)))
def chain(d,s=1):
    r=np.random.default_rng(s);y=np.zeros(int(d*SR)+9000)
    for i in range(int(d*13)):a=int(r.uniform(0,d)*SR);n=steel(.16,r.uniform(1500,3400))*r.uniform(.2,1);y[a:a+len(n)]+=n
    return y
def crowd(d,s=3,ang=0):q=q_(d);y=nz(d,350 if ang else 500,1900 if ang else 2600,s);v=sum(np.sin(2*pi*f*q+f)*(.5+.5*np.sin(2*pi*r*q+f)) for f,r in((210,3.1),(262,2.7),(330,3.7),(180,2.2)));return (y*(.7+.3*np.sin(2*pi*(3.2 if ang else .8)*q))+.10*v)*env(q,d,.25,.5)
def wind(d,s=1):q=q_(d);n=np.random.default_rng(s).standard_normal(len(q));return (flt(n,200,700)*(.6+.4*np.sin(2*pi*.35*q+s))+.5*flt(n,700,1500)*(.5+.5*np.sin(2*pi*.23*q)))*env(q,d,.4,.5)
def fall(d,s=1):q=q_(d);n=np.random.default_rng(s).standard_normal(len(q));return (lp(n,900)+.35*flt(n,1500,7000))*env(q,d,.2,.3)
def rain(d,s=1):q=q_(d);return .7*nz(d,2500,9000,s)*env(q,d,.2,.3)
def steps(d,b=.33,s=1):
    y=np.zeros(int(d*SR)+9000);i=0;t=0
    while t<d:k=knock(s+i,900)*.8;a=int(t*SR);y[a:a+len(k)]+=k;t+=b;i+=1
    return y
def march(d,b=.45):
    y=np.zeros(int(d*SR)+9000);i=0;t=0
    while t<d:k=knock(i,500)+.4*np.pad(crack(i,3)[:4000],(0,1000));a=int(t*SR);y[a:a+5000]+=k;t+=b;i+=1
    return y
def riser(d):q=q_(d);return nz(d,300,3000,2)*(q/d)**2.4
# ---- music
def Hit(X,t,g=1,m=38):X.fx(boom(46,1.7),t,.9*g);X.fx(brass(m,1.0),t,.22*g);X.fx(brass(m+7,1.0),t,.18*g);X.fx(nz(.9,2000,8000,8)*np.exp(-q_(.9)*5),t,.15*g)
def low(X,t0,t1,m=38,g=1):d=t1-t0;X.mu(strs(m,d,700,.4,.4),t0,.32*g);X.mu(strs(m+7,d,700,.4,.4),t0,.16*g)
def tense(X,t0,t1,m=50,g=1,b=.30):
    low(X,t0,t1,m-12,g);t=t0;n=0;P=[0,0,1,0,3,0,1,0]
    while t<t1-.05:X.mu(strs(m+P[n%8],min(.2,t1-t),2600,.01,.08),t,.24*g,(-.2,.2)[n%2]);(n%8==0) and X.mu(drum(56,.7,4),t,.6*g);(n%8==5) and X.mu(drum(70,.4,7),t,.35*g);t+=b;n+=1
# Ember's tune (D major / B minor): used soft, sad and big
TUNE=[(74,1.5),(78,.5),(76,1),(73,1),(74,1.5),(69,.5),(71,2),(74,1.5),(78,.5),(81,1),(79,1),(78,1.5),(76,.5),(74,2)]
CH=[(50,57,62,66),(45,57,61,64),(47,54,59,62),(43,55,59,62),(50,57,62,66),(43,55,59,62),(45,57,61,64),(50,57,62,66)]
def tune(X,t0,t1,b=.55,g=1,lead=flute,tr=0,pad=1,arp=1,k0=0,dr=0,lo=0):
    t=t0;c=k0
    while t<t1-.05:
        ch=CH[c%8];d=min(2*b,t1-t)
        for m in ch[1:]:pad and X.mu(strs(m+tr,d+.12,1700,.18,.18),t,.12*g*pad)
        X.mu(strs(ch[0]+tr-(12 if lo else 0),d+.1,800,.1,.15),t,.26*g)
        if arp:
            for i in range(4):
                if t+i*b/2<t1-.08:X.mu(harp(ch[(1,2,3,2)[i]]+tr+12),t+i*b/2,.17*g*arp,(-.35,.35)[i%2])
        if dr:X.mu(drum(56,.7,4),t,.75*g*dr);X.mu(drum(74,.4,8),t+b,.4*g*dr);X.mu(drum(74,.3,9),t+1.5*b,.28*g*dr)
        t+=2*b;c+=1
    t=t0;i=0;pos=0
    st=k0*2;acc=0
    while acc<st%16:acc+=TUNE[i%14][1];i+=1
    t+=(acc-st%16)*b
    while t<t1-.1:
        m,l=TUNE[i%14];d=min(l*b,t1-t);X.mu(lead(m+tr,d+(.05 if lead is not piano else 1.2)),t,(.13 if lead is flute else .2 if lead is piano else .13)*g,.08);t+=l*b;i+=1
def sad(X,t0,t1,g=1,b=.62,k0=0):
    C_=[(47,54,62,66),(43,55,62,67),(38,54,62,69),(45,57,61,69)];L=[78,78,76,74,73,74,71,69];t=t0;n=k0
    while t<t1-.05:
        c=C_[(n//2)%4];d=min(4*b,t1-t) if n%2==0 else 0
        if d:[X.mu(strs(m,d+.15,1500,.25,.25),t,.15*g) for m in c]
        X.mu(piano(L[n%8],1.8),t,.24*g,.1);[X.mu(piano(c[1+(i+n)%3],1.4),t+i*b/1,.10*g,-.2) for i in(0,1) if t+i*b<t1-.1];t+=2*b;n+=1
