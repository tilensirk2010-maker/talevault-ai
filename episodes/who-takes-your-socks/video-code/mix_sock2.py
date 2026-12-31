from snd import *
X=Mix('sock2');S,E,wd,add,MU,FX=X.S,X.E,X.wd,X.add,X.MU,X.FX;D=X.D;rng=np.random.default_rng(8)
X.voice();slide=lambda a,b,d:np.sin(2*pi*np.cumsum(np.linspace(a,b,int(d*SR)))/SR)*bump(int(d*SR))
hat=lambda d=.05:hp(rng.standard_normal(int(d*SR)),7000)*np.exp(-q_(d)*80)
def jazz(t0,t1,g=1,bpm=118,lv=2,tr=0):   # dry, polite office jazz: walking bass, brush, clarinet
    b=60/bpm;t=t0;n=0;W_=[36,40,43,45,41,45,43,38,36,40,43,46,41,38,43,47];C=[(64,67,71),(65,69,72),(64,67,70),(65,69,74)];L_=[72,0,74,76,0,79,76,0,77,0,76,74,0,71,72,0]
    while t<t1-.05:
        add(MU,pluck(W_[n%16]+tr,.55,.45,4),t,.62*g);add(MU,nz(.12,2500,8000,n)*bump(int(.12*SR)),t+.02,.12*g,.2);n%2 and add(MU,hat(),t+b*.66,.10*g,.2)
        if n%4 in(1,3):[add(MU,pluck(m+tr,.3,.7,8),t+b*.5*(n%4==3),.12*g,(-.3,0,.3)[j]) for j,m in enumerate(C[(n//4)%4])]
        m=L_[n%16]
        if lv>1 and m:add(MU,clar(m+tr,b*.8),t+(.66*b if n%2 else 0),.085*g,-.2)
        t+=b;n+=1
def wash(t0,t1,g=.1,muf=1200):
    q=q_(t1-t0);add(FX,nz(t1-t0,80,muf,int(t0*9))*(.55+.45*np.sin(2*pi*1.1*q))*np.minimum(1,q/.05)*np.minimum(1,(q[-1]-q)/.06),t0,g)
    for x in np.arange(t0+.2,t1-.1,.46):add(FX,boom(70,.25),x,g*1.6)
clunk=lambda t,g=.9:(add(FX,knock(3,700),t,g),add(FX,boom(80,.3),t,g*.6))
flop=lambda t,g=.4:add(FX,nz(.16,150,900,int(t*7))*bump(int(.16*SR)),t,g)
steps=lambda a,b_,d,g=.35:[add(FX,knock(int(x*9)%70,900),x,g,rng.uniform(-.2,.2)) for x in np.arange(a,b_,d)]
snap=lambda t,g=.4:(add(FX,tick(3200,120),t,g),add(FX,nz(.12,3000,9000,3)*bump(int(.12*SR)),t+.03,g*.5))
T2=S(2)-.25;one=wd(0,'one')-.1;cmr=S(1)-.16;two=wd(1,'at')-.16;lit=wd(1,'turned')+.06
jazz(0,one-.05,.8);flop(.02,.4);add(FX,whoosh(.55,5,400,3200),1.15,.45);flop(1.62,.7);flop(1.72,.5);clunk(2.0,.5)
add(FX,whoosh(.3,9,500,4500),one+.0,.5);flop(one+.28,.8);add(FX,stab((60,66),.45),one+.3,.2);add(MU,clar(58,.45),one+.45,.10)
add(MU,clar(48,1.6),cmr+.05,.07);[add(MU,pluck(m_,.9,.4,3),cmr+.1+i*.42,.30) for i,m_ in enumerate((36,43,39,42,36,43))];add(FX,whoosh(.7,3,200,1200),cmr+.25,.25);clunk(cmr+1.12,.45)
for x in np.arange(cmr+.3,lit,.62):add(FX,tick(2600,60),x,.12)
add(FX,nz(lit-two,150,900,4)*.5,two,.10);snap(two,.35);steps(two+.3,two+1.35,.2,.45);[add(MU,stab((40+j,47+j),.9),two+.15+j*.55,.10) for j in range(3)]
clunk(lit,1.1);snap(lit+.02,.5);add(FX,stab((60,66,69),.5),lit+.05,.32);add(FX,bell(84,.8),lit+.14,.12);add(MU,clar(63,.2),lit+.45,.10);add(MU,clar(58,.6),lit+.68,.12)
jazz(T2,S(4)-.2)
pop_=lambda t,g=.4:add(FX,pop(520),t,g);pop_(wd(2,'five')-.1);add(FX,slide(500,1200,.25),S(2),.05)
beh=wd(2,'and')-.12;steps(beh,S(3)-.25,.2);wash(beh,S(3)-.2,.12,500)
for i in range(2):flop(S(3)+.5+i*.2,.4)
take=wd(3,'she')-.14;clunk(take+.05);motor=lambda a,b_,f,g:add(FX,lp(np.sign(np.sin(2*pi*np.cumsum(f(q_(b_-a)))/SR)),900)*bump(int((b_-a)*SR))**.3,a,g)
motor(take+.05,take+.42,lambda q:95-60*q,.10);snap(take+.42,.4);motor(take+.5,S(4)-.22,lambda q:70+50*q,.10)
clunk(wd(4,'never')-.02,.6);ste=wd(4,'both',1)-.12;[add(MU,bell(m,1.6),ste+.25+i*.07,.12) for i,m in enumerate((72,76,79,84,88))]
s5=S(5)-.22;jazz(s5,S(6)-.22,.55,118,1,-3);wash(s5,wd(5,'you',1)-.12,.10,400);add(FX,slide(700,300,.3),wd(5,'you',1)-.1,.06)
for i in range(3):add(FX,knock(20+i,600),s5+.3+i*.35,.3)
add(FX,clar(58,.5),S(6)-.18,.13);snap(S(6)+.53,.7);col=wd(6,'doris')-.12;jazz(col,S(7)-.25);snap(col+.68,.3);clunk(col+.72,.4)
s7=S(7)-.25;add(MU,clar(60,.5),s7+.1,.10);add(MU,clar(58,.5),s7+.6,.10);add(MU,clar(55,.9),s7+1.1,.10);add(FX,whoosh(.4,5,400,3000),s7+.75,.35);flop(s7+1.22,.8);add(FX,boom(120,.5),s7+1.22,.4)
s8=S(8)-.25;[add(FX,tick(1500,70),s8+i*.18,.15) for i in range(2)];clunk(s8+.35,.4);jazz(s8,wd(8,'she')-.14,.5,118,1)
gv=wd(8,'she')-.14;add(FX,whoosh(.35,9,500,5000),gv+.05,.45);[add(MU,clar(m,.16 if i<3 else .7),gv+.35+(0,.13,.26,.42)[i],.13) for i,m in enumerate((67,67,67,72))];[add(MU,bell(m,1.2),gv+.78+i*.05,.09) for i,m in enumerate((84,88,91))]
s9=S(9)-.35;jazz(s9,wd(9,'all')-.12,.9,132,2,2);[flop(s9+.45+i*.035,.22) for i in range(20)]
bl=wd(9,'all')-.12;[flop(bl+.25+i*.03,.3) for i in range(20)];add(FX,stab((45,51,57),.8),bl+.02,.3);clunk(bl+.02,.8)
s10=S(10)-.25;[add(FX,tick(1900 if i%2 else 1500,70),s10+i*.36,.24) for i in range(int((S(11)-.4-s10)/.36)+1)]
add(MU,clar(48,1.0),wd(10,'for')-.1,.07)
s11=S(11)-.35;steps(s11,S(12)-.4,.2,.5);clunk(wd(11,'quits')+.1,1);[add(MU,clar(m,.3 if i<3 else .7),E(11)-.05+i*.13,.11) for i,m in enumerate((64,63,62,60))]
s12=S(12)-.35;jazz(s12,wd(12,'in')-.12,.9,126,2,2)
for x in np.arange(s12+.1,wd(12,'she'),.45):add(FX,np.sin(2*pi*(2900+500*np.sin(2*pi*19*q_(.12)))*q_(.12))*bump(int(.12*SR)),x,.04,.4)
add(FX,slide(400,900,.3),wd(12,'she'),.05);add(FX,whoosh(.35,4,300,2500),wd(12,'in')-.15,.4)
kn=wd(12,'in');jazz(kn,S(14)-.4,1,138,2,0);[add(FX,tick(2300 if i%2 else 1900,130),kn+.1+i*.196,.2,(-.2,.2)[i%2]) for i in range(int((S(14)-.55-kn)/.196))]
s14=S(14)-.4;add(FX,stab((57,63,66),.45),s14+.05,.24);jazz(s14+.5,D-1.0,.8,126,2,0);pop_(wd(14,'lose')-.02)
[add(MU,bell(m,1.6),D-1.0+i*.1,.12) for i,m in enumerate((72,76,79,84))]
X.out(float(sys.argv[1]),mg=.32,fg=.42,dk=.36)
