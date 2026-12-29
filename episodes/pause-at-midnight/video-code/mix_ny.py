import numpy as np,re
src=open('/home/user/talevault-ai/episodes/pause-the-key/video-code/mix_pause.py').read().split("off=17/30")[0].replace('4.8','6.4')
exec(src)
# 8 bars of 0.8 s, midnight at frames where (f+16)%24<2
B=[41,43,45,45,41,43,48,48];Ch=[[65,69,72],[67,71,74],[69,72,76],[69,72,76],[65,69,72],[67,71,74],[72,76,79],[72,76,79]]
def crack(d=.8):
    n=rng.normal(size=int(d*SR))*np.exp(-T(d)*9);b=lfilter(*butter(2,[300/(SR/2),6000/(SR/2)],'band'),n)
    for k in range(24):
        i=int(rng.uniform(.06,.7)*d*SR);l=min(300,len(b)-i);b[i:i+l]+=rng.normal(size=l)*np.exp(-np.arange(l)/50)*.5*rng.uniform(.3,1)
    return b
W=[((24*k-16)%192)/30 for k in range(8)]
for k,w in enumerate(W):
    leg=k==5
    put(w,crack(),.34,.3 if k%2 else -.3)
    for j,m in enumerate([84,88,91,96][:4 if leg else 3]):put(w+j*.045,bell(m,1.4),.20 if not leg else .24)
    put(w-.42,whoosh(.6),.35)
    c=Ch[k];b=B[k]
    for q in range(2):
        put(w+.4*q,kick(),.6 if q==0 else .4);put(w+.4*q,bass(b),.24);put(w+.4*q+.2,bass(b+12,.16),.11);put(w+.4*q+.2,hat(),.12)
    for i in range(4):put(w+.2*i,pluck(c[i%3]+12*(i==3)),.13,.5 if i%2 else -.5)
    for i in range(1,8):put(w+.1*i,hat(.03),.05+.012*i)          # the hand ticks faster and louder
x=o[N:2*N];x=x-x.mean(0);x=np.tanh(x*1.25);x*=.82/np.abs(x).max();wavfile.write('mix_ny.wav',SR,(x*32767).astype(np.int16));print('edge',np.abs(x[0]-x[-1]).max(),len(x)/SR)
