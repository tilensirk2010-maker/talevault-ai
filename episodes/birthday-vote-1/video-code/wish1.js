// in this town, your birthday wish comes true only if the whole town says yes (part 1)
import * as K from './more.js';const {T,V,s,P,seed,rr,clamp,lerp,ez,eo,eb,box,cyl,M,paint,g,pi,sin,cos,wd,S0,E0,plane,glow,big,over,sh,obj,who,on,put,lite,fl,wood,tile,paper,room,win,house,tree,lamp,street,board,bub,chip,puff,flash,tx,O,DAY,EVE,NIG,DIM,INS,LAMP,cake,plate,vstreet}=K;
K.words({font:'Fredoka',on:'#ffd86a',px:94,dark:'#1a1030',max:17,n:3,y:1565,who:{F:'#ff9ae0'}});
const VS=vstreet(0,6);const NL=VS.L.length;const lights=n=>VS.L.forEach((q,i)=>q.set(i<n));
// night kitchen and morning kitchen
const mkK=(x,night)=>{const G=room(x,paper('#ffe8a8','#fff0c0',2),tile('#fff','#cfe0f0',4,6,6));win(G,-6,10,6,6,night);box(12,.5,6,'#c8804a',2,3.5,1,G,.1);for(const a of[-3.6,7.6])box(.5,3.5,.5,'#8a5a34',a,1.75,1,G,.05);return G};
const KN=mkK(400,1),KM=mkK(600,0);const CK=cake(KN,6,4.2,3.75,1.2);const MC=cake(null,1);MC.visible=false;const MCO=obj();MCO.add(MC);MC.visible=true;
const PL=[-1.2,2,5.2].map(x=>plate(KM,x,3.82,1.4));
const ME=who({top:'#2ab0b0',leg:'#3a3a5a',hair:'short',hairC:'#6a3a1a',skin:'#f4c8a0',shoe:'#fff'}),FI=who({top:'#ffd23a',leg:'#3a4a7a',hair:'short',hairC:'#e8b040',skin:'#f4c8a0',shoe:'#fff',scale:.72}),MOM=who({top:'#e0607a',leg:'#4a3a5a',skirt:'#5a4a8a',hair:'bun',hairC:'#6a3a1a',skin:'#f0c39c'}),DAD=who({top:'#4a6ab0',leg:'#3a3a5a',hair:'short',hairC:'#6a3a1a',beard:'#6a3a1a',skin:'#f0c39c'}),MIA=who({top:'#ff8ac0',leg:'#7a4ac8',skirt:'#ffb0d8',hair:'braids',hairC:'#2a1a14',skin:'#c88a5a',scale:.75}),JOE=who({top:'#8a6a4a',leg:'#4a4a5a',hair:'bald',beard:'#f0f0f0',skin:'#f0c0a0',glasses:1});
const HAT=new T.Mesh(new T.ConeGeometry(.6,1.3,16),M('#ff5aa0'));FI.head.add(HAT);HAT.position.set(0,1.75,0);
const SS={ss:26,ao:1},c0=O(0),ck=O(400),cm=O(600);
const streetCam=(k,z=0)=>c0([0,13,32-z],[0,12.4,29.5-z],[0,3.4,-14],[0,3.4,-14],k,50);
const blown=()=>CK.fl.forEach(f=>f.visible=false);
// ---- shots
sh(0,NIG,(u,k,t)=>{on(VS,MCO);lights(Math.floor(clamp((t-wd(0,'yes')+1.6)/1.8)*NL));put(MCO,0,0,0);MIA.visible;ME.at(0,8).idle(t);ME.face('happy',t);put(MCO,0,2.2,9.3,.55);ME.arm(-1,1.4,-.2);ME.arm(1,1.4,.2);streetCam(k);big('YES?',300,220,'#ffd86a',t-wd(0,'yes')+.05)},SS);
const tn=wd(1,'town')-.15,sl=wd(1,'still')-.3;
sh(S0(1)-.12,INS,(u,k,t)=>{on(KN);FI.at(401,-1.4,0,1.5).idle(t);FI.face('grin',t);for(let i=0;i<4;i++)puff(i,2+sin(i)*.4,5.4-u*.6,2.4-u*1.4,.3+u*.4,.3*(1-u),'#ffffff');if(u>.5)blown();lite('#ffb050',u<.5?40:0,402,6.6,3);ck([2.2,7.4,14],[2.2,7.2,13],[2.3,5.2,1.5],[2.3,5.2,1.5],k,40)},SS);
sh(tn,NIG,(u,k,t)=>{on(VS);lights(Math.floor(clamp(u/.6)*NL));streetCam(k,3);big('YES',300,240,'#ffd86a',u-.2)},SS);
sh(sl,INS,(u,k,t)=>{on(KN);blown();ME.at(398,3,.2).idle(t);ME.face('worried',t);ME.arm(1,.3,2.4+.3*sin(t*8));ck([-1.4,6,11],[-1.6,6,10],[-1.8,5,0],[-1.8,5,0],k,40);big('STILL HERE',300,200,'#fff',u-.3)},SS);
const onw=wd(2,'on')-.1;
sh(S0(2)-.15,NIG,(u,k,t)=>{on(VS);VS.L[3].set(t>onw);c0([-3,7,-1],[-2.4,7,-1.6],[9,5.6,-6.8],[9,5.6,-6.8],k,44);chip('ON = YES',540,300,t-onw,'#ffb03a')},SS);
sh(S0(3)-.15,NIG,(u,k,t)=>{on(VS,MCO);lights(t>wd(3,'three')-.1?3:0);MIA.at(0,8).idle(t);MIA.face(t>wd(3,'no')-.2?'cry':'happy',t);put(MCO,0,1.7,9.2,.5);MIA.arm(-1,1.4,-.2);MIA.arm(1,1.4,.2);streetCam(k,6);big('NO PONY',300,200,'#ff6a7a',t-wd(3,'no')+.05)},SS);
sh(S0(4)-.15,NIG,(u,k,t)=>{on(VS);const a=t>wd(4,'every')-.1;lights(a?NL:0);JOE.at(0,14).idle(t);JOE.face(a?'grin':'neutral',t);c0([0,6.4,25],[0,6.2,23],[0,5.2,6],[0,5.2,6],k,44);big('NEW TEETH',300,200,'#fff',t-wd(4,'teeth')+.05)},SS);
const fn=wd(5,'finn')-.1,bw=wd(5,'blew')-.1;
sh(S0(5)-.15,LAMP,(u,k,t)=>{on(KN);MOM.at(396.4,-1.6,.3).idle(t);MOM.face('grin',t);DAD.at(407.4,-1.6,-.3).idle(t);DAD.face('grin',t);ME.at(398.8,-2.4,.1).idle(t);ME.face('happy',t);FI.at(401,-1.4,0,1.5).idle(t);FI.face(t>bw?'talk':'grin',t);if(t>bw+.5)blown();lite('#ffb050',t<bw+.5?50:10,402,6.6,3);ck([2,8.4,17],[2,8,15],[2,5,0],[2,5,0],k,42);if(t>fn)chip('FINN, 6',540,300,t-fn,'#ffb03a')},SS);
sh(S0(6)-.1,LAMP,(u,k,t)=>{on(KN);blown();FI.at(401,-1.4,0,1.5).idle(t);FI.face(sin(t*19)>-.2&&u<.9?'talk':'grin',t);FI.arm(-1,2.6,.3);FI.arm(1,2.6,.3);ME.at(397.4,5.2,.6).idle(t);ME.face('shock',t);ck([.6,6.2,10.6],[.7,6.1,10],[1.2,5.2,2],[1.2,5.2,2],k,40);bub('DISAPPEAR!',540,360,u-.5,{px:84})},SS);
const lk=wd(7,'looked')-.15;
sh(S0(7)-.15,LAMP,(u,k,t)=>{on(KN);blown();ME.at(398.2,5,t>lk?-1.0:.2).idle(t);ME.face(t<lk?'grin':'worried',t);if(t<lk){ME.body.rotation.x=-.1+.06*sin(t*20)}ck([.2,6,15],[0,6,14],[-1.6,5,5],[-2.4,5.2,3],k,42);bub('HA HA',700,400,u-.1,{px:76,e:.5})},SS);
const L1=wd(8,'one')-.05,L10=wd(8,'ten')-.05,LW=wd(8,'whole')-.05;
sh(S0(8)-.15,NIG,(u,k,t)=>{on(VS);lights(t<L1?0:t<L10?1:t<LW?10:NL);streetCam(k*.6,2);big(t<L10?'1':t<LW?'10':'ALL',300,260,'#ffd86a',t-(t<L10?L1:t<LW?L10:LW))},SS);
sh(S0(9)-.15,DAY,(u,k,t)=>{on(KM);MOM.at(601.4,-2,0).idle(t);MOM.face('happy',t);MOM.arm(-1,1.2,.1);MOM.arm(1,1.2,.1);cm([2,11,12],[2,10.4,10.6],[2,3.6,1],[2,3.6,1],k,44);big('3',300,260,'#fff',t-wd(9,'three')+.05);big('NOT 4',520,150,'#ff6a7a',t-wd(9,'not')+.05)},SS);
const ob=wd(10,'only')-.15;
sh(S0(10)-.15,DAY,(u,k,t)=>{on(KM);MOM.at(601.4,-2,0).idle(t);MOM.face('happy',t);ME.at(597,4.2,.9).idle(t);ME.face(sin(t*15)>0?'talk':'annoyed',t);ME.arm(-1,2.4,.5);ME.arm(1,2.4,.5);cm([-3,6.6,13],[-3.2,6.4,12],[-.6,5,0],[-.6,5,0],k,42);bub('MOM!',700,420,u-.1,{px:96})},SS);
sh(ob,DAY,(u,k,t)=>{on(KM);FI.at(603.6,5.4,-.5).idle(t);FI.face(u>.45?'cry':'sad',t);FI.head.rotation.y=-.3;cm([2.2,4.4,12.4],[2.4,4.3,11.8],[3.6,3.5,5.4],[3.6,3.5,5.4],k,40)},SS);
sh(S0(11)-.15,NIG,(u,k,t)=>{on(VS);lights(0);streetCam(k,1);big('YES',300,220,'#7aff8a',t-wd(11,'yes')+.05,{x:330});big('NO',300,220,'#ff6a7a',t-wd(11,'no')+.05,{x:760});big('?',560,200,'#fff',t-wd(11,'no')-.2)},SS);
K.go({base:t=>{lights(0);CK.fl.forEach(f=>f.visible=true);FI.r.position.y=0}});
