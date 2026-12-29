from dsnd import *
X=DM('p2');S,E,wd,fx,mu=X.S,X.E,X.wd,X.fx,X.mu;A=lambda i,w,n=0:wd(i,w,n)-.08
sw=lambda t,g=.22,p=0,d=.35:fx(whoosh(d,int(t*11)%97,400,4500),t-d*.6,g,p)
stretch=lambda t,g=.2,s=1:fx(nz(.45,700,2600,s)*np.linspace(0,1,int(.45*SR))**2,t,g)
Hit(X,.03,.9,36);tense(X,0,S(2),48,1.1,.26);[stretch(.05+i*.12,.25,i) for i in range(4)];fx(growl(1.1,4),A(0,'at')+.1,.35)
t=A(1,'dropped');fx(knock(4,700),t+.62,.5);fx(steel(1.6,1900),t+.60,.30);fx(steel(.9,2500),t+.95,.12);Hit(X,A(1,'and'),.5,41)
t=S(2);Hit(X,t+.05,1,33);[fx(whoosh(.5,i,900,6000),t+.55+i*.05,.28,(-.5,.5)[i%2]) for i in range(9)];[fx(tick(260,30),t+.5+i*.03,.4) for i in range(7)]
a=S(3);mu(riser(A(3,'but')-a),a,.2);z=A(3,'but');fx(wing(.9,4),z-.35,.9);[fx(knock(i,1500),z+.02+i*.05,.45,(-.4,.4)[i%2]) for i in range(9)];fx(boom(50,1.4),z,.8)
low(X,z,S(5),38,.8);[mu(drum(46,.45,7),z+.5+i*.9+j,.6) for i in range(4) for j in(0,.2)];mu(choir(62,2.4),S(4),.10);mu(choir(66,2.2),A(4,'and'),.10)
a=S(5);tune(X,a,S(8)-.05,.62,1.1,piano,0,1.1,.8);fx(purr(1.8),S(7)+.6,.3);fx(chirp(1.2),A(7,'like')+.3,.10)
a=S(8);j=A(8,'through');tune(X,a,S(9)-.05,.40,.95,brass,0,1,.8,0,1.1,1);[fx(wing(.5,i),a+.2+i*.5,.55) for i in range(3)];fx(roar(1.1,84,3),j-.1,.28);fx(fall(1.6,3),j-.1,.4);fx(boom(52,1.3),j,.8);[fx(wing(.5,i+9),E(8)+i*.68,.4) for i in range(2)]
# burned village
a=S(9)-.05;b=S(11);fx(wind(b-a,8),a,.2);low(X,a,b,45,.8);[mu(piano(m,2.4),a+.5+i*1.0,.17,.1) for i,m in enumerate((69,72,71,67,64,65))];[fx(wing(.55,i+3),a+.1+i*.55,.4) for i in range(3)];fx(boom(48,1.3),a+1.7,.8)
t=S(11);fx(flame(1.5,4),t+.1,.42);fx(boom(60,1),t+.1,.4);[fx(bell(m,1.6),t+.2+i*.1,.05) for i,m in enumerate((74,78,81,86))];tune(X,t,S(13)-.05,.6,.9,flute,0,1,.9);fx(fire(S(13)-S(12),2),S(12),.16);fx(bell(86,1.8),A(12,'it')+.05,.05)
a=S(13);tense(X,a,S(15)-.05,45,.7,.40);t=A(13,'was');sw(t,.2);Hit(X,A(13,'black'),.5,33);[fx(crack(i,3),a+.4+i*.4,.12) for i in range(3)];t=A(14,'found');fx(tick(2400,18),t+.3,.18);fx(steel(.5,3000),t+.3,.06);t=A(14,'with');sw(t,.2);Hit(X,A(14,'crown'),.8,36)
a=S(15);low(X,a,A(15,'the'),43,.8);fx(whine(.9,.6),a+1.6,.10);t=A(15,'the');Hit(X,t,1.0,33);fx(fire(S(16)-t,4),t,.45);tense(X,t,S(17)-.1,45,1.0,.28);t=S(16);[fx(coin(),t+.1+i*.13,.09,(-.4,.4)[i%2]) for i in range(10)];[fx(steel(.12,3000+200*i),t+.05+i*.11,.05) for i in range(11)]
# home
a=S(17)-.05;tune(X,a,S(18)-.05,.5,1.1,flute);[fx(wing(.55,i),a+.1+i*.62,.4) for i in range(2)];fx(boom(52,1),A(17,'to')+.65,.6);[fx(pluck(m,.5,.7,5),S(18)+i*.26,.28) for i,m in enumerate((55,57,59,55,54))];fx(pop(300),E(18)+.05,.3);fx(whine(.5,.8),E(18)+.05,.12)
a=S(19);tune(X,a,S(20)-.05,.62,1.1,piano,0,1.1,.7,2);t=S(20);tune(X,t,S(22)-.3,.40,1.25,flute,0,1,1,0,.5);fx(chirp(.7),E(20)-.05,.16);fx(growl(.4,3),E(20)+.05,.12);d=(S(22)-S(21))/3;[fx(crack(i,2),S(21)+.15+i*.2,.14) for i in range(3)];[fx(knock(i,1500),S(21)+d+.05+i*.17,.4) for i in range(5)];fx(purr(d),S(21)+2*d,.3);[fx(pop(500+i*90),S(21)+i*d-.02,.25) for i in range(3)]
# gone
a=S(22);fx(wind(S(24)-a,9),a,.24);low(X,a,S(24)-.05,38,.8);t=A(22,'was');Hit(X,t,.6,35);[mu(piano(m,2.6),t+.3+i*.85,.2) for i,m in enumerate((66,62,59,57,54,59))];fx(chain(.8,2),S(23)+.1,.20);fx(nz(.2,2500,8000,3)*np.exp(-q_(.2)*15),A(23,'and')+.1,.2)
a=S(24);Hit(X,a,.7,33);tense(X,a,E(25)+.2,45,1.0,.30);t=A(24,'everybody');fx(crowd(S(25)-t,6,1),t,.25);fx(chain(1.5,4),t,.18);fx(growl(1.2,6),t+.5,.2);Hit(X,E(25)+.15,1.0,31)
X.out(1.5,mg=.30,fg=.34,rev=(1.5,4200,.18),dk=.36)
