from dsnd import *
X=DM('p3');S,E,wd,fx,mu=X.S,X.E,X.wd,X.fx,X.mu;A=lambda i,w,n=0:wd(i,w,n)-.08
sw=lambda t,g=.22,p=0,d=.35:fx(whoosh(d,int(t*11)%97,400,4500),t-d*.6,g,p)
fx(crowd(S(2),4,1),0,.30);Hit(X,.03,.9,35);tense(X,0,S(2)-.05,47,1.0,.32);fx(growl(1.2,4),A(0,'dragon')+.2,.25);fx(chain(1.0,3),A(0,'dragon'),.14)
a=S(2);fx(crowd(S(3)-a,6),a,.08);sad(X,a,S(3)-.05,.9,.6);fx(chain(1.1,5),a,.22);fx(whine(.7,.8),A(2,'she')+.25,.18);t=A(2,'and');[fx(knock(i,420),t+.3+i*.35,.7) for i in range(4)];fx(chain(1.2,7),t,.14)
a=S(3);Hit(X,a,.7,33);tense(X,a,S(5)-.05,45,1.1,.28);fx(crowd(S(5)-S(4),8,1),S(4)-.1,.55);fx(crowd(S(4)-a,8,1),a,.18)
a=S(5);tense(X,a,S(6)-.05,50,.9,.30);fx(steps(.95,.21),a+.05,.45);fx(steel(.7,2600),A(5,'and')+.35,.12);Hit(X,A(5,'bottle'),.5,38);low(X,S(6),S(8),38,.7);t=S(7);fx(crowd(1.0,8,1)*np.linspace(1,0,SR)**2 if False else crowd(1.0,8,1),t-.4,.12);mu(strs(69,2.2,4000,.6,.6),t,.10);fx(wind(S(8)-t,3),t,.14)
a=S(8);sad(X,a,S(9)-.05,1.0,.6,2);t=A(8,'the');fx(fire(A(8,'was')-t,3),t,.45);low(X,S(9),S(11),43,1);[mu(drum(46,.45,7),S(10)+i*.62+j,.65) for i in range(3) for j in(0,.2)];fx(chirp(.6),S(9)+.35,.12);t=A(10,'but');mu(riser(S(11)-t),t,.34);fx(growl(1.4,5),t+.2,.4)
t=S(11);Hit(X,t,.7,38);fx(flame(2.1,4),t,.36);fx(roar(1.9,82,4),t,.16);fx(boom(44,2),t+.05,.5);tune(X,t,S(12)-.03,.42,1.1,brass,0,1.2,.8,0,1,1);[mu(choir(m,2.2),t,.16) for m in(62,66,69,74)];fx(crowd(1.6,3),A(11,'blue'),.25)
a=S(12);low(X,a,S(13),38,.8);[(fx(nz(.18,500,3000,i)*bump(int(.18*SR)),a+.2+i*.27,.25),mu(strs(50+i*2,.5,2600),a+.2+i*.27,.2)) for i in range(5)];Hit(X,A(12,'king'),.8,36);a=S(13);[mu(drum(46,.45,7),a+i*.6+j,.8) for i in range(4) for j in(0,.2)];low(X,a,S(14),41,.9)
a=S(14);tense(X,a,S(16),46,1.2,.25);fx(nz(1.1,500,2200,5)*np.linspace(0,1,int(1.1*SR))**2,A(14,'and')+.2,.4);fx(wood(4),A(14,'and')+.4,.12)
for t in(A(15,'break')+.1,A(15,'one')+.05):fx(steel(1.0,1500),t,.5);fx(crack(6,8),t,.45);fx(boom(70,.8),t,.6);fx(chain(.5,8),t+.05,.3)
fx(roar(1.1,84,2),A(15,'one')+.25,.45);t=S(16);fx(tick(200,16),t-.03,.9);fx(whoosh(.7,3,700,5000),t,.6);h=A(16,'reached')-.02;fx(boom(42,2.2),h,1.2);fx(knock(9,900),h,1.0);fx(whine(1.1,.7),h+.15,.30);mu(strs(86,2.0,6000,.02,1.4),h,.05)
# falling: only a high tone, then strings
a=S(17)-.1;fx(boom(38,2.4),E(17)-.15,1.1);fx(knock(5,300),E(17)-.15,.8);fx(crowd(2.0,3),a+.1,.10);sad(X,a+.05,S(19)-.05,1.5,.66);[mu(choir(m,3.0),S(18),.12) for m in(59,66)]
sad(X,S(19),S(21)-.05,1.35,.66,4);fx(whine(1.0,.55),S(19)+.7,.13);fx(wind(S(26-1)-S(19),4),S(19),.12)
a=S(21);fx(flame(2.6,3),a+.3,.10);[mu(piano(m,3.0),a+i*.72,.26) for i,m in enumerate((74,78,76,73,74,69))];low(X,a,S(22),38,.45);[fx(bell(m,1.8),a+.5+i*.14,.035) for i,m in enumerate((81,86,90))]
t=S(22)+.35;fx(nz(.7,600,3500,6)*np.exp(-q_(.7)*5),t+.05,.12);mu(piano(62,3.5),A(22,'it')+.45,.3);mu(piano(50,3.5),A(22,'it')+.45,.25)
a=S(23);sad(X,a,E(25)+.3,1.5,.70);[mu(choir(m,3.2),a+.1,.13) for m in(62,66,69)];[mu(choir(m,3.0),S(24)+.4,.12) for m in(59,62,66)];fx(nz(.6,900,4500,3)*bump(int(.6*SR)),S(24)+.6,.10);Hit(X,E(25)+.15,.6,35)
X.out(1.5,mg=.32,fg=.34,rev=(1.9,4200,.24),dk=.38)
