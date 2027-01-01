// in this town, your birthday wish comes true only if the whole town says yes (part 2)
import * as K from './more.js';const {T,V,s,P,seed,rr,clamp,lerp,ez,eo,eb,box,cyl,M,paint,g,pi,sin,cos,wd,S0,E0,plane,glow,big,over,sh,obj,who,on,put,lite,fl,wood,tile,paper,room,win,house,tree,lamp,street,board,bub,chip,puff,flash,tx,O,DAY,EVE,NIG,DIM,INS,LAMP,cake,plate,vstreet,cookie}=K;
K.words({font:'Fredoka',on:'#ffd86a',px:94,dark:'#1a1030',max:17,n:3,y:1565,who:{F:'#ff9ae0'}});
const VS=vstreet(0,6);const NL=VS.L.length;const lights=n=>VS.L.forEach((q,i)=>q.set(i<n));
const mkK=(x,night)=>{const G=room(x,paper('#ffe8a8','#fff0c0',2),tile('#fff','#cfe0f0',4,6,6));win(G,-6,10,6,6,night);box(12,.5,6,'#c8804a',2,3.5,1,G,.1);for(const a of[-3.6,7.6])box(.5,3.5,.5,'#8a5a34',a,1.75,1,G,.05);return G};
const KN=mkK(400,1),KM=mkK(600,0);[-2.2,.6,3.4,6.2].map(x=>plate(KM,x,3.82,1.4));
board(KM,4.4,4.4,6,11,-5.7,'JAN|14',110,{bg:'#fff',c:'#2a2030',fr:'#e0364a'});const RING=new T.Mesh(new T.TorusGeometry(1.5,.12,8,30),M('#e0364a'));RING.position.set(6,10.4,-5.4);KM.add(RING);
const CKO=obj();CKO.add(cake(null,7));const CO=cookie(null,1);
const ME=who({top:'#2ab0b0',leg:'#3a3a5a',hair:'short',hairC:'#6a3a1a',skin:'#f4c8a0',shoe:'#fff'}),FI=who({top:'#ffd23a',leg:'#3a4a7a',hair:'short',hairC:'#e8b040',skin:'#f4c8a0',shoe:'#fff',scale:.72}),MOM=who({top:'#e0607a',leg:'#4a3a5a',skirt:'#5a4a8a',hair:'bun',hairC:'#6a3a1a',skin:'#f0c39c'}),DAD=who({top:'#4a6ab0',leg:'#3a3a5a',hair:'short',hairC:'#6a3a1a',beard:'#6a3a1a',skin:'#f0c39c'});
const SS={ss:26,ao:1},c0=O(0),ck=O(400),cm=O(600);
const streetCam=(k,z=0)=>c0([0,13,32-z],[0,12.4,29.5-z],[0,3.4,-14],[0,3.4,-14],k,50);
const talk=(p,i,t,r='happy')=>p.face(t>S0(i)&&t<E0(i)-.05&&sin(t*19)>-.15?'talk':r,t);
// ---- shots
sh(0,NIG,(u,k,t)=>{on(VS);lights(Math.floor(clamp((t-wd(0,'town')+.8)/1.2)*NL));streetCam(k);big('YES',300,240,'#7aff8a',t-wd(0,'yes')+.05)},SS);
sh(S0(1)-.15,NIG,(u,k,t)=>{on(KN);FI.at(395.6,-2.4,pi,1.4).idle(t);FI.face('sad',t);lite('#a8b8ff',30,394,10,-2);ck([-3.6,6.4,7],[-3.9,6.6,6],[-5.2,7.2,-5],[-5.6,7.6,-5],k,42)},SS);
sh(S0(2)-.12,NIG,(u,k,t)=>{on(KN);FI.at(395.2,1,.15,1.4).idle(t);talk(FI,2,t,'soft');FI.arm(-1,1.5,-.55);FI.arm(1,1.5,-.55);lite('#a8b8ff',14,395,9,4);ck([-4.4,5.6,6.4],[-4.5,5.6,5.9],[-4.8,4.6,1],[-4.8,4.6,1],k,40)},SS);
sh(S0(3)-.15,NIG,(u,k,t)=>{on(VS);lights(Math.floor(clamp(u/.7)*NL));streetCam(k*.6,4);big('ALL YES',300,200,'#ffd86a',u-.6)},SS);
const hm=wd(4,'mom')-.15,hd=wd(4,'dad')-.15;
sh(S0(4)-.15,DAY,(u,k,t)=>{on(KM);ME.at(600.6,5,.1).idle(t);ME.face(t>hm?'grin':'shock',t);flash(u,.3);if(t>hm){MOM.at(598.2,5.6,.9).idle(t);MOM.face('soft',t);MOM.arm(-1,1.5,-.5);MOM.arm(1,1.5,-.5)}if(t>hd){DAD.at(603,5.6,-.9).idle(t);DAD.face('soft',t);DAD.arm(-1,1.5,-.5);DAD.arm(1,1.5,-.5)}cm([2,9.2,19],[1.6,8.4,17],[1.2,4.6,2],[1,4.8,3],k,42);big('4',300,260,'#fff',t-wd(4,'four')+.05,{e:1.2})},SS);
const pw=wd(5,'punched')-.05;
sh(S0(5)-.12,DAY,(u,k,t)=>{on(KM);ME.at(599.6,5,.4).idle(t);ME.face(t>pw+.1?'shock':'happy',t);FI.at(602.6,5.6,-.9).idle(t);FI.face('grin',t);FI.arm(1,t>pw&&t<pw+.4?1.6:.2,.1);cm([1.2,6,14],[1.2,5.9,13.2],[1.2,4,5],[1.2,4,5],k,40);big('POW',300,200,'#ffd86a',t-pw-.05,{e:.8,r:-.1})},SS);
const ty=wd(6,'thank')-.15;
sh(S0(6)-.15,DAY,(u,k,t)=>{on(KM);ME.at(599.4,5,.3).idle(t);ME.face(t>ty&&t<ty+1?'grin':'soft',t);MOM.at(603.2,5.2,-.6).idle(t);MOM.face(t>ty+.6?'shock':'happy',t);cm([1.4,6.6,16],[1.4,6.4,15],[1.4,4.8,4],[1.4,4.8,4],k,42);bub('THANK YOU!',360,420,t-ty,{px:74,tx:-40})},SS);
sh(S0(7)-.15,DAY,(u,k,t)=>{on(KM,CO);ME.at(599.4,5,.5).idle(t);ME.face('soft',t);ME.arm(1,1.5,0);put(CO,602.0+.4*ez(u/.5),3.2,7.6,.9,0,0,pi/2);FI.at(603.8,5.8,-.7).idle(t);FI.face(u>.5?'shock':'think',t);cm([1.8,5.4,15],[1.8,5.3,14],[2,3.6,5.6],[2,3.6,5.6],k,40);chip('THE LAST COOKIE',540,300,u-.2,'#c8804a',62)},SS);
sh(S0(8)-.15,DAY,(u,k,t)=>{on(KM);ME.at(600.6,5,0).idle(t);ME.face('grin',t);cm([.6,5.6,11],[.6,5.5,10],[.6,5,0],[.6,5,0],k,38);big('NICER.',300,200,'#fff',t-wd(8,'nicer')+.05);big('FOREVER.',620,170,'#ff9ae0',t-wd(8,'forever')+.05);over(g=>{for(let i=0;i<7;i++){const a=t*1.4+i*.9;g.fillStyle='rgba(255,240,170,.8)';g.beginPath();g.arc(540+300*cos(a),900+250*sin(a*1.3),10+6*sin(t*5+i),0,7);g.fill()}})},SS);
const bd=wd(9,'birthday')-.2;
sh(S0(9)-.15,DAY,(u,k,t)=>{on(KM);ME.at(601.6,3,-.5).idle(t);ME.face(t>bd?'grin':'think',t);ME.head.rotation.y=-.6;cm([2.2,9,14],[3,9.4,12],[4,8,-3],[5.6,9.6,-5],ez(k),42);big('MY WISH',300,200,'#ffd86a',t-wd(9,'wish')+.05)},SS);
sh(S0(10)-.15,NIG,(u,k,t)=>{on(VS,CKO);lights(0);ME.at(0,8).idle(t);ME.face('grin',t);ME.arm(-1,1.4,-.2);ME.arm(1,1.4,.2);put(CKO,0,2.2,9.3,.55);lite('#ffb050',30,0,6,12);c0([0,6.4,20],[0,6,17.4],[0,4.4,6],[0,4.4,6],k,42);big('WISH?',300,240,'#ffd86a',t-wd(10,'wish')+.05)},SS);
K.go({base:t=>{lights(0)}});
