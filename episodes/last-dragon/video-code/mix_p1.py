from dsnd import *
X=DM('p1');S,E,wd,fx,mu=X.S,X.E,X.wd,X.fx,X.mu;A=lambda i,w,n=0:wd(i,w,n)-.08
sw=lambda t,g=.22,p=0,d=.35:fx(whoosh(d,int(t*11)%97,400,4500),t-d*.6,g,p)
# hook
fx(fall(S(1),2),0,.10);Hit(X,.03,.9);fx(roar(1.25,72,2),.02,.5);fx(steel(1.0),A(0,'kill'),.10);Hit(X,A(0,'dragon'),.55,41);tense(X,0,S(1)-.05,50,1)
sw(S(1),.25);low(X,S(1),A(1,'that'),38,.9)
t=A(1,'that');tune(X,t,S(2)-.1,.5,1.0);fx(chirp(1.2),t+.3,.12,.2);fx(chirp(1.4),t+1.0,.10,.2)
# egg
a,b=S(2)-.05,S(4);fx(wind(b-a,3),a,.16);low(X,a,b,45,.8);[mu(piano(m,2.2),a+.3+i*1.15,.2,.1) for i,m in enumerate((69,67,64,62,60,64))];fx(knock(2,500),A(2,'found')+.4,.25);Hit(X,A(3,'dead'),.4,33)
# nine nights
a=S(4);tune(X,a,S(5),.52,.8,piano);n=(S(5)-A(4,'and'))/9.6;[fx(tick(1500+i*90,60),A(4,'and')+i*n,.14) for i in range(9)];[fx(bell(74+i,.8),A(4,'and')+i*n,.035) for i in range(9)]
a=S(5);z=A(5,'sneezed');fx(knock(3,900),a+.55,.3);fx(crack(4,3),a+.6,.18);fx(crack(5,4),z-.35,.22);mu(riser(z-a),a,.12);low(X,a,z,50,.5)
fx(crack(6,10),z,.4);fx(wood(3),z,.16);fx(sneeze(),z+.0,.30);fx(flame(.45,3),z+.08,.28);fx(chirp(1.3),z+1.05,.13)
tune(X,z+.25,A(7,'and'),.5,1.15);fx(chirp(1.2),S(6)+.55,.14);fx(chirp(1.5),S(6)+.95,.12);fx(wing(.12,2),S(6)+.3,.1);q=q_(.5);fx((np.sin(2*pi*np.cumsum(620+260*np.sin(pi*q/.5))/SR)+.4*np.sin(4*pi*np.cumsum(620+260*np.sin(pi*q/.5))/SR))*np.sin(pi*q/.5),A(7,'cat')+.1,.07,-.3)
t=A(7,'and');fx(tick(900,30),t+.22,.4);fx(wind(1.4,4),t,.10);low(X,t,S(8),40,.8);fx(whine(.7,1.5),t+.7,.10)
t=S(8);tune(X,t,S(11),.56,1.0,flute,0,1,1,4);fx(flame(2.4,5),t+.38,.22);[fx(bell(m,1.4),A(8,'blue')+i*.09,.05) for i,m in enumerate((78,81,86))]
fx(whoosh(.5,4,800,5000),S(9)+.5,.10);fx(purr(2.0),A(9,'and')+.2,.30);fx(purr(1.8),S(10)+.3,.14)
# grows
t=S(11);tune(X,t,A(12,'then'),.42,1.2,flute,0,1,1,0,.6);[(fx(pop(320-i*60),x,.4),fx(chirp(1.2-.25*i),x+.12,.14)) for i,x in enumerate((t+.05,A(11,'dragons'),A(11,'grow')))]
t=A(12,'broke');fx(wood(5),t,.75);fx(boom(60,.9),t,.8);fx(wood(6),t+.1,.4)
r=A(12,'broke',1);tune(X,A(12,'then'),S(13)-.1,.42,1.2,flute,0,1,1,4,.7);fx(wood(7),r,.8);fx(boom(52,1.2),r,.9);fx(wood(8),r+.18,.45);fx(growl(.8,4),r+.45,.22);[fx(knock(i,900),r+.5+i*.13,.25,(-.4,.4)[i%2]) for i in range(5)]
# war
a,b=S(13)-.05,S(15);Hit(X,a+.03,1.0,33);fx(fire(b-a,4),a,.42);tense(X,a,b,45,1.2,.27);fx(crowd(S(14)-a,5,1),a,.15);fx(crowd(b-S(14),7,1),S(14),.20);bl=sum(strs(m,1.1,2200,.05,.3) for m in(57,60,64))
fx(bell(57,2.5),A(13,'started'),.12);fx(brass(45,.8),A(14,'dragon'),.12);fx(boom(50,1.2),A(14,'dragon'),.6)
# farewell
a,b=S(15)-.05,S(18)-.1;fx(wind(b-a,6),a,.20);[fx(wing(.6,i),a+.15+i*.68,.42) for i in range(5)];sad(X,a+.05,b,1.15,.60);fx(whine(1.0,.8),S(17)+.55,.16);fx(whine(1.1,.62),S(17)+1.35,.13);t=A(17,'she',1);[fx(wing(.6,i+7),t+1.15+i*.6,.5-.09*i) for i in range(3)];fx(roar(1.5,95,6,1500),t+1.9,.10)
# training
a,b=S(18)-.05,S(19)-.05;tune(X,a,b,.40,1.25,brass,0,1,.7,0,1.1,1);t2=A(18,'i');fx(rain(t2-a,3),a,.16);[fx(knock(i,1600),a+.28+i/2.1,.6) for i in range(4) if a+.28+i/2.1<t2];fx(steel(.9,1700),t2+.62,.16);fx(knock(8,1200),t2+.62,.9);sw(t2+.6,.4);Hit(X,A(18,'best'),.45,38);fx(thu:=boom(200,.9),t2-.02,0)
a=S(19);sad(X,a,S(20)-.05,.8,.55,2);fx(wind(1.6,3),a,.10);t=A(19,'to',1);fx(fall(S(20)-t,3),t,.12);fx(march(1.4,.38),t,.16);fx(pop(500),t+.5,.18)
# order
a,b=S(20)-.05,S(22)-.05;tense(X,a,b,48,.75,.36);fx(brass(57,.35),a,.13);fx(brass(64,.7),a+.3,.13);fx(knock(4,500),a+.5,.4);Hit(X,A(21,'heart'),.7,36);sw(A(21,'bring'),.2)
# cave
a,b=S(22)-.05,S(23)-.05;tense(X,a,b,50,.9,.33);t=A(22,'she');fx(fall(t-a,5),a,.34);fx(fall(b-t+.2,6),t,.09);fx(steps(t-a,.42),a,.3);fx(growl(1.4,7),t+.1,.42);fx(choir(62,2.2),t+.5,.14);fx(choir(65,2.2),t+.5,.12);fx(wing(1.0,5),t+.9,.45);fx(boom(44,1.6),t+.6,.8)
a=S(23);Hit(X,a+.1,.9,34);fx(roar(1.9,70,1),a+.05,.72);fx(roar(1.7,104,5),a+.12,.25);t=A(23,'and');fx(growl(1.7,9),t+.25,.32);low(X,t,S(24),38,1);[mu(drum(50,.5,6),t+i*.55,.6) for i in range(4)]
a=S(24);mu(riser(S(25)-a+.3),a,.22);tense(X,a,S(25)+.3,51,1.05,.26);fx(draw(),a+.2,.18);fx(steel(1.4,2300),a+.95,.11)
# the scarf: everything stops
t=S(25)+.32;[mu(drum(46,.45,7),t+i,.75) for i in(.25,.47)];u=A(25,'on');mu(strs(74,S(26)-u,5000,.8,.4),u,.10);mu(strs(81,S(26)-u,5000,.8,.4),u,.06);sw(u,.22)
a=S(26)-.02;tune(X,a,S(28)-.02,.62,1.15,piano,0,1.1,.8,0);w=A(26,'scarf')+.32;mu(choir(66,2.0),w,.12);mu(choir(74,2.0),w,.10);fx(chirp(1.2),w+.45,.06)
fx(whine(1.1,.55),E(27)+.28,.20);fx(wind(S(28)-S(27),8),S(27),.07)
# army
a=S(28);Hit(X,a+.02,.8,34);tense(X,a,X.D-.2,46,1.15,.27);fx(march(1.5,.32),a,.35);t=A(28,'lifted');[fx(nz(.35,700,2600,i)*np.linspace(0,1,int(.35*SR))**2,t+i*.08,.22,(-.4,0,.4)[i]) for i in range(3)];fx(steel(.5,1900),t+.1,.07)
t=A(29,'now');Hit(X,t+.02,.7,38);fx(roar(1.7,74,8),t+.55,.30);Hit(X,E(29)+.45,1.0,31)
X.out(1.5,mg=.30,fg=.34,rev=(1.5,4200,.18),dk=.36)
