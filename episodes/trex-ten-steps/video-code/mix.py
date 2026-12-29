from dsnd import *
import json
X=DM('rex');S,E,wd,fx,mu=X.S,X.E,X.wd,X.fx,X.mu
def toy(m,d=.22):q=q_(d);return (np.sin(2*pi*hz(m)*q)+.35*np.sin(6*pi*hz(m)*q)+.12*np.sin(10*pi*hz(m)*q))*np.exp(-q*13)*np.minimum(1,q/.003)
def bigroar(d,s=1):  # low throat, breath, a high scream on top
    a=roar(d,58,s,2600);b=roar(d,96,s+3,3000);c=roar(d,176,s+6,4200);q=q_(d);u=q/d;return .75*a+.5*b[:len(a)]+.28*c[:len(a)]*np.sin(pi*np.minimum(1,u*1.3))+.4*lp(a,160)
RO=E(12)+.10;W=[S(1)+.10]+[X.L[i+2]['w'][1][1]-.05 for i in range(1,10)]
# rain and storm under the real pictures
fx(rain(W[0]+.2,2),0,.20);fx(wind(W[0]+.2,3),0,.16)
a=W[9];fx(rain(S(13)+.3-a,5),a,.24);fx(rain(X.D-E(14)+1.6,6),E(14)-1.6,.16);fx(rain(E(14)-1.6-S(13),7),S(13),.12)
fx(wind(S(13)-W[6],8),W[6],.15)
for t in(0.05,W[6]+.35,RO+.05,W[9]+.9):fx(boom(34,2.6),t,.5);fx(lp(nz(2.4,40,400,int(t*9)+1),260)*np.exp(-q_(2.4)*1.6),t,1.1)
# roars
fx(bigroar(1.9,2),.0,.80);fx(bigroar(2.2,5),RO,1.05);Hit(X,RO,1.0,33);fx(boom(30,2.4),RO+.02,.9);fx(bigroar(1.0,9),X.D-.62,.5)
fx(growl(1.2,4),W[5]+1.7,.16);fx(growl(1.3,7),W[7]+1.4,.18);fx(growl(1.4,8),S(12)-1.0,.30)
# feet: same clock as the picture
tl=X.D;rp=[(0,0),(2.3,0),(3.1,1),(RO-1.1,1),(RO-.2,0),(RO+2.5,0),(RO+3.3,1),(tl-1.1,1),(tl-.2,0),(tl+1,0)];tt=np.arange(0,tl,.005);v=np.interp(tt,*zip(*rp));c=np.cumsum(v)*.005;TC=1.5
c1=np.interp(RO,tt,c);k1=round(c1/TC)*TC/c1;c2=c[-1]-c1;k2=round(c2/TC)*TC/c2;w=.06*TC+np.where(tt<RO,c*k1,c1*k1+(c-c1)*k2);ph=np.floor(w/TC*2).astype(int);hit=tt[1:][np.diff(ph)>0]
for i,t in enumerate(hit):
    toyT=W[0]<t<W[1]
    if toyT:q=q_(.16);fx(np.sin(2*pi*(420+900*np.sin(pi*q/.16))*q)*np.sin(pi*q/.16),t,.16,(-.3,.3)[i%2])      # squeaky shoes
    else:
        big=np.interp(t,[W[1],W[7]],[.35,.85]);fx(boom(40,.9),t,big);fx(drum(48,.5,7),t,big*.7);
        if t>W[7]:fx(nz(.35,900,6000,i)*np.exp(-q_(.35)*14),t+.02,.20)
        elif t>W[4]:fx(crack(i,5),t+.02,.10)
# wipes and one little sound for each step
for i,t in enumerate(W):fx(whoosh(.55,i,300,5000),t,.30);(fx(bell(74+i,1.2),t+.40,.05) if i<6 else fx(boom(50,.8),t+.4,.3))
fx(whoosh(.5,20,300,5000),S(13)+.15,.3);fx(whoosh(.5,21,300,5000),S(14)-.1,.3)
for i in range(26):  # jungle birds by day
    t=W[4]+.5+i*.21
    if t<W[6]-.3:fx(chirp(2.6+.5*np.sin(i*2.3),(-1)**i),t,.035,.8*np.sin(i))
# music: silly toy tune, then it grows darker
t=W[0]+.25;n=0;TU=[72,76,79,76,74,77,81,77,72,76,79,84,83,79,76,74]
while t<W[1]-.15:mu(toy(TU[n%16]),t,.20);(mu(toy(TU[n%16]-24,.3),t,.20) if n%2==0 else 0);t+=.21;n+=1
B=[38,38,41,36];t=W[1];n=0
while t<RO-.5:
    lv=np.interp(t,[W[1],W[6],RO],[.35,.6,1.]);m=B[(n//8)%4]
    mu(strs(m+12,.28,900+1800*lv,.02,.08),t,.26*lv);
    if n%4==0:mu(drum(52,.6,6),t,.55*lv)
    if n%8==0:mu(brass(m,1.4),t,.26*lv);mu(choir(m+24,1.7),t,.13*lv)
    t+=.2125;n+=1
fx(riser(1.0),RO-1.0,.35)
t=S(13);[ (mu(strs(m,X.D-t-.2,1500,.4,.6),t,.10)) for m in(38,45,50,53)];[mu(drum(52,.6,6),t+i*.85,.45) for i in range(int((X.D-t)/.85))]
X.out(1.12,mg=.36,fg=.50,dk=.18)
