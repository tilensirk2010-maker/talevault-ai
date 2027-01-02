import sys;n='lit';sys.path.insert(0,'../t5')
from mlib import *
X=setup(n);S,E,wd,D=X.S,X.E,X.wd,X.D;k=Kit(X,12)
box_=[69,76,72,76,69,77,72,77,67,74,71,74,64,72,69,71]
def mbox(a,b,g=.07,d=.5,tr=0,s=1.2):
    for i,x in enumerate(np.arange(a,b,d)):k.mu(bell(box_[i%16]+tr,s),x,g)
def hum(a,b,g=.03):
    q=int((b-a)*SR);e=np.minimum(1,np.arange(q)/(.3*SR))*np.minimum(1,(q-np.arange(q))/(.25*SR));k.fx(sum(np.sin(2*pi*f*np.arange(q)/SR) for f in(49,73.5,98.4))*e,a,g)
C=[(57,60,64),(53,57,60),(48,52,55),(55,59,62)];B=[45,41,48,43];L=[76,0,72,0,69,0,72,0,77,0,74,0,71,0,0,0]
def knock3(l):
    for x,g in l:
        k.fx(knock(7,700),x,1.0*g);k.fx(boom(60,.18),x,.5*g)
kn=lambda i:[(wd(i,'three')+.02,1),(wd(i,'knocks'),1),(wd(i,'knocks')+.27,1),(wd(i,'one')+.12,.45)]
off=lambda t,i=0,v=1:(k.fx(tick(900,30),t,.9*v),k.fx(pop(200-12*i),t+.05,.7*v),k.slide(300-15*i,80,.3,t+.02,.06*v))
k.wind(0,S(15),.05,500)
# opening, as the user heard it
k.fx(boom(38,1.6),.02,.7);k.pad(0,S(1),(45,52,57,60),.055);k.rumble(0,S(0)+1.6,.22);mbox(.25,S(3)-.1,.075)
on=wd(0,'on');k.fx(tick(900,30),on,.6);k.arp((64,69,72,76),on+.02,.06,.09)
k.pad(S(1)-.1,S(2),(41,48,53,57),.05);k.low((57,56),S(1)+.15,.16,.06,.4)
k.fx(whoosh(.5,6),S(2)-.15,.35);k.pad(S(2)-.1,S(3)+.3,(40,47,52,55),.055);k.rumble(S(2)+.3,S(3),.25)
g=S(3)+.2;off(g);a=g+.3;hum(a,E(4),.03);k.rumble(a,E(3)+.1,.12);k.fx(whoosh(1.9,12,70,700),a,.28);k.fx(boom(36,1.8),E(3)+.08,.9);k.heart(E(3)+.1,S(4)+.2,.62,.3)
k.rumble(S(4),wd(4,'and'),.14);k.slide(90,70,.8,wd(4,'lights'),.05)
# funny part: clarinet and plucks
k.band(S(5)-.05,S(7)-.15,C,L,B,bpm=108,g=.8,lead='clar',hat=0)
k.breath(S(5)+.1,.35,.8,.5);k.breath(S(5)+1.1,.35,.8,.5);k.fx(bell(93,.5),wd(5,'sunglasses'),.12)
k.cash(wd(6,'pays')+.1,.14);k.cash(wd(6,'and',2) if 0 else wd(6,'second')-.1,.12);k.fx(pop(520),wd(6,'first')+.45,.4);k.low((62,61),wd(6,'first')+.5,.14,.05,.3)
# Nora counts
k.pad(S(7)-.1,S(8),(57,60,64,69),.05);k.arp((69,72,76),S(7),.07,.1)
t0=wd(7,'houses')-.3;t0=wd(7,'ten')-.05;e0=E(7)+.05
for i in range(10):k.fx(bell([69,71,72,74,76,77,79,81,83,84][i],.5),t0+(e0-t0)*i/10,.12);k.fx(pop(500+40*i),t0+(e0-t0)*i/10,.25)
k.pad(S(8)-.1,S(11)-.2,(53,57,60,65),.05);mbox(S(8),S(9)-.2,.05,.45);knock3(kn(9));mbox(E(9)+.35,S(11)-.3,.05,.4,12)
# the light goes out, moths
k.pad(S(11)-.1,S(12),(45,52,56,60),.05);off(wd(11,'out')+.02);k.fx(boom(38,1.2),wd(11,'out')+.25,.5)
k.band(S(12)-.05,S(13)-.1,C,L,B,bpm=116,g=.75,lead='clar',hat=0);q=int((S(13)-S(12)-.3)*SR);k.fx(nz((S(13)-S(12)-.3),200,1600,5)*(.5+.5*np.sign(np.sin(2*pi*17*np.arange(q)/SR))),S(12)+.1,.05);k.fx(knock(55,1200),wd(12,'ticket')+.3,.8);k.cash(wd(12,'ticket')+.35,.1)
# counting down, each time deeper
def count(i,ws,base):
    for j,w_ in enumerate(ws):x=wd(i,w_)+.04;off(x+.1,base+j,.35);k.fx(boom(44-base-j,.8),x+.12,.15)
