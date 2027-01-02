import sys;n='G';sys.path.insert(0,'../t5')
from mlib import *
X=setup(n);S,E,wd,D=X.S,X.E,X.wd,X.D;k=Kit(X,21)
def paper(t,d=.3,g=.3):
    q=int(d*SR);r=np.random.default_rng(int(t*91));x=nz(d,900,7500,int(t*13));e=np.repeat(r.uniform(.15,1,int(d*60)+1),SR//60)[:q];e=np.pad(e,(0,q-len(e)))
    k.fx(x*e*bump(q)**.7,t,g)
def bub(d,s):r=np.random.default_rng(s);q=q_(.13);f=r.uniform(330,620);return np.sin(2*pi*(f*q+2600*q*q))*np.exp(-q*24)*np.minimum(1,q/.006)
def slap(t,g=1):k.fx(knock(7,900),t,.8*g);k.fx(boom(70,.16),t,.6*g);paper(t,.12,.35*g)
def squeak(t,f=1500,d=.16,g=.06):m=int(d*SR);k.fx(np.sin(2*pi*np.cumsum(np.linspace(f,f*1.35,m)+60*np.sin(np.arange(m)/SR*2*pi*38))/SR)*bump(m),t,g)
def toot(t,g=.08):
    q=q_(.5)
    for m in(74,77,81):k.fx(np.sin(2*pi*hz(m)*q)*np.minimum(1,q/.04)*np.minimum(1,(q[-1]-q)/.1)*(1+.2*np.sin(2*pi*9*q)),t,g)
# ---------- sly band
C=[(57,60,64),(57,60,64),(53,57,60),(52,56,59)];B=[45,45,41,40];L=[69,0,72,71,69,0,64,0,65,0,69,68,0,71,68,0]
C2=[(57,60,64),(50,53,57),(52,56,59),(57,60,64)];B2=[45,38,40,45];L2=[76,0,74,72,0,74,0,69,71,0,72,71,69,0,0,0]
k.band(.1,S(1)-.2,C,L,B,bpm=126,g=.55,lead='clar')
s=wd(0,'sold')+.04;slap(s+.05,.55);k.cash(s+.3,.1)
h=wd(1,'his');k.low((57,56,57),S(1)+.02,.12,.05,.3);k.fx(pop(520),h+.05,.35);k.fx(bell(88,.7),h+.1,.14)
k.band(S(2),S(4)-.2,C,L[4:]+L[:4],B,bpm=126,g=.75,lead='clar');k.steps(S(2)+.3,S(4)-.3,.17,.12);slap(wd(3,'paris'),1)
for w in('nineteen','twenty','five'):k.fx(tick(1500,70),wd(3,w),.6);k.fx(knock(40,1600),wd(3,w),.3)
k.band(S(4)+.05,S(6)-.1,C2,L2,B2,bpm=126,g=.65,lead='clar');paper(wd(4,'opens')-.2,.42,.6)
k.slide(520,300,.45,wd(5,'old'),.05);slap(wd(5,'old'),.5)
for i in range(14):k.fx(knock(i*5,1400),wd(5,'costs')+.05+i*.07,.28);paper(wd(5,'costs')+.02+i*.07,.1,.2)
k.pad(S(6),S(7),(57,60,64),.05);k.slide(500,330,.6,wd(6,'how')+.1,.06);k.low((64,63,62,61),wd(6,'how')+.05,.16,.07)
k.band(S(7),wd(7,'how')-.05,C,L,B,bpm=126,g=.6,lead='clar');k.cash(wd(7,'how')+.02,.2);k.arp((69,73,76,81),wd(7,'much'),.06,.12)
k.band(S(8),S(13)-.15,C,L2,B,bpm=132,g=.75,lead='clar')
for i in range(3):slap(S(8)+i*.2,.32);k.fx(pop(420+i*90),S(8)+.03+i*.2,.25)
k.steps(S(9)+.1,E(9),.16,.14);k.fx(bell(84,.8),wd(9,'hotel')+.05,.13)
slap(wd(10,'paper')+.05,.6);paper(S(10)-.2,.3,.4)
k.fx(boom(60,.4),S(11)+.02,.4);k.low((45,45,44),wd(11,'very'),.14,.07,.35);k.fx(pop(700),wd(11,'face')+.14,.22)
for i in range(4):k.fx(pop(330+i*60),wd(12,'men')-.22+i*.13,.3)
k.fx(knock(4,900),S(13)+.02,.5);k.fx(knock(5,900),S(13)+.16,.5)
k.band(wd(13,'tower')-.05,S(15)-.15,C2,L2,B2,bpm=126,g=.5,lead='clar');k.slide(420,180,.6,wd(13,'coming'),.08)
k.fx(nz(.5,200,2400,6)*np.exp(-q_(.5)*6),S(14)+.05,.35);[k.fx(bell(m,.25),S(14)+.08+i*.07,.06) for i,m in enumerate((74,69,66,62,57))]
slap(wd(14,'for'),.9);k.cash(wd(14,'sale')+.08,.16)
k.tk(S(15),E(16),.42,.16);k.pad(S(15),E(15),(45,52),.05);k.fx(nz(.35,3000,9000,2)*bump(int(.35*SR)),wd(15,'shh')+.25,.06)
for i in range(4):k.fx(pop(500+i*40),wd(16,'course')-.05+i*.06,.18)
k.pad(S(17),E(17),(60,64,67),.05);k.fx(pop(300),wd(17,'tower')+.1,.4);k.fx(pop(330),wd(17,'tower')+.18,.3);[k.fx(pop(640+i*90),wd(17,'yet')+i*.08,.3) for i in range(3)];k.slide(330,620,.3,wd(17,'either')+.1,.07)
# fish
C3=[(55,59,62),(55,59,62),(50,54,57),(50,54,57)];B3=[43,43,38,38];L3=[67,0,71,0,74,0,71,69,0,66,0,69,62,0,0,0]
k.band(S(18),wd(19,'fish')-.1,C3,L3,B3,bpm=116,g=.7,lead='clar')
f=wd(19,'fish');k.fx(pop(260),f,.6);[k.fx(bub(.12,i),f+.12+i*.11,.4) for i in range(6)];k.fx(nz(.4,500,3500,9)*np.exp(-q_(.4)*9),f,.25)
for i in range(3):k.fx(nz(.13,900,4500,40+i)*bump(int(.13*SR)),wd(20,'smells')+.02+i*.2,.3)
k.tk(S(20),E(22),.34,.2);k.pad(S(20),S(23),(45,51),.06);k.low((57,60,63),S(21),.16,.08,.3);k.low((60,63,66),S(22),.14,.1,.3)
k.heart(S(23),wd(23,'prison')-.1,.62,.55);k.pad(S(23),wd(23,'prison'),(44,50,51),.06)
p=wd(23,'prison');k.fx(boom(52,1.1),p,.36);[k.fx(bell(m,1.1),p+.01,.045) for m in(50,57,61,68)];k.fx(knock(3,2200),p,.4)
k.tk(S(24),wd(24,'crazy')-.1,.25,.2);z=wd(24,'crazy');k.mu(stab((57,61,64,67),.7),z,.16);k.fx(whoosh(.4,3),z-.25,.4)
k.low((57,60,64,63),S(25),.17,.08,.3);k.fx(pop(440),wd(25,'asks'),.3);k.cash(wd(25,'bribe')+.05,.14)
k.slide(300,300,.01,S(26),.01);k.tk(S(26),wd(26,'relaxes')-.1,.25,.2);r=wd(26,'relaxes');k.arp((67,71,74,79),r,.09,.13);[k.fx(bub(.12,20+i),r+.2+i*.12,.3) for i in range(5)];k.breath(r+.25,.12,.6)
k.band(S(27),S(29)-.05,C3,L3,B3,bpm=120,g=.6,lead='clar');k.arp((79,83,86),wd(28,'government'),.06,.1)
for i in range(7):paper(S(29)-.05+i*.07,.1,.3)
p=wd(29,'pays')+.08;slap(p,.5);k.cash(p+.2,.2)
# train
t0,t1=S(30)-.1,wd(30,'waits')-.2;toot(t0+.05,.07);toot(wd(30,'austria')+.35,.05)
for i,x in enumerate(np.arange(t0,t1,.125)):k.fx(nz(.1,300,3000,i)*np.exp(-q_(.1)*30),x,.42 if i%4==0 else .2)
k.band(t0,t1,C,L2,B,bpm=120,g=.5,lead='clar')
k.tk(wd(30,'waits')-.15,S(31)-.2,.33,.4)
for i in range(3):[k.fx(tick(4300,60)*.5,S(31)+.05+i*.42+j*.045,.3,.4) for j in range(4)]
k.wind(S(31)-.2,S(32)-.1,.09,600)
k.pad(S(32)-.1,S(33)-.1,(55,58,62),.07);k.arp((74,70,67,62),S(32)+.1,.3,.07);paper(wd(32,'ashamed'),.4,.25);[k.fx(bub(.1,50+i),wd(32,'anyone')+i*.13,.22) for i in range(3)]
k.band(S(33),S(34)-.1,C,L,B,bpm=136,g=.75,lead='clar');k.steps(S(33),S(33)+.6,.13,.15);slap(wd(33,'again')+.02,1.1);k.cash(wd(33,'again')+.15,.14)
u=wd(34,'not');k.mu(stab((44,50,53),.8),u,.12);k.fx(boom(50,.8),u,.35);k.fx(nz(.16,1200,6000,5)*bump(int(.16*SR)),wd(34,'fish')+.02,.35)
k.band(S(35)-.05,E(35)+.2,C2,[81,80,78,76,74,72,71,69]*2,B2,bpm=200,g=.8,lead='clar');k.steps(S(35)-.1,E(35)+.25,.09,.3);[k.fx(np.sin(2*pi*(2300+260*np.sign(np.sin(2*pi*22*q_(.28))))*q_(.28))*bump(int(.28*SR)),S(35)+i*.42,.05,-.4) for i in range(2)]
# new york
C4=[(53,57,60,63),(53,57,60,63),(58,62,65,68),(48,52,55,58)];B4=[41,41,46,36];L4=[72,0,75,72,0,68,70,0,72,0,77,75,72,0,70,0]
k.band(S(36)-.1,S(37)-.05,C4,L4,B4,bpm=140,g=.9,lead='clar');k.fx(nz(.05,800,5000,3)*0,0,0)
c=wd(37,'catch');slap(c,.6);k.mu(stab((53,57,60,63),.5),c,.14)
for i,x in enumerate(np.arange(S(37)+.05,E(37)+.2,.16)):k.fx(knock(i,500),x,.35);k.fx(nz(.06,1500,6000,i)*np.exp(-q_(.06)*40),x+.08,.2)
k.band(S(37),S(38)-.1,C4,L4,B4,bpm=140,g=.55,lead='clar')
k.tk(S(38)-.1,S(39),.5,.12);k.band(S(38),S(39)-.1,C,[57,0,0,60,0,59,57,0,56,0,0,57,0,0,0,0],B,bpm=112,g=.55,lead='clar',hat=0)
for i in range(3):paper(wd(38,'bedsheets')-.05+i*.22,.2,.3);k.fx(knock(i,400),wd(38,'bedsheets')+.12+i*.22,.3)
for i in range(4):squeak(wd(38,'climbs')+.1+i*.36,500+30*i,.18,.035)
k.fx(pop(300),wd(39,'stop'),.4);k.pad(S(39),S(40)-.1,(57,61,64,68),.05);[k.fx(pop(520+i*60),wd(39,'stop')+.05+i*.04,.18) for i in range(4)]
paper(wd(40,'rag')-.1,.2,.4);k.band(wd(40,'rag'),E(41)+.1,C,L2,B,bpm=140,g=.7,lead='bell')
for i,x in enumerate(np.arange(wd(40,'cleans')-.05,E(40),.21)):squeak(x,1500 if i%2 else 1150,.17,.06)
k.arp((84,88,91),wd(40,'windows')+.15,.06,.08)
for i,x in enumerate(np.arange(S(41),E(41)-.05,.13)):squeak(x,1900-90*i,.11,.05)
k.slide(1300,380,.9,S(41),.06)
k.pad(S(42)-.1,wd(42,'had'),(57,60,64),.05);h=wd(42,'had');slap(h,.5);k.fx(boom(55,.5),h,.25);a=wd(42,'again');[k.fx(bell(m,.25),a+i*.08,.12) for i,m in enumerate((86,91))];[k.fx(knock(9+i,3000),a+i*.08,.6) for i in range(2)]
# the strange part
k.pad(S(43)-.1,S(45)-.1,(45,52,57,59),.065);k.low((57,60,59,56),wd(43,'strange'),.24,.07,.5);k.fx(boom(44,1.2),S(43)-.1,.45)
for i in range(3):paper(S(44)+.05+i*.25,.18,.22)
k.tk(S(44),E(44),.5,.14);o=wd(44,'proof')+.5;paper(o-.1,.3,.5);[k.fx(nz(.04,800,4000,i)*bump(int(.04*SR)),o+.3+i*.07,.12,.3*np.sin(i)) for i in range(8)]
k.pad(S(45)-.1,S(47)-.1,(41,53,56,60),.065);b=wd(45,'book');k.fx(boom(48,1),b,.75);k.fx(whoosh(.4,4),b-.35,.4)
for w in('nineteen','sixty','one'):k.fx(tick(1500,70),wd(45,w),.5);k.fx(knock(41,1600),wd(45,w),.3)
k.fx(bell(45,3),wd(46,'already')-.05,.3);k.fx(bell(57,2.4),wd(46,'already')-.05,.1);k.wind(S(46)-.1,S(47),.1,500)
for i in range(4):k.fx(pop(300+i*50),wd(47,'who')-.25+i*.16,.25);k.fx(nz(.16,1800,6000,60+i)*bump(int(.16*SR)),wd(47,'who')+i*.18,.05,(-.5,.5)[i%2])
k.pad(S(47),wd(48,'victor')-.2,(45,52,58),.06);k.heart(S(48),wd(48,'victor')-.3,.6,.4)
v=wd(48,'victor');k.mu(stab((57,61,64,67),.8),v,.06);k.fx(bell(93,.9),v+.28,.16)
k.band(S(49),wd(51,'bought')-.12,C,L,B,bpm=112,g=.7,lead='clar')
k.fall(wd(49,'never'),wd(49,'never')+.6,.05);slap(wd(49,'never')+.62,.5);paper(S(50),.35,.5)
z=wd(51,'bought')+.02;k.fx(boom(44,1.5),z,.42);slap(z,.55);k.cash(z+.3,.2);k.mu(stab((45,57,61,64),1.1),z,.07)
k.band(S(52),E(52)-.1,C,L,B,bpm=126,g=.6,lead='clar');k.fx(pop(500),wd(52,'true'),.3);slap(wd(52,'trick'),.7)
e=E(52)+.1;k.low((64,63,64),e,.13,.11,.2);k.mu(pluck(45,1,.4,3),e+.45,.6);k.mu(stab((57,61,64),.5),e+.45,.11)
# paper sound for scene changes
for a in(5,6,7,9,11,12,14,16,18,20,23,26,28,30,32,34,36,39,42,43,45,47,49):k.fx(whoosh(.28,a),S(a)-.24,.22);paper(S(a)-.18,.2,.25)
X.out(1.36,mg=.42,fg=.6,dk=.45)
