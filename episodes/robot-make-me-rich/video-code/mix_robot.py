from snd import *
X=Mix('robot');S,E,wd,add,MU,FX=X.S,X.E,X.wd,X.add,X.MU,X.FX;D=X.D;rng=np.random.default_rng(4)
def bot(a):   # friendly machine: a little ring and a short metal echo, words stay clear
    n=len(a);q=np.arange(n)/SR;b=.62*a+.42*a*np.sin(2*pi*62*q);y=b.copy()
    for d,g in((.011,.38),(.019,.24)):k=int(d*SR);y[k:]+=g*b[:-k]
    y=hp(y,170);return y*rms(a)/rms(y)
X.voice(dict(R=bot))
def kick(f=52,d=.3):q=q_(d);return np.sin(2*pi*(f*q+f*1.6*(1-np.exp(-q*30))/30*3))*np.exp(-q*11)*np.minimum(1,q/.002)
def hat(d=.05):return hp(rng.standard_normal(int(d*SR)),7500)*np.exp(-q_(d)*80)
def bass(m,d):q=q_(d);p=2*pi*hz(m)*q;return np.tanh(1.7*(np.sin(p)+.3*np.sin(2*p)))*np.minimum(1,q/.005)*np.minimum(1,(d-q)/.03)*np.exp(-q*2)
def pad(ms,d,br=1600):q=q_(d);return lp(sum(np.sin(2*pi*hz(m)*h*q*(1+.002*c))/h for m in ms for h in(1,2,3) for c in(-1,1)),br)/len(ms)/2*np.minimum(1,q/.15)*np.minimum(1,(d-q)/.15)
beep=lambda m,d=.09:np.sign(np.sin(2*pi*hz(m)*q_(d)))*.35*np.minimum(1,q_(d)/.004)*np.exp(-q_(d)*14)+np.sin(2*pi*hz(m)*q_(d))*bump(int(d*SR))*.6
def lull(t0,t1,g=1):   # music box
    t=t0;M=[72,79,76,79,72,79,76,81];n=0
    while t<t1-.05:add(MU,bell(M[n%8],1.4),t,.15*g,(-.2,.2)[n%2]);(n%8==0) and add(MU,pad((48,55,64),min(2.4,t1-t)),t,.3*g);t+=.3;n+=1
