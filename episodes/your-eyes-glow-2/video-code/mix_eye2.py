from mlib import *
X=Mix('eye2');X.voice();S,E,wd,D=X.S,X.E,X.wd,X.D;K=Kit(X,12)
C=[(57,60,64),(53,57,60),(55,59,62),(52,55,59)];B=[33,29,31,28];L=[76,0,79,0,81,79,76,0,74,0,76,72,0,71,0,0];BB=lambda a,b,g=1,bp=114:K.band(a,b,C,L,B,bp,g,'bell')
gl=lambda t,g=1:(K.slide(500,1900,.4,t,.05*g),K.arp([84,88,91,96],t+.05,.05,.07*g))
K.arp([72,76,79],.05,.08,.1);BB(.1,S(5)-.3);[K.fx(knock(i+3,1300),wd(0,'laughs')+.1+i*.16,.25) for i in range(5)]
gl(wd(2,'glowed')-.2,.8);gl(wd(3,'glowed')-.2,.8);K.rumble(S(3),E(3),.15);gl(wd(4,'glowed')-.2,1);[K.fx(bub(.3,i) if False else pop(300+i*90),S(4)+1+i*.25,.25) for i in range(5)]
K.steps(S(5),S(6),.35,.2);K.pad(S(6),E(8),(48,52,55),.04);gl(wd(7,'glowed')-.1,1.2);K.fx(stab((60,64,67),.4),E(8)+.05,.15);K.low([67,64],E(8)+.1,.15,.08,.4)
BB(S(9)-.1,S(10)-.2,.8,104);K.pad(S(10),D,(45,48,52),.05);[K.fx(nz(1,80,400,i)*bump(int(SR)),wd(10,w)+.1,.25) for i,w in enumerate(('mom','dad','dog'))]
K.heart(S(11),D-.3,.7,.28);K.fx(boom(44,1.6),wd(11,'under')-.05,.35);K.low([57,56,55,51],E(11)+.1,.2,.12,.9);K.fx(stab((45,48,51),.7),S(12)+.1,.25);K.wind(S(12),D,.08)
X.out(float(sys.argv[1]),mg=.5,fg=.45,dk=.36)
