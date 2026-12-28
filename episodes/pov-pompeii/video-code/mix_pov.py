from sn_snd import *
X=scene('pov',[(3,72)],None,0);S,E,wd,add,MU,FX,D=X.S,X.E,X.wd,X.add,X.MU,X.FX,X.D
P=X.pad;rs=np.random.RandomState(79)
def hit(t,g=1.):add(FX,boom(60,.5),t,.75*g);add(FX,knock(int(t*7)%40,1500),t,.6*g)
def drums(t0,t1,g=.30,p=.30):
    pat=(1,0,.55,.7,0,.6,.85,.35)
    for i,t in enumerate(np.arange(t0,t1-.1,p/2)):
        v=pat[i%8]
        if v:add(MU,boom(74 if i%8 else 54,.26),t,g*v);add(MU,knock(i%40,700),t,g*.35*v)
def pluck(m,t,g=.12,d=1.0):
    q=q_(d);f=hz(m);add(MU,(np.sin(2*pi*f*q)+.45*np.sin(4*pi*f*q)*np.exp(-q*5)+.25*np.sin(6*pi*f*q)*np.exp(-q*9))*np.exp(-q*4.2)*np.minimum(1,q/.004),t,g)
def steps(t0,t1,p,g=.4,c=700):
    for i,t in enumerate(np.arange(t0,t1-.1,p)):add(FX,knock(int(i*7)%45,c),t,g);add(FX,nz(.09,700,2600,i%20)*np.exp(-q_(.09)*38),t,g*.35)
def bird(t,g=.05):
    d=.13;q=q_(d);f=rs.uniform(2600,4200)
    for k in range(rs.randint(2,5)):add(FX,np.sin(2*pi*(f*q+900*np.sin(2*pi*9*q)/60))*np.sin(pi*q/d)**2,t+k*.17,g)
def rumble(t0,t1,g=.3,a=.4):
    d=t1-t0;q=q_(d);add(FX,nz(d,28,150,int(t0)%30)*(1+.35*np.sin(2*pi*2.3*q))*np.minimum(1,q/a)*np.minimum(1,(d-q)/.3),t0,g)
def clay(t,g=.3):
    for i in range(6):add(FX,bell(88+rs.randint(12),.22),t+i*.035+rs.rand()*.03,g*.35);add(FX,nz(.05,2500,8000,i)*np.exp(-q_(.05)*60),t+i*.04,g*.4)
def shout(t,d,g=.05):add(FX,nz(d,380,1500,int(t*3)%30)*np.sin(pi*q_(d)/d)**2*(1+.6*np.sin(2*pi*5*q_(d))),t,g)
c0=S(7)-.25;cM=S(8)-.30;iB=S(13)+.62;c14=S(14)-.30;c16=S(15)+.95;c19=S(19)-.30
# a warm morning : birds, people far away, a lyre
X.wind(0,iB,.05,400,2200,.6);[bird(t) for t in np.arange(.4,iB-.6,1.35)];q=q_(iB);add(FX,nz(iB,300,900,5)*(.6+.4*np.sin(2*pi*.7*q)*np.sin(2*pi*1.9*q)),0,.045)
for t in(.05,.45,.85,1.25,1.65):add(FX,nz(.16,300,1700,int(t*9))*np.sin(pi*q_(.16)/.16),t,.20)
hit(S(2)-.05,.5);add(MU,bell(64,1.8),wd(2,'pompeii') if 'pompeii' in str(X.__dict__.get('L','')).lower() else S(2)+.05,.10)
sc=(57,60,64,69,67,64,60,62)
for i,t in enumerate(np.arange(S(2)+.5,cM-.2,.36)):pluck(sc[i%8]+(0 if (i//8)%2==0 else -2),t,.085)
P((45,52,57),0,S(6),.07,600);P((43,50,55),S(6),cM,.08,560)
add(FX,whoosh(.4,5,300,2600),S(2)+.5,.25);steps(c0,cM,.44,.30);steps(c0+.2,cM,.44,.18,950)
rumble(S(7)+.4,S(7)+2.3,.42);clay(S(7)+.9,.22)
for i in range(7):shout(S(8)-.5+i*.21,.17,.09)
P((41,48,53),cM,S(12)-.2,.07,520);hit(S(11)-.10,.3);X.riser(S(12)+.2,iB+.02,.16);P((38,44,50),S(12)-.1,iB,.12,380)
for t in np.arange(S(12),iB-.1,.62):add(FX,boom(46,.24),t,.40)
# the mountain
for i in range(26):add(FX,nz(.07,900,3800,i%20)*np.exp(-q_(.07)*30),iB-.35+i*.05+rs.rand()*.03,.10)
add(FX,boom(34,3.2),iB,1.0);add(FX,boom(48,1.6),iB+.03,.8);add(FX,nz(2.6,60,1400,11)*np.exp(-q_(2.6)*1.9),iB,.52);add(FX,boom(40,2.2),iB+.55,.7)
rumble(iB,c16,.27,.05);clay(iB+.60,.40);clay(iB+.95,.32);clay(c14+.3,.2);[shout(iB+.7+i*.3,.35,.06) for i in range(5)]
hit(S(15)-.08,.8);add(FX,whoosh(.6,9,300,3200),S(15)+.45,.45)
# run
drums(c16-.1,c19-.1,.34);P((33,40,45),c16,c19,.12,420);rumble(c16,c19,.24);X.wind(c16,D-.2,.10,200,1500,.4);steps(c16,c19,.196,.42);steps(c16+.09,c19,.2,.24,1000)
for t in np.arange(c16+.2,D-.5,.085):
    if rs.rand()<(.8 if t<c19 else .4):add(FX,knock(rs.randint(45),rs.choice([1700,2300,2900])),t+rs.rand()*.05,.13 if t<c19 else .06)
for t in(c16+1.4,c16+3.3):add(FX,boom(50,.9),t,.6);add(FX,nz(.8,200,2600,int(t)%20)*np.exp(-q_(.8)*4),t,.30)
[shout(t,.5,.05) for t in np.arange(c16+.3,c19,.8)];X.riser(S(18),c19,.12)
# outside the gate
add(FX,boom(44,1.6),c19,.5);rumble(c19,D-.2,.20)
for t in(S(19)+1.6,S(21)-.3,S(22)+.3,S(23)+1.6):add(FX,boom(38,2.0),t+.1,.42);add(FX,nz(1.4,70,700,int(t)%20)*np.exp(-q_(1.4)*3),t+.1,.20)
P((40,47,52,56),c19,S(20)-.2,.10,700);P((45,52,57,60),S(20)-.2,S(22)-.3,.10,760);P((41,48,53,56),S(22)-.3,S(23)-.2,.11,640);P((38,45,50,53),S(23)-.2,D-.5,.12,560)
for i,(m,t) in enumerate(zip((69,72,76,74,72,69,68,69),np.arange(S(20)-.3,S(23),.92))):pluck(m,t,.11,1.6)
for t in np.arange(S(22)-.2,D-.6,.72):add(FX,boom(46,.24),t,.40);add(FX,boom(42,.22),t+.2,.28)
add(FX,boom(40,1.4),E(23)+.35,.7);X.riser(E(23)-.6,E(23)+.33,.10)
X.out(float(sys.argv[1]),mg=.40,fg=.40,dk=.24)
