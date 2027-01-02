import sys;n=sys.argv[1];sys.path.insert(0,'../t5')
from mlib import *
X=setup(n);S,E,wd,D=X.S,X.E,X.wd,X.D;k=Kit(X,21)
END=E(4)+.9
def paper(t,d=.3,g=.3):
    q=int(d*SR);r=np.random.default_rng(int(t*91));x=nz(d,900,7500,int(t*13));e=np.repeat(r.uniform(.15,1,int(d*60)+1),SR//60)[:q];e=np.pad(e,(0,q-len(e)))
    k.fx(x*e*bump(q)**.7,t,g)
def slap(t,g=1):k.fx(knock(7,900),t,.8*g);k.fx(boom(70,.16),t,.6*g);paper(t,.12,.35*g)
# sly little band: clarinet, plucks, small cymbal
C=[(57,60,64),(57,60,64),(53,57,60),(52,56,59)];B=[45,45,41,40];L=[69,0,72,71,69,0,64,0,65,0,69,68,0,71,68,0]
k.band(.1,S(1)-.2,C,L,B,bpm=126,g=.55,lead='clar')
paper(.0,.3,.25);s=wd(0,'sold')+.04;slap(s+.05,.55);k.cash(s+.3,.1)
# silence, then the grin
h=wd(1,'his');k.low((57,56,57),S(1)+.02,.12,.05,.3);k.fx(pop(520),h+.05,.35);k.fx(bell(88,.7),h+.1,.14)
k.fx(whoosh(.45,6),S(2)-.3,.4);paper(S(2)-.25,.35,.45)
k.band(S(2)+.05,S(4)-.2,C,L[4:]+L[:4],B,bpm=126,g=.75,lead='clar')
k.steps(S(2)+.3,S(4)-.3,.17,.12)
slap(wd(3,'paris'),1)
for w in('nineteen','twenty','five'):
    x=wd(3,w)
    for j in range(2):k.fx(tick(1500,70),x+j*.11,.7);k.fx(knock(40,1600),x+j*.11,.35)
k.fx(bell(93,.9),E(3)+.02,.15)
paper(S(4)-.3,.28,.25);paper(wd(4,'opens')-.2,.42,.6);slap(wd(4,'opens')+.12,.5)
k.band(S(4)+.05,wd(4,'newspaper')+.3,C,L,B,bpm=126,g=.55,lead='clar')
p=wd(4,'newspaper')+.3;k.slide(300,520,.3,p,.06);paper(p,.3,.35);e=p+.8;k.fx(pop(640),e,.35);k.arp((69,72,76),e+.03,.07,.12)
X.out(1.36,mg=.42,fg=.6,dk=.45)
