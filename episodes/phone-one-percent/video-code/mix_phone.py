from snd import *
X=Mix('phone');S,E,wd,add,MU,FX=X.S,X.E,X.wd,X.add,X.MU,X.FX;D=X.D;rng=np.random.default_rng(9)
small=lambda a:(lambda b:b*rms(a)/rms(b))(np.tanh(2.2*(flt(a,380,5200)/rms(a)*.3))+.35*a/rms(a)*.3)
X.voice(dict(P=small,S=small))
# ---- home: small jazzy bass and finger clicks
def home(t0,t1,g=1,bpm=126):
    b=60/bpm;t=t0;n=0;B=[40,47,45,47,43,50,47,46]
    while t<t1-.04:
        if n%2==0:add(MU,pluck(B[(n//2)%8],.6,.25,4),t,.5*g)
        if n%4==2:add(MU,nz(.05,1500,6000,n)*bump(int(.05*SR)),t,.34*g,.2)
        add(MU,hp(rng.standard_normal(1400),7000)*np.exp(-np.arange(1400)/260),t+(b/2*.16 if n%2 else 0),(.05,.03)[n%2]*g,-.3)
        if n%16 in(6,7,11,14):add(MU,pluck({6:67,7:70,11:71,14:74}[n%16],.5,.6,5),t,.17*g,.25)
        t+=b/2;n+=1
# ---- theatre: slow organ-like strings and one sad violin
def vio(m,d,v=1):
    q=q_(d);f=hz(m)*(1+.007*np.sin(2*pi*5.6*q)*np.minimum(1,q/.25));p=2*pi*np.cumsum(f)/SR;return lp(sum(np.sin(h*p)/h for h in range(1,9)),3200)*np.minimum(1,q/.09)*np.minimum(1,(d-q)/.12)*v
def pad(ms,d):
    q=q_(d);y=sum(np.sin(2*pi*hz(m)*q)+.5*np.sin(2*pi*hz(m)*1.004*q)+.3*np.sin(4*pi*hz(m)*q) for m in ms)/len(ms);return y*np.minimum(1,q/.12)*np.minimum(1,(d-q)/.15)
def drama(t0,t1,ms=((45,57,60,64),(41,57,60,65)),mel=((0,76),(1,72),(1.7,71),(2.4,69),(3.4,68),(4.2,69)),g=1):
    d=t1-t0;h=d/len(ms)
    for i,c in enumerate(ms):add(MU,pad(c,h+.1),t0+i*h,.24*g)
    M=[(a,m) for a,m in mel if a<d-.25]
    for i,(a,m) in enumerate(M):add(MU,vio(m,(M[i+1][0] if i+1<len(M) else d)-a+.05),t0+a,.10*g,.2)
def harp(t,ms,g=.12,dt=.05):[add(FX,pluck(m,1.4,.7,2),t+i*dt,g,-.4+.8*i/len(ms)) for i,m in enumerate(ms)]
def curt(t):add(FX,whoosh(.4,int(t*10),200,1800),t-.3,.4);add(FX,boom(70,.5),t-.02,.35)      # to the theatre
def cut(t):add(FX,knock(int(t*7),900),t-.02,.55);add(FX,nz(.12,500,4000,int(t))*bump(int(.12*SR)),t-.06,.18)  # back home
def low(t,g=.12):[add(FX,np.sin(2*pi*880*q_(.09))*bump(int(.09*SR)),t+o,g) for o in(0,.14)]
a1=S(1)-.2;a2=S(2)-.15;a3=S(3)-.15;a4=S(4)-.15;a5=S(5)-.15;a6=S(6)-.2;a7=S(7)-.15;off=wd(7,'off');a9=S(9)-.2;a10=S(10)-.2;a11=S(11)-.2;no=wd(11,'and')-.1;a12=S(12)-.35;a13=S(13)-.18;IN=39.42;a14=S(14)-.3
home(.02,a1);home(a2,a3);home(a4,wd(4,'you',1)-.12);home(a5,a6,1.1,158);home(a9,a10);home(a11,no)
drama(a1,a2);drama(a3,a4,((45,57,60,64),(40,56,59,64)),((0,69),(.6,72),(1.2,76),(2.0,75),(2.6,76)));drama(a12,a13,((45,57,60,64),(38,57,62,65),(40,56,59,64)),((.1,76),(1.1,77),(1.8,76),(2.6,74),(3.3,72),(4.1,71),(4.8,68)),1.1);drama(a10,a11,((48,60,63,67),),((0,79),(.7,75),(1.2,74)),.8)
for t in(a1,a3,a10,a12):curt(t)
for t in(a2,a4,a7,a11,a13):cut(t)
low(.3,.15);low(wd(0,'one')+.45,.15);add(FX,stab((45,51,57),.7),wd(0,'and')-.08,.14)
for i in range(4):add(FX,whoosh(.4,60+i,600,3500),a1+.75+i*.22,.14,(-.5,.5)[i%2]);add(FX,pop(260),a1+1.2+i*.22,.10,(-.5,.5)[i%2])
c=wd(3,'i')-.12;add(FX,nz(a4-c,300,1400,5)*np.minimum(1,q_(a4-c)/.2)[:int((a4-c)*SR)]*(.6+.4*np.sin(2*pi*.9*q_(a4-c))),c,.12)
for i in range(int((a4-c)/.055)):add(FX,tick(2300+300*(i%2),160),c+i*.055,.055)
h=wd(4,'you',1)-.12
for i,m in enumerate((60,64,67,72,67,64)):add(MU,pluck(m,.7,.9,4),h+i*.17,.22,.2)        # holiday ukulele
[add(MU,pluck(m,.9,.3,3),h+o,.35) for m,o in((48,0),(43,.5))]
nn=wd(5,'no')-.1
for i in range(9):add(FX,knock(80+i,700),a5+.02+i*(nn-a5)/9,.35,(-.2,.2)[i%2])
for i in range(4):add(FX,knock(90+i,1800),nn+.03+i*.05,.8,-.5+.33*i)
[add(FX,clar(m,.22),nn+.35+i*.2,.10) for i,m in enumerate((58,57,56))]
for i,m in enumerate((72,76,79,84,88,91,96)):add(MU,bell(m,1.8),a6+i*.07,.10,-.4+.13*i)
add(MU,pad((60,67,72,76),a7-a6),a6,.3);add(MU,pad((60,63,67),off-a7),a7,.10)
add(FX,tick(1500,60),off,.6);add(FX,knock(4,2500),off,.5)
for i in range(3):add(FX,tick(4300,40)*np.sin(2*pi*30*q_(.09)),off+.35+i*.22,.05)                    # cricket
add(FX,pop(300),S(8)-.02,.2)
for i,m in enumerate((79,84,88)):add(FX,bell(m,.9),wd(9,'ninety')+i*.07,.13)
add(FX,whoosh(.3,30,500,4000),wd(11,'i')+.35,.3);p=wd(11,'i',1)+.17;add(FX,knock(33,1600),p,1.0)
for i in range(7):add(FX,tick(4300,30)*np.sin(2*pi*28*q_(.09)),no+.25+i*.21,.06,.4)
z=E(12)-.03;[add(FX,np.sin(2*pi*hz(m)*q_(.2))*bump(int(.2*SR)),z+i*.17,.13) for i,m in enumerate((79,74,67))]
add(FX,stab((55,61,67),.6),a13+.02,.2);tt=wd(13,'the')-.1
i=0;x=tt
while x<IN-.05:add(FX,tick((1400,1100)[i%2]),x,.16);x+=.26;i+=1
q=q_(IN-38.0);add(MU,np.sin(2*pi*(110*q+70*q*q))*np.minimum(1,q/.4)*np.minimum(1,(IN-38.0-q)/.03),38.0,.09)
add(FX,knock(6,1300),IN,1.5);add(FX,boom(80,.5),IN,.5);[add(FX,np.sin(2*pi*hz(m)*q_(.16))*bump(int(.16*SR)),IN+.10+o,.24) for m,o in((84,0),(91,.13))]
# ---- it lives: fast happy band
def party(t0,t1,g=1):
    b=60/150;t=t0;n=0;C=[(48,(64,67,72)),(53,(65,69,72)),(55,(67,71,74)),(48,(64,67,72))]
    while t<t1-.04:
        r,c=C[(n//4)%4];n%2==0 and add(MU,pluck(r-(12 if n%4 else 0),.5,.5,4),t,.6*g)
        if n%2:[add(MU,pluck(m,.35,.95,7),t+.004*j,.24*g,(-.3,0,.3)[j]) for j,m in enumerate(c)];add(MU,nz(.09,1200,7000,n)*np.exp(-q_(.09)*40),t,.3*g)
        add(MU,vio((84,83,84,88,91,88,86,84)[n%8]-12,b*.45),t,.06*g,.3);t+=b/2;n+=1
party(a14,S(15)-.2);harp(a14,(60,64,67,72,76,79,84),.16,.035)
for i in range(18):add(FX,pop(rng.uniform(300,900)),a14+.1+rng.uniform(0,.8),.05,rng.uniform(-.8,.8))
r=S(15)-.2;[add(FX,clar(m,.26),r+.12+i*.24,.10) for i,m in enumerate((64,63,62))]                        # deflated
home(S(16)-.2,S(17)-.2);k=wd(17,'to')-.12;home(S(17)-.2,k)
[add(FX,clar(m-5,.24 if i<3 else .5),E(17)-.02+i*.17,.12) for i,m in enumerate((63,62,61,60))]
home(S(18)-.1,D+1,1.1);low(D-1.25,.16);low(D-.6,.16);add(FX,pop(420),wd(18,'percent'),.25)
X.out(float(sys.argv[1]))
