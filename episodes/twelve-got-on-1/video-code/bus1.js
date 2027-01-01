// in this town, the school bus is never wrong (part 1)
import * as K from './more.js';const {T,V,s,P,seed,rr,clamp,lerp,ez,eo,eb,box,cyl,M,paint,g,pi,sin,cos,wd,S0,E0,plane,glow,big,over,sh,obj,who,on,put,lite,fl,wood,tile,paper,room,win,house,tree,lamp,street,board,bub,chip,puff,flash,tx,O,DAY,EVE,NIG,DIM,INS,LAMP,busOut,busIn,seatsLit,school}=K;
K.words({font:'Fredoka',on:'#ffc21a',px:94,dark:'#2a1a08',max:17,n:3,y:1565});
const ST=K.stage(0),BUS=busOut(ST),BI=busIn(1200);
// school front for the stop in the afternoon
const SCH=obj(0);box(30,14,4,'#d86a4a',-14,7,-4,SCH,.2);plane(12,2.4,tx(1200,240,'#fff4e0','SCHOOL',170,'#d84a3a'),-14,11,-1.9,SCH);for(let i=0;i<4;i++)box(3,3.6,.3,M('#8ac8f0',{roughness:.2}),-24+i*6.4,6,-1.85,SCH,.05);
const CLR=['#3a6af0','#e83a3a','#2fb84a','#ffd23a','#9a5ae0','#ff8ac0','#f4f4f4','#ff8a1a','#2a2a30','#8a5a3a','#2ab0b0','#9a9aa8'];
const HR=['short','long','short','braids','bun','long','short','short','short','braids','bun','short'],HC=['#d8782a','#2a1a14','#1a1210','#d8a040','#4a2a1a','#6a3a1a','#2a1a14','#2a1a14','#d8a040','#1a1210','#6a3a1a','#4a2a1a'],SK=['#f4c8a0','#c88a5a','#8a5a3a','#f4c8a0','#f0c39c','#e8b890','#f4c8a0','#f0c39c','#c88a5a','#f4c8a0','#8a5a3a','#f0c39c'];
const KD=CLR.map((c,i)=>who({top:c,hair:HR[i],hairC:HC[i],skin:SK[i],leg:'#3a4a7a',shoe:'#fff',scale:.8,...(i==7?{hat:'cap',hatC:'#ff8a1a'}:{}),...(i==0?{glasses:1}:{})}));const SAM=KD[0],MAX=KD[7];
const DRV=who({top:'#4a5a8a',leg:'#2a2a3a',hair:'short',hairC:'#8a8a8a',stache:'#8a8a8a',skin:'#f0c39c',hat:'cap',hatC:'#2a3a6a'}),TE=who({top:'#e0607a',leg:'#4a3a5a',skirt:'#5a4a8a',hair:'bun',hairC:'#4a2a1a',glasses:1,skin:'#e8b890'});
const SIGN=obj();board(SIGN,5.4,2,0,0,0,'ALL HERE ✓',84,{bg:'#1a1a24',c:'#5aff7a',fr:'#3a3a44'});
const SS={ss:26,ao:1},c0=O(0),cb=O(1200);
// queue at the door. order: kids in the order they get on
const ON=[3,10,0,5,1,9,7,2,11,4,8,6],OFF=[2,6,11,0,4,9,1,10,3,5,8];
const queue=(t,t0,ord,gap,inn,sp=6)=>{ord.forEach((n,j)=>{const p=KD[n];const d=(t-t0)*sp-j*gap*sp;
 if(inn){const z=24-d;if(z>34){p.g.visible=false;return}if(z>9.4){p.at(7.4,z,pi).walk(t+j,1.2);return}const x=7.4-(9.4-z);if(x<4.6){p.g.visible=false;return}p.at(x,9.4,-pi/2).walk(t+j,1.2)}
 else{if(d<0){p.g.visible=false;return}const x=4.4+d;if(x<7.4){p.at(x,9.4,pi/2).walk(t+j,1.2);return}const z=9.4+(x-7.4);if(z>34){p.g.visible=false;return}p.at(7.4,z,0).walk(t+j,1.2)}})};
