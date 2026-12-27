from snd import *
X=Mix('lift');S,E,wd,add,MU,FX=X.S,X.E,X.wd,X.add,X.MU,X.FX;D=X.D;rng=np.random.default_rng(2)
def room(d,f,g):h=ir(d,f,11);return lambda a:np.r_[a,np.zeros(int(.45*SR))]+g*fftconvolve(np.r_[a,np.zeros(int(.45*SR))],h)[:len(a)+int(.45*SR)]
X.voice({'N':room(.45,3500,.20),'H':lambda a:room(1.0,2600,.42)(a+.35*np.interp(np.arange(len(a))*.94,np.arange(len(a)),a)),'W':room(.8,3000,.30)})
t=np.arange(X.N)/SR
def env(p,v):return np.interp(t,p,v)
st5=wd(7,'stops');op=S(13)-.35;cl2=S(19)-.4;rl=wd(19,'floor')-.15;mo=S(21)-.3;la=S(24)-.55
# the machine : hum + rails, only while it moves
hum=sum(np.sin(2*pi*f*t+.4*np.sin(2*pi*.7*t))*a for f,a in((48,.5),(96,.32),(144,.14),(193,.06)))+.5*lp(rng.standard_normal(X.N),220)
mv=env([0,.4,S(1)-.2,S(3),S(4),S(5)-.3,S(5),st5-.25,st5+.1,E(10)-.1,S(11)-.1,op-.25,op,cl2+1.4,cl2+1.7,rl-.3,rl,rl+.1,D],[.05,.08,.08,.08,.10,.14,.26,.28,.03,.03,.28,.36,.02,.02,.3,.3,.04,0,0])
add(MU,hum*mv,0,.62)
x=S(5)
while x<rl:
    if (x<st5-.2) or (S(11)-.1<x<op-.2) or (cl2+1.6<x<rl-.3):add(FX,knock(int(x*7),420),x,.42,(-.3,.3)[int(x*2)%2])
    x+=.62
# dread : low slow chord, rises until the doors
dr=sum(np.sin(2*pi*f*t*(1+.0006*np.sin(t*.9+k))+k)*a for k,(f,a) in enumerate(((55,.5),(82.4,.3),(110,.16),(116.5,.13),(164.8,.06))))
add(MU,dr*env([0,S(1),S(3),S(6),S(8),S(11),op,op+.3,S(14)-.2,S(16),S(18)-.6,cl2+1.2,rl-.2,rl+.3,mo-.3,mo,la,la+1.5,D],[.03,.06,.11,.12,.16,.16,.24,.06,.10,.15,.19,.20,.15,.02,.02,0,0,.17,.20]),0,.50)
hi=sum(np.sin(2*pi*f*t+3*np.sin(2*pi*.13*t+k)) for k,f in enumerate((932,988,1047)))
add(MU,hi*env([0,S(13),S(14)-.1,wd(14,'me'),S(16),S(18)-.7,wd(18,'smiling'),cl2+1.5,cl2+1.7,la,D],[0,0,0,.012,.015,.018,.028,.028,0,0,0]),0,.55);add(MU,hi*env([0,la+.3,D],[0,0,.018]),0,.5)
def ding(tt,g=.22,m=76):[add(FX,bell(x,2.2),tt+o,g) for x,o in((m,0),(m-4,.32))]
def one(tt,g=.10,m=84):add(FX,bell(m,1.0),tt,g)
def door(tt,d=.9,g=.30):add(FX,nz(d,150,1100,int(tt*7))*bump(int(d*SR))**.5,tt,g);add(FX,knock(int(tt),500),tt+d-.06,1.0)
def click(tt,g=.5):add(FX,knock(3,2600)[:1800],tt,g)
def hbm(f,d):b=boom(f,d);return b+.45*boom(f*2,d)+.22*boom(f*3.02,d)
def hit(tt,g=.6,f=46):add(FX,hbm(f,1.5),tt,g*.36)
for i in range(7):click(.35+i*.27,.35);one(.35+i*.27,.035,72+[0,2,4,5,7,9,11][i])
hit(wd(1,'eight')-.02,.7);add(FX,whoosh(.8,2,150,900),wd(1,'eight')-.8,.35)
add(FX,nz(E(2)-S(2)+.5,200,700,5)*(.6+.4*np.sin(q_(E(2)-S(2)+.5)*1.6)),S(2)-.3,.10)
click(wd(3,'already')-.05,.9);one(wd(3,'already')-.02,.16,59);hit(wd(3,'already')-.03,.55,41)
for a in(wd(4,'alone')-.02,):hit(a,.4,50)
for i,w in((5,'three'),(5,'four'),(11,'six'),(11,'seven')):one(wd(i,w)-.05,.15,84)
for a in(wd(6,'press')+.05,wd(6,'seven',1)-.15,wd(6,'not')-.05,wd(6,'not')+.28,wd(6,'light')+.1):click(a,.7)
one(st5-.35,.15,84);ding(st5-.12,.16);door(st5-.02,.85)
for i in range(3):add(FX,knock(30+i,380),S(8)-.1+i*.55,.5)
hit(wd(8,'button')-.1,.4,44)
door(S(10)+.0,1.25);
# it does not stop
for i in range(14):add(FX,knock(50+i,650),S(12)-.05+i*.135,.35+.03*i,rng.uniform(-.5,.5))
q=q_(1.5);add(FX,flt(np.sign(np.sin(2*pi*(190*q+70*q*q))),500,2600)*bump(len(q)),S(12)+.3,.045);one(wd(12,'not')-.03,.10,90)
hit(op+.05,.75,40);ding(op+.02,.15,71);door(op+.12,1.0,.35)
hit(wd(14,'me')-.04,.95,38);add(FX,stab((56,57,62,63),1.6),wd(14,'me')-.04,.10);add(FX,whoosh(.35,9,300,3000),wd(14,'me')-.35,.35)
def beat(a,b,p,g):
    x=a
    while x<b:add(FX,hbm(56,.4),x,g*.30);add(FX,hbm(50,.4),x+.2,g*.21);x+=p
