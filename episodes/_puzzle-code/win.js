// a dark house in the snow : sixty windows, one light never goes out
import * as E from './eng.js';import{lit}from'./wins.js';const {T,V,W,H,s,cam,U,P,R,rr,pick,clamp,lerp,ez,eo,box,cyl,M,Bld,mood,look,draw,g,outline,paint}=E;const pi=Math.PI,sin=Math.sin,cos=Math.cos;
const G=await(await fetch('win.json')).json(),D=G.dur,C=6,Ro=10,DX=1.5,DY=1.5;const X=c=>(c-2.5)*DX,Y=r=>(4.5-r)*DY+9.2;
const MO={top:'#0a1238',bot:'#2c3c78',sun:'#9ab0ff',sp:.75,hs:'#5a72c8',hg:'#2a3050',hp:1.0,ep:.35,fill:.12,dir:[-.5,.6,.6],haze:'#22305e',hk:.0012,ex:1.1,cloud:.5,star:.9,sat:1.2,bl:.10,vig:.3};
{const b=new Bld();E.seed(3);b.box(10.6,17.2,4,'#6a4658',0,9.1,-2.02,0,0,0,.1);for(let r=0;r<=Ro;r++)b.box(10.75,.13,4.1,'#8a6272',0,Y(r)+DY/2,-1.98,0,0,0,.03);for(const e of[-1,1])b.box(.5,17.3,.4,'#83596b',e*5.15,9.1,.02,0,0,0,.06);b.box(11.6,.7,4.8,'#4a3044',0,17.95,-2,0,0,0,.12);
 for(const[x,h]of[[-3.6,1.8],[2.9,2.4],[4.2,1.5]]){b.box(1,h,1,'#7a4a48',x,18.2+h/2,-2,0,0,0,.06);b.box(1.2,.25,1.2,'#e8f0fa',x,18.3+h,-2,0,0,0,.1)}b.box(11.9,.42,5.0,'#e8f0fa',0,18.45,-2,0,0,0,.2);
 for(let r=0;r<Ro;r++)for(let c=0;c<C;c++){const x=X(c),y=Y(r);for(const e of[-1,1]){b.box(.09,1.13,.16,'#e9dccb',x+e*.49,y,.05,0,0,0,.02);b.box(1.05,.09,.16,'#e9dccb',x,y+e*.54,.05,0,0,0,.02)}b.box(1.22,.10,.34,'#c9b8a8',x,y-.62,.14,0,0,0,.03);b.box(1.18,.09,.30,'#eef4fc',x,y-.54,.15,0,0,0,.04)}
 b.box(1.5,1.25,.3,'#3a2030',0,.6,.05,0,0,0,.05);s.add(b.mesh());
 const t=new Bld();E.seed(12);for(let i=0;i<26;i++){const e=i%2?1:-1,x=e*rr(6.6,17),z=rr(-9,1);t.at(x,-.1,z,R()*6,rr(.7,1.5));t.cyl(.2,.3,1,'#4a3428',0,.4,0,6);for(let k=0;k<4;k++){const q=1.5-k*.33;t.cone(q,1.7,'#28465a',0,1.5+k*1.0,0,8,k);t.cone(q*.84,1.1,'#dfe9f8',0,1.85+k*1.0,0,8,k)}}s.add(t.mesh());const f=new T.Mesh(new T.PlaneGeometry(200,200).rotateX(-pi/2),M('#c4d2ee'));f.receiveShadow=true;s.add(f)}
