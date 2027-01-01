# little bands and sounds shared by the four "in this town" films
from snd import *
import builtins
def setup(film,seed=8):
    X=Mix(film);g=dict(X=X,S=X.S,E=X.E,wd=X.wd,D=X.D);X.voice();return X
class Kit:
    def __init__(k,X,seed=8):
        k.X=X;k.r=np.random.default_rng(seed)
    def mu(k,x,t,g=1,p=0):k.X.add(k.X.MU,x,t,g,p)
    def fx(k,x,t,g=1,p=0):k.X.add(k.X.FX,x,t,g,p)
    def band(k,t0,t1,C,L,B,bpm=112,g=1,lead='bell',tr=0,hat=1):
        b=60/bpm;t=t0;n=0
        while t<t1-.06:
            c=C[(n//4)%len(C)];k.mu(pluck(B[(n//4)%len(B)]+(7 if n%4==2 else 0)+tr,.7,.4,3.5),t,.5*g) if n%2==0 else None
            for j,m in enumerate(c):k.mu(pluck(m+tr,.35,.6,7),t+b*.5,.11*g,(-.35,0,.35)[j%3])
            if hat:k.mu(hp(k.r.standard_normal(2600),7000)*np.exp(-q_(2600/SR)[:2600]*70),t+b*.5,.07*g,.25)
            m=L[n%len(L)]
            if m:k.mu(bell(m+tr,.9) if lead=='bell' else clar(m+tr,b*.85),t,(.085 if lead=='bell' else .075)*g,-.15)
            t+=b;n+=1
    def pad(k,t0,t1,ms,g=.06):
        q=q_(t1-t0);e=np.minimum(1,q/.5)*np.minimum(1,(q[-1]-q)/.4)
        for i,m in enumerate(ms):k.mu(lp(sum(np.sin(2*pi*hz(m)*(1+d)*q) for d in(-.002,.002)),1800)*e,t0,g,(-.4,.4)[i%2])
    def slide(k,a,b,d,t,g=.05):n=int(d*SR);k.fx(np.sin(2*pi*np.cumsum(np.linspace(a,b,n))/SR)*bump(n),t,g)
    def steps(k,a,b,d,g=.3):[k.fx(knock(int(x*9)%70,900),x,g,k.r.uniform(-.2,.2)) for x in np.arange(a,b,d)]
    def arp(k,ms,t,d=.08,g=.1,s=1.4):[k.mu(bell(m,s),t+i*d,g) for i,m in enumerate(ms)]
    def low(k,ms,t,d=.13,g=.11,last=.7):[k.mu(clar(m,d*1.2 if i<len(ms)-1 else last),t+i*d,g) for i,m in enumerate(ms)]
    def cash(k,t,g=.16):k.fx(coin(),t,g);k.fx(bell(91,.5),t+.05,g*.5);k.fx(nz(.12,2500,9000,int(t*9))*bump(int(.12*SR)),t-.05,g*1.3)
    def shrink(k,t,g=.16):n=int(.3*SR);k.fx(np.sin(2*pi*np.cumsum(np.linspace(900,230,n))/SR)*np.exp(-q_(.3)*5),t,g);k.fx(pop(300),t+.2,.4)
    def grow(k,t,g=.14):n=int(.28*SR);k.fx(np.sin(2*pi*np.cumsum(np.linspace(300,1000,n))/SR)*np.exp(-q_(.28)*4),t,g);k.fx(pop(620),t+.16,.35)
    def crash(k,t,g=1):k.fx(boom(46,1.3),t,g);k.fx(nz(.7,80,1800,int(t*7))*np.exp(-q_(.7)*6),t,g*.7);[k.fx(knock(30+i,1200),t+.1+i*.07+.03*k.r.random(),.35*g,k.r.uniform(-.5,.5)) for i in range(7)]
    def fall(k,t0,t1,g=.09):n=int((t1-t0)*SR);k.fx(np.sin(2*pi*np.cumsum(np.linspace(1500,350,n))/SR)*np.linspace(.2,1,n),t0,g)
    def wind(k,t0,t1,g=.1,f=700):q=q_(t1-t0);k.fx(nz(t1-t0,120,f,int(t0*9))*(.6+.4*np.sin(2*pi*.35*q))*np.minimum(1,q/.4)*np.minimum(1,(q[-1]-q)/.4),t0,g)
    def breath(k,t,g=.5,d=.8,f=1):n=int(d*SR);k.fx(nz(d,250*f,1700*f,int(t*5))*bump(n)**1.3,t,g);k.fx(nz(d,90*f,420*f,int(t*5)+1)*bump(n)**1.3,t,g*.8)
    def heart(k,t0,t1,d=.85,g=.5):
        for x in np.arange(t0,t1,d):k.fx(boom(52,.3),x,g);k.fx(boom(46,.28),x+.18,g*.7)
    def rumble(k,t0,t1,g=.5):q=q_(t1-t0);k.fx(nz(t1-t0,30,130,int(t0*3))*np.minimum(1,q/.15)*np.minimum(1,(q[-1]-q)/.4),t0,g)
    def tk(k,t0,t1,d=.5,g=.2):[k.fx(tick(1900 if i%2 else 1500,70),x,g) for i,x in enumerate(np.arange(t0,t1,d))]
    def fire(k,t0,t1,g=.18):
        q=q_(t1-t0);k.fx(nz(t1-t0,100,900,3)*np.minimum(1,q/.2)*np.minimum(1,(q[-1]-q)/.2),t0,g);[k.fx(tick(k.r.uniform(1500,4000),200),x,.2) for x in np.arange(t0,t1,.11)+k.r.random(len(np.arange(t0,t1,.11)))*.08]
    def jingle(k,t0,t1,g=.05):
        for i,x in enumerate(np.arange(t0,t1,.17)):[k.fx(bell(m,.3),x,g*(1 if i%2 else .6),.3) for m in(98,101,105)]