beat(S(15)-.2,S(17)-.4,1.05,.45);beat(S(17)-.3,S(18)-.7,.82,.6);beat(S(18)-.65,wd(18,'smiling')-.3,.7,.7);beat(E(18)+.3,cl2+1.3,.55,.7)
hit(wd(18,'smiling')-.14,1.0,36);add(FX,stab((50,51,57,58),1.4),wd(18,'smiling')-.14,.09)
for i in range(5):add(FX,flt(rng.standard_normal(2400),2500,8000)*np.exp(-np.arange(2400)/500),E(18)+.28+i*.13,.16)
for i in range(6):add(FX,knock(70+i,500),S(19)-.5+i*.27,.55+.06*i)
door(cl2+.1,1.25,.35);one(wd(19,'down')-.05,.12,76);ding(rl-.1,.17);door(rl+.08,.8)
i=0;x=S(20)-.2
while x<wd(20,'and')-.1:add(FX,knock(80+i,800),x,.8,(-.2,.2)[i%2]);x+=.24;i+=1
click(wd(20,'lock')-.03,1.3);add(FX,knock(5,1800),wd(20,'lock')+.05,1.2);add(FX,knock(6,300),wd(20,'and')-.1,1.3)
# morning : music box and birds, then it turns wrong
b=60/88;x=mo+.1;n=0;ml=[72,76,79,76,77,81,79,76,74,77,76,72,71,74,72,72]
while x<la+.7:
    k=max(0,(x-la)/.7);add(MU,bell(ml[n%16]+12-k*1.6,1.6),x,.17*(1-.4*k),.2);
    if n%4==0:add(MU,pluck([48,53,55,48][(n//4)%4],2.2,.2),x,.42)
    x+=b*(1+.5*k);n+=1
for i in range(9):
    a=mo+.2+rng.uniform(0,la-mo-.6);q=q_(.13);[add(FX,np.sin(2*pi*(3300*q+500*np.sin(2*pi*16*q)/50+3000*q*q*(1 if i%2 else -1)))*bump(len(q)),a+.16*j,.035,rng.uniform(-.8,.8)) for j in range(2)]
hit(wd(24,"didn't")-.3,.8,40);add(FX,whoosh(1.0,40,120,700),wd(24,"didn't")-1.2,.35)
hit(S(25)-.45,.6,42);beat(S(25)-.1,D-.4,.9,.5);one(wd(25,'stay')-.03,.12,79);one(wd(25,'run')-.03,.12,73);ding(D-.75,.13,71)
X.out(float(sys.argv[1]),mg=.55,fg=.60,rev=(2.2,3000,.25),dk=.5)
