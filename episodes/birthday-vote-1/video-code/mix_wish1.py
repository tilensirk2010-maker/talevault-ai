from mlib import *
X=Mix('wish1');X.voice();S,E,wd,D=X.S,X.E,X.wd,X.D;K=Kit(X,15)
C=[(60,64,67),(57,60,64),(65,69,72),(67,71,74)];B=[36,33,41,43];L=[79,0,76,0,77,76,74,0,72,0,74,76,72,0,0,0];BB=lambda a,b,g=1,bp=110:K.band(a,b,C,L,B,bp,g,'bell')
on_=lambda t,g=.1:K.fx(tick(2400,90),t,g)
BB(.1,S(1)-.2);[on_(wd(0,'yes')-1.5+i*.15) for i in range(12)];K.fx(nz(.5,500,3000,3)*bump(int(.5*SR)),S(1)+.6,.3);K.fx(stab((45,51,57),.5),wd(1,'yes')+.1,.2);[on_(wd(1,'town')+i*.08) for i in range(12)]
BB(S(2)-.1,S(5)-.2,.9,114);on_(wd(2,'on'),.2);[on_(wd(3,'three')+i*.2,.15) for i in range(3)];K.low([62,60],wd(3,'no')+.2,.15,.09,.5);[on_(wd(4,'every')+i*.06) for i in range(12)];K.arp([79,84,88],wd(4,'went'),.08,.1)
K.jingle(S(5),S(6)-.2,.03);K.pad(S(5),S(6),(48,52,55),.04);K.fx(nz(.6,400,3000,8)*bump(int(.6*SR)),wd(5,'blew'),.4)
K.fx(stab((45,48,51),.6),E(6)-.2,.25);[K.fx(knock(i,1200),S(7)+.1+i*.15,.25) for i in range(4)];K.heart(wd(7,'looked'),E(8),.7,.4)
on_(wd(8,'one'),.25);[on_(wd(8,'ten')+i*.05,.15) for i in range(10)];[on_(wd(8,'whole')+i*.05,.15) for i in range(12)];K.fx(boom(55,1),wd(8,'whole'),.28)
K.pad(S(9),D,(45,48,52),.05);[K.fx(knock(9+i,700),wd(9,'three')+i*.35,.5) for i in range(3)];K.low([60,57,56],E(10),.2,.1,.7);K.wind(S(11),D,.07);K.tk(S(11)+.5,D-.3,.5,.12)
X.out(float(sys.argv[1]),mg=.5,fg=.45,dk=.36)
