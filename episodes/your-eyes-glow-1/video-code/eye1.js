// in this town, when somebody thinks about you, your eyes glow (part 1)
import * as K from './more.js';const {T,V,s,P,seed,rr,clamp,lerp,ez,eo,eb,box,cyl,M,paint,g,pi,sin,cos,wd,S0,E0,plane,glow,big,over,sh,obj,who,on,put,lite,fl,wood,tile,paper,room,win,house,tree,lamp,street,board,bub,chip,puff,flash,tx,O,DAY,EVE,NIG,DIM,INS,LAMP,eyes,pulse,desk,school,dog}=K;
K.words({font:'Fredoka',on:'#5af0ff',px:94,dark:'#0c1c30',max:17,n:3,y:1565});
const ST=street(0),CL=school(600,'MATH TEST|3 + 4 = ?');
const KC=[['#e83a3a','short','#2a1a14','#f0c39c','RED'],['#2fb84a','short','#1a1210','#c88a5a','GREEN'],['#ffd23a','braids','#d8782a','#f4c8a0','YELLOW'],['#3a6af0','bun','#4a2a1a','#e8b890','BLUE']];
const KD=KC.map(a=>eyes(who({top:a[0],hair:a[1],hairC:a[2],skin:a[3],leg:'#3a4a7a',shoe:'#fff'})));const LEO=KD[1];
const NO=eyes(who({top:'#9a5ae0',leg:'#3a3a5a',hair:'long',hairC:'#6a3a1a',skin:'#f4c8a0',shoe:'#fff'}));
const MOM=eyes(who({top:'#e0607a',leg:'#4a3a5a',skirt:'#5a4a8a',hair:'bun',hairC:'#6a3a1a',skin:'#f0c39c'}),'#ff5a5a');
const MAN=eyes(who({top:'#3a9a8a',leg:'#4a4a5a',hair:'short',hairC:'#2a1a14',skin:'#c88a5a',beard:'#2a1a14'}),'#ffd86a'),WO=who({top:'#ff9a3a',leg:'#3a3a5a',skirt:'#2a6ab0',hair:'long',hairC:'#d8a040',skin:'#f4c8a0'});
const DG=dog();DG.visible=false;K.on;const DGO=obj();DGO.add(DG);DG.visible=true;
const KT=room(200,paper('#ffe8a8','#fff0c0',2),tile('#fff','#cfe0f0',4,6,6));box(12,4,3,'#e8eef4',-3,2,-4.4,KT,.1);box(12.4,.4,3.4,'#8a6a5a',-3,4.2,-4.4,KT,.05);board(KT,4.2,2,3.6,10.6,-5.7,'8:15',170,{bg:'#1a1a24',c:'#ff4a4a',fr:'#3a3a44'});
const SP=[[-1.7,3],[1.7,3],[-1.7,7.4],[1.7,7.4]];SP.forEach(([x,z])=>desk(CL,x,z-2));desk(CL,0,9.4);
const seat=(t,turn=0)=>{KD.forEach((p,i)=>{p.at(600+SP[i][0],SP[i][1],pi,-1).sit();p.idle(t+i*1.3);p.face(['neutral','annoyed','happy','think'][i],t);p.head.rotation.y=i==1?turn*pi*.92:.06*sin(t*1.2+i*2);p.arm(-1,1.3,.1);p.arm(1,1.3,.1)});NO.at(600,11.2,pi,-1).sit();NO.idle(t);NO.arm(-1,1.3,.1);NO.arm(1,1.3,.1)};
const SS={ss:22,ao:1},c0=O(0),cc=O(600),ck=O(200);
// front of the class: the four faces
const front=(k,z=0)=>cc([0,12.6-z,-4.6+z*.8],[0,12.1-z,-4+z*.8],[0,1.0,6.8],[0,1.0,6.8],k,50);
// ---- shots
const gw=wd(0,'glow');
sh(0,INS,(u,k,t)=>{on(CL);seat(t);NO.face(t>gw?'shock':'think',t);NO.glow(pulse(t,gw-.1,9));cc([.2,5.5,3.2],[.2,5.3,4.6],[0,4.35,11],[0,4.35,11],ez(k),40);big('👀',330,260,'#fff',t-gw+.05)},SS);
const bd=wd(1,'but')-.1;
sh(S0(1)-.15,INS,(u,k,t)=>{on(CL);seat(t);NO.face('shock',t);NO.glow(1);cc([8.6,6.4,-1.5],[7.8,6.2,-.6],[0,3.8,8],[0,3.8,8],k,44)},SS);
sh(bd,INS,(u,k,t)=>{on(CL);seat(t);NO.face('worried',t);NO.glow(1);front(k);chip('ALL EYES ON THE BOARD',540,300,u-.3,'#2f6a50',66)},SS);
sh(S0(2)-.15,DAY,(u,k,t)=>{on(ST);WO.at(-2.6,-1,.5).idle(t);WO.face('grin',t);WO.arm(1,.3,2.4+.3*sin(t*9));MAN.at(2.4,-2,-.4).idle(t);MAN.face('soft',t);MAN.glow(pulse(t,S0(2)+.6,9));c0([.5,5.8,15],[.3,5.6,13.2],[0,5,0],[0,5,0],k,42);big('NORMAL',300,210,'#ffd86a',u-.5)},SS);
sh(S0(3)-.15,INS,(u,k,t)=>{on(KT);MOM.at(200.8,1,-.15).idle(t);MOM.face('annoyed',t);MOM.arm(-1,1.6,-.55);MOM.arm(1,1.6,-.55);MOM.glow(pulse(t,wd(3,'late')-.5,9));ck([.6,7.2,15],[.4,6.9,13.4],[1.2,6.6,0],[1.2,6.6,0],k,42)},SS);
sh(S0(4)-.15,DAY,(u,k,t)=>{on(ST,DGO);DGO.position.set(0,0,2);DGO.rotation.y=-pi/2+.35;DG.tail.rotation.x=.6*sin(t*16);DG.eyes.forEach(e=>e.visible=true);KD[0].at(-3.4,-1.5,.5).idle(t);KD[0].face('grin',t);KD[0].arm(1,1.4,.1);KD[2].at(3.4,-1.2,-.5).idle(t);KD[2].face('grin',t);KD[2].arm(-1,1.4,-.1);c0([1.0,5.6,16],[.8,5.2,14],[.4,3.4,0],[.4,3.4,0],k,42);big('GLOWS ALL DAY',300,220,'#ffe06a',t-wd(4,'all')+.05)},SS);
const nr=wd(5,'nora')-.1,bk=wd(5,'sit')-.1;
sh(S0(5)-.15,INS,(u,k,t)=>{on(CL);seat(t);NO.face('sad',t);cc([.1,4.6,6.8],[.1,4.5,6.2],[0,3.5,11],[0,3.5,11],k,40);if(t>nr)chip('NORA',540,320,t-nr,'#9a5ae0')},SS);
sh(bk,INS,(u,k,t)=>{on(CL);seat(t);NO.face('sad',t);cc([11,12,-2],[10,11.4,-1],[0,3.4,9],[0,3.4,9],k,44)},SS);
sh(S0(6)-.15,INS,(u,k,t)=>{on(CL);seat(t);NO.face('determined',t);front(k,1);KD.forEach((p,i)=>{}) ;big('4 KIDS',300,200,'#fff',t-wd(6,'four')+.05)},SS);
const g7=wd(7,'glowed')-.05;
sh(S0(7)-.15,INS,(u,k,t)=>{on(CL);seat(t);NO.face(t>g7?'shock':'think',t);NO.glow(pulse(t,g7,1.1));cc([0,4.1,7.9],[0,4.1,8.3],[0,3.3,11.2],[0,3.3,11.2],k,36);flash(t-g7,.2,'120,240,255');big('1 SECOND',300,200,'#5af0ff',t-wd(7,'one')+.05)},SS);
sh(S0(8)-.15,INS,(u,k,t)=>{on(CL);seat(t);NO.face('determined',t);cc([.3,7,-3],[.2,5.6,4],[0,4.2,11],[0,4.2,11],ez(k),44);big('WHO?',300,230,'#5af0ff',t-wd(8,'who')+.05)},SS);
// the replay: Leo turns for 7 frames
const RP=E0(9)+1.55;
sh(S0(9)-.15,INS,(u,k,t)=>{on(CL);const tr=t>RP&&t<RP+.24?1:0;seat(t,tr);NO.face('think',t);NO.glow(pulse(t,RP-.05,1.1));front(0);chip('REPLAY',540,150,t-E0(9),'#e83a3a',70);over(g=>{if(t<E0(9))return;g.fillStyle='rgba(255,255,255,.05)';for(let y=(t*300)%12;y<1920;y+=12)g.fillRect(0,y,1080,3);g.fillStyle='#ff3a4a';g.beginPath();g.arc(90,110,20,0,7);if(sin(t*8)>0)g.fill()})},{ss:22,ao:1});
sh(S0(10)-.1,INS,(u,k,t)=>{on(CL);seat(t);NO.face('think',t);front(k*.5);big('PAUSE ⏸',300,220,'#fff',u-.05);KD.forEach((p,i)=>{})},SS);
sh(S0(11)-.15,INS,(u,k,t)=>{on(CL);seat(t);NO.face('happy',t);front(0);big('PART 2 →',300,210,'#5af0ff',t-wd(11,'part')+.05)},SS);
K.go({base:t=>{for(const p of[...KD,NO,MOM,MAN])p.glow(0);DGO.visible=false}});
