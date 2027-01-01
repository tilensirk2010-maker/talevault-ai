// in this town, when somebody thinks about you, your eyes glow (part 2)
import * as K from './more.js';const {T,V,s,P,seed,rr,clamp,lerp,ez,eo,eb,box,cyl,M,paint,g,pi,sin,cos,wd,S0,E0,plane,glow,big,over,sh,obj,who,on,put,lite,fl,wood,tile,paper,room,win,house,tree,lamp,street,board,bub,chip,puff,flash,tx,O,DAY,EVE,NIG,DIM,INS,LAMP,eyes,pulse,desk,school,dog,busIn,seatsLit,bed,tub}=K;
K.words({font:'Fredoka',on:'#5af0ff',px:94,dark:'#0c1c30',max:17,n:3,y:1565,who:{L:'#7aff8a'}});
const CL=school(600,'SHOW AND TELL');
const NO=eyes(who({top:'#9a5ae0',leg:'#3a3a5a',hair:'long',hairC:'#6a3a1a',skin:'#f4c8a0',shoe:'#fff'}));
const LEO=eyes(who({top:'#2fb84a',leg:'#3a4a7a',hair:'short',hairC:'#1a1210',skin:'#c88a5a',shoe:'#fff'}));
const KD=[['#e83a3a','short','#2a1a14','#f0c39c'],['#ffd23a','braids','#d8782a','#f4c8a0'],['#3a6af0','bun','#4a2a1a','#e8b890']].map(a=>who({top:a[0],hair:a[1],hairC:a[2],skin:a[3],leg:'#3a4a7a',shoe:'#fff'}));
const MOM=who({top:'#e0607a',leg:'#4a3a5a',hair:'bun',hairC:'#6a3a1a',skin:'#f0c39c'}),DAD=who({top:'#4a6ab0',leg:'#3a3a5a',hair:'short',hairC:'#6a3a1a',beard:'#6a3a1a',skin:'#f0c39c'});
for(let i=0;i<3;i++)desk(CL,-4+i*4,4);
// hallway with lockers
const HW=room(800,paper('#a8c8f0','#b0d0f4',1),tile('#e8e8f0','#d0d0e0',4,6,6));for(let i=0;i<9;i++)box(2.2,8,1.4,['#e85a5a','#3a8af0','#ffc23a'][i%3],-9+i*2.25,4,-5.2,HW,.08);
// lunch room
const LR=room(1000,tile('#fff0c0','#ffe8a8',4,6,4),tile('#fff','#e8d8c8',2,6,6));box(16,.4,5,'#ff8a5a',0,3.2,2,LR,.1);for(const x of[-6,6])box(.5,3,.5,'#8a94a8',x,1.6,2,LR,.05);const BOWL=[-1.6,1.6].map(x=>{const b=cyl(1,.7,.8,'#fff',x,3.8,1.2,LR,20);cyl(.88,.88,.1,'#e8a04a',x,4.15,1.2,LR,20);return b});
// bus, bath, bedroom, parents
const BI=busIn(1200);
const BA=room(1400,tile('#cfefff','#bfe4f8',5,6,5),tile('#fff','#d8e8f0',3,6,6));const W=tub(BA,0,0);const DUCK=new T.Group();BA.add(DUCK);box(1,.8,.9,'#ffd23a',0,0,0,DUCK,.35);box(.6,.6,.6,'#ffd23a',.3,.7,0,DUCK,.25);box(.35,.18,.3,'#ff8a2a',.7,.65,0,DUCK,.05);
const BR=room(1600,paper('#3a3a8a','#42429a',2),wood('#6a4a3c','#765444'));win(BR,-6,12,4.4,5,1);bed(BR,1.6,1.4,'#c89af0');
const PR=room(1800,paper('#2a4a6a','#30526f',1),wood('#6a4a3c','#765444'));box(10,1.6,9,'#a8704a',0,1.1,1,PR,.2);box(9.6,1,8.6,'#fff',0,2.2,1,PR,.3);box(9.8,.9,5.6,'#5a8ac8',0,2.6,2.4,PR,.4);
const DG=dog();const DGO=obj();DGO.add(DG);
const UB=new T.Group();BR.add(UB);for(const x of[-.55,.55]){const e=new T.Mesh(new T.SphereGeometry(.28,14,10),new T.MeshStandardMaterial({color:'#ffe23a',emissive:'#ffd23a',emissiveIntensity:7}));e.scale.set(1.2,.6,.3);e.position.set(1.6+x,.75,5.9);UB.add(e)}
const SS={ss:22,ao:1},cc=O(600),ch=O(800),cl=O(1000),cb=O(1200),ca=O(1400),cr=O(1600),cp=O(1800),c0=O(0);
const seat=t=>{KD.forEach((p,i)=>{p.at(596+i*4,6,pi,-1).sit().idle(t+i);p.face('happy',t)})};
// ---- shots
const lf=wd(0,'laughs')-.1;
sh(0,INS,(u,k,t)=>{on(CL);LEO.at(600,1,0).idle(t);LEO.face(t<lf?'neutral':'grin',t);LEO.arm(-1,.3,.1);cc([0,6,8.4],[0,5.7,7.6],[0,4.7,0],[0,4.7,0],k,40);chip('LEO',540,300,u-.5,'#2fb84a');big('GREEN ✓',300,180,'#7aff8a',u-.05,{e:1.4})},SS);
sh(lf,INS,(u,k,t)=>{on(CL);NO.at(597.4,-1.6,.5).idle(t);NO.face(sin(t*17)>0?'talk':'worried',t);NO.arm(1,1.2,.2);LEO.at(601.8,1.4,-.4).idle(t);LEO.face('grin',t);LEO.body.rotation.z=.12*sin(t*14);LEO.arm(-1,1.9,-.5);LEO.arm(1,.5,.3);cc([0,6.2,13],[0,6,11.6],[0,4.4,0],[0,4.4,0],k,42);bub('HA HA HA',700,430,u-.2,{px:70,tx:-40})},SS);
sh(S0(1)-.15,INS,(u,k,t)=>{on(HW);NO.at(800,0,.2).idle(t);NO.face('think',t);NO.arm(1,2.2,-.3);NO.head.rotation.z=.15;ch([.8,5.6,12],[.6,5.4,10.6],[.2,4.8,0],[.2,4.8,0],k,42);big('WHY?',300,220,'#5af0ff',t-wd(1,'why')+.05)},SS);
sh(S0(2)-.15,INS,(u,k,t)=>{on(LR);NO.at(998.4,-1,0,.7).sit().idle(t);NO.face('shock',t);NO.glow(pulse(t,wd(2,'glowed')-.2,9));LEO.at(1001.6,-1,0,.7).sit().idle(t);LEO.face('neutral',t);LEO.head.rotation.x=.45;cl([0,5.3,11],[0,5.2,9.8],[0,4.7,0],[0,4.7,0],k,42);chip('LUNCH',540,300,u-.2,'#ff8a5a')},SS);
sh(S0(3)-.15,INS,(u,k,t)=>{on(BI);seatsLit(BI,i=>i<6);NO.at(1203.4,-3.6,0).sit().idle(t);NO.r.position.y=.2;NO.face('shock',t);NO.glow(pulse(t,wd(3,'glowed')-.2,9));for(let i=0;i<3;i++){}cb([-1.6,6.6,6],[-1.2,6.4,5],[3.4,4.6,-4.4],[3.4,4.6,-4.4],k,46);big('NO LEO',300,220,'#ff6a7a',t-wd(3,'leo')+.05)},SS);
sh(S0(4)-.15,LAMP,(u,k,t)=>{on(BA);const b=pulse(t,wd(4,'glowed')-.2,9);NO.at(1400,-.4,0,-.9).idle(t);NO.lL.visible=NO.lR.visible=false;NO.face('shock',t);NO.glow(b*.6);W.material.emissiveIntensity=b*.9*clamp((t-wd(4,'green')+.6)/.4)+.2;DUCK.position.set(2,2.9+.1*sin(t*3),.8);lite('#7aff9a',b*22,1400,6,5);ca([.3,6.4,8],[.2,6.1,6.8],[0,3.9,0],[0,3.9,0],k,42);for(let i=0;i<8;i++){const q=(t*.4+i/8)%1;puff(i,-2+i*.6,3+q*4,-.5,.5+q,.25*(1-q),'#e0fff0')}},SS);
sh(S0(5)-.2,INS,(u,k,t)=>{on(HW);const x=lerp(795,799,ez(k*1.2));NO.at(x,1.4,pi/2).walk(t);NO.face('determined',t);LEO.at(803,0,-.5).idle(t);LEO.face('neutral',t);ch([0,6,15],[0,5.8,14],[0,4.6,0],[0,4.6,0],k,44)},SS);
const talk=(p,i,t,r='happy')=>{p.face(t>S0(i)&&t<E0(i)-.05&&sin(t*19)>-.15?'talk':r,t)};
sh(S0(6)-.12,INS,(u,k,t)=>{on(HW);NO.at(798.4,1.4,.75).idle(t);talk(NO,6,t,'worried');LEO.at(801.6,1,-.75).idle(t);LEO.face('shock',t);ch([0,6,12.4],[0,5.9,11.2],[0,4.6,0],[0,4.6,0],k,40)},SS);
const lg=wd(7,'glowed')-.1;
sh(S0(7)-.12,INS,(u,k,t)=>{on(HW);LEO.at(801.6,1,-.5).idle(t);LEO.face(t>lg?'shock':'neutral',t);LEO.glow(pulse(t,lg,9));ch([.4,5.6,6.4],[.4,5.6,6],[1.4,4.8,0],[1.4,4.8,0],k,38);flash(t-lg,.18,'120,240,255')},SS);
sh(S0(8)-.12,INS,(u,k,t)=>{on(HW);LEO.at(801.6,1,-.75).idle(t);talk(LEO,8,t,'grin');LEO.glow(1);LEO.arm(-1,1.5,-.4);NO.at(798.4,1.4,.75).idle(t);NO.face(u>.6?'soft':'shock',t);NO.glow(u>.55?1:0);ch([1.2,5.8,9.6],[1.0,5.8,9],[-.4,4.8,0],[-.4,4.8,0],k,40);bub('?!',330,500,u-.6,{px:90})},SS);
sh(S0(9)-.15,INS,(u,k,t)=>{on(HW);NO.at(lerp(799,796,k),2,-pi/2).walk(t);NO.face('annoyed',t);NO.glow(pulse(t,wd(9,'else')-.2,9));ch([-2,5.6,13],[-2.2,5.6,12],[-2.4,4.6,0],[-2.8,4.6,0],k,42);big('SOMEBODY ELSE',300,200,'#5af0ff',t-wd(9,'somebody')+.05)},SS);
const mo=wd(10,'mom')-.1,da=wd(10,'dad')-.1,dg=wd(10,'dog')-.25;
sh(S0(10)-.15,DIM,(u,k,t)=>{on(BR);NO.at(1601.6,-.4,0,1.7).idle(t);NO.body.rotation.x=-.1;NO.lL.visible=NO.lR.visible=false;NO.face('worried',t);NO.glow(1);lite('#5af0ff',30,1601.6,6,4);cr([2,7.4,11],[1.8,7,9.6],[1.6,5.2,0],[1.6,5.2,0],k,42)},SS);
sh(mo,DIM,(u,k,t)=>{on(PR);MOM.at(1797.8,3.2,0,3.1);MOM.g.rotation.x=-pi/2;MOM.face('sleep',t);MOM.f.material=MOM.f.material;lite('#8aa0ff',30,1798,9,4);cp([-2.2,12.5,3.4],[-2.2,12.3,3],[-2.2,3,-1.6],[-2.2,3,-1.6],k,40);big('Zzz',300,200,'#cfd8ff',u-.1)},SS);
sh(da,DIM,(u,k,t)=>{on(PR);DAD.at(1802.2,3.2,0,3.1);DAD.g.rotation.x=-pi/2;DAD.face('sleep',t);lite('#8aa0ff',30,1802,9,4);cp([2.2,12.5,3.4],[2.2,12.3,3],[2.2,3,-1.6],[2.2,3,-1.6],k,40);big('Zzz',300,200,'#cfd8ff',u-.1)},SS);
sh(dg,DIM,(u,k,t)=>{on(BR,DGO);DGO.position.set(1593,0,4);DGO.rotation.y=0;DG.scale.y=.7+.04*sin(t*2);DG.eyes.forEach(e=>e.visible=false);lite('#8aa0ff',20,1594,6,8);cr([-6.2,3.6,17],[-6.2,3.4,16],[-6.6,2.0,4],[-6.6,2.0,4],k,40);big('Zzz',300,200,'#cfd8ff',u-.1)},SS);
sh(S0(11)-.15,DIM,(u,k,t)=>{on(BR,UB);const op=t>wd(11,'under')-.2;UB.visible=op;UB.children.forEach(e=>e.scale.y=.6*(sin(t*1.6)>.96?.1:1));NO.at(1601.6,-.4,0,1.7).idle(t);NO.lL.visible=NO.lR.visible=false;NO.face('scared',t);NO.glow(1);lite('#5af0ff',26,1601.6,6,4);cr([1.6,2.6,15],[1.6,2.2,13.4],[1.6,1.6,0],[1.6,1.4,0],k,40)},SS);
sh(S0(12)-.15,DIM,(u,k,t)=>{on(BR,UB);UB.children.forEach(e=>e.scale.y=.6*(sin(t*2.2)>.95?.1:1));NO.at(1601.6,-.4,0,1.7).idle(t);NO.lL.visible=NO.lR.visible=false;NO.face('scared',t);NO.glow(1);NO.body.rotation.x=.5*ez(u/.8);lite('#5af0ff',22,1601.6,6,4);cr([4.8,5.2,14.5],[4.5,4.9,13.5],[1.6,2.8,4.4],[1.6,2.6,4.6],k,46);big('WHO?',300,220,'#ffe23a',u-.5)},SS);
K.go({base:t=>{for(const p of[NO,LEO])p.glow(0);for(const p of[NO,MOM,DAD])p.lL.visible=p.lR.visible=true;UB.visible=true;DGO.visible=false;W.material.emissiveIntensity=.2}});
