// shared cast, words, small helpers for all four parts
import * as K from './kit.js';import * as W from './wld.js';import * as Q from './ppl.js';import {dragon} from './drag.js';import * as E from './eng.js';
export {K,W,Q,dragon,E};const {T,V,s,M,box,cyl,clamp,lerp,ez,eo,eb,pi,sin,cos,L,S0,E0,TL,over,g,P,seed,rr,pick,R}=K;const {Bld}=E;
const CO={};const put=(c,w)=>w.split(' ').forEach(x=>CO[x]=c);
put('#ff4a4a',"kill dead burn burned heart die angry fire broke monster lose chain chains arrows arrow scared cold oil king's lied");put('#5ac8ff','blue ember ember\'s dragon dragons');put('#ff8ab8','raised love warm forever family mother');put('#ffd23a','promise always come back sneezed remembered scarf nine tenth hunter castle home hundred');put('#ff9a3a','orange');
export const words=()=>K.words({font:'Fredoka',px:98,max:13,n:2,y:1375,dark:'#15100e',key:w=>CO[w]||'#ffffff'});
export const c={};export const mk=o=>{for(const k in o){c[k]=o[k]();}return c};
export const D=dragon(),Y=dragon({baby:1,k:.42});
export const on=(...a)=>a.forEach(q=>q.visible=true);
export const hideAll=()=>{W.hide();Q.P0.forEach(q=>{q.g.visible=false;q.g.scale.setScalar(q.o.scale||1)});D.g.visible=Y.g.visible=false;D.g.scale.setScalar(1);Y.g.scale.setScalar(.42);XX.forEach(q=>q.visible=false)};
export const XX=[];export const prop=f=>{const q=new T.Group();s.add(q);q.visible=false;XX.push(q);f?.(q);return q};
export const shk=(u,a=.25,d=5)=>[a*Math.exp(-u*d)*sin(u*47),a*Math.exp(-u*d)*cos(u*39)];
export const cam=(p,q,l,m,k,f=40,j=[0,0],r=0)=>{const a=K.D3(p,q,k),b=K.D3(l,m,k);a[0]+=j[0];a[1]+=j[1];K.look(a,b,f,r)};
export const foc=(d,k=1)=>{P.foc=d;P.dof=k};
export const talk=(q,i,t,a='talk',b='neutral')=>{const x=L[i],o=t>x.s-.02&&t<x.e-.08&&sin(t*21)+.5*sin(t*13+1)>-.25;q.face(o?a:b,t)};
// giant places for the grown dragon
export const TAIL=[[0,3.6,-6],[2,2.2,-10],[6,1.2,-13],[11,.9,-14]];
export const stand=(t,o={})=>D.pose({t,scarf:'horn',tail:TAIL,sway:1,sp:1.4,...o,H:o.H||[.35*sin(t*.8),9+.2*sin(t*1.3),6.6]});
export const lie=(t,o={})=>D.pose({t,y:1.75,yb:1.8,H:[0,1.25,8.4],hr:[.02,0,0],arch:.12,scarf:'horn',legs:[[1.35,-1.1,.35,.0],[1.35,-1.1,.35,.0],[1.0,-2.0,.45,.6],[1.0,-2.0,.45,.6]],tail:[[1.2,1.2,-6],[4.2,.9,-8.6],[8.4,.7,-8.0],[11,.6,-5]],br:2,...o});
export const FLY={legs:[[-.7,1.5,.1,.9],[-.7,1.5,.1,.9],[-1.1,.7,.1,.6],[-1.1,.7,.1,.6]],tail:[[0,4,-6],[0,4,-10],[0,4.3,-14],[0,4.4,-18]]};
export const flap=(t,sp=4.2)=>[1,.12+.62*sin(t*sp),.1*cos(t*sp)];
// soldiers in the back rows: one drawing, many copies
const sold=(()=>{const b=new Bld(),m='#8d97a6';b.at();for(const x of[-.5,.5]){b.box(.96,1.2,.96,'#33333a',x,1.4,0);b.box(1.04,.9,1.06,m,x,.5,0)}b.box(2,2,1,'#8a1a2a',0,3,0);b.box(2.12,1.35,1.18,m,0,3.3,0);b.box(1.28,1.22,1.2,'#d8a680',0,4.6,0,0,0,0,.2);b.box(1.5,.7,1.46,m,0,5.05,0,0,0,0,.25);b.box(1.5,1.2,.7,m,0,4.6,-.4);b.box(.24,.7,1.2,'#b01c30',0,5.55,-.1);for(const x of[-.22,.22])b.box(.13,.2,.04,'#1a1210',x,4.6,.61,0,0,0,0);
 b.box(.96,2.0,.96,m,-1.1,3.4,.95,-1.45,.25,0);b.box(.96,2.0,.96,m,1.2,3.4,.95,-1.45,-.35,0);const c_=new T.CatmullRomCurve3([V(0,2,-.55),V(0,1.55,.1),V(0,.6,.42),V(0,-.6,.42),V(0,-1.55,.1),V(0,-2,-.55)]);b.add(new T.TubeGeometry(c_,14,.09,5),'#6a3c1e',-.9,3.5,2.0);b.cyl(.05,.05,3,'#caa06a',-.8,3.5,1.7,5,pi/2);return b.mesh({roughness:.45,metalness:.25})})();
