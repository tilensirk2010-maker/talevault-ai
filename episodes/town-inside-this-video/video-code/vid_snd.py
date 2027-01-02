import sys;n='vid';sys.path.insert(0,'../t5')
from mlib import *
X=setup(n);S,E,wd,D=X.S,X.E,X.wd,X.D;k=Kit(X,21)
C=[(64,67,72),(65,69,72),(62,65,71),(64,67,72)];B=[48,53,55,48];L=[76,0,79,0,81,0,79,0,77,0,74,0,72,0,0,0];L2=[79,76,0,79,81,0,79,0,77,74,0,77,76,0,72,0]
Cm=[(57,60,64),(53,57,60),(55,59,62),(52,56,59)];Bm=[45,41,43,40];Lm=[69,0,72,71,69,0,0,0,67,0,71,69,68,0,0,0]
# opening, the same as the one the user chose
k.pad(.0,S(0)+1.3,(57,64,69,72),.05);k.low((45,52),.05,1.2,.08,1.1)
k.fx(boom(46,1.0),.02,.8);k.fx(bell(81,1.6),.12,.14)
c=S(0)+.52*(E(0)-S(0));k.fx(whoosh(.55,9,200,2600),c-.12,.7);k.fx(pop(420),c+.42,.5)
k.band(c+.1,S(3)+.2,C,B,L,bpm=112,g=.9,lead='clar') if 0 else k.band(c+.1,S(3)+.2,C,L,B,bpm=112,g=.9,lead='clar')
k.fx(whoosh(.25,5),wd(1,'not')-.08,.4);k.fx(pop(600),wd(1,'not')+.05,.5);k.fx(stab((60,61,66),.5),wd(1,'not')+.05,.10)
k.fx(whoosh(.5,6),S(2)-.15,.5)
# the end
k.pad(S(3),E(3)+.3,(45,52,57,60),.06);k.rumble(S(3)+.5,E(3)+.3,.18);k.fx(boom(41,1.4),wd(3,'end'),.9)
k.band(S(4)-.1,S(5)-1.0,C,L2,B,bpm=120,lead='clar');k.tk(wd(4,'seventy')-.1,S(5)-1.0,.5,.2)
# swipe
k.fx(whoosh(.8,9,120,2200),S(5)-1.0,1.0);k.rumble(S(5)-.95,S(5),.5);[k.fx(knock(40+i,1400),S(5)-.75+i*.1,.45,k.r.uniform(-.6,.6)) for i in range(7)]
k.fx(whoosh(.5,7),S(5)+.4,.5);k.fx(whoosh(.5,7),S(5)+1.1,.4)
k.pad(S(6)-.1,S(8)-.1,(57,60,64),.045);k.fx(nz(1.3,1500,6000,4)*.5,E(6)+.15,.14);k.low((64,63,62,61),E(7)-.1,.14,.07,.4)
# pause: music stops dead
fz=wd(8,'freeze')+.1;k.band(S(8)-.05,fz,C,L2,B,bpm=132,lead='bell');k.fx(tick(900,30),fz,1.0);k.fx(pop(200),fz,.8)
k.fire(S(9)-.1,S(10)-.15,.05);k.fx(bell(84,.5),S(9)+.2,.08)
k.band(S(10),S(10)+1.7,C,L,B,bpm=112,g=.8,lead='clar');sz=S(10)+.66*(E(10)-S(10));k.breath(sz-.55,.6,.5,1.6);k.fx(nz(.25,900,6000,9)*np.exp(-q_(.25)*12),sz,1.0);k.fx(tick(900,30),sz+.3,1.0);k.fx(pop(200),sz+.3,.8)
for i in range(3):k.fx(bell(96+i%2*2,.1),S(11)+.35+i*.09,.12)
k.tk(S(11),E(11)+.1,.16,.12)
k.band(S(12)-.05,E(12)+.02,C,L2,B,bpm=120,lead='clar')
# ---- silence E(12) .. S(13)
k.fx(pop(300),S(13)-.03,.3)
k.band(S(14)-.1,S(17)-.6,C,L2,B,bpm=138,g=1.05,lead='clar')
k.fx(boom(44,1),S(15)-.02,.5);k.jingle(S(15)+.2,S(15)+.9,.04);k.slide(160,120,.3,S(16)+.3,.1);k.slide(170,130,.3,S(16)+.9,.1)
k.crash(S(17)-.55,.7);k.rumble(S(17)-.5,S(17)+.8,.5);k.fx(whoosh(1.5,13,80,900),S(17)-.5,.8);k.slide(260,900,1.2,S(17)-.4,.06);k.low((60,59,58),wd(17,'no')+.2,.2,.07,.7)
# grandma: small music box waltz
W=[(60,64,67),(57,60,64),(53,57,60),(55,59,62)];k.band(S(18)-.1,S(20)-.1,W,[76,0,72,0,79,0,76,0,77,0,72,0,74,0,71,0],[48,45,41,43],bpm=96,g=.8,lead='bell',hat=0)
for x in(S(19)+.5,S(19)+1.3):k.fx(bell(99,.25),x,.10);k.fx(knock(int(x*3),1600),x,.3)
k.steps(S(20)-.1,S(20)+.4,.1,.35);k.fx(stab((57,60,63),.6),wd(20,'end'),.14)
k.fx(bell(84,.9),S(21)-.05,.08)
# the plan, big
def plan(a,b):
    t=a;i=0
    while t<b-.05:
        k.mu(pluck(Bm[(i//8)%4]-0,.3,.8,6),t,.42);k.mu(pluck(Bm[(i//8)%4]+12,.25,.7,8),t+.11,.2)
        if i%4==0:k.fx(boom(50,.4),t,.28)
        if i%2==0:[k.mu(clar(m,.4),t,.03) for m in Cm[(i//8)%4]]
        t+=.22;i+=1
plan(S(22)-.05,S(24)-1.0);k.steps(S(23)-.1,S(23)+1.3,.16,.3);k.slide(120,90,.9,S(23)+1.6,.1);k.fx(whoosh(.9,7,80,900),S(23)+1.7,.6)
# rewind
a,b=S(24)-1.0,S(24)-.04;q=q_(b-a);k.fx(np.sin(2*pi*np.cumsum(700+900*np.abs(np.sin(2*pi*7*q)))/SR)*bump(len(q))**.4,a,.10);k.fx(nz(b-a,1500,7000,3)*(.5+.5*np.sign(np.sin(2*pi*13*q))),a,.22);k.fx(tick(900,30),b,.7)
plan(S(24),S(25)-.05);k.steps(S(24)+1.2,S(25)-.1,.16,.25)
k.arp((72,76,79,84,88),S(25)-.05,.07,.14);k.band(S(25)+.05,S(26)-.1,C,L2,B,bpm=140,g=1.1,lead='clar')
br=wd(26,'broke')+.12;k.slide(200,260,.9,S(26)-.1,.07);k.tk(S(26),br,.12,.1);k.fx(pop(160),br,1.0);k.fx(nz(.2,500,5000,8)*np.exp(-q_(.2)*18),br,.9)
j=wd(27,'jumped');k.fx(whoosh(.8,10,120,2600),j-.1,.6);k.crash(j+.55,.32);k.fx(boom(38,1.8),wd(27,'forward'),.4);k.fx(stab((57,60,63,66),.9),wd(27,'forward'),.07)
k.tk(S(28)-.2,S(30),.5,.2);k.heart(S(28),S(30)-.1,.9,.25);k.pad(S(28)-.2,S(30)+.2,(45,52,57,60),.06);k.steps(S(29)-.05,S(30)-.1,.15,.22)
k.pad(S(30),S(31),(57,60,64),.05)
k.fx(nz(1.1,1800,8000,6)*bump(int(1.1*SR)),S(31)+.3,.45);k.jingle(S(31)+.35,S(31)+1.2,.03)
k.pad(S(31)+1.0,S(33)+.1,(53,60,65,69,72),.06);k.arp((65,69,72,77,81,84),S(31)+1.6,.13,.1);k.fx(bell(77,2),S(32),.12)
# warm theme to the end
H=[(60,64,67,76),(57,60,64,72),(53,57,60,69),(55,59,62,71)];t=S(33);i=0;st=(S(39)-S(33))/8
for i in range(8):
    a=S(33)+i*st;k.pad(a,a+st+.5,H[i%4],.045)
    for z,m in enumerate(H[i%4]):k.mu(pluck(m,1.8,.35,1.8),a+z*.3,.2)
k.fx(whoosh(.5,7),S(35)+.47*(E(35)-S(35)),.35);k.fx(pop(520),S(35)+.47*(E(35)-S(35))+1.0,.5)
k.fx(nz(.85,2200,7000,12)*bump(int(.85*SR)),S(38)+.35,.32);k.fx(bell(84,1.4),S(38)+1.2,.12)
dk=wd(39,'dark')+.28;k.pad(S(39),dk,(48,55,60,64),.05);k.slide(420,60,.5,dk-.45,.10);k.fx(boom(40,.6),dk-.02,.5)
# ---- black silence, morning
g=S(40)-.12;k.arp((72,76,79,84),g,.08,.14);k.band(g+.1,D-1.05,C,L2,B,bpm=126,lead='clar')
for i,m in enumerate((91,93,91,95)):k.slide(hz(m),hz(m)*1.15,.07,g+.25+i*.16,.05)
k.slide(180,520,1.0,D-1.05,.05);k.pad(D-1.05,D,(57,64,69,72),.05);k.fx(whoosh(1.0,7,80,700),D-1.05,.4)
# absolute silence when the sound is off and when it is dark
def cut(a,b):
    a,b=int(a*SR),int(b*SR);e=np.ones(X.N);e[a:b]=0;r=int(.03*SR);e=np.minimum(e,1);e=np.convolve(e,np.ones(r)/r,'same');X.MU[:]*=e[:,None];X.FX[:]*=e[:,None]
X.out.__func__
cuts=[(E(12)+.04,S(13)-.05),(fz+.15,fz+.0)]
X.out(1.36,mg=.42,fg=.60,dk=.42)
from scipy.io import wavfile as wf
sr,m=wf.read('vid/mix.wav');m=m.astype(float);e=np.ones(len(m))
for a,b in((E(12)+.06,S(13)-.06),(dk+.25,S(40)-.13)):e[int(a*sr):int(b*sr)]=0
r=int(.05*sr);e=np.convolve(e,np.ones(r)/r,'same');wf.write('vid/mix.wav',sr,(m*e[:,None]).astype(np.int16))
print('silence',round(S(13)-E(12),2),'black',round(S(40)-.12-dk,2))
