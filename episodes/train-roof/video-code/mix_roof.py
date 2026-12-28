from sn_snd import *
X=scene('roof',[(3,72)],None,0);S,E,wd,add,MU,FX,D=X.S,X.E,X.wd,X.add,X.MU,X.FX,X.D
P=X.pad
def chuff(t0,t1,g=.4,sp=.165,cut=1500):
    t=t0;n=0
    while t<t1-.05:
        d=.15;q=q_(d);add(FX,nz(d,130,cut,n%23)*np.exp(-q*21)*np.minimum(1,q/.010),t,g*(1 if n%4==0 else .66));n%4==0 and add(FX,boom(52,.2),t,g*.5);t+=sp;n+=1
def rails(t0,t1,g=.10,p=.60):
    for t in np.arange(t0,t1-.2,p):
        for d in(0,.09,.24,.33):add(FX,knock(int(t*10)%50,1300),t+d,g)
def whistle(t,d=1.1,g=.12):
    q=q_(d);b=1-.05*np.exp(-q*9);add(FX,(sum(np.sin(2*pi*np.cumsum(hz(m)*b)/SR)+.3*np.sin(4*pi*np.cumsum(hz(m)*b)/SR) for m in(67,70,74,76))/4+.18*nz(d,1500,5000,4))*np.minimum(1,q/.06)*np.minimum(1,(d-q)/.22),t,g)
def swing(t,g=.3,d=.32):add(FX,whoosh(d,int(t*10),350,3600),t-d*.62,g)
def hit(t,g=1.):add(FX,boom(66,.42),t,.75*g);add(FX,knock(int(t*7)%40,1900),t,.8*g);add(FX,nz(.09,700,4200,int(t*3)%30)*np.exp(-q_(.09)*45),t,.38*g)
def drums(t0,t1,g=.34,p=.30):        # a low beat that drives the fight
    pat=(1,0,.55,.7,0,.6,.85,.35)
    for i,t in enumerate(np.arange(t0,t1-.1,p/2)):
        v=pat[i%8]
        if v:add(MU,boom(74 if i%8 else 56,.26),t,g*v);add(MU,knock(i%40,700),t,g*.35*v)
