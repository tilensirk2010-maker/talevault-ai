from snd import *
RO=[(0,3.7),(25,3.9),(50,5.6),(75,4.1),(100,4.7)];D=22.0;m=Mix(D);t0=0
def clang(f,sec=1.3,d=1):q=q_(sec);return sum(a*np.sin(2*np.pi*f*k*q)*np.exp(-q*e*d) for k,a,e in((1,.6,5),(2.32,.5,7),(3.87,.35,11),(5.9,.2,18)))
def squish(d,s,f=500):
    n=int(d*SR);r=np.random.default_rng(s);e=np.convolve(np.repeat(r.random(n//900+2)**2,900)[:n],np.hanning(900)/450,'same');q=np.arange(n)/SR
    return (flt(r.standard_normal(n),f*.5,f*2.2)*e+.25*np.sin(2*np.pi*np.cumsum(110+90*e+25*np.sin(2*np.pi*3*q))/SR)*e)*bump(n)**.4
def blob(f=150):q=q_(.35);return np.sin(2*np.pi*(f*q+f*1.3*q*q))*np.exp(-q*11)+.3*nz(.35,200,1200,3)*np.exp(-q*25)
for i,(k,d) in enumerate(RO):
    b=open(f's{k}.bin','rb').read();n,fr=np.frombuffer(b[:8],'i4');y=np.frombuffer(b[8:],'f4').reshape(-1,n,3)[1:,:,1].mean(1).astype(float)[10:];v=np.gradient(y)*30
    m.add(m.fx,whoosh(.45,500,3000,i),t0,.22)
    a=np.gradient(v)*30;hits=[j for j in range(2,min(len(a)-2,int(d*30))) if a[j]>40 and a[j]==max(a[j-2:j+3]) and v[j-2]<-1.5];last=-1;inside=[j for j in range(len(y)) if j<d*30 and -1.3<y[j]<.6 and v[j]<-.12]
    H=[]
    for j in hits:
        if j-last<4:continue
        last=j;g=min(1,abs(v[j-2])/9);H.append((round(j/30,2),round(g,2)))
        if k==0:m.add(m.fx,clang(620+90*(len(H)%3),1.4),t0+j/30,.36*g+.06,.2*(-1)**len(H))
        elif k==25:m.add(m.fx,clang(400,.6,2.2),t0+j/30,.30*g);m.add(m.fx,blob(170),t0+j/30,.6*g+.1)
        else:m.add(m.fx,blob(150-25*(i-2)),t0+j/30,.95*g+.1)
    if k>=50:
        c0=next(j for j in range(len(y)) if y[j]<2.3);m.add(m.fx,blob((0,0,190,165,140)[i]),t0+c0/30,.95)
    if k>=50 and inside:a0,a1=inside[0]/30,inside[-1]/30;m.add(m.fx,squish(a1-a0+.1,i,(520,430,340)[i-2]),t0+a0,(1.1,1.15,1.0)[i-2]);print(k,'squeeze',round(a0,2),round(a1,2))
    out=next((j for j in range(len(y)) if y[j]<-2.45),None)
    if out and out<d*30:m.add(m.fx,blob(95),t0+out/30,1.0);[m.add(m.fx,bell(x,1.6),t0+out/30+.1+.07*z,.09,-.3+.2*z) for z,x in enumerate((79,83,86,91)[:i+1 if i<4 else 4])]
    print(k,'hits',H,'lands in chest',out and round(out/30,2));t0+=d

# no voice (the user, Dec 28) : the music leads now, 96 bpm, warm chords, bass, small melody, soft beat
b=60/96;CH=[(45,57,60,64,69),(41,53,57,60,65),(48,55,60,64,67),(43,55,59,62,67)];ML=[76,None,79,81,None,79,76,None,72,None,74,76,None,74,72,None]
def pad(f,sec):q=q_(sec);x=sum(np.sin(2*np.pi*hz(k)*d*q+j)*a for j,k in enumerate(f) for d,a in((1,.5),(1.004,.35),(2,.08)));return x/4*np.minimum(1,q/.25)*np.minimum(1,(sec-q)/.35)
n=0
while n*b/2<D-.1:
    t=n*b/2;c=CH[(n//8)%4];k=n%8
    if k==0:m.add(m.mu,pad(c[1:],min(4*b+.3,D-t)),t,.20)
    if k in(0,3,6):m.add(m.mu,pluck(c[0],1.3,.2),t,.55)
    m.add(m.mu,marimba(c[1+[0,2,1,3,2,1,3,2][k]]+12,.6),t,.13,-.45+.3*(n%4))
    x=ML[n%16]
    if x and n>=8:m.add(m.mu,bell(x,1.3),t,.15,.15)
    if k in(0,4):m.add(m.mu,kick(),t,.42)
    if k in(2,6):m.add(m.mu,clap(n),t,.10)
    if n%2:m.add(m.mu,hat(n),t,.05,.3)
    n+=1
m.out('mix_star2.wav',.62,.62,-14.3,.5,.5)
b_=lambda x:flt(x.mean(1),150,6000);print('effects over music, each star:',[round(20*np.log10(b_(m.fx*.62)[int(a*SR):int(z*SR)].std()/b_(m.mu*.62)[int(a*SR):int(z*SR)].std()),1) for a,z in((.4,1.2),(4.2,4.9),(8.2,11.6),(13.8,15.9),(17.9,18.8))])
