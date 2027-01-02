import sys;n=sys.argv[1];sys.path.insert(0,'../t5')
from mlib import *
X=setup(n);S,E,wd,D=X.S,X.E,X.wd,X.D;k=Kit(X,12)
# night, sea wind, a slow music box that stops when the light goes out
k.wind(0,D,.06,500);k.fx(boom(38,1.6),.02,.7);k.pad(0,S(1),(45,52,57,60),.055);k.rumble(.0,S(0)+1.6,.22)
q=int(1.5*SR);k.fx(sum(np.sin(2*pi*f*q_(1.5)) for f in(55,82.5,110.3))*bump(q)**.6,.15,.07)
for i,m in enumerate([69,76,72,76,69,77,72,77,67,74,71,74]):
    t=.25+i*.5
    if t<S(3)-.1:k.mu(bell(m,1.2),t,.075)
on=wd(0,'on');k.fx(tick(900,30),on,.6);k.arp((64,69,72,76),on+.02,.06,.09)
k.pad(S(1)-.1,S(2),(41,48,53,57),.05);k.low((57,56),S(1)+.15,.16,.06,.4)
k.fx(whoosh(.5,6),S(2)-.15,.35);k.pad(S(2)-.1,S(3)+.3,(40,47,52,55),.055);k.rumble(S(2)+.3,S(3),.25)
g=S(3)-.08+.28;k.fx(tick(900,30),g,.9);k.fx(pop(180),g+.14,.8);k.slide(300,70,.35,g+.12,.07)
a=g+.3;q=int((D-a)*SR);e=np.linspace(.2,1,q)*np.minimum(1,(q-np.arange(q))/(.25*SR));k.fx(sum(np.sin(2*pi*f*np.arange(q)/SR)+.4*np.sin(4*pi*f*np.arange(q)/SR) for f in(49,73.5,98.4))*e,a,.03)
k.rumble(a,E(3)+.1,.12);k.rumble(E(3)+.1,D,.45);k.fx(whoosh(1.9,12,70,700),a,.28);k.fx(boom(36,1.8),E(3)+.08,.9);k.jingle(a+.5,D-.2,.03);k.heart(E(3)+.2,D-.1,.62,.3)
X.out(1.36,mg=.42,fg=.60,dk=.42)
