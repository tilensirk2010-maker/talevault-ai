import sys;sys.path.insert(0,'../t5')
from mlib import *
X=setup('hat');S,E,wd,D=X.S,X.E,X.wd,X.D;k=Kit(X,21)
# polite little waltz-like walk: pizzicato and clarinet
C=[(64,67,72),(65,69,72),(62,65,71),(64,67,72)];B=[48,53,55,48];L=[76,0,79,77,76,0,74,0,72,0,74,76,79,0,0,0,77,0,81,79,77,0,76,0,74,76,74,71,72,0,0,0]
k.band(.1,S(11)-.1,C,L,B,bpm=116,lead='clar')
k.pad(.1,5.3,(60,67,72),.03)
# church: soft organ until HEL
k.pad(S(11)+1.1,S(13),(48,60,64,67,72),.05);[k.fx(bell(m,2.6),S(11)+.1+i*.42,.16) for i,m in enumerate((67,64,67))]
q=q_(S(15)-S(13));k.mu(lp(k.r.standard_normal(len(q)),400)*0,S(13),0)
k.tk(S(12)+1.2,S(13),.25,.12)
# the lift
k.rumble(S(17),S(23)+.3,.3);k.wind(S(18),S(23)+1,.06,900)
Cm=[(60,63,67),(56,60,63),(58,62,65),(55,59,62)];BL=[48,44,46,43]
t=S(18);n=0
while t<S(22)-.1:
    k.mu(pluck(BL[(n//8)%4]-0,.35,.7,6),t,.3);k.mu(pluck(BL[(n//8)%4]+12,.3,.7,8),t,.2)
    if n%4==0:k.fx(boom(52,.5),t,.2)
    if n%8==0:
        for m in Cm[(n//8)%4]:k.mu(clar(m,1.15),t,.05)
    t+=.155;n+=1
# after goodbye: silence, then polite tune back
k.arp((72,76,79,84),S(25)+1.95,.09,.1)
k.band(S(24)+.1,S(26)-.15,C,L,B,bpm=104,g=.8,lead='clar')
k.wind(S(26),S(28),.1,600)
for i,(ms) in enumerate(((60,64,67,76),(57,60,64,72),(53,57,60,69),(55,59,62,71))):
    a=S(26)+i*(S(29)-S(26))/4;k.pad(a,a+(S(29)-S(26))/4+.5,ms,.045)
    for j,m in enumerate(ms):k.mu(pluck(m,1.8,.35,1.8),a+j*.24,.2)
k.band(S(29),S(32)-.1,C,L,B,bpm=126,g=1.05,lead='clar')
k.pad(S(32),S(33)+.1,(55,62,65,71),.05)
k.band(E(33)+.55,D-.7,C,L,B,bpm=120,lead='clar');k.arp((72,76,79,84,88),D-1.0,.07,.1)
# effects
k.fx(whoosh(.7,3),1.15,.5);[k.fx(nz(.35,2500,7000,i)*bump(int(.35*SR)),S(1)+.25+i*1.5,.16) for i in(0,1)]
k.fx(bell(96,.6),S(2)+1.15,.12)
k.fx(whoosh(.3,5),wd(3,'he')-.02,.5);k.fx(pop(500),wd(3,'he')+.1,.4)
for i in range(7):k.fx(knock(40+i,1500),wd(4,'off')+.02+i*.085,.55,k.r.uniform(-.5,.5))
k.fall(wd(4,'fall')-.1,wd(4,'off')+.1,.05)
for i in range(7):k.fx(bell(93+(i%2)*3,.12),S(6)-.05+i*.05,.16)
k.breath(S(6)+1.2,.5,.7,1.1);k.breath(S(6)+1.9,.4,.5,.8)
for i in range(3):k.slide(300+90*i,240,.14,S(7)+.9+i*.5,.16)
k.grow(S(8)+1.3,.1);k.jingle(S(10)+.1,S(10)+1.4,.04);k.cash(S(10)+1.5,.08)
k.steps(S(11)+.1,S(11)+1.1,.22,.25);k.fx(pop(500),S(12)+1.9,.3)
k.fx(stab((60,61,66),.5),E(13)+.02,.16);k.steps(S(14)-.02,S(14)+.4,.09,.4);k.fx(pop(260),S(14)+.42,.8)
k.slide(160,120,.25,S(14)+1.6,.1);k.fx(pop(900),S(15)-.03,.9);k.fx(whoosh(.4,8),S(15)+.05,.6);k.fx(knock(5,500),S(15)+1.05,.6)
k.tk(E(15)+.35,S(17)-.2,.5,.25)
k.crash(S(17)-.05,.35);k.fx(whoosh(1.1,11,80,700),S(18)+.1,.5)
k.fall(S(19)+.2,S(19)+1.2,.05);k.crash(E(19)-.05,.3);k.steps(S(19)+1.35,S(20),.1,.3)
k.crash(S(21)+.9,.12);k.fx(whoosh(.5,9,80,900),S(23)-.2,.9);k.fx(bell(88,1.2),S(23)+.55,.16)
k.fx(whoosh(1.4,13,80,600),S(25)+.3,.4);k.fx(boom(44,1.2),S(25)+1.9,.7);k.fx(pop(200),S(25)+1.95,.6)
k.steps(S(26)+.1,S(26)+1.4,.27,.22);k.fx(bell(91,1.0),S(27)+.75,.12);k.low((67,64,60),S(28)+1.1,.2,.06,.8)
for i in range(3):k.fx(nz(.16,300,1800,60+i)*bump(int(.16*SR)),S(29)+1.9+i*.28,.5)
for i,w in enumerate(('one','two','three')):k.fx(bell((72,76,79)[i],.5),wd(30,w),.2)
k.cash(S(31),.12);k.jingle(S(31),S(31)+1.2,.05)
k.breath(S(33)-.95,.9,.9,.6);k.fx(whoosh(1.7,17,60,1400),S(33)+.05,1.5);k.rumble(S(33)-.02,E(33)+.4,1.0);[k.fx(knock(70+i,1400),S(33)+.25+i*.1,.45,k.r.uniform(-.6,.6)) for i in range(9)]
k.fx(pop(330),wd(34,'roof')-.35,.6);k.grow(S(35)+.1,.1);k.fx(whoosh(.5,4),S(35)+1.05,.4)
# deep church-size voice
i=33;a=int((S(i)-.02)*SR);b=int((E(i)+.1)*SR);v=X.VO[a:b].copy();h=np.stack([fftconvolve(v[:,c],ir(1.6,1800,c+9)) for c in(0,1)],1);n=min(len(h),X.N-a);X.VO[a:a+n]+=h[:n]*.5;X.VO[a:b]+=lp(v.T,260).T*.6
X.out(1.32,mg=.40,fg=.60,dk=.42)
