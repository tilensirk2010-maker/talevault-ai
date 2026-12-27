from sn_snd import *
X=scene('train',[(2,72),(4,74),(6,76),(8,77),(10,79),(13,81)],None,0);S,E,wd,add,MU,FX,D=X.S,X.E,X.wd,X.add,X.MU,X.FX,X.D
def chuff(t0,t1,g=.4,sp=.19,cut=1500):   # four puffs for each turn, the first one strongest
    t=t0;n=0
    while t<t1-.05:
        d=.17;q=q_(d);add(FX,nz(d,130,cut,n%23)*np.exp(-q*19)*np.minimum(1,q/.012),t,g*(1 if n%4==0 else .68));n%4==0 and add(FX,boom(52,.2),t,g*.55);t+=sp;n+=1
def rails(t0,t1,g=.13,p=.78):
    for t in np.arange(t0,t1-.2,p):
        for d in(0,.1,.3,.4):add(FX,knock(int(t*10)%50,1300),t+d,g)
def whistle(t,d=1.1,g=.12):
    q=q_(d);b=1-.05*np.exp(-q*9);add(FX,(sum(np.sin(2*pi*np.cumsum(hz(m)*b)/SR)+.3*np.sin(4*pi*np.cumsum(hz(m)*b)/SR) for m in(67,70,74,76))/4+.18*nz(d,1500,5000,4))*np.minimum(1,q/.06)*np.minimum(1,(d-q)/.22),t,g)
toot=lambda t,g=.10:(whistle(t,.22,g),whistle(t+.3,.4,g))
P=X.pad
chuff(0,S(1)-.05,.5);rails(0,S(1)-.1);X.wind(0,S(1),.10);whistle(.02,.9,.13);P((38,45,53),0,S(1),.10)
X.wipe(S(1));X.toybox(S(1),S(2)-.05);toot(S(1)+.2,.07)
P((45,52,57,60),S(2),S(4),.07);[add(FX,knock(i,2200),wd(3,'bolts')+i*.09,.25) for i in range(4)];[add(FX,knock(9+i,900),wd(3,'wheels')+i*.12,.35) for i in range(3)]
[add(MU,bell(76+i*2,.5),wd(3,'five')+i*.11,.10) for i in range(5)];chuff(S(3)+.4,S(4),.16,.26)
P((41,48,57,60),S(4),S(6),.08);chuff(S(4),S(6),.28,.22);rails(S(4),S(6),.09);[add(FX,bell(88,.7)*.6,wd(5,'metal')+i*.22,.10) for i in range(2)]
P((43,50,59,62),S(6),S(8),.08);chuff(S(6),S(8),.30,.21,1100);X.wind(S(6),S(8),.07);[add(MU,bell(m,1.5),wd(7,'tree')+i*.1,.08) for i,m in enumerate((91,88,84))]
P((40,47,55,59),S(8),S(10),.09,520);chuff(S(8),S(10),.32,.2,1000);rails(S(8),S(10),.10);X.wind(S(8),S(10),.05);whistle(S(9)+1.45,.75,.05)
P((38,45,53,57),S(10),S(12)-.1,.12,900);X.wind(S(10),S(12)-.1,.26,300,2400,.7);chuff(S(10),S(12)-.1,.5,.165,1800);rails(S(10),S(12)-.1,.13,.68);whistle(S(11)+.55,1.1,.12)
s=S(12)-.1;add(FX,boom(48,1.6),s,.6);X.wind(s,S(14),.12);chuff(s+.3,S(14)-.1,.24,.2,900);P((38,44,50),s,S(14),.10,420)
for i in range(5):t=wd(14,('one','two','three','four','five')[i])-.02;add(MU,bell(67+i,1.0),t,.24);add(FX,knock(30+i,900),t,.4)
rails(S(14)-.1,E(14),.07);chuff(S(14)-.1,E(14)+.1,.16,.2,800)
q=E(14)+.12;X.riser(q,S(15)-.12,.10)   # breath held, then the sixth
t=S(15)-.1;add(FX,boom(44,2.2),t,.42);add(FX,stab((45,51,54),1.4),E(15)+.02,.24);add(MU,bell(60,1.8),E(15)+.02,.2)
P((37,44,51),S(15),S(17),.13,380);X.wind(S(15)+.4,S(17),.09);[add(FX,boom(46,.3),S(16)+i*.7,.4) for i in range(3)]
X.wipe(S(17)+.45);X.toybox(S(17)+.45,S(19)-.1,.9);toot(S(17)+.75,.07);[add(FX,pop(500),x,.3) for x in(wd(18,'tunnel')-.05,)]
X.toybox(S(19)-.1,wd(19,'six')-.15,.55,126)
a=wd(19,'six');add(FX,boom(50,1.2),a,.55);[add(MU,bell(60-i*1.5,1.2),a+.12+i*.2,.12) for i in range(3)]
s=S(20)-.55;X.wipe(s);P((38,45,50,53),s,D-.1,.14,420);X.wind(s,D-.15,.13);chuff(s+.2,D-.5,.16,.24,700);rails(s,D-.4,.07)
dr=wd(20,'door')-.55;q=q_(1.5);add(FX,lp(np.sign(np.sin(2*pi*np.cumsum(70+45*np.sin(2*pi*.55*q)+12*np.sin(2*pi*7*q))/SR)),1500)*(.4+.6*(np.sin(2*pi*13*q)>0))*bump(len(q))**.5,dr,.07)
add(FX,boom(42,2.4),wd(20,'yes')-.1,.7);[add(FX,boom(48,.28),D-1.7+i*.62,.45) for i in range(2)]
X.out(float(sys.argv[1]),mg=.34,fg=.38,dk=.38)
