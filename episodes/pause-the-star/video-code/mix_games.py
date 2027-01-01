# sound for both pause games: python mix_games.py egg|power
import sys,numpy as np
src=open('/home/user/talevault-ai/episodes/pause-the-key/video-code/mix_pause.py').read().split("off=17/30")[0].replace('4.8','6.4');exec(src)
G=sys.argv[1];egg=G=='egg';OFF=14 if egg else 12;LEG=5 if egg else 6
W=[((24*k-OFF)%192)/30 for k in range(8)]
def slide(a,b,d,sh=1):
    t=T(d);f=a*(b/a)**(t/d)**1 if sh==1 else a*(b/a)**(t/d);p=2*np.pi*np.cumsum(f)/SR;return (np.sin(p)+.25*np.sin(2*p))*np.sin(np.pi*np.minimum(1,t/d))**.6
def shell():
    b=np.zeros(int(.3*SR))
    for k in range(9):
        i=int(rng.uniform(0,.16)*SR);l=int(rng.uniform(.004,.016)*SR);b[i:i+l]+=rng.normal(size=l)*np.exp(-np.arange(l)/(l*.25))*rng.uniform(.4,1)
    return lfilter(*butter(2,[1200/(SR/2),9000/(SR/2)],'band'),b)
def pop():
    t=T(.09);return np.sin(2*np.pi*(500*t+3500*t*t))*np.exp(-t*30)*np.minimum(1,t/.002)
if egg:
    B=[48,45,41,43,48,48,41,43];Ch=[[72,76,79],[69,72,76],[65,69,72],[67,71,74],[72,76,79],[72,76,79],[65,69,72],[67,71,74]]
else:
    B=[40,36,43,38,40,36,43,47];Ch=[[64,67,71],[64,67,72],[67,71,74],[66,69,74],[64,67,71],[64,67,72],[67,71,74],[66,71,75]]
for k,w in enumerate(W):
    leg=k==LEG;c=Ch[k];b=B[k]
    if egg:
        put(w-.01,shell(),.55);put(w+.07,slide(190,520,.28),.16);put(w+.40,pop(),.22);put(w+.47,slide(900,300,.30),.07)
    else:
        put(w-.02,pop(),.25);put(w+.1,slide(300,1500,.34),.055,.5);put(w+.46,slide(1500,320,.32),.055,-.5)
    for j,m in enumerate([84,88,91,96][:4 if leg else 3]):put(w+j*.045,bell(m+(0 if egg else -5),1.4),.24 if leg else .17)
    put(w-.40,whoosh(.55),.28)
    for q in range(2):
        put(w+.4*q,kick(),.55 if q==0 else .36);put(w+.4*q,bass(b),.23);put(w+.4*q+.2,bass(b+(7 if egg else 12),.16),.11);put(w+.4*q+.2,hat(),.12)
    pat=[0,2,1,3] if egg else [3,1,2,0]
    for i,j in enumerate(pat):put(w+.2*i,pluck(c[j%3]+12*(j==3)),.13,.5 if i%2 else -.5)
    if not egg:
        for i in range(8):put(w+.1*i+.05,pluck(c[i%3]+12,.12),.035,.7 if i%2 else -.7)
x=o[N:2*N];x=x-x.mean(0);x=np.tanh(x*1.25);x*=.82/np.abs(x).max();wavfile.write(f'mix_{G}.wav',SR,(x*32767).astype(np.int16));print(G,'edge',np.abs(x[0]-x[-1]).max(),len(x)/SR)