def heist(t0,t1,g=1,lv=1,bpm=132):   # sneaky night shift, one more layer every hour
    b=60/bpm/2;t=t0;n=0;B=[45,0,45,48,0,45,43,44];C=[(57,60,64),(56,60,64),(55,60,64),(54,60,63)]
    while t<t1-.04:
        k=n%8;m=B[k]
        if m:add(MU,bass(m-(0 if (n//16)%2==0 else 2),b*.9),t,.55*g)
        if k%4==2:add(MU,nz(.05,1500,6500,n)*bump(int(.05*SR)),t,.36*g,.2)
        if lv>1 and k in(0,3,6):add(MU,kick(),t,.6*g)
        if lv>1:add(MU,hat(),t,(.05,.10)[k%2]*g,-.3)
        if k in(1,4,6):[add(MU,pluck(x,.4,.6,7),t,.12*g,(-.3,0,.3)[j]) for j,x in enumerate(C[(n//8)%4])]
        if lv>2 and k in(0,2,3,5,7):add(MU,pluck({0:81,2:84,3:83,5:81,7:76}[k],.5,.7,5),t,.13*g,.3)
        t+=b;n+=1
sold=lambda t:(add(FX,coin(),t,.30),add(FX,knock(3,1700),t-.02,.5),add(FX,bell(91,.8),t+.07,.10))
tap=lambda a,b_,d,g=.3:[add(FX,knock(int(x*9)%80,650),x,g,rng.uniform(-.3,.3)) for x in np.arange(a,b_,d)]
def motor(a,b_,f=70,g=.10):q=q_(b_-a);add(FX,lp(np.sign(np.sin(2*pi*np.cumsum(f*(1+.1*np.sin(2*pi*3*q)))/SR)),700)*np.minimum(1,q/.08)*np.minimum(1,(b_-a-q)/.1),a,g)
hr=lambda t:[add(FX,beep(88,.07),t+o,.12) for o in(0,.11)]
snore=lambda t,g=.12:add(FX,nz(.8,120,900,int(t*3))*bump(int(.8*SR))*(.6+.4*np.sin(2*pi*24*q_(.8))),t,g)
# start
r=wd(0,'rich')-.08;off=wd(1,'good')-.05
lull(.02,off,1);[add(FX,beep(m,.1),r+i*.07,.16) for i,m in enumerate((76,81,88))];sold(r+.05);add(FX,stab((52,58),.4),wd(1,'ask')-.03,.10)
add(FX,tick(1400,60),off,.6);add(FX,knock(4,2500),off,.6);snore(off+.35)
a2=S(2)-.15;add(MU,pad((45,52,57),S(3)-.25-a2+.1,900),a2,.5);[add(FX,beep(m,.12),a2+i*.09,.15) for i,m in enumerate((69,76))];add(FX,whoosh(.3,3,300,1600),a2,.2)
# night shift
a3=S(3)-.25;heist(a3,S(4)-.17,.85,1);heist(S(4)-.17,S(6)-.14,1,2);heist(S(6)-.14,S(7)+.1,1,3);heist(S(8)-.2,S(9)-.1,1.05,3);heist(S(11)-.22,S(11)+.62,1.05,3)
for i in(3,4,5,6,8,11):hr({3:a3,8:S(8)-.2}.get(i,S(i)-.15))
motor(a3,S(4)-.2,85,.06)
for t in np.arange(a3+.2,S(4)-.3,.17):add(FX,np.sin(2*pi*(1400*q_(.1)+3500*q_(.1)**2))*bump(int(.1*SR)),t,.05,rng.uniform(-.5,.5))
sold(wd(4,'tv'));tap(S(4),S(5)-.2,.26);sold(wd(5,'fridge'));tap(S(5),S(6)-.2,.24,.5);add(FX,lp(boom(48,.7),200),S(5)+.35,.5);sold(wd(6,'sofa'));motor(S(6)-.1,S(7)-.1,55,.12);add(FX,nz(.9,200,900,3)*bump(int(.9*SR)),S(6),.16)
mw=S(7)+.42;q=q_(.55);f=700+420*np.sin(pi*np.minimum(1,q/.5))-150*q;p=2*pi*np.cumsum(f)/SR;add(FX,(np.sin(p)+.5*np.sin(2*p)+.3*np.sin(3*p))*bump(int(.55*SR))**.7,mw,.16);add(FX,coin(),mw+.12,.16)
# car
c=S(8)+.35;q=q_(S(11)-.25-c);en=lp(np.sign(np.sin(2*pi*np.cumsum(52+26*np.minimum(1,q/1.4)+2*np.sin(2*pi*7*q))/SR)),420)*np.minimum(1,q/.2)*np.minimum(1,(q[-1]-q)/.3);add(FX,en,c,.17);sold(wd(8,'car'));[add(FX,stab((65,69),.16),S(8)-.1+o,.28) for o in(0,.2)]
snore(S(9)+.05,.25);snore(E(9)-.1,.2);[add(FX,clar(m,.26),E(10)+.02+i*.2,.10) for i,m in enumerate((58,57))]
# bed
pull=S(11)+.62;fall=pull+.62;add(FX,whoosh(.5,8,400,6000),pull-.05,.9);sold(pull+.2);q=q_(.6);add(FX,np.sin(2*pi*np.cumsum(1500-1100*q/.6)/SR)*np.minimum(1,q/.05),fall-.42,.05);add(FX,boom(62,.7),fall+.2,1.0);add(FX,knock(7,900),fall+.2,1.1);lull(fall+.55,S(12)-.4,.6);snore(E(11)-.5,.14)
# morning
m0=S(12)-.4
def sunny(t0,t1,g=1):
    b=60/138;t=t0;n=0;C=[(48,(64,67,72)),(53,(65,69,72)),(55,(67,71,74)),(48,(64,67,72))]
    while t<t1-.04:
        r_,c_=C[(n//4)%4];n%2==0 and add(MU,pluck(r_-(12 if n%4 else 0),.5,.5,4),t,.55*g)
        if n%2:[add(MU,pluck(m,.35,.95,7),t+.004*j,.22*g,(-.3,0,.3)[j]) for j,m in enumerate(c_)]
        t+=b/2;n+=1
for i in range(5):q=q_(.12);add(FX,np.sin(2*pi*(2600+500*np.sin(2*pi*22*q))*q)*bump(int(.12*SR)),m0+.05+i*.17,.05,.4)
sunny(m0,S(13)-.15);[add(MU,bell(m,1.2),wd(12,'rich')+i*.06,.12) for i,m in enumerate((72,76,79,84))];sunny(S(13)-.15,S(15)-.17,.8)
f=wd(14,'four')-.05;add(FX,nz(.35,2500,9000,5)*bump(int(.35*SR)),S(14)-.05,.25);sold(f+.05)
for o in(.05,.2):add(FX,coin(),wd(14,'twelve')+o,.14)
[add(FX,clar(m,.24 if i<2 else .45),E(14)+.0+i*.17,.10) for i,m in enumerate((60,59,58))]
q=q_(1.3);add(FX,nz(1.3,300,1200,9)*bump(int(1.3*SR)),S(15)-.1,.06)          # wind in an empty room
add(MU,pad((45,51,57),wd(16,'the')-S(16),1000),S(16)-.1,.4);x=wd(16,'the')-.1
for o in(0,.45):[add(FX,bell(m,1.2),x-.0+o,.0) for m in(76,)]
add(FX,bell(76,1.2),x-.38,.22);add(FX,bell(72,1.4),x-.02,.22);add(FX,knock(3,1300),x+.2,1.1);add(FX,boom(70,.5),x+.2,.6);sunny(x+.25,S(17)-.17,.7)
h=S(17)-.17;add(FX,stab((45,51,57,63),.9),h,.4);add(FX,boom(46,1.2),h,.8);add(MU,pad((45,51,57),S(18)-.17-h,1300),h,.4)
d=S(18)-.17;[add(FX,beep(m,.12),d+i*.1,.13) for i,m in enumerate((69,69))];add(FX,stab((52,58),.4),wd(18,"don't")-.02,.10)
# garden
g0=S(19)-.3;lull(g0,S(20)-.35,.8);lull(E(23)-.9,D-.1,.8)
for t in np.arange(g0+.1,D-.4,.62):
    for j in range(3):add(FX,tick(4300,40)*np.sin(2*pi*30*q_(.09)),t+j*.07,.035,.5)
snore(g0+.2,.12);a=S(20)-.35;motor(a,a+.45,95,.08);[add(FX,beep(m,.1),S(20)-.1+i*.09,.10) for i,m in enumerate((81,))]
add(MU,pad((45,52),S(21)-a,700),a,.3);add(FX,stab((57,63,69),.4),S(21)-.03,.25);b=E(21)+.3;motor(b,b+.35,110,.08);add(FX,boom(50,.8),b+.05,.5);heist(S(23)-.25,E(23)-.8,.75,2);add(FX,pop(500),wd(23,'sell'),.3)
X.out(float(sys.argv[1]),mg=.27,fg=.38,dk=.32)