def bass(t0,t1,ms,g=.12,p=.30):
    for i,t in enumerate(np.arange(t0,t1-.1,p)):
        q=q_(p*.8);f=hz(ms[(i//8)%len(ms)]);add(MU,lp(np.sign(np.sin(2*pi*f*q))+np.sign(np.sin(2*pi*f*1.006*q)),420)*np.exp(-q*7)*np.minimum(1,q/.005),t,g)
def heart(t0,t1,p=.82,g=.5):
    for t in np.arange(t0,t1-.2,p):add(FX,boom(46,.24),t,g);add(FX,boom(42,.22),t+.20,g*.7)
def step(t,g=.5):add(FX,knock(int(t*9)%45,520),t,g*1.3);add(FX,boom(70,.16),t,g*.55);add(FX,nz(.12,900,3200,3)*np.exp(-q_(.12)*30),t+.02,g*.16)
p1=S(5)+.72;p2=S(6)+.62;th=S(7)+.72;ld=th+.95;T1=S(9)+.92;T2=S(14)-.22;kk=S(13)+.70;pu=wd(15,'pin')+.25
# outside : wind, wheels, engine
X.wind(0,T1,.13,300,2300,.5);chuff(0,S(1)-.2,.30);rails(0,T1-.1,.09);chuff(S(2)-.2,S(8),.20,.165,1100);whistle(S(3)-.05,.8,.08)
swing(.62,.40);hit(1.42,.45);swing(2.3,.34);drums(0,S(1)-.2,.30);bass(0,S(1)-.2,(33,),.10)
s=S(1)-.18;add(FX,boom(46,1.8),s,.6);P((37,44,51),s,S(3)-.1,.13,420);t=S(1)+1.0;X.riser(S(1)+.3,t,.10);add(FX,stab((45,51,54),1.2),t,.17);add(MU,bell(61,1.8),t,.12)
for i in range(4):step(S(2)+.05+i*.58,.42)
P((35,42,50),S(3)-.1,S(5)-.3,.12,460);add(MU,bell(57,1.8),wd(3,'five'),.14);add(MU,bell(56,1.8),wd(3,'five')+.24,.11);X.wind(S(4),S(5),.08)
for i,t in enumerate((S(4)+.0,S(4)+.45,S(4)+1.0)):add(FX,knock(20+i,1500),t,.42)
step(S(4)+1.55,.4)
X.riser(S(4)+1.2,S(5)-.26,.10);drums(S(5)-.26,p1-.1,.36);bass(S(5)-.26,p1-.1,(33,35),.12);[step(S(5)-.1+i*.19,.26) for i in range(4)]
swing(p1,.45);hit(p1,1.0);P((36,43,49),p1+.25,S(6)-.35,.10,380);add(MU,bell(58,1.4),wd(5,'nothing'),.13)
drums(S(6)-.34,p2-.05,.36);bass(S(6)-.34,p2-.05,(33,36),.12);swing(p2,.42);hit(p2,.6);P((36,42,49),p2+.12,S(7)-.3,.13,360);add(FX,stab((45,51,54),1.1),p2+.7,.12)
X.riser(S(7)-.2,th+.1,.13);swing(th+.15,.55,.7);hit(ld,1.0);add(FX,nz(.75,500,3000,8)*np.exp(-q_(.75)*4),ld,.26);hit(ld+.22,.4)
P((38,45,50),ld+.3,S(8)-.4,.11,420);drums(ld+.55,S(8)-.4,.22)
s=S(8)-.42;P((33,40,46),s,T1,.15,420);[step(s+.35+i*.72,.36) for i in range(3)];drums(s+.3,T1-.35,.24);whistle(wd(8,'tunnel')+.28,.75,.12);X.riser(S(8)+1.2,T1,.24)
add(FX,whoosh(1.0,7,200,3500),T1-.55,.62);add(FX,boom(40,2.4),T1,.95);add(FX,nz(.6,300,2600,9)*np.exp(-q_(.6)*6),T1,.36)
# in the tunnel : a deep roar, dripping dark, his hands on the wood
d=T2-T1;q=q_(d);add(FX,nz(d,45,260,12)*(1+.25*np.sin(2*pi*3.3*q))*np.minimum(1,q/.3)*np.minimum(1,(d-q)/.1),T1,.26);chuff(T1+.4,T2-.1,.13,.165,420)
P((31,37,43),T1+.5,S(13)-.2,.12,300);heart(S(10)-.5,S(12)-.1,.86,.42);heart(S(12)-.05,S(13)-.3,.56,.42)
for t in(S(10)+1.55,S(11)+.18,S(12)+.36,S(13)+.42,S(13)+.86,S(13)+1.5,S(13)+2.1):add(FX,whoosh(.42,int(t*10),250,2000),t-.24,.20)
for t in(S(10)+.9,S(10)+1.9,S(11)-.30,S(11)-.02,S(11)+.24,S(12)-.05,S(12)+.2):step(t,.46)
add(FX,stab((44,50,55),1.3),S(12)+.02,.15);X.riser(S(12)+.6,kk-.1,.10)
swing(kk,.5);hit(kk,1.15)
for i in range(16):add(FX,nz(.10,2600,8000,i)*np.exp(-q_(.10)*26),kk+.10+i*.034,.16)
add(FX,boom(44,1.3),kk+.62,.45);P((31,38,43),kk+.5,T2,.10,300);X.riser(S(13)+1.5,T2,.18)
# light
add(FX,boom(60,1.6),T2,.55);add(FX,whoosh(.8,31,300,4200),T2-.3,.42);X.wind(T2,S(16),.13,300,2300,.5);P((45,52,57,62),T2,S(15)-.2,.10,900);[add(MU,bell(m,1.8),wd(14,'gone')+i*.12,.09) for i,m in enumerate((81,76,72))]
rails(T2,S(16),.07);chuff(S(15)-.2,S(17)-.3,.15,.18,900);P((40,47,52,56),S(15)-.2,S(16)-.4,.11,620);X.riser(S(15)-.1,pu-.02,.10)
add(FX,knock(12,2300),pu,1.0);add(FX,bell(83,.8)*.6,pu,.14);add(FX,boom(54,.7),pu+.12,.6);[add(FX,nz(.10,2600,8000,i)*np.exp(-q_(.10)*26),pu+i*.03,.12) for i in range(5)];add(FX,nz(1.6,90,600,3)*np.linspace(1,0,int(1.6*SR))**1.5,pu+.2,.20)
P((45,52,57,60,64),S(16)-.4,S(17)-.4,.12,900);[add(MU,bell(67+i*2,1.2),wd(16,'five')+i*.14,.13) for i in range(5)]
# steps behind her
s=S(17)-.35;X.wind(s,D-.2,.10,300,1500);P((32,39,44),s,D-.9,.13,320)
for t in(S(17)+.05,S(17)+.72,S(17)+1.38,S(17)+2.05,S(17)+2.75,S(18)+.1,S(18)+.9):step(t,.80);add(FX,boom(50,.35),t,.30)
heart(S(18)+1.2,D-.8,.60,.5);X.riser(S(18)+1.4,E(18)+.35,.12);t=E(18)+.42;add(FX,boom(40,1.6),t,.8);add(FX,stab((44,50,55),1.2),t,.22)
X.out(float(sys.argv[1]),mg=.36,fg=.40,dk=.24)