count(13,('nine','eight','seven'),0);k.pad(S(13)-.1,S(15)-.1,(45,51,57),.05);hum(S(13),S(15)-.1,.03);k.rumble(S(14),S(15)-.1,.25);k.fx(whoosh(1.6,11,70,600),S(14)+.1,.35)
# morning
k.fx(bell(81,.8),S(15),.12);k.pad(S(15)-.05,S(17)-.15,(60,64,67),.04)
for i in range(3):k.slide(hz(93+i%2*3),hz(95),.07,S(15)+.2+i*.2,.05)
k.band(S(15),S(17)-.2,[(60,64,67),(57,60,64),(53,57,60),(55,59,62)],[79,0,76,0,72,0,76,0,77,0,74,0,71,0,0,0],[48,45,41,43],bpm=104,g=.7,lead='clar',hat=0)
k.steps(S(15)+.2,wd(15,'in'),.42,.3)
for i in range(3):k.fx(pop(420+90*i),wd(15,'raincoat')+[-.3,.42,.84][i],.35)
k.cash(wd(16,'paid')+.1,.16);k.fx(bell(86,1.5),wd(16,'old'),.16)
# six to one, music grows
count(17,('six','five','four'),3);hum(S(17),S(19),.015);k.rumble(S(17),E(17),.10);k.pad(S(17)-.1,S(19)-.2,(45,51,56,60),.055);k.tk(S(17),S(19)-.3,.33,.07)
h=E(17)+.0;h=wd(17,'church')+.05;k.crash(E(17)+.02,.2);k.fx(bell(57,2.2),E(17),.14);k.fx(bell(56,1.8),E(17)+.1,.18)
count(18,('three','two','one'),6)
k.fx(whoosh(.5,8),S(19)-.5,.4);k.heart(S(19)-.35,S(22)-.1,.72,.22);k.rumble(S(19)-.3,S(22)-.15,.12);hum(S(19)-.3,S(22)-.12,.018);k.pad(S(20)-.1,S(21),(44,50,56,59),.05)
b=wd(21,'pulled');k.fx(nz(.7,500,5000,5)*bump(int(.7*SR)),b-.05,.22);off(E(21)+.02,9,.8)
# it stops: everything stops
k.fx(boom(34,2.0),S(22)-.05,.8);tt=wd(22,'and');k.slide(64,48,1.4,tt,.09);k.fx(whoosh(1.9,13,60,500),tt,.35);k.pad(tt,S(23),(45,52,57),.045)
# the photo: the theme, slow
k.pad(S(23)-.1,S(24)+2.3,(53,57,60,64),.05);mbox(S(23)+.1,wd(24,'lost')-.1,.055,.56)
l=wd(24,'lost');k.wind(l-.1,S(25)-.1,.22,900);k.fx(nz(S(25)-l,300,3000,6)*(.5+.5*np.sin(2*pi*.6*q_(S(25)-l))),l,.10);k.fx(boom(38,1.8),wd(24,'sea'),.5);off(wd(24,'ago')-.05,6)
k.pad(S(25)-.05,S(26)-.1,(45,52,57,60),.045);k.fx(bell(69,2),S(25),.1);k.fx(whoosh(.9,9,150,1800),E(25)-.75,.4);k.fx(stab((57,60,64,69),.9),E(25)-.1,.09)
# to the roof: big
c=[(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62)];T=(S(28)-1.0-S(26))/6
for i in range(6):
    a=S(26)+i*T;k.pad(a,a+T+.15,c[i%4],.05);k.fx(boom(c[i%4][0],.5),a,.4)
    for j in range(4):k.mu(pluck(c[i%4][j%4]+12,.3,.7,7),a+j*T/4,.24)
k.steps(S(26),S(26)+1.25,.14,.32);k.wind(S(26),S(28)-.9,.12,800);k.fx(bell(81,1.4),wd(26,'high'),.14)
# nothing: only wind, then the knock
k.wind(S(28)-1.0,S(29)+.2,.10,450);k.fx(bell(57,2.4),S(28)-.02,.08)
knock3(kn(30));k.pad(E(30)+.1,S(31)+.1,(53,57,60,65),.045)
o=S(31)-.5-.45;k.slide(190,310,.55,S(31)-.4,.045);k.fx(nz(.4,300,1500,5)*bump(int(.4*SR)),S(31)-.35,.2)
H=[(53,57,60,65),(55,59,62,67),(57,60,64,69),(48,55,60,64)];i=0;st=(wd(35,'light')-S(31))/10
for i in range(10):
    a=S(31)+i*st;k.pad(a,a+st+.4,H[i%4],.05)
    for z,m in enumerate(H[i%4]):k.mu(pluck(m+(12 if i>3 else 0),1.6,.4,2),a+z*st/4,.2)
    if i>=3:k.mu(bell([77,79,81,79,77,84,83,81,79,76][i],1.6),a,.09)
for i in range(8):k.fx(drop() if 'drop' in globals() else pop(900+70*(i%3)),S(31)+.1+i*.19,.13)
k.arp((72,76,79,84),S(33)-.05,.08,.12);k.cash and None
f=wd(34,'off')+.06;k.fx(tick(900,30),f,.9);k.fx(pop(200),f+.04,.5)
x=wd(35,'light');k.arp((72,76,79,84,88),x-.02,.04,.14);d=wd(35,'dark');off(d-.02,4);k.fx(boom(36,1.6),d+.05,.7);hum(d,D,.03);bk=E(35)+.55;k.fx(tick(900,30),bk,.7);k.arp((64,69,72),bk+.03,.07,.11);k.rumble(bk,D,.22)
X.out(1.36,mg=.42,fg=.60,dk=.42)
