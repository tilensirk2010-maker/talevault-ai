from snd import *
J=json.load(open('key.json'));D=round(J['dur']*30)/30;E=J['end'];m=Mix(D);RV=E+5.45;Q0=E+.35
m.voice('v/k0.wav',.08);m.voice('v/k1.wav',E+.12);m.voice('v/k2.wav',RV+.5);m.voice('v/k3.wav',RV+1.75)
# groove : a sneaky marimba tune in A minor that gets faster with the chests
t=3.05;n=0;mel=[69,None,72,76,75,None,72,69,68,None,71,76,74,None,71,68];bass=[45,45,40,40,41,41,40,40]
while t<E:
    k=(t-3)/(E-3);st=60/(112+44*k)/2;s=n%16
    if mel[s] is not None:m.add(m.mu,marimba(mel[s]+(12 if (n//32)%2 and s%4==2 else 0)),t,.30,-.15)
    if s%4==0:m.add(m.mu,kick(),t,.62)
    if s%8==4:m.add(m.mu,clap(n),t,.16)
    if s%2==0:m.add(m.mu,pluck(bass[(n//8)%8]+(12 if s%8==6 else 0),.45,.25),t,.42)
    m.add(m.mu,hat(n),t,.10 if s%2 else .06,.3)
    if k>.45 and s%2:m.add(m.mu,marimba((mel[s-1] or 69)+12,.25),t,.10,.4)
    t+=st;n+=1
for i,e in enumerate(J['ev']):
    if e['ty']=='ring':m.add(m.fx,whoosh(e['d'],250,1800,i),e['t'],.55);[m.add(m.fx,thud(),e['t']+e['d']*(j+1)/5.2,.18) for j in range(5)]
    else:
        m.add(m.fx,whoosh(e['d']*.95,350,2600,i),e['t'],.16+.05*e['n'],(-.4,.4)[i%2]);m.add(m.fx,thud(),e['t']+e['d'],.30+.05*e['n'])
# the key : shimmer, sinks, lid closes
for j,x in enumerate((76,81,85,88,93)):m.add(m.fx,bell(x,2),.02+.06*j,.10,-.4+.2*j)
m.add(m.fx,whoosh(.5,600,4000,50),1.6,.25);m.add(m.fx,thud(),2.52,1.3);m.add(m.fx,tick(1500),2.55,.3)
# question
m.add(m.fx,thud(),E+.05,1.0)
for i in range(16):m.add(m.fx,pop(360+22*i),E+.15+.022*i,.09,-.6+.08*i)
for i in range(5):
    m.add(m.fx,tick(1900),Q0+i,.55);m.add(m.fx,tick(1500),Q0+i+.5,.35);m.add(m.mu,pluck(45,.8,.2),Q0+i,.35);m.add(m.mu,kick(),Q0+i,.4)
    if i>2:m.add(m.fx,tick(1700),Q0+i+.25,.3);m.add(m.fx,tick(1700),Q0+i+.75,.3)
q=q_(1.1);r=np.random.default_rng(9).standard_normal(len(q));m.add(m.fx,flt(r,150,1500)*(.55+.45*np.sign(np.sin(2*np.pi*22*q)))*(q/1.1)**1.5,RV-1.1,.45)
# reveal
m.add(m.fx,thud(),RV,1.4);m.add(m.fx,kick(),RV+.02,1.0);m.add(m.fx,whoosh(.7,500,5000,60),RV,.35)
for j,x in enumerate((57,64,69,73,76,81,85,88)):m.add(m.mu,bell(x+0,2.6),RV+.04+.04*j,.17,-.5+.14*j);m.add(m.mu,pluck(x-12,1.8,.5),RV+.08,.12)
t=RV+.65;n=0
while t<D-.1:
    if n%4==0:m.add(m.mu,kick(),t,.5)
    m.add(m.mu,marimba([81,85,88,85,83,86,90,86][n%8],.4),t,.22,.2 if n%2 else -.2);m.add(m.mu,hat(n),t,.07);t+=60/132/2;n+=1
m.out('mix_key.wav',.55,.55,-14,.42)
