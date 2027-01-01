# sound for the five games: python mix5.py claw|town|planet|food|garage
import sys
src=open('mix_games.py').read().split("G=sys.argv[1]")[0]+"def slide"+open('mix_games.py').read().split("def slide")[1].split("if egg:")[0]
exec(src);from scipy.signal import fftconvolve
G=sys.argv[1];rng=np.random.default_rng(len(G)*7)
OFF={'planet':12}.get(G,14);LEG=7;W=[((24*k-OFF)%192)/30 for k in range(8)]
m7={'claw':([45,45,50,43,48,48,41,43],[[69,73,76],[69,73,78],[66,69,74],[67,71,74],[67,72,76],[67,72,76],[65,69,72],[67,71,74]],[0,1,2,1]),
'town':([41,46,43,48,41,46,43,48],[[65,69,72],[65,70,74],[67,70,74],[64,67,72]]*2,[2,1,0,1]),
'planet':([38,38,46,45,38,38,43,45],[[62,65,69],[62,65,69],[62,65,70],[61,64,69],[62,65,69],[62,65,69],[62,67,70],[61,64,69]],[0,2,1,2]),
'food':([43,40,45,38,43,40,45,38],[[67,71,74],[67,71,76],[69,72,76],[66,69,74]]*2,[0,1,2,3]),
'garage':([40,40,45,47,40,40,45,47],[[64,68,71],[64,68,71],[64,69,73],[63,66,71]]*2,[3,2,1,0])}[G]
def nz(d,a,b):return lfilter(*butter(2,[a/(SR/2),b/(SR/2)],'band'),rng.normal(size=int(d*SR)))
def knk(f=700,d=.12):t=T(d);return lfilter(*butter(2,f/(SR/2)),rng.normal(size=len(t)))*np.exp(-t*40)*2
def motor(d,a,b):t=T(d);f=a+(b-a)*t/d;p=2*np.pi*np.cumsum(f)/SR;return np.tanh(2*np.sin(p)+.8*np.sin(2.01*p))*np.sin(np.pi*t/d)**.5
def clang(d=.5):t=T(d);return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t*q) for f,a,q in[(830,1,9),(1970,.6,12),(3310,.4,16),(5200,.2,24)])
B,Ch,pat=m7
for k,w in enumerate(W):
    leg=k==LEG;c=Ch[k];b=B[k]
    if G=='claw':put(w-.02,clang(.3),.12);put(w+.12,motor(.3,90,150),.05);put(w+.45,motor(.3,150,80),.05);put(w-.05,knk(),.5)
    elif G=='town':put(w,bell(84,1.0),.2);put(w+.22,bell(80,1.0),.12);put(w+.15,nz(.3,200,900)*np.hanning(int(.3*SR)),.5);put(w+.4,knk(400),.5);put(w+.64,nz(.18,300,1500)*np.hanning(int(.18*SR)),.5)
    elif G=='planet':put(w,knk(200,.3),1.2);e=nz(.66,60,900);put(w+.08,e*np.linspace(1,.15,len(e)),.55);put(w+.5,slide(1100,420,.28),.05)
    elif G=='food':put(w-.03,clang(.7),.10);put(w+.33,clang(.25),.13);put(w+.33,knk(900),.4);put(w+.02,nz(.35,3000,9000)*np.hanning(int(.35*SR)),.25)
    else:
        put(w+.02,motor(.28,70,160),.07)
        for i in range(5):put(w+.1+i*.05,knk(1400,.05),.22)
        put(w+.27,knk(300,.2),.8);put(w-.4,bell(76,.2),.10);put(w-.2,bell(76,.2),.10);put(w,bell(88,.5),.16)
    for j,m in enumerate(c+[c[0]+12]if leg else c):put(w+j*.045,bell(m+12,1.4),.22 if leg else .15)
    put(w-.40,whoosh(.5),.22)
    for q in range(2):
        put(w+.4*q,kick(),.55 if q==0 else .36);put(w+.4*q,bass(b),.23);put(w+.4*q+.2,bass(b+(12 if G in('garage','planet') else 7),.16),.11);put(w+.4*q+.2,hat(),.12)
        if G in('garage','claw'):put(w+.4*q+.2,nz(.12,1200,7000)*np.exp(-T(.12)*28),.22)
    for i,j in enumerate(pat):put(w+.2*i,pluck(c[j%3]+12*(j==3)),.13,.5 if i%2 else -.5)
    if G=='planet':
        for i in range(8):put(w+.1*i,pluck(c[i%3]+12*(i%2),.14),.05,.7 if i%2 else -.7)
x=o[N:2*N];x=x-x.mean(0);x=np.tanh(x*1.25);x*=.82/np.abs(x).max();wavfile.write(f'mix_{G}.wav',SR,(x*32767).astype(np.int16));print(G,'edge',round(np.abs(x[0]-x[-1]).max(),4),len(x)/SR)
