// the castle square: stage, posts, chains, king's stand, sleeping Ember
import {K,W,Q,E,c,D,Y,on,prop,stand,lie,TAIL} from './com.js';const {T,V,s,M,box,cyl,clamp,lerp,ez,pi,sin,cos,seed,rr,pick}=K;
export const SY=1.2;
export const SUN={...W.GOLDEN,top:'#4a5aa8',bot:'#ffb07c',sun:'#ffb878',sp:3.3,hs:'#cfcbf0',hg:'#4a4258',hp:.8,haze:'#e8a890',hk:.0045,dir:[.8,.42,.75],sat:1.1,bl:.32};
export const DUSK={...W.GOLDEN,top:'#1c2458',bot:'#d8685a',sun:'#ff7a50',sp:2.0,hs:'#b090c0',hg:'#2a2040',haze:'#8a5a7a',hk:.005,dir:[.9,.22,.5],ex:1.08,star:.4,cloud:.5,bl:.4};
export const DARK={...W.NIGHT,ex:1.22,hk:.004};
export const DAWN={...W.GOLDEN,top:'#5a78c0',bot:'#ffc8a8',sun:'#ffb890',sp:2.2,hs:'#d8d0f0',hg:'#5a4a50',haze:'#e0b8b8',hk:.0035,dir:[-.8,.35,.7],ex:1.05};
export const stage=prop(q=>{const m=W.STONE(6,1,'#6a665f',['#a09a8c','#8f897c','#aaa496']);const a=cyl(12.5,13,SY,m,0,SY/2,-12,q,40);const top=new T.Mesh(new T.CircleGeometry(12.4,48),W.COBB(8,8));top.rotation.x=-pi/2;top.position.set(0,SY+.02,-12);top.receiveShadow=true;q.add(top);for(let i=0;i<3;i++)box(7-i*.8,.4,1.1,'#9a9486',0,.2+i*.3,1.9-i*.75,q,.05);for(const[x,z]of[[-9,-5],[9,-5],[-9,-19],[9,-19]]){cyl(.42,.55,4.2,'#4a3322',x,SY+2.1,z,q,12);cyl(.6,.6,.3,'#5a5a62',x,SY+3.4,z,q,14);cyl(.6,.6,.3,'#5a5a62',x,SY+1,z,q,14)}});
const col=(p,x,y,z,r,rx=pi/2)=>{const t=new T.Mesh(new T.TorusGeometry(r,.2,8,26),M('#767c88',{metalness:.75,roughness:.35}));t.position.set(x,y,z);t.rotation.x=rx;t.castShadow=true;p.add(t)};
export const chF=[-1,1].map(x=>prop(q=>{W.chainP(q,[[x*9,SY+3.3,-5],[x*5.5,SY+2.2,-7],[x*1.5,SY+4.6,-9.2]],1.7)}));export const chB=[-1,1].map(x=>prop(q=>{W.chainP(q,[[x*9,SY+3.3,-19],[x*5,SY+2,-17.5],[x*1.5,SY+3.6,-15.6]],1.7)}));
export const nk=prop(q=>col(q,0,SY+5.6,-9.3,1.35,.75));
export const KS=prop(q=>{q.position.set(-15,0,-13);q.rotation.y=.85;box(9,4.4,7,W.PLANK(undefined,2,1),0,2.2,0,q,.1);box(9.6,.4,7.6,'#9a6e44',0,4.35,0,q,.06);for(const x of[-4.2,4.2]){cyl(.16,.2,10,'#d9a23a',x,5,-3,q);const f=new T.Mesh(new T.PlaneGeometry(2,4),W.flagT());f.position.set(x,8,-2.7);q.add(f)}box(9.4,.5,4,'#9a1a2e',0,10.2,-1.6,q,.1);for(let i=0;i<9;i++)box(.9,1,.2,i%2?'#f0c04a':'#9a1a2e',-4+i,9.7,.4,q,.05)});
export const kAt=(o=0,z=1.4)=>{const r=.85,x=-15+cos(r)*o+sin(r)*z,Z=-13-sin(r)*o+cos(r)*z;return[x,Z]};
export const king=(t,o=0,z=1.2,ry=.85)=>{const[x,Z]=kAt(o,z);c.king.at(x,Z,ry,4.5);c.king.cl.wave(t);return c.king};
export const sq=(o={})=>{on(W.yard,stage,KS);if(o.ch!=0)on(...chF,...chB,nk)};
export const emb=(t,o={})=>{D.at(0,-13.4,0,SY);stand(t,{H:[.2*sin(t*1.2),5.8,7.4],hr:[.28,0,.04*sin(t)],wing:[.04,0],...o})};
// from standing to lying, k 0..1
export const fallE=(t,k,o={})=>{D.at(0,-13.4,0,SY);const h=k**1.6;D.pose({t,scarf:'horn',y:lerp(4.3,1.75,h),yb:lerp(4.3,1.8,Math.min(1,h*1.15)),H:[lerp(0,-.4,h),lerp(7,1.2,k**2.2),lerp(7.6,8.6,h)],hr:[lerp(.1,.02,h),0,.35*sin(k*pi)],arch:lerp(.45,.12,h),wing:[.25*(1-h),-.5*h],legs:[0,1,2,3].map(i=>i<2?[lerp(-.1,1.35,h),lerp(.15,-1.1,h),.35*h,0]:[lerp(.1,1.0,h),lerp(-.2,-2.0,h),.45*h,.6*h]),tail:TAIL.map((p,i)=>p.map((v,j)=>lerp(v,[[1.2,1.2,-6],[4.2,.9,-8.6],[8.4,.7,-8],[11,.6,-5]][i][j],h))),br:2*(1-k),...o})};
export const rest=(t,g=1,o={})=>{D.at(0,-13.4,0,SY);lie(t,{H:[-.4,1.2,8.6],wing:[0,-.5],br:g>.9?0:2,sway:0,...o});D.eyes('big',1,.8);D.grey.value=g};
export const HP=[-.4,SY+1.2,-4.8]; // where the sleeping head is
export const moonM=prop(q=>{const m=new T.Mesh(new T.CircleGeometry(13,48),new T.MeshBasicMaterial({color:new T.Color('#e8f0ff').multiplyScalar(1.5),fog:false}));q.add(m);q.position.set(30,74,-190)});
export const sunM=prop(q=>{const m=new T.Mesh(new T.CircleGeometry(16,48),new T.MeshBasicMaterial({color:new T.Color('#ffb060').multiplyScalar(2.2),fog:false}));q.add(m)});
export const sit=(q)=>{q.lL.rotation.x=q.lR.rotation.x=-1.5;q.r.position.y=-1.95;return q};
