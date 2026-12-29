from dsnd import *
X=DM('p4');S,E,wd,fx,mu=X.S,X.E,X.wd,X.fx,X.mu;A=lambda i,w,n=0:wd(i,w,n)-.08
sw=lambda t,g=.22,p=0,d=.35:fx(whoosh(d,int(t*11)%97,400,4500),t-d*.6,g,p)
fx(wind(S(8),4),0,.16);mu(drum(46,1,3),.03,.9);sad(X,0,S(3)-.05,1.4,.62);t=S(1);sw(t+.05,.2);sw(A(2,'just'),.2);fx(bell(74,2),A(2,'egg'),.06)
a=S(3);sad(X,a,S(4)-.05,1.2,.62,2);fx(steps(.8,.35),a+.2,.25)
# nights: the tune grows with each night
tune(X,S(4),S(5)-.03,.62,.8,piano,0,.5,.5);tune(X,S(5),S(6)-.03,.60,.9,piano,0,.9,.8,2);tune(X,S(6),S(7)-.03,.60,1.0,flute,0,1.0,.8,0);tune(X,S(7),S(8)-.03,.60,1.0,flute,0,1.0,.8,4)
for i in(4,5,6,8,9):fx(bell(74+{4:0,5:2,6:4,8:7,9:12}[i],2),S(i),.07);fx(drum(60,.7,5),S(i),.6)
fx(steps(1.1,.36),S(5)+.1,.25);fx(nz(.6,400,2500,5)*bump(int(.6*SR)),A(5,'blanket')-.1,.30);fx(steps(1.6,.42),S(6),.25);fx(fire(S(10)-S(6),5),S(6),.10);fx(knock(4,800),A(6,'down')+.25,.4)
a=S(8);tune(X,a,S(10)-.03,.56,1.35,strs,0,1.2,.9,0,.6);[mu(choir(m,3.2),a,.12) for m in(62,66,69)];[mu(choir(m,4.0),S(9),.15) for m in(62,66,69,74)];[fx(flame(.25,i),a+.2+i*.17,.10,(-.5,.5)[i%2]) for i in range(9)];fx(crowd(2.2,3),S(9),.07);fx(nz(.5,400,2500,5)*bump(int(.5*SR)),A(9,'he')+.3,.30);fx(steps(.5,.3),A(9,'even'),.3)
# morning: almost silence
a=S(10);fx(wind(S(12)-a,7),a,.12);mu(strs(74,A(10,'went')-a,4000,.8,.6),a,.09);low(X,a,A(10,'went'),38,.4);[fx(nz(.5,700,3500,i)*np.exp(-q_(.5)*7),A(10,'went')+.05*i,.10) for i in range(6)];[mu(piano(m,3),S(11)+i*.9,.22) for i,m in enumerate((66,62,59))]
z=A(12,'sneezed');[mu(drum(44,.5,7),z-1.35+i*.62+j,.65) for i in(0,1) for j in(0,.2)]
sn=resample_poly(sneeze(),17,10);fx(sn,z-.42,.75);fx(roar(.5,120,3),z+.02,.30);fx(flame(.8,3),z+.05,.4);fx(boom(50,1.4),z+.05,.9);[fx(bell(m,2),z+.25+i*.09,.06) for i,m in enumerate((74,78,81,86,90))]
tune(X,z+.55,S(14)-.03,.44,1.6,brass,0,1.2,1,0,1.2,1);[mu(choir(m,3.4),z+.55,.18) for m in(62,66,69,74)];fx(crowd(S(14)-E(13)+.4,3),E(13)-.1,.36);fx(chirp(.6),S(13)+.4,.14);fx(roar(1.2,90,5),E(13)+.2,.22)
# king: a small joke
a=S(14);[fx(pluck(m,.6,.7,4),a+i*.27,.26,(-.2,.2)[i%2]) for i,m in enumerate([50,57,54,57,50,57,54,57,48,55,52,55,45,52,49,52,50,57,54,57,50,57,54,57,48,55,52,55,45,52,49,52][:int((S(17)-a)/.27)])]
t=A(14,'crown');q=q_(.55);fx(np.sin(2*pi*np.cumsum(900-900*q)/SR)*bump(len(q)),t-.2,.12);[fx(steel(.5,1900+i*200),x,.22/(1+i*.5)) for i,x in enumerate((A(14,'that')+.05,A(14,'that')+.35,A(14,'that')+.55))]
for i in range(int((S(17)-S(15))*1.9)):
    x=np.ceil(S(15)*1.9)/1.9+(i+.74-1)/1.9
    if x>S(15):fx(knock(i%5,1700),x,.42);fx(steel(.12,2600),x,.05)
fx(growl(1.3,7),S(16)+.35,.45);fx(growl(1.0,9),A(16,'very')+.15,.30)
# years later
a=S(17);tune(X,a,S(19)-.03,.58,1.0,flute,0,1,1);[fx(chirp(3.2+.3*(i%2)),a+.4+i*.9,.02,(-.6,.6)[i%2]) for i in range(5)];k=A(17,'knocked');[fx(knock(3,900),k+i*.22,.75) for i in range(3)];low(X,S(19),S(20),38,.6);[mu(piano(m,2.6),S(19)+i*.65,.22) for i,m in enumerate((69,66,62))]
a=S(20);tune(X,a,S(22)-.03,.60,1.2,piano,0,1.1,.9);fx(nz(.6,900,4500,3)*bump(int(.6*SR)),a+.6,.14);[mu(choir(m,2.6),S(21),.10) for m in(62,66,69)]
a=S(22);Hit(X,a,.6,38);fx(roar(1.1,76,2),a,.22);t=A(22,'the',1);tune(X,t,X.D-.1,.46,1.15,strs,0,1.2,1,0,1,1);[mu(choir(m,2.4),t,.17) for m in(62,66,69,74)];[fx(wing(.5,i),t+.1+i*.7,.4) for i in range(3)]
h=S(23)+.55;fx(crack(6,10),h,.5);fx(wood(3),h,.14);fx(chirp(1.3),h+.35,.16);fx(sneeze(),h+.95,.38);fx(chirp(1.5),h+2.1,.14);fx(purr(1.2),h+1.9,.18);[fx(bell(m,1.8),h+1.35+i*.09,.05) for i,m in enumerate((78,81,86))];[mu(choir(m,2.6),h+.4,.15) for m in(62,66,69,74)]
X.out(1.5,mg=.32,fg=.34,rev=(1.8,4200,.22),dk=.38)
