# shared sounds of the toy-turns-real films
from snd import *
def scene(name,steps,toy,real_from):
    X=Mix(name);S,E,wd,add,MU,FX=X.S,X.E,X.wd,X.add,X.MU,X.FX;D=X.D;rng=np.random.default_rng(5);X.voice()
    def pad(ms,t0,t1,g,muf=700):
        q=q_(t1-t0);x=0
        for m in ms:
            for d in(-.05,.05):x=x+2*((hz(m+d)*q+rng.random())%1)-1
        add(MU,lp(x,muf)/len(ms)*np.minimum(1,q/.6)*np.minimum(1,(q[-1]-q)/.5),t0,g)
    def toybox(t0,t1,g=1,bpm=126,lines=((72,76,79,76),(74,77,81,77),(72,76,79,84),(71,74,79,74))):   # happy music box, the toy world
        b=60/bpm/2;t=t0;n=0
        while t<t1-.05:
            c=lines[(n//8)%4];add(MU,bell(c[n%4],.7),t,.13*g,(-.25,.25)[n%2]);n%4==0 and add(MU,pluck(c[0]-24,.6,.5,4),t,.5*g);n%4==2 and add(MU,pluck(c[1]-12,.4,.6,7),t,.18*g);t+=b;n+=1
    def wipe(t):add(FX,whoosh(.55,int(t*10),300,3800),t-.32,.34);add(FX,boom(62,.7),t-.03,.30)
    def stepb(i,m):add(MU,bell(m,1.4),S(i),.16);add(MU,bell(m+7,1.4),S(i)+.09,.10)
    for i,(l,m) in enumerate(steps):stepb(l,m);wipe(S(l))
    def riser(a,b,g=.22):n=int((b-a)*SR);add(FX,hp(rng.standard_normal(n),1800)*np.linspace(0,1,n)**2.5,a,g)
    def wind(a,b,g,lo=250,hi=1500,sp=.35):
        q=q_(b-a);add(FX,nz(b-a,lo,hi,int(a*11)+3)*(.62+.38*np.sin(2*pi*sp*q+a))*np.minimum(1,q/.35)*np.minimum(1,(q[-1]-q)/.35),a,g)
    X.pad,X.toybox,X.wipe,X.riser,X.wind,X.rng=pad,toybox,wipe,riser,wind,rng
    return X
