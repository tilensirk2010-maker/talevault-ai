# mixall.py film [gain] : music + sounds for one town film, from the table below
import sys
from mlib import *
# name: key mode bpm lead | line:style ... | cue list  line.word[#n][+off]:sound
T='''
sorry 0 maj 118 clar|0:band 5:soft 8:tense 12:quiet 14:band|0.door:lock 2.click:lock 3.click:lock 4.robber:arpd 5.locked:thud 6.cookies:pop 6.frog:frog 6.socks:pop 7.nothing:sting 9.right:chime 10.heavy:low 11.robot:crash 13.click:lock 13.click+.1:magic 16.pocket:pop
laugh 2 maj 124 clar|0:band 8:quiet 11:tense 13:quiet 15:soft 16:band|0.dishes:clink 2.laugh:sting 4.fsh:drum 5.nose:splash 6.something:drum 7.dog:bark 8.stone:low 12.door:thud 12.photo:chime 14.laughs:arpu 16.ten:arpu 17.fish:pop 17.stairs:pop
blanket 5 maj 104 bell|0:band 4:soft 6:quiet 10:soft 13:band|1.got:whoosh 2.gloves:steps 3.bus:ding 3.bit:clink 3.wrong:drum 5.follow:steps 5.around:whoosh 6.stops:low 7.climbs:whoosh 10.corner:ding 10.red:chime 12.home:chime 14.back:pop
umbrella 7 maj 132 bell|0:band 4:tense 11:soft 13:tense 14:band|0.opens:upop 1.opened:upop 2.pop:upop 2.bird:splash 2.pop#1:upop 2.pot:crash 3.opened:upop 3.cake:splash 5.forty:hit 5.guilty:meow 6.twenty:hit 6.helmet:thud 7.ten:hit 7.rings:ring 8.five:hit 8.four:hit 8.three:hit 8.two:hit 8.one:hit 9.surprise:fanf 10.drums:roll 11.weeks:sting 13.pop:upop 14.front:low 15.open:pop
hour25 9 min 92 bell|0:soft 4:tense 7:quiet 12:soft|0.hours:gong 1.light:fall 1.soup:splash 3.ear:pop 3.clean:shine 3.strawberry:pop 4.ice:clink 5.midnight:gong 5.falls:thud 5.falls#1:thud 6.number:sting 8.mom:chime 11.bear:pop 11.shoes:shine 11.drawings:arpu 13.strawberry:pop 14.hour:ding
photo 3 maj 100 bell|0:band 1:soft 5:tense 8:quiet 11:soft 13:band|0.back:chime 1.in:sting 2.waves:pop 2.waves#1:pop 2.never:drum 4.empty:low 5.left:whoosh 6.left:splash 7.follow:steps 7.whole:whoosh 8.zero:sting 9.stands:chime 12.first:magic 13.photo:shutter
mirror 10 min 108 bell|0:band 4:tense 11:fan 13:soft|0.tomorrow:magic 1.empty:sting 2.pizza:splash 3.hair:shave 3.gum:pop 4.me:low 6.cup:glass 8.steps:steps 8.boxes:thud 8.name:whoosh 9.night:heart 10.no:sting 11.here:fanf 12.tomorrow:magic 13.behind:drum 14.it:pop
weather 1 maj 112 clar|0:band 5:soft 6:rainq 9:rainq 11:soft 12:band|0.weather:chime 1.sun:chime 1.wet:splash 2.thunder:boom 2.rainbow:arpu 2.fog:whoosh 3.cloudy:low 6.rain:thunder 7.lamp:clink 10.half:magic 11.rains:thunder 12.umbrella:upop 13.weather:pop
houses 8 maj 116 clar|0:band 5:tense 7:soft 9:quiet 13:tense|0.places:boom 1.never:low 2.ice:arpu 2.school:sting 3.cries:arpd 4.broken:drum 5.midnight:gong 6.up:crash 6.up#1:crash 7.shakes:roll 7.down:boom 9.lamp:magic 9.sea:waves 10.boat:waves 11.stay:ding 12.stop:low 13.wet:steps 14.open:knock
hats 4 maj 128 clar|0:band 5:tense 8:soft 9:band|0.tallest:arpu 1.pulled:boing 2.taller:arpu 3.barber:pop 3.dentist:pop 3.birds:bark 4.won:fanf 5.moves:boing 5.down:boing 6.climb:steps 7.nest:tweet 7.kite:whoosh 7.clouds:whoosh 8.another:magic 9.looks:sting 10.longest:stompb 11.longest:boom 12.standing:drum 13.hat:pop 13.boot:thud
stair 6 min 120 clar|0:band 4:tense 10:fan 11:tense 12:band|0.seven:gong 2.five:pop 2.six:pop 2.hop:boing 2.eight:pop 3.hops:boing 3.hops#1:boing 3.hops#2:boing 4.monster:growl 5.everything:sting 6.cookie:ding 7.five:stp 7.six:stp 7.slips:slip 8.seven:boom 9.lights:buzz 9.big:steps 10.mom:drum 11.step:stp 11.again+.35:buzz 12.alarm:buzz 13.tv:arpd 15.others:pop
echo 2 maj 102 bell|0:band 5:soft 9:tense 11:soft 13:band|0.shout:whoosh 1.hello:fanf 2.late:gong 4.no:gong 5.five:ding 6.lena:gong 8.who:gong 9.ask:sting 10.sandwich:pop 10.climb:steps 11.town:magic 12.somebody:steps 13.echo:drum 14.mine:drum 15.left:pop 15.right:pop
moon 11 maj 90 bell|0:soft 7:tense 9:quiet 14:soft|0.moon:magic 1.down:stp 1.still:sting 2.dark:stp 2.by:stp 2.click:lock 3.baby:cry 4.up:lock 4.down:lock 4.nothing:low 5.on:ding 5.off:stp 6.up:lock 6.on:ding 6.down:lock 6.off:stp 7.cable:sting 8.follow:steps 8.window:whoosh 9.boy:chime 10.moon:arpd 11.last:chime 13.click:lock 14.yes:pop 14.no:pop
copycat 0 maj 126 bell|0:band 5:fan 8:soft 11:band|0.color:shrink 1.otto:chime 2.pling:pling 3.pling:pling 4.wall:drum 5.pot:clink 5.raincoat:pop 5.summer:drum 6.pot:clink 7.stop:sting 9.like:ding 10.ever:low 11.frogs:frog 11.frogs#1:frog 12.pling:magic 12.greener:fanf 13.frogs:frogs 13.gray:shrink 14.come:pop
petday 7 maj 96 bell|0:band 4:soft 7:quiet 12:soft|0.chooses:chime 2.cats:meow 2.rabbits:boing 2.goose:honk 2.want:honk 3.hands:splash 3.cheese:pop 4.empty:low 6.cats:meow 6.rabbits:boing 6.goose:honk 6.nothing:sting 7.hear:steps 8.dog:bark 8.slow:low 11.somebody:low 12.me:chime 12.years:magic 13.word:bark
dadschool 5 maj 122 clar|0:band 7:soft 9:quiet 13:band|0.school:ring 1.sixth:sting 2.star:shine 2.banana:splash 2.corner:arpd 3.two:pop 4.office:tickt 5.apples:pop 5.more:pop 6.pie:drum 7.eight:pop 8.never:sting 10.fast:tickt 10.right:fanf 11.five:stp 12.alone:chime 13.two:pop 14.five:drum 15.wrong:buzz 15.again:chime 16.number:ring
promise 9 min 130 clar|0:band 4:soft 5:tense 8:quiet 9:tense 11:fan 14:band|0.breaks:glass 1.cracked:crack 2.crash:glass 2.crash#1:glass 3.outside:arpd 4.promise:ding 5.crack:crack 6.longer:crack 7.everywhere:crack 7.second:crack 8.empty:low 9.nine:heart 10.bell:bike 10.small:bike 11.here:fanf 12.train:fall 12.bike:bike 12.five:drum 13.stops:chime 14.best:chime 15.yes:pop 15.no:pop
shoes 3 maj 114 clar|0:band 5:tense 7:band 10:quiet 12:soft|0.never:steps 1.two:coin 1.six:ding 1.walk:steps 2.boring:arpd 2.everything:magic 3.alone:steps 3.runs:steps 4.left:whoosh 4.cross:steps 4.win:fanf 5.stop:stp 5.knock:knock 6.opens:creak 6.shoes:ding 7.worked:fanf 9.hundred:steps 9.sold:coin 11.find:chime 12.small:pop 13.six:ding 14.take:pop
statue 8 min 94 clar|0:soft 5:tense 10:fan 11:soft 13:band|0.step:stompb 1.front:sting 2.steps:stompb 2.fountain:splash 2.shop:crash 3.ticket:pop 3.twice:pop 5.hammer:clink 5.list:pop 6.midnight:gong 6.step:stompb 7.opens:creak 8.no:low 9.slowly:scrape 10.ball:boing 11.nose:boing 11.ran:steps 12.walks:stompb 13.play:fanf 14.jumps:scrape 15.hand:pop
ages 4 min 110 bell|0:soft 4:tense 6:quiet 9:soft 11:quiet 13:tense 14:fan|0.ages:ding 1.seventy:sting 2.five:ding 2.jam:splash 3.guitar:guit 4.never:low 5.close:thud 5.twenty:hit 5.forty:hit 5.sixty:hit 6.ding:ring1 7.cat:meow 7.nose:drum 8.early:low 9.laughs:arpu 10.phone:ring1 11.fight:sting 13.close:thud 13.press:ding 14.run:steps 15.call:ring1
letter 7 maj 106 bell|0:band 3:soft 8:fan 9:quiet 11:soft 13:band|0.letter:pap 1.nine:drum 2.love:chime 2.angry:sting 2.own:chime 3.brother:pap 4.bike:buzz 4.pizza:buzz 4.breathe:buzz 6.bike:bike 6.pizza:pop 6.promise:chime 7.knock:knock 8.away:sting 9.letter:pap 9.quiet:low 10.cuts:shave 10.half:ding 11.back:pap 12.show:magic 13.yourself:pop
kindshop 10 maj 98 clar|0:band 4:soft 5:quiet 9:fan 11:soft 14:band|0.kind:regb 1.forty:low 1.walked:ding 2.apple:pop 2.bike:bike 3.true:ding 3.pizza:buzz 4.onions:arpd 6.nothing:low 7.paper:pap 8.forty:steps 8.singing:chime 9.rings:regb 9.bell+.8:regb 9.stop:regb 10.bread:coin 10.bakery:coin 10.street:fanf 11.small:pop 13.change:chime 14.pay:regb
freeze 6 maj 126 bell|0:band 4:tense 11:fan|0.freezes:ice 1.nobody:ding 2.fries:pop 2.mustache:drum 2.stand:ice 3.hey:sting 4.wrong:sting 5.square:gong 6.turn:whoosh 6.second:hit 7.look:whoosh 8.moved:sting 9.before:ding 9.after:ding 10.cream:arpd 11.only:low 12.color:pop
babymayor 1 maj 120 clar|0:band 8:soft 11:band|0.mayor:fanf 1.four:drum 2.cried:cry 2.cookie:pop 3.law:gavel 3.sleeps:arpd 4.law:gavel 4.carry:fanf 5.law:gavel 5.burp:burp 5.closed:thud 7.spits:burp 7.right:drum 8.cries:cry 8.shoes:shine 8.horse:steps 9.four:low 10.finger:chime 11.friday:sting 12.twins:cry 13.law:gavel
wishtree 11 maj 110 bell|0:band 4:fan 5:soft 6:band 8:tense 10:quiet 13:band|0.hang:pap 1.skateboard:chime 1.this:sting 2.lose:pap 3.elephant:boom 3.cow:moo 4.no:thud 4.no#1:thud 4.woof:bark 5.dust:low 6.four:stp 6.laughs:arpu 6.birds:tweet 7.tuesday:ding 7.wednesday:ding 7.forty:arpd 9.checkmate:fanf 10.opens:creak 11.skateboard:fanf 12.same:chime 12.back:chime 13.tree:pop
knock 2 min 84 clar|0:dark 7:dark 13:dark|0.never:knock 1.knocking:knock 1.next:sting 2.walks:stompb 2.anyone:low 3.opened:creak 3.never:sting 4.open:knock 5.look:heart 6.not:low 7.hand:ding 7.sure:low 8.sofa:hit 9.door:hit 10.smile:sting 11.you:low 12.you:sting 13.door:hit 13.sofa:hit
sea 5 maj 108 clar|0:band 3:soft 6:band 8:storm 9:quiet 12:soft 14:band|0.sea:waves 1.bottle:splash 1.never:sting 2.shoe:splash 2.piano:pian 2.goat:goat 3.don't:low 5.funny:drum 6.key:ding 6.throw:whoosh 6.into+.5:splash 7.angry:sting 8.black:boom 8.higher:thunder 9.nobody:low 10.don't:low 11.throw:whoosh 11.in+.4:splash 12.sea:waves 13.key:magic 14.back:splash
frogs 9 maj 130 clar|0:band 6:soft 7:tense 10:fan 12:band|0.frog:frog 1.frogs:frogs 2.hits:thud 2.ribbit:frog 3.ball:frogs 4.baby:frog 5.cakes:ding 5.bless:chime 6.pond:frogs 6.ask:drum 8.closes:thud 9.breath:inh 10.takes+.3:frogs 10.takes+1.1:crash 10.takes+1.8:frogs 10.takes+2.6:crash 11.sees:sting 12.forty:ding 13.net:fanf 14.number:frog
snore 0 min 116 clar|0:band 4:soft 7:tense 10:fan 13:band|0.sleep:snr 1.mistake:sting 2.curtains:snr 2.bed:snr 2.car:crash 3.pillow:thud 3.clip:stp 3.bigger:clink 4.puff:whoosh 5.silence:low 5.cried:cry 6.three:ding 7.steps:stompb 7.forest:stompb 7.lot:stompb 8.bears:growl 9.afraid:low 9.bigger:growl 10.jump:boing 11.in:inh 11.in+.9:bigsnr 12.running:steps 13.statue:fanf 14.free:coin 15.snores:snr
roomkey 8 maj 96 bell|0:soft 4:tense 5:quiet 7:soft 9:quiet 12:soft 13:fan 15:band|0.locked:lock 1.singing:arpu 2.towel:pop 3.horse:steps 4.warm:magic 4.open:creak 5.light:stp 5.girl:chime 6.loud:arpu 6.wrong:arpd 6.happy:arpu 7.laughed:sting 8.stopped:low 9.me:chime 10.sing:ding 11.can't:low 12.neither:fanf 13.hear:arpu 14.skates:roll 15.stop:pop
'''
CF={l.split()[0]:l for l in T.strip().split('\n')}
F=sys.argv[1];h,sg,cu=CF[F].split('|');_,key,mode,bpm,lead=h.split();key=int(key);bpm=float(bpm);X=Mix(F);X.voice();R=np.random.default_rng(sum(map(ord,F))*7);K=Kit(X,sum(map(ord,F)));S,E,D=X.S,X.E,X.D
sc=[0,2,4,5,7,9,11] if mode=='maj' else [0,2,3,5,7,8,10];nt=lambda d,o=60:o+key-(12 if key>6 else 0)+sc[d%7]+12*(d//7)
PR=([[0,4,5,3],[0,5,3,4],[0,3,0,4],[0,2,3,4],[3,4,0,5],[0,3,1,4]] if mode=='maj' else [[0,5,2,6],[0,3,5,4],[0,6,5,4],[0,2,5,6]]);P=PR[R.integers(len(PR))]
C=[tuple(sorted(60+(nt(d+x)-60)%12 for x in(0,2,4))) for d in P];B=[nt(d,36) if nt(d,36)<46 else nt(d,24) for d in P]
# tune: a small motive of its own, answered and repeated
mot=[0]
while len(mot)<8:mot.append(mot[-1]+int(R.choice([-2,-1,1,2,3,-3])) if R.random()<.74 else 99)
L=[]
for b,d in enumerate(P):
    for i in range(4):
        m=mot[(i+4*(b%2))%8] if b<3 else (mot[i]-(1 if i>1 else 0) if mot[i]!=99 else 99)
        L.append(0 if m==99 or (b==3 and i==3) else nt(int(np.clip(d%7+m,-1,11)),72 if lead=='bell' else 67))
def quiet(a,b,sl=1.0):
    t=a;i=0;st=60/bpm*2
    while t<b-.1:
        c=C[i%len(C)];e=min(b,t+st*2);K.pad(t,e+.3 if e<b else e,(c[0]-12,c[1],c[2]),.055)
        for j,m in enumerate((c[0],c[2],c[1]+12,c[2])):
            x=t+j*st/2
            if x<e:K.mu(pluck(m,1.4,.35,2.2),x,.13,(-.25,.25)[j%2])
        if L[(i*4)%len(L)]:K.mu(bell(L[(i*4)%len(L)],1.6),t,.05)
        t+=st*2;i+=1
def tense(a,b,ht=1,dk=0):
    c=C[0];lo=B[0]+12;K.pad(a,b,(lo,lo+7,lo+(3 if not dk else 1)+12),.05 if dk else .042);st=60/bpm
    for i,x in enumerate(np.arange(a,b-.1,st/2)):K.mu(pluck(lo+[0,0,3,0,0,0,5,3][i%8]+(0 if i%2 else 0),.3,.3,8),x,.2)
    if ht:K.heart(a,b,st*2,.28)
    for i,x in enumerate(np.arange(a+.2,b-.2,st*4)):K.mu(bell(lo+36+[0,1,-1,3][i%4],1.5),x,.045,.3)
ST=[(int(s.split(':')[0]),s.split(':')[1]) for s in sg.split()]
for i,(a,st) in enumerate(ST):
    t0=max(0,S(a)-.15) if a else 0.02;t1=S(ST[i+1][0])-.2 if i+1<len(ST) else D-.45
    if st=='band':K.band(t0,t1,C,L,B,bpm,.95,lead)
    elif st=='fan':K.band(t0,t1,C,[m+(12 if m and lead=='clar' else 0) for m in L],B,bpm*1.06,1.0,lead)
    elif st=='soft':K.band(t0,t1,C,[m if i%2==0 else 0 for i,m in enumerate(L)],B,bpm*.82,.62,'bell',0,0)
    elif st=='quiet':quiet(t0,t1)
    elif st=='rainq':quiet(t0,t1);K.fx(nz(t1-t0,1800,8000,3)*np.minimum(1,q_(t1-t0)/.3),t0,.05)
    elif st=='storm':K.wind(t0,t1,.3,900);K.fx(nz(t1-t0,1500,8000,3),t0,.07);tense(t0,t1)
    elif st=='dark':tense(t0,t1,1,1);K.wind(t0,t1,.07,500)
    else:tense(t0,t1)
def chirp(a,b,d,t,g=.15,tri=0):
    n=int(d*SR);f=np.linspace(a,b,n);y=np.sin(2*pi*np.cumsum(f)/SR);K.fx((np.tanh(3*y) if tri else y)*bump(n)**.6,t,g)
def voicey(f0,f1,d,t,g=.2,form=(600,1600)):
    n=int(d*SR);f=np.linspace(f0,f1,n)*(1+.03*np.sin(2*pi*6*np.arange(n)/SR));s_=2*((np.cumsum(f)/SR)%1)-1;K.fx((flt(s_,form[0]*.7,form[0]*1.4)+.6*flt(s_,form[1]*.8,form[1]*1.3))*bump(n)**.5,t,g)
def frog(t,g=.3):
    for o in(0,.16):n=int(.13*SR);q=np.arange(n)/SR;K.fx((np.sign(np.sin(2*pi*(75+30*(o>0))*q))*np.exp(-((q*(75+30*(o>0)))%1)*6)*np.sin(2*pi*(700+500*q/.13)*q))*bump(n)**.5,t+o,g)
def snr(t,d=1.1,g=.5):q=q_(d);K.fx(nz(d,80,900,int(t*9))*(.35+.65*(np.sin(2*pi*26*q)>0))*bump(len(q)),t,g)
def sn(k,t):
    r=K.r
    if k=='lock':K.fx(tick(2300,120),t,.35);K.fx(knock(3,1500),t+.05,.55);K.fx(tick(1500,90),t+.1,.3)
    elif k=='pop':K.fx(pop(520),t,.4)
    elif k=='thud':K.fx(boom(64,.5),t,.6);K.fx(knock(5,700),t,.5)
    elif k=='boom':K.fx(boom(50,1.1),t,.8)
    elif k=='stp':K.fx(knock(7,1100),t,.6);K.fx(tick(900,90),t,.15)
    elif k=='steps':K.steps(t,t+1.3,.23,.35)
    elif k=='stompb':K.fx(boom(44,.9),t,.9);K.fx(nz(.35,80,700,4)*np.exp(-q_(.35)*9),t,.3);K.fx(boom(44,.9),t+.55,.6)
    elif k=='knock':[K.fx(knock(9+i,800),t+i*.2,.9) for i in range(3)]
    elif k in('chime',):K.arp([nt(d,72) for d in(0,2,4,7)],t,.07,.085)
    elif k=='magic':K.arp([nt(d,72) for d in(0,2,4,6,7,9,11)],t,.045,.06);K.fx(whoosh(.5,3,2000,8000),t,.12)
    elif k=='fanf':K.low([nt(0,60),nt(2,60),nt(4,60),nt(7,60)],t,.09,.11,.5);K.arp([nt(7,72),nt(9,72)],t+.3,.08,.07)
    elif k=='arpu':K.low([nt(d,64) for d in(0,1,2,4)],t,.08,.09,.25)
    elif k=='arpd':K.low([nt(d,60) for d in(4,2,1,0)],t,.15,.1,.5)
    elif k=='low':K.low([nt(0,48),nt(-1,48)],t,.25,.13,.7)
    elif k=='sting':K.fx(stab((nt(0,48),nt(0,48)+3,nt(0,48)+6),.7),t,.24);K.fx(boom(52,.7),t,.35)
    elif k=='drum':K.fx(knock(5,900),t,.7);K.fx(knock(6,700),t+.13,.7);K.fx(nz(.4,3500,11000,2)*np.exp(-q_(.4)*9),t+.27,.16)
    elif k=='hit':K.fx(boom(58,.5),t,.6);K.fx(tick(1800,80),t,.25)
    elif k=='ding':K.fx(bell(nt(4,84),.9),t,.13)
    elif k=='ring1':K.fx(bell(88,1.2),t,.14);K.fx(bell(84,1.4),t+.3,.12)
    elif k=='gong':[K.fx(bell(m,2.2),t,g) for m,g in((48,.22),(55,.1),(60,.08))]
    elif k=='ring':[K.fx(bell(91+(i%2)*3,.25),t+i*.06,.07) for i in range(12)]
    elif k=='bike':[K.fx(bell(93,.4),t+x,.11) for x in(0,.09,.3,.39)]
    elif k=='whoosh':K.fx(whoosh(.5,int(t*7),300,3000),t-.15,.45)
    elif k=='splash':K.fx(nz(.45,500,5000,6)*np.exp(-q_(.45)*8),t,.35);K.fx(pop(300),t,.3);K.fx(pop(420),t+.08,.2)
    elif k=='waves':K.wind(t-.4,t+2.2,.22,1200)
    elif k=='crash':K.crash(t,.5)
    elif k=='glass':[K.fx(tick(r.uniform(2200,6000),r.uniform(18,50)),t+abs(r.normal(0,.13)),.14) for i in range(26)];K.fx(nz(.4,2500,10000,3)*np.exp(-q_(.4)*12),t,.35);K.fx(boom(70,.4),t,.4)
    elif k=='crack':[K.fx(tick(r.uniform(2500,5000),160),t+i*.045+r.random()*.02,.3) for i in range(6)]
    elif k=='clink':K.fx(bell(96,.35),t,.13);K.fx(tick(3100,60),t,.15)
    elif k=='shine':K.arp([96,99,103],t,.06,.05,.6)
    elif k=='coin':K.cash(t,.13)
    elif k=='regb':K.fx(bell(91,.9),t,.13);K.cash(t,.1);K.fx(bell(91,.7),t+.16,.1)
    elif k=='upop':K.fx(pop(260),t,.55);K.fx(whoosh(.25,5,500,5000),t-.05,.5)
    elif k=='boing':chirp(180,620,.28,t,.2);chirp(620,260,.2,t+.24,.12)
    elif k=='slip':chirp(1400,300,.4,t,.14)
    elif k=='fall':K.fall(t,t+.6,.08)
    elif k=='pling':K.fx(bell(91,.9),t,.16);K.shrink(t+.12,.12)
    elif k=='shrink':K.shrink(t,.14)
    elif k=='frog':frog(t)
    elif k=='frogs':[frog(t+r.uniform(0,1.3),r.uniform(.1,.25)) for i in range(7)]
    elif k=='snr':snr(t-.3)
    elif k=='bigsnr':snr(t,2.3,1.0);K.rumble(t,t+2.3,.7);K.crash(t+.3,.3)
    elif k=='inh':K.breath(t,.6,1.0,1.4)
    elif k=='growl':q=q_(1.1);K.fx(nz(1.1,50,420,8)*(.5+.5*np.sin(2*pi*31*q))*bump(len(q))**.6,t,.9)
    elif k=='cry':[voicey(520,430,.34,t+i*.42,.2,(900,2200)) for i in range(3)]
    elif k=='meow':voicey(430,620,.22,t,.17,(900,2100));voicey(620,360,.3,t+.2,.17,(700,1700))
    elif k=='bark':[voicey(300,170,.13,t+i*.22,.35,(600,1300)) for i in range(2)]
    elif k=='moo':voicey(130,105,.9,t,.3,(350,800))
    elif k=='goat':[voicey(330+20*(i%2),310,.08,t+i*.09,.3,(700,1600)) for i in range(8)]
    elif k=='honk':voicey(310,260,.2,t,.3,(900,1500));voicey(330,270,.24,t+.28,.3,(900,1500))
    elif k=='burp':voicey(95,70,.5,t,.5,(300,700))
    elif k=='tweet':[chirp(2400+300*i,3300,.07,t+i*.11,.07) for i in range(5)]
    elif k=='buzz':q=q_(.45);K.fx(np.tanh(4*np.sin(2*pi*155*q))*np.minimum(1,(.45-q)/.05),t,.11)
    elif k=='gavel':K.fx(knock(11,1600),t,1.0);K.fx(knock(12,1600),t+.2,.9)
    elif k=='tickt':[K.fx(tick(1200+300*(i%3),140),t+i*.075,.25) for i in range(12)]
    elif k=='pap':K.fx(nz(.22,2500,9000,int(t*5))*bump(int(.22*SR)),t,.25)
    elif k=='shave':K.fx(nz(.45,1500,7000,5)*bump(int(.45*SR)),t,.22)
    elif k=='scrape':K.fx(nz(1.1,120,900,5)*(.6+.4*np.sin(2*pi*17*q_(1.1)))*bump(int(1.1*SR)),t,.35)
    elif k=='creak':chirp(210,330,.5,t,.05,1);chirp(330,260,.3,t+.45,.04,1)
    elif k=='shutter':K.fx(tick(2600,150),t,.4);K.fx(knock(8,2500),t+.07,.5)
    elif k=='ice':[K.fx(bell(m,1.0),t+i*.03,.06) for i,m in enumerate((103,100,96,91))];K.fx(nz(.5,4000,11000,4)*np.exp(-q_(.5)*6),t,.2)
    elif k=='thunder':K.fx(nz(1.6,30,400,9)*np.exp(-q_(1.6)*2.4),t,1.0);K.fx(boom(42,1.4),t,.6)
    elif k=='heart':K.heart(t,t+1.8,.6,.5)
    elif k=='roll':[K.fx(knock(4+i%5,1000),t+i*.07,.35+.03*i) for i in range(12)];K.fx(nz(.5,3500,11000,2)*np.exp(-q_(.5)*7),t+.86,.22)
    elif k=='guit':[K.fx(np.tanh(6*pluck(m,1.2,.9,1.5)),t+i*.02,.1) for i,m in enumerate((40,47,52,56))];[K.fx(np.tanh(6*pluck(m,1.2,.9,1.5)),t+.45+i*.02,.1) for i,m in enumerate((45,52,57,61))]
    elif k=='pian':[K.fx(pluck(m,1.6,.7,1.4),t+i*.1,.3) for i,m in enumerate((60,64,67,72))]
    else:print('no sound',k)
import re
for c in cu.split():
    w,k=c.rsplit(':',1);m=re.match(r"(\d+)\.([\w']+)(?:#(\d))?(?:\+([\d.]+))?$",w);i,wd_,n,o=int(m[1]),m[2],int(m[3] or 0),float(m[4] or 0)
    try:t=X.wd(i,wd_,n)
    except IndexError:print(F,'word?',c,[x[0] for x in X.L[i]['w']]);continue
    sn(k,max(.02,t+o-.04))
X.out(float(sys.argv[2]) if len(sys.argv)>2 else 1.0,mg=.5,fg=.45,dk=.36)
