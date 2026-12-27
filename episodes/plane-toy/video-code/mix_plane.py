from sn_snd import *
X=scene('plane',[(2,72),(4,74),(6,76),(8,77),(10,79),(13,81)],None,0);S,E,wd,add,MU,FX,D=X.S,X.E,X.wd,X.add,X.MU,X.FX,X.D;P=X.pad
def eng(t0,t1,g=.12,f=74,cut=420):   # two old engines, a little out of step with each other
    q=q_(t1-t0);x=0
    for k,b in((1,1),(1.013,.9)):ph=f*k*q;x=x+b*(np.sign(np.sin(2*pi*ph))*.5+np.sin(2*pi*ph*.5)*.7)
    x=lp(x*(.8+.2*np.sin(2*pi*f*.5*q)),cut)+.25*nz(t1-t0,100,700,int(t0*7));add(FX,x*np.minimum(1,q/.2)*np.minimum(1,(q[-1]-q)/.2),t0,g)
def wing(t,g=.5,s=1):   # one slow beat of very big wings
    add(FX,nz(.9,60,480,int(t*5)+s)*bump(int(.9*SR))**2,t-.3,g);add(FX,boom(38,.6),t+.1,g*.6)
def growl(t,d=1.2,g=.16):q=q_(d);f=52+10*np.sin(pi*q/d);add(FX,lp((((np.cumsum(f*(1+.10*np.sin(2*pi*21*q)))/SR)%1)<.3)*1.-.3+.3*nz(d,80,600,9),620)*bump(len(q)),t,g)
prop=lambda a,b_,g=.12,r=9:[add(FX,nz(.07,300,1600,int(x*30))*bump(int(.07*SR)),x,g) for x in np.arange(a,b_,1/r)]
two=wd(12,'two')-.55
P((40,47,52,56),0,S(1),.12);eng(0,S(1)-.05,.10);X.wind(0,S(1),.08);[wing(t,.5) for t in(1.15,2.2)];add(FX,bell(88,.6)*.5,.1,.12)
X.wipe(S(1));X.toybox(S(1),S(2)-.05);prop(S(1)+.1,S(2)-.1,.10)
P((45,52,57,60),S(2),S(4),.07);[add(FX,knock(9+i,1100),wd(3,'wings')+i*.14,.35) for i in range(2)];prop(wd(3,'engines')-.1,S(4)-.2,.12,7);[add(FX,knock(i,2300),wd(3,'rivets')+i*.07,.2) for i in range(6)]
P((41,48,57,60),S(4),S(6),.08);eng(S(4),S(6),.07);[add(FX,bell(90+i*3,.8)*.6,wd(5,'shiny')+i*.12,.10) for i in range(3)]
P((43,50,59,62),S(6),S(8),.10);eng(S(6),S(8),.08);X.wind(S(6),S(8),.10);[add(MU,bell(m,1.6),wd(7,'fly')+i*.1,.09) for i,m in enumerate((79,83,86,91))]
P((41,48,53,57,60),S(8),S(10),.12);eng(S(8),S(10),.08);X.wind(S(8),S(10),.05);[add(MU,bell(m,1.8),wd(9,'shadow')+i*.12,.08) for i,m in enumerate((84,81,77))]
P((40,47,52,55),S(10),two,.09,450);eng(S(10),S(11)+.3,.07);eng(S(11)+.2,two,.035,74,260);X.wind(S(10),two,.05,150,700)
P((39,45,51),two,S(16)-.1,.13,380);add(FX,boom(42,2.4),two-.1,.45);X.wind(two,S(16)-.1,.07,120,600);eng(two+.3,S(16)-.1,.03,74,240)
for t in np.arange(two+.8,S(16)-.5,1.52):wing(t,.42)
add(FX,stab((44,50,53),1.0),E(14)+.02,.2);X.riser(E(15)-.1,S(16),.10)
X.wipe(S(16)+.15);X.toybox(S(16)+.15,S(17)+.1,.9);prop(S(16)+.3,S(17)+.1,.10);X.toybox(S(17)+.1,S(18)-.25,.5,96)
u=S(17)-.1;q=q_(1.5);add(FX,np.sin(2*pi*np.cumsum(260+420*q/1.5)/SR)*bump(len(q)),u,.05)
[add(MU,clar(m,.25 if i<2 else .7),S(18)-.12+i*.2+(.55 if i>1 else 0),.10) for i,m in enumerate((60,64,67))];growl(E(18)+.15,1.1,.10);[add(FX,pop(480),x,.35) for x in(S(18)+.75,S(18)+1.7)]
s=S(19)-.45;X.wipe(s);P((38,45,50,53),s,D-.1,.15,440);eng(s,D-.3,.05,74,300);X.wind(s,D-.2,.10);[wing(t,.5) for t in np.arange(s+.7,D-.5,1.52)]
e=wd(19,'look')-.05;add(MU,bell(74,2),e,.12);add(MU,bell(77,2),e+.15,.10);growl(D-1.75,1.5,.16);add(FX,boom(40,2.0),D-1.75,.6)
X.out(float(sys.argv[1]),mg=.34,fg=.38,dk=.38)