const door=(k=1)=>{BUS.door.position.z=9.4-2.6*k};
const qcam=(k)=>c0([21,6.2,11.5],[20.6,6.1,11.5],[6,2.9,11.5],[6,2.9,11.5],k,46);
const sitAll=(t,skip=-1)=>{KD.forEach((p,i)=>{if(i==skip)return;const q=BI.seats[i<7?i*2:(i-7)*2+1];p.at(q.x+(q.x>1200?-.7:.7),q.z+.3,pi,.5).sit().idle(t+i)})};
// ---- shots
sh(0,DAY,(u,k,t)=>{on(ST);BUS.position.set(-3.5,0,lerp(-40,-14,ez(k)));BUS.rotation.y=0;c0([2,4.4,30],[2,4.6,27],[-3,5,0],[-3,5.4,0],k,42);big('NEVER WRONG',300,210,'#ffc21a',t-wd(0,'never')+.05)},SS);
const tw=wd(1,'twelve')-.1,el=wd(1,'eleven')-.1,dr=wd(1,'driver')-.15;
sh(S0(1)-.1,DAY,(u,k,t)=>{on(ST);BUS.position.set(0,0,0);door();queue(t,S0(1)-1.4,ON,.3,1,8);qcam(k);big('12',300,300,'#fff',t-tw)},SS);
sh(el,DAY,(u,k,t)=>{on(ST,SCH);BUS.position.set(0,0,0);door();queue(t,el-.5,OFF,.3,0,8);qcam(k);big('11',300,300,'#ff5a5a',t-el-.05)},SS);
sh(dr,DAY,(u,k,t)=>{on(ST);BUS.position.set(0,0,0);door();DRV.at(5.6,8.4,-.4,.2).idle(t);DRV.face('grin',t);DRV.arm(1,1.6,-.3);c0([9.2,5.8,12.6],[9,5.8,12],[5.6,4.9,8.4],[5.6,4.9,8.4],k,40);bub('NOBODY IS MISSING!',540,420,u-.2,{px:60,tx:-40})},SS);
sh(S0(2)-.15,INS,(u,k,t)=>{on(BI);const n=Math.floor(clamp((t-wd(2,'light')+.6)/1.4)*14);seatsLit(BI,i=>i<n);sitAll(t);KD.forEach(p=>p.face('happy',t));cb([0,9,-37],[0,8.6,-35],[0,3.6,-8],[0,3.6,-8],k,48);},SS);
sh(S0(3)-.15,INS,(u,k,t)=>{on(BI);seatsLit(BI,i=>i==11?'r':1);sitAll(t);KD.forEach(p=>p.face('worried',t));cb([-1,6.6,-38],[-1,6.4,-37],[3,4.4,-29],[3,4.4,-29],k,44);big('STOP',300,230,'#ff3a4a',t-wd(3,'not')+.05)},SS);
sh(S0(4)-.15,INS,(u,k,t)=>{on(BI);seatsLit(BI,i=>i==6);const p=KD[9],q=BI.seats[6];p.at(q.x-.8,q.z+.3,pi,.5).sit();p.head.rotation.z=.5;p.body.rotation.z=.15;p.face('sleep',t);cb([-2.2,5.2,-22],[-2.3,5.1,-21.2],[-4,3.7,-15.9],[-4,3.7,-15.9],k,40);chip('TIMMY',540,300,t-wd(4,'timmy')+.1,'#8a5a3a');big('3 HOURS',300,200,'#fff',t-wd(4,'three')+.05);big('Zzz',300,600,'#cfd8ff',t-wd(4,'asleep'),{x:760})},SS);
const sm=wd(5,'sam')-.1;
sh(S0(5)-.15,DAY,(u,k,t)=>{on(ST);SAM.at(9,16,-.3).idle(t);SAM.face('happy',t);SAM.arm(1,1.6,-.2+.3*sin(t*5));c0([8.6,3.9,21.6],[8.6,3.8,21],[9,3.4,16],[9,3.4,16],k,40);if(t>sm)chip('SAM',540,300,t-sm,'#3a6af0');big('1, 2, 3...',300,200,'#ffc21a',t-wd(5,'count')+.05)},SS);
const sc=wd(6,'school')-.4;
sh(S0(6)-.15,DAY,(u,k,t)=>{on(ST);SAM.at(9,16,-.3).idle(t);SAM.face('determined',t);c0([8.6,3.9,21.6],[8.6,3.8,21],[9,3.4,16],[9,3.4,16],k,40);big('12',300,300,'#fff',t-wd(6,'twelve')+.05)},SS);
sh(sc,DAY,(u,k,t)=>{on(ST,SCH);SAM.at(9,16,-.3).idle(t);SAM.face('worried',t);c0([8.6,3.9,21.6],[8.6,3.8,21],[9,3.4,16],[9,3.4,16],k,40);big('11',300,300,'#ff5a5a',t-wd(6,'eleven')+.05)},SS);
const tc=wd(7,'teacher')-.15;
sh(S0(7)-.15,INS,(u,k,t)=>{on(BI,SIGN);put(SIGN,1200,9.2,-39.2);seatsLit(BI,i=>1);sitAll(t,7);cb([0,7.4,-24],[0,7.2,-26],[0,7.6,-39],[0,7.8,-39],k,46)},SS);
sh(tc,DAY,(u,k,t)=>{on(ST,SCH);TE.at(-12,3,.2).idle(t);TE.face('grin',t);TE.arm(1,1.6,-.2);c0([-11.6,5.6,13],[-11.6,5.5,12],[-11.8,5.2,0],[-11.8,5.2,0],k,40);bub('ALL HERE!',540,430,u-.15,{px:78})},SS);
sh(S0(8)-.15,INS,(u,k,t)=>{on(BI);seatsLit(BI,i=>1);const q=BI.seats[0];SAM.at(q.x-1.1,q.z+.3,pi,.5).sit().idle(t);SAM.face('sad',t);SAM.head.rotation.y=u>.4?-.6:0;lite('#ffd8a0',40,1203,9,10);cb([-1.6,4.4,-1.4],[-1.6,4.4,-1.0],[-3.9,3.5,3.3],[-3.9,3.5,3.3],k,50)},SS);
// replay: getting on
const R0=E0(9)+.2,R1=E0(10)+.2;
const vhs=(t,t0)=>over(g=>{if(t<t0)return;g.fillStyle='rgba(255,255,255,.05)';for(let y=(t*300)%12;y<1920;y+=12)g.fillRect(0,y,1080,3);g.fillStyle='#ff3a4a';g.beginPath();g.arc(90,110,20,0,7);if(sin(t*8)>0)g.fill()});
sh(S0(9)-.15,DAY,(u,k,t)=>{on(ST);BUS.position.set(0,0,0);door();queue(t,R0,ON,.5,1);qcam(0);chip('THIS MORNING',540,150,u-.2,'#3a6af0',66);vhs(t,S0(9))},SS);
sh(S0(10)-.15,DAY,(u,k,t)=>{on(ST,SCH);BUS.position.set(0,0,0);door();queue(t,R1,OFF,.46,0);qcam(0);chip('AT SCHOOL',540,150,u-.2,'#d84a3a',66);vhs(t,S0(10))},SS);
sh(S0(11)-.15,INS,(u,k,t)=>{on(BI);seatsLit(BI,i=>1);sitAll(t,7);KD.forEach(p=>p.face('happy',t));cb([0,9,-37],[0,8.6,-35.6],[0,3.4,-10],[0,3.4,-10],k,48);big('WHO?',300,220,'#ffc21a',t-wd(11,'who')+.05);big('PART 2 →',540,150,'#fff',t-wd(11,'part')+.05)},SS);
K.go({base:t=>{KD.forEach(p=>{p.g.rotation.order='XYZ';p.g.rotation.set(0,0,0)});BUS.door.position.z=9.4}});