export const army=(rows,w=2.7,z0=0,dz=2.6)=>{const n=rows.reduce((a,b)=>a+b,0),m=new T.InstancedMesh(sold.geometry,sold.material,n),o=new T.Object3D();let i=0;seed(8);rows.forEach((k,r)=>{for(let j=0;j<k;j++){o.position.set((j-(k-1)/2)*w+(r%2)*.8+rr(-.2,.2),0,z0-r*dz);o.rotation.y=rr(-.08,.08);o.scale.setScalar(rr(.96,1.04));o.updateMatrix();m.setMatrixAt(i++,o.matrix)}});m.castShadow=m.receiveShadow=true;m.frustumCulled=false;const q=prop(q=>q.add(m));return q};
export const crowd=(n,x0,x1,z0,z1,pal=['#7a6a4a','#4a6a5a','#9a5a4a','#c08a3a','#5a4a6a','#4a7a7a','#8a4a3a'],gap)=>{const b=[0,1,2].map(k=>{const q=new Bld();q.at();q.box(2,3,1.1,'#ffffff',0,2.5,0);q.box(.9,1.9,.9,'#ffffff',-1.45,3,0);q.box(.9,1.9,.9,'#ffffff',1.45,3,0);return q.mesh()}),hd=()=>{const q=new Bld();q.at();q.box(1.28,1.22,1.2,'#ffffff',0,4.6,0,0,0,0,.22);for(const x of[-.25,.25])q.box(.17,.24,.04,'#241712',x,4.62,.6,0,0,0,.02);q.box(.3,.06,.04,'#5a2a20',0,4.3,.6,0,0,0,.01);return q.mesh()},hr=()=>{const q=new Bld();q.at();q.box(1.42,.62,1.36,'#ffffff',0,5.12,-.03,0,0,0,.2);q.box(1.42,1,.5,'#ffffff',0,4.7,-.46,0,0,0,.18);for(let i=0;i<7;i++)q.cone(.25,.6,'#ffffff',.45*sin(i),5.45,.4*cos(i));return q.mesh()};seed(n+3);const pos=[...Array(n)].map((_,i)=>{let x,z,k=0;do{x=rr(x0,x1);z=rr(z0,z1)}while(gap&&gap(x,z)&&k++<30);return[x,z,rr(-.3,.3),i%3]});
 const q=prop();q.gs=[0,1,2].map(k=>{const u=new T.Group();q.add(u);const l=pos.filter(p=>p[3]==k),o=new T.Object3D(),cc=new T.Color();for(const[m,cs]of[[b[k],pal],[hd(),['#e8b48c','#c98e62','#f0c8a8','#8a5a3c']],[hr(),['#4a2a18','#1c1410','#a06a34','#8a8078','#6a3a20']]]){const i=new T.InstancedMesh(m.geometry,m.material,l.length);l.forEach((p,j)=>{o.position.set(p[0],0,p[1]);o.rotation.y=p[2]+(q.ry||0);o.scale.setScalar(.92+.1*((j*7)%3)/2);o.updateMatrix();i.setMatrixAt(j,o.matrix);i.setColorAt(j,cc.set(pick(cs)))});i.castShadow=i.receiveShadow=true;i.frustumCulled=false;u.add(i)}return u});q.cheer=(t,k=1)=>q.gs.forEach((u,i)=>u.position.y=k*.35*Math.abs(sin(t*6+i*2.1)));return q};
export const label=(tx,x,y,px,cl='#fff',a=1,f='Fredoka',lw=.2)=>over(()=>{if(a<=0)return;g.save();g.globalAlpha=clamp(a);K.outline(tx,x,y,px,cl,f,lw);g.restore()});
export const tbc=(u,a=.35)=>{W.fade(clamp(u/.5)*.88);if(u>a)over(()=>{g.save();g.globalAlpha=clamp((u-a)/.35);g.textAlign='center';g.fillStyle='#f4ead6';g.font='700 78px Fredoka';g.letterSpacing='6px';g.fillText('TO BE CONTINUED...',540,985);g.letterSpacing='0px';g.restore()})};
export const go=(o={})=>{words();K.go({hide:hideAll,...o})};
