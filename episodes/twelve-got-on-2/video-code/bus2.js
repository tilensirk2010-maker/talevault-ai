// in this town, the school bus is never wrong (part 2)
import * as K from './more.js';const {T,V,s,P,seed,rr,clamp,lerp,ez,eo,eb,box,cyl,M,paint,g,pi,sin,cos,wd,S0,E0,plane,glow,big,over,sh,obj,who,on,put,lite,fl,wood,tile,paper,room,win,house,tree,lamp,street,board,bub,chip,puff,flash,tx,O,DAY,EVE,NIG,DIM,INS,LAMP,busOut,busIn,seatsLit,school}=K;
K.words({font:'Fredoka',on:'#ffc21a',px:94,dark:'#2a1a08',max:17,n:3,y:1565,who:{M:'#ff9a3a'}});
const ST=K.stage(0),BUS=busOut(ST),BI=busIn(1200);
const SAM=who({top:'#3a6af0',hair:'short',hairC:'#d8782a',skin:'#f4c8a0',leg:'#3a4a7a',shoe:'#fff',glasses:1,scale:.8}),MAX=who({top:'#ff8a1a',hair:'short',hairC:'#2a1a14',skin:'#f0c39c',leg:'#3a4a7a',shoe:'#fff',hat:'cap',hatC:'#ff8a1a',scale:.8});
const DRV=who({top:'#4a5a8a',leg:'#2a2a3a',hair:'short',hairC:'#8a8a8a',stache:'#8a8a8a',skin:'#f0c39c',hat:'cap',hatC:'#2a3a6a'}),TE=who({top:'#e0607a',leg:'#4a3a5a',skirt:'#5a4a8a',hair:'bun',hairC:'#4a2a1a',glasses:1,skin:'#e8b890'});
const CAP=obj();box(1.5,.5,1.4,'#ff8a1a',0,.25,0,CAP,.2);box(1.2,.1,.6,'#ff8a1a',0,.05,.9,CAP,.04);
// kitchen table with the bag and two sandwiches
const KT=room(400,paper('#ffe8a8','#fff0c0',2),tile('#fff','#cfe0f0',4,6,6));box(12,.5,6,'#c8804a',0,3.5,0,KT,.1);for(const x of[-5,5])box(.5,3.5,.5,'#8a5a34',x,1.75,0,KT,.05);box(3,3,1.4,'#3a6af0',-3.4,5.2,-.6,KT,.35);
const sand=(x,lab)=>{for(const[y,c]of[[.15,'#f0c890'],[.38,'#7ac84a'],[.55,'#ff6a5a'],[.75,'#f0c890']])box(2.2,.22,2.2,c,x,3.75+y,.8,KT,.1);if(lab)plane(2.2,.8,tx(440,160,'#fff',lab,80,'#e0364a'),x,4.9,1.95,KT,{rx:-.3})};sand(.4,'FOR SAM');sand(3.4,'FOR MAX');
const SCR=plane(3.4,1.8,tx(680,360,'#2f7a4a','SAM + MAX|BEST FRIENDS',84,'#d8f0c8','Bangers'),0,0,0,s,{tr:false});SCR.visible=false;
const SIGN=obj();const SGT=[0,1].map(i=>board(SIGN,5.4,2,0,0,.02*i,i?'13':'2',150,{bg:'#1a1a24',c:i?'#ff3a4a':'#5aff7a',fr:'#3a3a44'}));
const SS={ss:26,ao:1},c0=O(0),cb=O(1200),ck=O(400);
const q0=BI.seats[13];
// ---- shots
sh(0,INS,(u,k,t)=>{on(BI,CAP);seatsLit(BI,i=>i==13);put(CAP,q0.x-.4,3.1,q0.z,1.2,pi-.4);cb([.4,6.2,-39.4],[.8,5.8,-38.8],[3.4,3.1,-35.4],[3.4,3.1,-35.4],k,44);big('ORANGE ✓',300,200,'#ff8a1a',u-.05,{e:1.6})},SS);
const dv=wd(1,'driver')-.15,tc=wd(1,'teacher')-.15,me=wd(1,'me')-.15;
sh(S0(1)-.1,DAY,(u,k,t)=>{on(ST);DRV.at(12,0,0).idle(t);DRV.face('think',t);DRV.arm(-1,.3,1.2);DRV.arm(1,.3,1.2);c0([12,6,12],[12,6,11],[12,5.2,0],[12,5.2,0],k,40);bub('MAX WHO?',540,420,u-.1,{px:76})},SS);
sh(tc,DAY,(u,k,t)=>{on(ST);TE.at(12,0,0).idle(t);TE.face('think',t);TE.arm(-1,.3,1.2);TE.arm(1,.3,1.2);c0([12,6,12],[12,6,11],[12,5.2,0],[12,5.2,0],k,40);bub('MAX WHO?',540,420,u-.1,{px:76})},SS);
sh(me,DAY,(u,k,t)=>{on(ST);SAM.at(12,0,0).idle(t);SAM.face('worried',t);SAM.arm(-1,.3,1.2);SAM.arm(1,.3,1.2);c0([12,4.6,10],[12,4.6,9.2],[12,3.9,0],[12,3.9,0],k,40);big('???',300,200,'#ffc21a',u-.1)},SS);
const mx=wd(2,'max')-.2;
sh(S0(2)-.15,INS,(u,k,t)=>{on(KT);ck([1.9,10,12.5],[1.9,9.4,11],[1.9,4.3,.8],[2.5,4.3,.8],k,44);if(t>mx)flash(t-mx,.2)},SS);
sh(S0(3)-.15,INS,(u,k,t)=>{on(BI);SCR.visible=true;SCR.position.set(1196.6,3.1,-1.38);SCR.rotation.set(0,0,0);seatsLit(BI,i=>0);cb([-3.4,5.4,3.4],[-3.4,4.8,2.2],[-3.4,3.2,-1.4],[-3.4,3.1,-1.4],ez(k),42)},SS);
sh(S0(4)-.15,EVE,(u,k,t)=>{on(ST);BUS.position.set(0,0,lerp(-8,-60,ez(k)));c0([6,4,26],[5,4.2,24],[0,4.4,-20],[0,4.4,-40],k,42);chip('THE END OF THE LINE',540,300,u-.6,'#d8782a',62)},SS);
const GAR={...DIM,hp:.25,ep:.16,fill:.1,sp:.4};
sh(S0(5)-.15,GAR,(u,k,t)=>{on(BI);seatsLit(BI,i=>i==13&&t>wd(5,'light')-.3);lite('#8affa0',t>wd(5,'light')-.3?30:0,1203.4,6,-34);cb([0,7,10],[0,6.6,6],[2,3.6,-34],[2.6,3.6,-34],k,44)},SS);
sh(S0(6)-.15,GAR,(u,k,t)=>{on(BI);seatsLit(BI,i=>i==13);lite('#8affa0',30,1203.4,6,-34);MAX.at(q0.x-.8,q0.z+.3,pi,.5).sit().idle(t);MAX.face('sad',t);cb([1.4,5.6,-40.5],[1.6,5.3,-39.8],[3,3.8,-35.2],[2.8,3.8,-35.2],k,40);chip('MAX',540,300,t-wd(6,'orange')+.2,'#ff8a1a')},SS);
const talk=(p,i,t,r='happy')=>p.face(t>S0(i)&&t<E0(i)-.05&&sin(t*19)>-.15?'talk':r,t);
sh(S0(7)-.12,GAR,(u,k,t)=>{on(BI);seatsLit(BI,i=>i==13);lite('#ffe0a0',34,1200.6,7,-36);MAX.at(1200.6,-34,pi).idle(t);MAX.r.position.y=Math.max(0,1.2*sin(u*pi*2.2));talk(MAX,7,t,'grin');MAX.arm(-1,2.7,.3);MAX.arm(1,2.7,.3);cb([-.2,5,-39.4],[-.1,5,-39],[.6,3.9,-34],[.6,3.9,-34],k,42)},SS);
sh(S0(8)-.12,GAR,(u,k,t)=>{on(BI);seatsLit(BI,i=>i==13);lite('#ffe0a0',34,1201,7,-34);MAX.at(1201.2,-36.8,pi+.3).idle(t);talk(MAX,8,t,'sad');cb([.2,4.4,-41.4],[.3,4.4,-40.8],[1.2,3.8,-36.8],[1.2,3.8,-36.8],k,40)},SS);
sh(S0(9)-.15,GAR,(u,k,t)=>{on(BI);seatsLit(BI,i=>i==13);lite('#ffe0a0',34,1200,7,-30);const z=lerp(-34,-27,k);SAM.at(1199,z,0).walk(t);MAX.at(1201.2,z,0).walk(t+.4);SAM.face('determined',t);MAX.face('soft',t);SAM.arm(1,.5,-.5);MAX.arm(-1,.5,.5);cb([.1,5,z+9],[.1,5,z+8.4],[.1,3.6,z],[.1,3.6,z],k,44)},SS);
const bl=i=>sin(i*7.3)>0;
sh(S0(10)-.15,GAR,(u,k,t)=>{on(BI);const f=Math.floor(t*7);seatsLit(BI,i=>bl(i+f));lite('#8affa0',20,1200,8,-16);SAM.at(1199,-27,pi).idle(t);MAX.at(1201.2,-27,pi).idle(t);SAM.face('worried',t);MAX.face('worried',t);cb([0,6,-38],[0,6.2,-38.6],[0,4,-20],[0,4.4,-20],k,46)},SS);
sh(S0(11)-.12,GAR,(u,k,t)=>{on(BI,SIGN);SGT[0].visible=false;put(SIGN,1200,9.2,-39.2);seatsLit(BI,i=>0);lite('#ff5a5a',30,1200,8,-34);cb([0,8.4,-31],[0,8.8,-33],[0,9.2,-39.2],[0,9.2,-39.2],k,44);flash(u-.02,.25,'255,60,60')},SS);
sh(S0(12)-.15,GAR,(u,k,t)=>{on(BI);seatsLit(BI,i=>i==1?'r':0);lite('#ff5a5a',26,1203.4,6,4);SAM.at(1199,-2.4,0).idle(t);MAX.at(1201.2,-2.4,0).idle(t);SAM.face('scared',t);MAX.face('scared',t);cb([-.6,6.4,9.5],[-.3,6,8.6],[1,3.6,-2.4],[1.2,3.4,-2.4],k,46);big('13?',300,240,'#ff3a4a',t-wd(12,'who')+.05)},SS);
K.go({base:t=>{SCR.visible=false;SGT[0].visible=true}});