// what is behind the glass
const tex=[...Array(10)].map((_,k)=>paint(256,256,q=>{E.seed(50+k);const a=q.createLinearGradient(0,0,0,256);a.addColorStop(0,['#ffd98a','#ffcf7a','#ffe09a','#ffc870','#ffd688'][k%5]);a.addColorStop(1,'#ffab48');q.fillStyle=a;q.fillRect(0,0,256,256);const d='#8a4416';q.fillStyle=d;q.strokeStyle=d;q.lineWidth=9;q.lineCap='round';
 const cur=()=>{q.fillStyle='#d9612e';for(const e of[0,1]){q.save();if(e){q.translate(256,0);q.scale(-1,1)}q.beginPath();q.moveTo(0,0);q.lineTo(74,0);q.quadraticCurveTo(66,120,22,170);q.lineTo(22,256);q.lineTo(0,256);q.fill();q.restore()}q.fillStyle=d};
 if(k==0){cur()}if(k==1){q.beginPath();q.ellipse(150,222,44,36,0,0,7);q.fill();q.beginPath();q.arc(116,182,25,0,7);q.fill();q.beginPath();q.moveTo(94,170);q.lineTo(98,140);q.lineTo(114,160);q.moveTo(120,160);q.lineTo(134,140);q.lineTo(138,172);q.fill();q.beginPath();q.moveTo(190,235);q.quadraticCurveTo(226,220,214,170);q.stroke()}
 if(k==2){q.fillRect(92,206,72,50);for(let i=0;i<7;i++){q.beginPath();q.ellipse(128+(i-3)*17,160-18*cos((i-3)*.6),13,40,(i-3)*.34,0,7);q.fill()}}
 if(k==3){q.beginPath();q.arc(128,128,30,0,7);q.fill();q.beginPath();q.roundRect(82,164,92,110,34);q.fill()}
 if(k==4){q.fillRect(124,0,8,74);q.beginPath();q.moveTo(82,118);q.lineTo(174,118);q.lineTo(148,70);q.lineTo(108,70);q.fill();cur()}
 if(k==5){for(let i=0;i<7;i++)q.fillRect(40+i*25,176-(i%3)*16,18,80+(i%3)*16)}
 if(k==6){q.beginPath();q.arc(94,150,24,0,7);q.fill();q.beginPath();q.roundRect(60,180,68,90,26);q.fill();q.beginPath();q.arc(170,178,18,0,7);q.fill();q.beginPath();q.roundRect(144,200,52,70,20);q.fill()}
 if(k==7){for(let i=0;i<9;i++)q.fillRect(0,14+i*20,256,7)}
 if(k==8){q.beginPath();q.moveTo(128,60);q.lineTo(66,230);q.lineTo(190,230);q.fill();q.fillRect(118,228,20,28);q.fillStyle='#fff3b0';for(let i=0;i<8;i++){q.beginPath();q.arc(128+sin(i*2.4)*(10+i*5),96+i*16,7,0,7);q.fill()}}
 if(k==9){cur();q.fillRect(96,196,64,60);q.beginPath();q.arc(128,176,26,0,7);q.fill()}
 q.fillStyle='#7a4a30';q.fillRect(123,0,10,256);q.fillRect(0,122,256,10)}));
E.seed(9);const pane=[];for(let w=0;w<60;w++){const k=(w*7+Math.floor(w/6)*3)%10;const m=new T.MeshStandardMaterial({color:'#0c1226',emissive:'#fff',emissiveMap:tex[k],emissiveIntensity:0,roughness:.55,metalness:0});const q=new T.Mesh(new T.PlaneGeometry(.92,1.02),m);q.position.set(X(w%6),Y(Math.floor(w/6)),.03);s.add(q);pane.push(m)}
const moon=new T.Mesh(new T.CircleGeometry(1.5,40),new T.MeshBasicMaterial({color:'#fff4d0'}));moon.position.set(8.6,25.5,-14);s.add(moon);
const NS=260,sn=new T.InstancedMesh(new T.SphereGeometry(.05,6,5),new T.MeshBasicMaterial({color:'#cfdcff'}),NS),O=new T.Object3D();sn.frustumCulled=false;s.add(sn);
window.INFO={dur:D,shots:[['a','',0,D]]};window.LIT=(w,t)=>lit(G,w,t);const pv=new T.Vector3();const at2=p=>{pv.copy(p).project(cam);return[(pv.x*.5+.5)*W,(-pv.y*.5+.5)*H]};
window.RECT=w=>{const a=at2(V(X(w%6)-.3,Y(Math.floor(w/6))+.36,.03)),b=at2(V(X(w%6)-.12,Y(Math.floor(w/6))+.18,.03));return[...a,...b]};
window.frame=(t,q=.93)=>{U.T.value=0;mood('N',MO);P.ss=26;P.ao=1.1;for(let w=0;w<60;w++)pane[w].emissiveIntensity=1.35*lit(G,w,t);
 E.seed(5);for(let i=0;i<NS;i++){const n=1+Math.floor(R()*2),ph=R(),u=(ph+t*n/D)%1;O.position.set(rr(-8,8)+.5*sin(2*pi*(t/D*2+ph)),24-u*26,rr(1,7));O.scale.setScalar(rr(.6,1.4));O.updateMatrix();sn.setMatrixAt(i,O.matrix)}sn.instanceMatrix.needsUpdate=true;
 look([0,10.0,43.5],[0,9.75,0],36);s.updateMatrixWorld(true);draw(t);
 outline('60 WINDOWS',W/2,150,118,'#ffffff','Baloo',.17,'#0a1030');outline('ONE LIGHT NEVER GOES OUT',W/2,258,68,'#ffd23e','Baloo',.18,'#0a1030');
 for(let c=0;c<C;c++){const[x,y]=at2(V(X(c),Y(0)+.98,.1));outline('ABCDEF'[c],x,y,40,'#dfe8ff','Baloo',.2,'#0a1030')}for(let r=0;r<Ro;r++){const[x,y]=at2(V(X(0)-1.12,Y(r),.1));outline(String(r+1),x,y,38,'#dfe8ff','Baloo',.2,'#0a1030')}
 outline('Which one? Comment it, like E2',W/2,1640,58,'#ffffff','Baloo',.18,'#0a1030');return E.jpg(q)};window.ready=1;
