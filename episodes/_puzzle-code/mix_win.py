from snd import *
J=json.load(open('win.json'));D=15.0;m=Mix(D)
m.voice('v/w0.wav',.25);m.voice('v/w1.wav',9.2)
# a small music box tune, 8 bars of 4 at 128 bpm = exactly 15 s, so the end fits the start
b=60/128;mel=[76,79,83,79,74,78,81,78,72,76,79,76,71,74,79,74,76,79,83,88,86,83,81,78,79,76,72,76,78,74,71,None];ba=[52,50,48,43,52,50,48,47]
for i in range(32):
    if mel[i]:m.add(m.mu,bell(mel[i],1.2),i*b,.24,.2 if i%2 else -.2);m.add(m.mu,bell(mel[i]+12,.6),i*b+b/2,.06,-.4)
    if i%4==0:m.add(m.mu,pluck(ba[i//4],1.6,.25),i*b,.42);m.add(m.mu,kick(),i*b,.25)
    if i%4==2:m.add(m.mu,pluck(ba[i//4]+7,1.0,.3),i*b,.26)
    m.add(m.mu,hat(i),i*b+b/2,.05,.3)
# every window clicks : softer when many change together ; the one that never goes out makes no sound
n=0
for w,s in enumerate(J['S']):
    for k in range(30):
        if s[k]!=s[k-1]:m.add(m.fx,tick(2600 if s[k] else 1500),(k*.5+J['ph'][w])%15,.085,-.7+.28*(w%6));n+=1
print(n,'switches');m.out('mix_win.wav',.62,.6,-14.5,.42,.004)
