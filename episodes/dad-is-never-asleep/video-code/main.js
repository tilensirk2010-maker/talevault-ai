import * as T from 'three';import {person,box,cyl,M,rb} from './chars.js';
const W=1080,H=1920,TL=await(await fetch('tl.json')).json();const K=Object.fromEntries(TL.L.map(l=>[l.k,l]));
await document.fonts.load('700 90px Fredoka');
const gl=document.createElement('canvas');const r=new T.WebGLRenderer({canvas:gl,antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.toneMapping=T.NeutralToneMapping;
const s=new T.Scene();s.fog=new T.Fog('#bcd',40,150);const cam=new T.PerspectiveCamera(42,W/H,.1,400);
const hemi=new T.HemisphereLight('#fff','#a86',1.5);s.add(hemi);const sun=new T.DirectionalLight('#fff',3);sun.castShadow=true;sun.shadow.mapSize.set(3072,3072);sun.shadow.bias=-.0004;sun.shadow.normalBias=.04;const fill=new T.DirectionalLight('#fff3e0',.75);s.add(sun,sun.target,fill,fill.target);
const c2=document.getElementById('c');c2.width=W;c2.height=H;const g=c2.getContext('2d');
// seeded random
let sd=7;const R=()=>(sd=(sd*16807)%2147483647)/2147483647,pick=a=>a[Math.floor(R()*a.length)];
const lerp=(a,b,p)=>a+(b-a)*p,ez=p=>p<0?0:p>1?1:p*p*(3-2*p),L3=(a,b,p)=>a.map((v,i)=>lerp(v,b[i],p)),clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
// ---- sky + textures
const skyC=document.createElement('canvas');skyC.width=8;skyC.height=512;const sky=new T.CanvasTexture(skyC);sky.colorSpace=T.SRGBColorSpace;s.background=sky;let skyK='';
function setSky(a,b){const k=a+b;if(k==skyK)return;skyK=k;const q=skyC.getContext('2d'),gr=q.createLinearGradient(0,0,0,512);gr.addColorStop(0,a);gr.addColorStop(.75,b);gr.addColorStop(1,b);q.fillStyle=gr;q.fillRect(0,0,8,512);sky.needsUpdate=true}
const P={day:['#4f9fe8','#cfeaff','#fff4dc',3.1,'#eaf4ff','#b08a5c',1.55,[18,34,20]],morning:['#6fb0ea','#ffe9c8','#ffe2b0',3.0,'#f4f0ff','#b08a5c',1.45,[24,20,22]],gold:['#e8895a','#ffd9a0','#ffb066',3.2,'#ffe0c8','#8a6048',1.25,[26,13,16]],night:['#101a3c','#33457c','#9fb6ff',1.5,'#7088d0','#2c2c48',1.35,[-14,30,18]],grey:['#8f9cab','#cdd2d6','#f0ece4',1.7,'#dfe6ee','#80766c',1.6,[10,34,18]],hot:['#e6a85a','#ffe6b0','#fff0c0',3.5,'#fff0d8','#b08050',1.4,[12,36,14]]};
const mixc=(a,b,p)=>'#'+new T.Color(a).lerp(new T.Color(b),p).getHexString();
function light(a,b=a,p=0){const x=P[a],y=P[b];setSky(mixc(x[0],y[0],p),mixc(x[1],y[1],p));s.fog.color.set(mixc(x[1],y[1],p));sun.color.set(mixc(x[2],y[2],p));sun.intensity=lerp(x[3],y[3],p);hemi.color.set(mixc(x[4],y[4],p));hemi.groundColor.set(mixc(x[5],y[5],p));hemi.intensity=lerp(x[6],y[6],p);sunDir=L3(x[7],y[7],p)}
let sunDir=[10,30,10];
function texCob(){const c=document.createElement('canvas');c.width=c.height=512;const q=c.getContext('2d');q.fillStyle='#8d7f6e';q.fillRect(0,0,512,512);for(let y=0;y<8;y++)for(let x=0;x<8;x++){const v=165+R()*38;q.fillStyle=`rgb(${v},${v*.91},${v*.79})`;q.beginPath();q.roundRect(x*64+4+(y%2)*32-(x==7&&y%2?0:0),y*64+4,56,56,16);q.fill();if(y%2&&x==7){q.beginPath();q.roundRect(-28,y*64+4,56,56,16);q.fill()}}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=8;return t}
const mkG=()=>{const v=new T.Group();s.add(v);return v};
const street=mkG(),room=mkG(),bed=mkG(),kitchen=mkG(),hall=mkG(),cls=mkG();
Object.assign(P,{room:['#1b2550','#33457c','#ffe0b4',2.3,'#fff0dc','#a87850',1.75,[8,26,22]],mem:['#e8b070','#ffe6b8','#ffe2a8',2.9,'#fff2d0','#c89058',2.0,[10,24,20]],snow:['#0e1838','#3a4f8c','#b8caff',2.0,'#92a8ea','#7480a8',1.9,[-14,30,20]],dim:['#141c3c','#28345f','#c4ccff',1.4,'#a8b0e0','#5a5478',1.4,[10,24,18]],cls:['#8cc8f0','#dff2ff','#fff6e4',2.7,'#ffffff','#b8a07c',1.7,[8,26,20]]});
{const f=new T.Mesh(new T.PlaneGeometry(110,150),new T.MeshStandardMaterial({color:'#e6edfb',roughness:1}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;street.add(f)}
function house(x,z,ry,w,h,col,o={}){const v=new T.Group();v.position.set(x,0,z);v.rotation.y=ry;street.add(v);const b='#5a3a26';
 box(w,h,8,col,0,h/2,-4,v,.05);box(w+.3,.5,8.3,'#8b8378',0,.25,-4,v,.05);
 for(const xx of[-w/2,w/2])box(.5,h,.5,b,xx,h/2,0,v,.04);for(const y of[h*.45,h])box(w+.4,.45,.5,b,0,y,.02,v,.04);box(.4,h*.55,.4,b,0,h*.72,.03,v,.04);
 for(const q of[-1,1]){const d=box(.35,h*.5,.35,b,q*w*.36,h*.72,.03,v,.04);d.rotation.z=q*.5}
 for(const q of[-1,1]){const X=q*w*.23,Y=h*.72;box(1.5,1.9,.3,'#3c2a1e',X,Y,.1,v,.04);box(1.15,1.55,.34,M('#ffe2a0',{emissive:'#ffb84d',emissiveIntensity:.9}),X,Y,.12,v,.03);box(.1,1.6,.4,b,X,Y,.13,v,.02);for(const e of[-1,1])box(.6,1.9,.16,o.sh||'#3f7a5a',X+e*1.1,Y,.2,v,.04);box(1.9,.35,.5,'#6b4428',X,Y-1.15,.3,v,.05);for(let i=0;i<4;i++)box(.36,.36,.36,pick(['#e0483e','#f2b632','#e87aa8','#fff']),X-.65+i*.43,Y-.85,.32,v,.14)}
 if(!o.shop){box(2,3.9,.3,'#4a2f1e',o.dx||0,1.95,.12,v,.05);box(.18,.18,.2,'#d8b050',(o.dx||0)+.65,1.9,.32,v,.06)}
 const rh=w*.62,sh=new T.Shape([new T.Vector2(-w/2-.7,0),new T.Vector2(w/2+.7,0),new T.Vector2(0,rh)]);const rf=new T.Mesh(new T.ExtrudeGeometry(sh,{depth:9,bevelEnabled:false}),M(col));rf.position.set(0,h,-8.4);rf.castShadow=true;v.add(rf);
 const a=Math.atan2(rh,w/2+.7),ln=Math.hypot(rh,w/2+.7);for(const q of[-1,1]){const p=box(ln+.7,.45,10,o.roof||'#a34a34',q*(w/4+.45),h+rh/2+.1,-3.9,v,.06);p.rotation.z=-q*a;const u=box(ln+.9,.35,10.3,'#f4f8ff',q*(w/4+.45)+q*.18,h+rh/2+.46,-3.9,v,.14);u.rotation.z=-q*a}
 box(1,3,1,'#8d6a58',w*.25,h+rh*.8,-5,v,.05);return v}
const cols=['#f2dfb8','#e8c48c','#f0b99a','#cfe0d4','#f5ead2','#e2a878','#d6d3ea'],roofs=['#a34a34','#8a3d30','#b5573a','#6e4538'];
for(let i=0;i<6;i++){house(-15,-34+i*10,Math.PI/2,9.6,10+R()*3,cols[i],{roof:pick(roofs),sh:pick(['#3f7a5a','#38608c','#8c3b38'])});house(15,-34+i*10,-Math.PI/2,9.6,10+R()*3,cols[(i+3)%7],{roof:pick(roofs),sh:pick(['#3f7a5a','#38608c','#8c3b38'])})}
for(const x of[-11,11])house(x,-42,0,9.6,12,cols[Math.round(x/11)+4],{roof:pick(roofs)});for(const x of[-10,0,10])house(x,34,Math.PI,9.8,11+R()*2,pick(cols),{roof:pick(roofs)});
{const v=new T.Group();v.position.set(-1,0,-72);street.add(v);const c='#c98a70',d='#a86c56';box(20,26,22,c,0,13,-8,v,.1);box(8,40,8,c,-6,20,2,v,.1);box(8,30,8,c,6,15,2,v,.1);const sp=cyl(.2,4.6,26,d,-6,53,2,v,8);for(const x of[-9.3,-2.7])for(const z of[-1.3,5.3])cyl(.05,.8,8,d,x,44,z,v,6);cyl(3,3,.4,'#7fb0d8',0,19,3.2,v,24).rotation.x=Math.PI/2;box(4,8,.5,'#4a2f28',0,4,3.2,v,.2);for(const y of[12,22,32])box(1.6,6,.4,'#5a4038',-6,y,6.1,v,.3)}
{for(const[x,z]of[[-8,6],[8,-2],[-8,-16],[8,-22]]){cyl(.16,.24,8.4,'#2c2f3c',x,4.2,z,street,10);box(1,1.2,1,M('#fff0c0',{emissive:'#ffd070',emissiveIntensity:1.6}),x,8.8,z,street,.2);box(1.4,.3,1.4,'#f4f8ff',x,9.6,z,street,.12)}
 for(const[x,z,r]of[[-10,0,1.8],[10,4,2],[-10,-12,2.2],[10,-14,1.7],[9.5,12,1.6],[-9.5,14,2]]){const m=new T.Mesh(new T.SphereGeometry(r,18,12),M('#f4f8ff'));m.scale.y=.55;m.position.set(x,0,z);m.castShadow=m.receiveShadow=true;street.add(m)}
 const sm=new T.Group();sm.position.set(-6.4,0,-3);street.add(sm);for(const[r,y]of[[1.4,1.1],[1.05,2.9],[.75,4.3]]){const m=new T.Mesh(new T.SphereGeometry(r,20,14),M('#fbfdff'));m.position.y=y;m.castShadow=true;sm.add(m)}box(.2,.2,.8,'#f08a2c',0,4.3,.9,sm,.05);for(const x of[-.26,.26])box(.16,.18,.1,'#1a1a1a',x,4.55,.68,sm,.05);cyl(.8,.8,.12,'#26262e',0,4.95,0,sm);cyl(.55,.55,.8,'#26262e',0,5.35,0,sm)}
// ---- rooms
const inner=(v,wall,floor,base)=>{for(let i=0;i<13;i++)box(1.98,.3,22,i%2?floor[0]:floor[1],-12+i*2,-.15,3,v,.02);box(26,15,.4,wall,0,7.5,-7.2,v,.02);for(const x of[-12.8,12.8])box(.4,15,20,wall,x,7.5,2.6,v,.02);box(26,.8,.3,base,0,.4,-6.9,v,.05)};
const win=(v,x,y,w,h)=>{box(w+.6,h+.6,.3,'#f4eee2',x,y,-6.95,v,.05);box(w,h,.34,M('#223a78',{emissive:'#1c3474',emissiveIntensity:.8}),x,y,-6.92,v,.03);box(.2,h,.4,'#f4eee2',x,y,-6.88,v,.02);box(w,.2,.4,'#f4eee2',x,y,-6.88,v,.02);box(w+1,.35,.9,'#f4eee2',x,y-h/2-.3,-6.6,v,.06);for(const q of[-1,1])box(1.1,h+1.2,.35,'#c8473c',x+q*(w/2+.6),y,-6.7,v,.12)};
inner(room,'#5fa0a0',['#b07c4c','#a57244'],'#f1e8d6');win(room,6.2,6.6,4,4.6);
const rug=(v,x,z,r,a,b)=>{cyl(r,r,.08,a,x,.05,z,v,40);cyl(r*.72,r*.72,.1,b,x,.06,z,v,40);cyl(r*.4,r*.4,.12,a,x,.07,z,v,40)};rug(room,0,1.5,5.2,'#c8473c','#f2dfb0');
for(const y of[4.6,7.4])box(5.4,.3,1.8,'#7a5030',-6.2,y,-6,room,.05);
const tree=new T.Group();tree.position.set(9.4,0,-3.4);room.add(tree);cyl(.4,.4,1.4,'#6b4428',0,.7,0,tree);[[2.9,3.4,2.4],[2.3,3,4.4],[1.6,2.7,6.2]].forEach(([r,h,y])=>{const m=new T.Mesh(new T.ConeGeometry(r,h,9),M('#2f7a4a',{flatShading:true}));m.position.y=y;m.castShadow=true;tree.add(m)});for(let i=0;i<26;i++){const y=1.3+i*.22,r=Math.max(.3,2.75-(y-1)*.44),a=i*2.4;box(.32,.32,.32,M(['#ff5a4a','#ffd23e','#58b8ff','#ff8ad0'][i%4],{emissive:['#ff3a2a','#ffb000','#2890ff','#ff50b0'][i%4],emissiveIntensity:.9}),Math.cos(a)*r,y,Math.sin(a)*r,tree,.15)}box(.7,.7,.7,M('#ffe060',{emissive:'#ffc020',emissiveIntensity:1.2}),0,7.7,0,tree,.1).rotation.z=.78;
const couch=new T.Group();room.add(couch);couch.position.set(-8.6,0,1);couch.rotation.y=Math.PI/2;box(7,1.3,3,'#d88a3c',0,1.3,0,couch,.3);box(7,2.6,1,'#c87a30',0,2.4,-1.4,couch,.3);for(const x of[-3.4,3.4])box(1,2.2,3,'#c87a30',x,1.6,0,couch,.3);
const pouf=new T.Group();room.add(pouf);cyl(1.55,1.65,1.1,'#7a5cc0',0,.55,0,pouf,28);cyl(1.45,1.55,.18,'#9a7ce0',0,1.15,0,pouf,28);
// bed
inner(bed,'#6f7fc0',['#b07c4c','#a57244'],'#f1e8d6');win(bed,5.4,6.8,4,4.4);box(5.4,1.4,8.6,'#8a5a34',-2.5,.9,-2.6,bed,.1);box(5.1,.9,8.2,'#f4eee2',-2.5,1.9,-2.5,bed,.3);box(5.4,.7,5.2,'#e8a23c',-2.5,2.25,-.9,bed,.25);box(5.6,4,.5,'#8a5a34',-2.5,2.6,-6.6,bed,.2);box(3.4,.9,1.6,'#fff',-2.5,2.7,-5.4,bed,.35);
// kitchen
inner(kitchen,'#e8cf8a',['#e8e2d4','#c8d4d0'],'#f1e8d6');const fr=new T.Group();fr.position.set(3,0,-4.6);kitchen.add(fr);box(4,9,3.4,'#dfe8ee',0,4.5,0,fr,.25);box(4.02,.12,3.44,'#9aa8b0',0,6,0,fr,.02);for(const y of[4.4,7])box(.22,1.6,.35,'#8a98a0',-1.5,y,1.8,fr,.08);box(.9,1.1,.06,'#fff6c8',.9,5,1.73,fr,.02);box(.7,.7,.06,'#ff9a8a',.2,7.3,1.73,fr,.02);
box(7,3,3,'#b8643c',-3.2,1.5,-4.8,kitchen,.08);box(7.3,.35,3.3,'#f4eee2',-3.2,3.15,-4.8,kitchen,.06);box(6.4,2.2,1.4,'#b8643c',-3.4,8.6,-6,kitchen,.08);const pot=new T.Group();pot.position.set(-1.7,3.3,-4.4);kitchen.add(pot);cyl(.95,.85,1.1,'#4a5a6a',0,.55,0,pot,24);cyl(.85,.85,.05,'#e08a3c',0,1.08,0,pot,24);
// hall
inner(hall,'#c98a6a',['#8a5c3a','#80542f'],'#f1e8d6');box(4.6,8.4,.4,'#f4eee2',-3.6,4.2,-6.9,hall,.05);const door=new T.Group();door.position.set(-5.5,0,-6.45);hall.add(door);box(3.8,7.8,.35,'#2f7a6a',1.9,3.9,0,door,.08);for(const y of[2.2,5.6])box(2.6,2.5,.42,'#28685a',1.9,y,0,door,.08);box(.35,.35,.5,'#e8c050',3.4,3.8,.2,door,.15);const night=box(3.8,7.8,.1,M('#2a3f7c',{emissive:'#2a3f7c',emissiveIntensity:.8}),-3.6,3.9,-6.73,hall,.02);
for(let i=0;i<10;i++){box(1.3,.8*(i+1),4,i%2?'#a87444':'#b58048',2.4+i*1.25,.4*(i+1),-4.8,hall,.04);box(1.34,.12,2.4,'#c8473c',2.4+i*1.25,.8*(i+1)+.03,-4.8,hall,.04)}
const tab=new T.Group();tab.position.set(-9.4,0,-4.2);hall.add(tab);cyl(1.9,1.9,.3,'#7a5030',0,2.6,0,tab,30);cyl(.3,.5,2.5,'#6b4428',0,1.3,0,tab,12);
const lamp=new T.Group();hall.add(lamp);cyl(.55,.7,.25,'#c88a3c',0,.12,0,lamp);cyl(.14,.14,1.7,'#c88a3c',0,1,0,lamp,10);{const m=cyl(.65,1.15,1.2,M('#ffe2a0',{emissive:'#ffb84d',emissiveIntensity:.75}),0,2.3,0,lamp,24);m.castShadow=false}
const fbox=new T.Group();s.add(fbox);{const c='#c89a5c';box(3,.15,2.4,c,0,.1,0,fbox,.02);for(const z of[-1.2,1.2])box(3,1.7,.14,c,0,.9,z,fbox,.02);for(const x of[-1.5,1.5])box(.14,1.7,2.4,c,x,.9,0,fbox,.02);for(const x of[-2,2]){const f=box(1.1,.1,2.4,'#d8ac70',x,1.6,0,fbox,.02);f.rotation.z=x>0?-.5:.5}
 const k=document.createElement('canvas');k.width=512;k.height=256;const q=k.getContext('2d');q.fillStyle='#fff';q.fillRect(0,0,512,256);q.fillStyle='#d8362c';q.font='700 190px Fredoka';q.textAlign='center';q.fillText('FREE',256,195);const t=new T.CanvasTexture(k);t.colorSpace=T.SRGBColorSpace;const m=new T.Mesh(new T.PlaneGeometry(2.1,1.05),new T.MeshStandardMaterial({map:t}));m.position.set(0,.9,1.29);m.rotation.z=.04;fbox.add(m)}
// classroom
inner(cls,'#f0dcae',['#c89a64','#bf905a'],'#8a5a34');box(12,5.6,.3,'#7a5030',-1.5,7.2,-6.9,cls,.06);box(11.4,5,.34,'#2f6a50',-1.5,7.2,-6.85,cls,.03);win(cls,9.2,7,3.4,4.6);cls.children.at(-1);{const k=document.createElement('canvas');k.width=1024;k.height=440;const q=k.getContext('2d');q.fillStyle='#fff';q.font='700 110px Fredoka';q.textAlign='center';q.fillText('2 + 2 = 4',512,170);q.fillText('HAPPY NEW YEAR',512,340);const t=new T.CanvasTexture(k);const m=new T.Mesh(new T.PlaneGeometry(10,4.3),new T.MeshBasicMaterial({map:t,transparent:true,opacity:.85}));m.position.set(-1.5,7.2,-6.6);cls.add(m);cls.txt=m}
const tdesk=new T.Group();cls.add(tdesk);box(7,.4,2.8,'#8a5a34',0,3,-2.6,tdesk,.08);box(6.4,2.8,.4,'#7a4c2a',0,1.5,-1.6,tdesk,.05);box(1.2,.4,1.6,'#c8473c',-2.3,3.4,-2.6,tdesk,.06);box(1.1,.35,1.5,'#3c78c8',-2.2,3.78,-2.6,tdesk,.06);cyl(.4,.4,.8,'#e05a4a',2.6,3.6,-2.8,tdesk);
// ---- clock (canvas face)
const ck=document.createElement('canvas');ck.width=ck.height=640;const ckT=new T.CanvasTexture(ck);ckT.colorSpace=T.SRGBColorSpace;ckT.anisotropy=8;const clk=new T.Group();s.add(clk);{const a=cyl(1.5,1.5,.35,'#7a4c2a',0,0,0,clk,48);a.rotation.x=Math.PI/2;const m=new T.Mesh(new T.CircleGeometry(1.32,48),new T.MeshStandardMaterial({map:ckT,roughness:.6}));m.position.z=.19;clk.add(m)}let ckK='';
function clock(min,sec){const key=min.toFixed(2)+'|'+sec.toFixed(2);if(key==ckK)return;ckK=key;const q=ck.getContext('2d');q.save();q.fillStyle='#fff8e4';q.fillRect(0,0,640,640);q.translate(320,320);q.fillStyle='#3a241a';q.font='700 86px Fredoka';q.textAlign='center';q.textBaseline='middle';for(let i=1;i<=12;i++){const a=i*Math.PI/6;q.fillText(i,Math.sin(a)*238,-Math.cos(a)*238+6)}
 const hand=(a,l,w,c)=>{q.strokeStyle=c;q.lineWidth=w;q.lineCap='round';q.beginPath();q.moveTo(-Math.sin(a)*30,Math.cos(a)*30);q.lineTo(Math.sin(a)*l,-Math.cos(a)*l);q.stroke()};hand((min/60)*Math.PI/6,128,30,'#3a241a');hand((min%60)*Math.PI/30,196,20,'#3a241a');hand(sec*Math.PI/30,214,8,'#e0402c');q.fillStyle='#e0402c';q.beginPath();q.arc(0,0,20,0,7);q.fill();q.restore();ckT.needsUpdate=true}
const cl=(x,y,z,sc,min,sec=0,ry=0)=>{clk.visible=true;clk.position.set(x,y,z);clk.scale.setScalar(sc);clk.rotation.y=ry;clock(min,sec)};
// ---- toys
const FT={};const toyFace=(k,n)=>FT[k+n]??=(()=>{const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.lineCap='round';const btn=k=='button',bearish=btn||k=='bear';
 if(bearish||k=='cat'||k=='bunny'){g.fillStyle=btn?'#f0d2a4':'rgba(255,255,255,.7)';g.beginPath();g.ellipse(128,176,62,48,0,0,7);g.fill();g.fillStyle=k=='bunny'||k=='cat'?'#f07a94':'#3a2418';g.beginPath();g.ellipse(128,150,18,12,0,0,7);g.fill()}
 const eye=x=>{if(n=='closed'||n=='blink'){g.lineWidth=11;g.strokeStyle='#241812';g.beginPath();g.arc(x,92,20,.15*Math.PI,.85*Math.PI);g.stroke();return}if(n=='joy'){g.lineWidth=12;g.strokeStyle='#241812';g.beginPath();g.arc(x,110,22,1.15*Math.PI,1.85*Math.PI);g.stroke();return}
  const r=n=='shock'||n=='scream'?30:25;g.fillStyle='#1b1310';g.beginPath();g.arc(x,98,r,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+8,88,r*.34,0,7);g.fill();if(btn&&n!='alive'&&n!='sad'&&n!='shock'){g.strokeStyle='#4a3a30';g.lineWidth=4;g.beginPath();g.arc(x,98,17,0,7);g.stroke()}};
 eye(btn?80:78);if(btn){g.strokeStyle='#3a2418';g.lineWidth=11;g.beginPath();g.moveTo(156,78);g.lineTo(194,116);g.moveTo(194,78);g.lineTo(156,116);g.stroke()}else eye(178);
 g.strokeStyle='#241812';g.lineWidth=8;const y=bearish||k=='cat'||k=='bunny'?178:160;
 if(n=='scream'||n=='shock'){g.fillStyle='#7a1c1c';g.beginPath();g.ellipse(128,y+16,n=='scream'?46:22,n=='scream'?48:24,0,0,7);g.fill()}
 else if(n=='happy'||n=='joy'||n=='alive'){g.fillStyle='#7a1c1c';g.beginPath();g.moveTo(94,y);g.quadraticCurveTo(128,y+8,162,y);g.quadraticCurveTo(154,y+46,128,y+46);g.quadraticCurveTo(102,y+46,94,y);g.fill()}
 else if(n=='sad'){g.beginPath();g.moveTo(100,y+24);g.quadraticCurveTo(128,y-6,156,y+24);g.stroke();g.beginPath();g.moveTo(54,64);g.lineTo(98,50);g.stroke()}
 else {g.beginPath();g.moveTo(104,y+4);g.quadraticCurveTo(128,y+22,152,y+4);g.stroke()}
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return new T.MeshStandardMaterial({map:t,transparent:true,roughness:.8,polygonOffset:true,polygonOffsetFactor:-2})})();
const toys=[];let tn=0;
function toy(k,col,c2='#fff',o={}){const c={g:new T.Group(),k,id:tn++};s.add(c.g);toys.push(c);c.r=new T.Group();c.g.add(c.r);c.b=new T.Group();c.b.position.y=.55;c.r.add(c.b);const R0=k=='robot'||k=='block'?.06:.22;
 box(1,.95,.74,col,0,.45,0,c.b,R0);if(k!='robot'&&k!='soldier'&&k!='doll')box(.62,.62,.12,c2,0,.42,.35,c.b,.2);
 c.h=new T.Group();c.h.position.y=.9;c.b.add(c.h);const hc=o.head||col;box(1.18,1,.96,hc,0,.48,0,c.h,k=='robot'?.08:.3);
 c.f=new T.Mesh(new T.PlaneGeometry(1.02,1.02),toyFace(k,'open'));c.f.position.set(0,.46,k=='dino'?.86:.49);c.h.add(c.f);
 const limb=(x,y,w,l,cc,p)=>{const v=new T.Group();v.position.set(x,y,0);p.add(v);box(w,l,w,cc,0,-l/2+.1,0,v,R0?Math.min(R0,.16):.1);return v};
 c.aL=limb(-.66,.8,.36,.88,o.arm||col,c.b);c.aR=limb(.66,.8,.36,.88,o.arm||col,c.b);c.lL=limb(-.28,.55,.42,.62,o.leg||col,c.r);c.lR=limb(.28,.55,.42,.62,o.leg||col,c.r);
 const H=c.h;if(k=='button'||k=='bear'){const e1=box(.44,.44,.24,col,-.46,1.02,0,H,.12);box(.24,.24,.1,c2,-.46,1.0,.12,H,.05);if(k=='button'){const e=box(.34,.2,.22,col,.5,.94,0,H,.08);e.rotation.z=-.5;box(.1,.26,.08,'#e8d8c0',.56,1.02,.1,H,.02);box(1.12,.22,.86,'#d8362c',0,.88,0,c.b,.1);box(.3,.7,.14,'#d8362c',.3,.6,.42,c.b,.06);box(.3,.3,.06,'#5c8ad0',-.32,.2,.38,c.b,.03)}else box(.44,.44,.24,col,.46,1.02,0,H,.12)}
 if(k=='bunny')for(const x of[-.3,.3]){box(.3,1.1,.2,col,x,1.4,0,H,.12);box(.14,.8,.06,'#ffb8c8',x,1.4,.1,H,.03)}
 if(k=='cat')for(const x of[-.4,.4]){const e=box(.42,.42,.2,col,x,.98,0,H,.05);e.rotation.z=.78}
 if(k=='robot'){box(.1,.5,.1,'#888',0,1.2,0,H,.02);box(.26,.26,.26,M('#ff5a4a',{emissive:'#ff2a1a',emissiveIntensity:1}),0,1.5,0,H,.12);for(const x of[-.66,.66])box(.18,.4,.4,'#667',x,.5,0,H,.06);box(.5,.4,.1,'#ffd23e',0,.5,.36,c.b,.04)}
 if(k=='soldier'){box(1.34,.42,1.2,o.hat||'#3f6a30',0,.98,0,H,.2);box(1.5,.12,1.4,o.hat||'#3f6a30',0,.8,.05,H,.05);box(1.04,.16,.78,'#2c4a22',0,.2,0,c.b,.04)}
 if(k=='dino'){box(.9,.52,.7,col,0,.28,.5,H,.2);c.f.position.set(0,.62,.5);for(let i=0;i<4;i++)box(.16,.34,.34,'#f2b632',0,1.05-i*.42,-.42-i*.06,i<2?H:c.b,.04);const t=box(.5,.45,1.2,col,0,.1,-.8,c.b,.18);t.rotation.x=-.35;for(const x of[-.2,.2])box(.12,.14,.1,'#fff',x,.02,.8,H,.02)}
 if(k=='doll'){box(1.34,.4,1.12,o.hair||'#f0c040',0,.96,-.02,H,.16);box(1.3,1.2,.36,o.hair||'#f0c040',0,.4,-.46,H,.14);const d=cyl(.5,.95,.75,col,0,.05,0,c.b,14);box(.5,.24,.16,'#ff5aa0',.4,1.2,.3,H,.06)}
 if(k=='penguin'){box(.34,.18,.3,'#f2a52e',0,.32,.56,H,.05)}
 if(k=='duck'){c.b.children.forEach(m=>{});}
 c.g.visible=false;c.arm=(sd,f,o2=0)=>{(sd<0?c.aL:c.aR).rotation.set(-f,0,sd*o2)};c.leg=(sd,f,o2=0)=>{(sd<0?c.lL:c.lR).rotation.set(-f,0,sd*o2)};
 c.face=n=>{c.f.material=toyFace(k,n)};
 c.at=(x,z,ry=0,y=0,sc=1)=>{c.g.visible=true;c.g.position.set(x,y,z);c.g.rotation.set(0,ry,0);c.g.scale.setScalar(sc);c.r.position.set(0,0,0);c.r.rotation.set(0,0,0);c.b.position.y=.55;c.b.rotation.set(0,0,0);c.h.rotation.set(0,0,0);for(const q of[c.aL,c.aR,c.lL,c.lR])q.rotation.set(0,0,0);c.aL.rotation.z=-.25;c.aR.rotation.z=.25;c.face('open');return c};
 c.sit=()=>{c.r.position.y=-.38;c.leg(-1,1.5,.18);c.leg(1,1.5,.18);return c};
 c.walk=(t,f=1)=>{const p=t*13*f+c.id;c.leg(-1,.9*Math.sin(p));c.leg(1,-.9*Math.sin(p));c.arm(-1,-.8*Math.sin(p),.3);c.arm(1,.8*Math.sin(p),.3);c.r.position.y=.14*Math.abs(Math.cos(p));c.b.rotation.z=.08*Math.sin(p);return c};
 c.dance=(t,st=c.id%4)=>{const p=t*13.8+c.id*.8,q=Math.sin(p),a=Math.abs(q);c.r.position.y=a*.5;if(st==0){c.arm(-1,.2,2.4+.4*q);c.arm(1,.2,2.4-.4*q);c.b.rotation.z=.18*q}if(st==1){c.arm(-1,1.6*q,.4);c.arm(1,-1.6*q,.4);c.r.rotation.y=.6*Math.sin(p/2)}if(st==2){c.r.rotation.y=t*5+c.id;c.arm(-1,0,1.6);c.arm(1,0,1.6)}if(st==3){c.arm(-1,2.6+.4*q,.2);c.arm(1,2.6-.4*q,.2);c.b.rotation.x=.12*q}c.leg(-1,Math.max(0,q)*1.1,.1);c.leg(1,Math.max(0,-q)*1.1,.1);c.h.rotation.z=.16*Math.cos(p);c.face('happy');return c};
 return c}
const B=toy('button','#b87a44','#f0d2a4');
const TY=[['robot','#8aa0b8','#fff',{arm:'#667890',leg:'#667890'}],['dino','#4fae5a','#d8f0a0'],['bunny','#f4b8cc','#fff'],['soldier','#c8392f','#fff',{head:'#f0c39c',hat:'#26262e',leg:'#26345c'}],['doll','#e060a0','#fff',{head:'#f6d3b3',leg:'#f6d3b3'}],['cat','#f0943c','#fff'],['penguin','#34405c','#fff',{leg:'#f2a52e'}],['bear','#6fb8e0','#fff'],['bunny','#a88ae0','#fff'],['robot','#e0783c','#fff',{arm:'#a8522a',leg:'#a8522a'}],['cat','#5c6478','#fff'],['doll','#3cb0a0','#fff',{head:'#c08a62',leg:'#c08a62',hair:'#3a241a'}],['bear','#f2c94c','#fff'],['dino','#e05a4a','#ffd8a0'],['penguin','#7a4a9c','#fff',{leg:'#f2a52e'}],['soldier','#2f6fb8','#fff',{head:'#f0c39c',hat:'#26262e',leg:'#e8e0d0'}]].map(a=>toy(...a));
const [ROB,DIN,,,DOL]=TY;const GR=[0,1,2,3,4,5].map(i=>toy('soldier','#6a9a48','#6a9a48',{head:'#7aac54',arm:'#5f8e40',leg:'#5f8e40',hat:'#4f7c36'}));
GR.forEach(c=>{const t=cyl(.09,.14,.4,'#ddd',0,-.72,.2,c.aR,8);t.rotation.x=Math.PI/2;const b=cyl(.75,.09,2.4,new T.MeshBasicMaterial({color:'#fff2a0',transparent:true,opacity:.28,depthWrite:false}),0,-.72,1.6,c.aR,16);b.rotation.x=Math.PI/2;b.castShadow=b.receiveShadow=false});
const brief=box(1.05,.75,.25,'#6b3d22',0,-1.0,0.05,DOL.aR,.05);brief.visible=false;
// duck
const duck=new T.Group();s.add(duck);box(1.7,1.1,2,'#ffd23e',0,.6,0,duck,.45);const dh=new T.Group();dh.position.set(0,1.2,.6);duck.add(dh);box(1.2,1.15,1.15,'#ffd23e',0,.4,0,dh,.45);const bk1=box(.8,.16,.7,'#f08a2c',0,.38,.75,dh,.07),bk2=box(.8,.14,.65,'#f08a2c',0,.2,.72,dh,.07),mo=box(.6,.3,.3,'#7a1c1c',0,.28,.5,dh,.1);for(const x of[-.35,.35]){box(.26,.32,.1,'#fff',x,.68,.54,dh,.1);box(.13,.17,.1,'#111',x,.68,.58,dh,.05)}box(.5,.5,.5,'#ffd23e',0,1,-1,duck,.2);
const cars=['#e0483e','#3c8fd8','#f2c230','#5cb85a','#f078b0'].map(c=>{const v=new T.Group();s.add(v);box(1.7,.5,1,c,0,.45,0,v,.16);box(.9,.45,.86,'#dff2ff',-.1,.85,0,v,.14);for(const x of[-.55,.55])for(const z of[-.5,.5]){const w=cyl(.25,.25,.2,'#26262e',x,.25,z,v,14);w.rotation.x=Math.PI/2}for(const z of[-.3,.3])box(.1,.18,.18,M('#fff8c0',{emissive:'#ffe880',emissiveIntensity:1.5}),-.86,.5,z,v,.04);return v});
const ring=new T.Group();s.add(ring);{const m=new T.Mesh(new T.TorusGeometry(.24,.06,10,24),M('#ffd23e',{metalness:.3,roughness:.3}));ring.add(m);box(.22,.22,.22,M('#a8f0ff',{emissive:'#60d8ff',emissiveIntensity:.9}),0,.34,0,ring,.04).rotation.z=.78}
const poster=new T.Group();s.add(poster);{const k=document.createElement('canvas');k.width=300;k.height=380;const q=k.getContext('2d');q.fillStyle='#fff6dc';q.fillRect(0,0,300,380);q.fillStyle='#c8302a';q.font='700 62px Fredoka';q.textAlign='center';q.fillText('MISSING',150,70);q.fillStyle='#6a9a48';q.fillRect(95,170,110,120);q.fillRect(105,110,90,70);q.fillStyle='#4f7c36';q.fillRect(90,100,120,24);q.fillStyle='#3a241a';q.fillText('1994',150,355);const t=new T.CanvasTexture(k);t.colorSpace=T.SRGBColorSpace;const m=new T.Mesh(new T.PlaneGeometry(1.5,1.9),new T.MeshStandardMaterial({map:t,side:2}));poster.add(m)}
// ---- people
const mk=o=>{const c=person(o);s.add(c.g);return c};
const N=mk({top:'#ffb52e',sleeve:'#ffb52e',leg:'#3f5c94',shoe:'#fff',hair:'long',hairC:'#2e1d1a',hat:'band',hatC:'#e0483e',skin:'#e8b48c'});N.o.scale=.84;
const G=mk({top:'#8a5fb0',sleeve:'#8a5fb0',skirt:'#6a4890',leg:'#d8c8b8',hair:'bun',hairC:'#dcdce4',glasses:1,collar:'#fff',scale:.92,apron:'#f6e8f0'});
const BOY=mk({top:'#3c8fd8',leg:'#4a3a5c',hair:'short',hairC:'#8a5a34',hat:'cap',hatC:'#5cb85a',scale:.62});
const KD=[mk({top:'#d8483c',leg:'#38507c',hairC:'#c9973a',scale:.86}),mk({top:'#5cb85a',leg:'#5b4630',hair:'braids',hairC:'#a8602c',scale:.82,skin:'#f6d3b3'}),mk({top:'#5a6fa8',leg:'#2c3038',hairC:'#1e1a18',scale:.88,skin:'#c08a62'})];
const NB=mk({top:'#d8842e',sleeve:'#f0c39c',leg:'#4a4a54',apron:'#fff',stache:'#5a3520',hair:'short'}),TE=mk({top:'#3f7f6a',leg:'#38383e',hair:'bun',hairC:'#7a4a2a',glasses:1}),CZ=mk({top:'#e87aa8',leg:'#6a4890',hair:'braids',hairC:'#e0b040',scale:.66});
const nina=(sc)=>N.g.scale.setScalar(sc);
// snow + fireworks
const SN=400,sg=new T.InstancedMesh(new T.SphereGeometry(.09,6,5),new T.MeshBasicMaterial({color:'#fff'}),SN);s.add(sg);sg.frustumCulled=false;const mm=new T.Matrix4();
const snow=(T_,frz)=>{sg.visible=true;const c=cam.position;for(let i=0;i<SN;i++){const x=(h1(i)*44-22),z=c.z-6-h1(i+500)*36,y=18-((h1(i+900)*18+(frz??T_)*(1.6+h1(i+70)))%18);mm.makeTranslation(x+Math.sin(T_+i)*.4,y,z);sg.setMatrixAt(i,mm)}sg.instanceMatrix.needsUpdate=true};
const FW=700,fg=new T.InstancedMesh(new T.SphereGeometry(.42,6,5),new T.MeshBasicMaterial({color:'#fff',toneMapped:false,fog:false}),FW);s.add(fg);fg.frustumCulled=false;const cc=new T.Color();for(let i=0;i<FW;i++)fg.setColorAt(i,cc.set('#fff'));
const fire=(t,z=-46,y0=30)=>{fg.visible=true;for(let b=0;b<10;b++){const st=b*.24,q=(t-st)%2.4;const cx=(h1(b*3)-.5)*34,cy=y0+(h1(b*7)-.4)*15;for(let j=0;j<70;j++){const i=b*70+j;if(t<st||q>1.5){mm.makeScale(0,0,0)}else{const u=j/70*2-1,a=j*2.4,r=11*(1-Math.exp(-q*3.2)),w=Math.sqrt(1-u*u);const k=Math.max(0,1-q/1.5);mm.makeScale(k,k,k);mm.setPosition(cx+Math.cos(a)*w*r,cy+u*r-q*q*1.6,z+Math.sin(a)*w*r)}fg.setMatrixAt(i,mm);fg.setColorAt(i,cc.set(['#ff5a4a','#ffd23e','#5ac8ff','#ff8ad0','#8aff9a'][b%5]))}}fg.instanceMatrix.needsUpdate=true;fg.instanceColor.needsUpdate=true};

let shake=0,label=null,big=null,flash=0,zz=null,small=0;const T3=T.Vector3;
function look(p,t,f=42){cam.position.set(...p);cam.fov=f;cam.up.set(0,1,0);cam.lookAt(...t);cam.updateProjectionMatrix()}
const mv=(p,a,b,ta,tb=ta,f=42,f2=f,e=ez)=>look(L3(a,b,e(p)),L3(ta,tb,e(p)),lerp(f,f2,e(p)));
const SETS=[street,room,bed,kitchen,hall,cls];const set=g=>{for(const x of SETS)x.visible=x==g};
const h1=i=>{const x=Math.sin(i*127.1)*43758.5453;return x-Math.floor(x)};
const ex=(o,x,y,z,ry=0,sc=1)=>{o.visible=true;o.position.set(x,y,z);o.rotation.set(0,ry,0);o.scale.setScalar(sc)};
const talk=(c,n,t)=>c.face(Math.sin(t*19)>-.2?'talk':n,t);
const shut=(c,n='talk')=>c.face(n,((31-c.id*.37)%3.1+.02)/.9);          // eyes closed, any mouth
Object.assign(P,{tv:['#1b2550','#33457c','#ffd8a0',2.1,'#ffe8cc','#a87850',1.7,[8,26,22]],moon:['#141c3c','#28345f','#b8c8ff',1.5,'#aab4ea','#5f5a80',1.6,[10,24,18]]});
// couch, TV, things
couch.visible=false;const sofa=new T.Group();room.add(sofa);sofa.position.set(0,0,-1);box(8.4,1.5,3.6,'#d88a3c',0,1.15,.1,sofa,.35);box(8.4,3.6,1.1,'#c87a30',0,3,-1.6,sofa,.4);for(const x of[-4.1,4.1])box(1.2,2.7,3.7,'#c87a30',x,1.7,.1,sofa,.4);for(const x of[-1.95,1.95])box(3.7,.5,3.2,'#e49a4c',x,1.95,.25,sofa,.22);for(const x of[-3.6,3.6])for(const z of[-1.2,1.3])box(.4,.5,.4,'#5a3420',x,.25,z,sofa,.05);box(1.5,1.5,.5,'#3c78c8',2.7,2.95,-.75,sofa,.3).rotation.z=.2;
const side=new T.Group();room.add(side);side.position.set(5.6,0,-1);cyl(1.1,1.1,.2,'#7a5030',0,2.4,0,side,28);cyl(.2,.4,2.3,'#6b4428',0,1.2,0,side,12);
const rem=new T.Group();s.add(rem);box(.42,.2,1.25,'#22242c',0,0,0,rem,.07);box(.16,.08,.16,'#ff4a3a',0,.1,-.42,rem,.03);for(let i=0;i<6;i++)box(.1,.07,.1,'#dfe4ea',(i%2-.5)*.18,.1,-.12+Math.floor(i/2)*.2,rem,.02);
const tvc=document.createElement('canvas');tvc.width=768;tvc.height=480;const tvT=new T.CanvasTexture(tvc);tvT.colorSpace=T.SRGBColorSpace;const tv=new T.Group();s.add(tv);box(8.4,5.5,.5,'#1c1e26',0,5.4,0,tv,.15);{const m=new T.Mesh(new T.PlaneGeometry(7.8,4.9),new T.MeshBasicMaterial({map:tvT,toneMapped:false}));m.position.set(0,5.4,.27);tv.add(m)}box(9,2,2.2,'#7a5030',0,1,0,tv,.1);box(1.2,.8,.4,'#1c1e26',0,2.4,0,tv,.05);
function tvd(t,txt){const q=tvc.getContext('2d');q.fillStyle='#ffcf5a';q.fillRect(0,0,768,480);q.fillStyle='#ffe08c';for(let i=0;i<9;i++)q.fillRect(i*96,0,48,480);q.fillStyle='#e0503c';q.fillRect(0,360,768,120);
 const b=Math.sin(t*9)*8;q.fillStyle='#fff';q.fillRect(290,250,190,120);q.fillStyle='#f0c39c';q.beginPath();q.roundRect(300,120+b,170,150,30);q.fill();q.fillStyle='#fff';q.beginPath();q.roundRect(295,70+b,180,66,16);q.fill();for(const x of[325,385,445]){q.beginPath();q.arc(x,66+b,46,0,7);q.fill()}
 q.fillStyle='#221814';for(const x of[345,425]){q.beginPath();q.arc(x,180+b,11,0,7);q.fill()}q.beginPath();q.ellipse(355,215+b,36,11,.25,0,7);q.ellipse(415,215+b,36,11,-.25,0,7);q.fill();q.fillStyle='#8a1c1c';q.beginPath();q.ellipse(385,240+b,24,6+14*Math.abs(Math.sin(t*14)),0,0,7);q.fill();
 q.fillStyle='#4a5a6a';q.beginPath();q.roundRect(540,270,180,110,18);q.fill();q.fillRect(515,290,230,18);q.strokeStyle='#fff';q.lineWidth=10;q.lineCap='round';for(let i=0;i<3;i++){q.beginPath();for(let j=0;j<8;j++){const y=250-j*18,x=580+i*50+12*Math.sin(j*.9+t*5+i);j?q.lineTo(x,y):q.moveTo(x,y)}q.stroke()}
 if(txt){q.fillStyle='#17120f';q.fillRect(0,392,768,88);q.fillStyle='#ffe04a';q.font='700 62px Fredoka';q.textAlign='center';q.fillText('¡QUÉ RICO!  ¡MÁS SAL!',384,458)}tvT.needsUpdate=true}
const cat=new T.Group();s.add(cat);const co='#f0943c';box(1,.95,1.9,co,0,1.05,0,cat,.3);const ch=new T.Group();ch.position.set(0,1.6,1.1);cat.add(ch);box(1.15,1,.95,co,0,.35,0,ch,.28);for(const x of[-.36,.36]){const e=box(.36,.36,.2,co,x,.92,0,ch,.05);e.rotation.z=.78;box(.16,.24,.06,'#1b1310',x*.72,.46,.48,ch,.05)}box(.2,.12,.1,'#f07a94',0,.24,.5,ch,.04);box(.5,.08,.05,'#241812',0,.7,.48,ch,.02);const clg=[];for(const x of[-.3,.3])for(const z of[-.6,.6]){const l=new T.Group();l.position.set(x,.75,z);cat.add(l);box(.3,.8,.3,co,0,-.35,0,l,.1);clg.push(l)}const ctl=new T.Group();ctl.position.set(0,1.3,-.9);cat.add(ctl);box(.24,1.4,.24,co,0,.6,0,ctl,.1);const suit=new T.Group();s.add(suit);box(1.5,1.05,.5,'#8a4a2c',0,.55,0,suit,.1);box(.5,.24,.14,'#5a2c18',0,1.2,0,suit,.05);for(const x of[-.45,.45])box(.14,1.07,.53,'#e8c050',x,.55,0,suit,.02);
const catAt=(x,z,ry,T_,w=1,y=0)=>{ex(cat,x,y,z,ry);clg.forEach((l,i)=>l.rotation.x=w*.7*Math.sin(T_*13+(i%3?3.14:0)));ctl.rotation.set(-.25,0,.35*Math.sin(T_*5));ch.rotation.set(0,0,0)};
const broom=new T.Group();s.add(broom);cyl(.11,.11,5,'#c89a5c',0,0,0,broom,12);box(1.5,.35,.5,'#c8473c',0,2.6,0,broom,.08);for(let i=0;i<7;i++)box(.2,1,.42,i%2?'#f2d27a':'#e4bc5c',-.63+i*.21,3.2,0,broom,.04);
const crk=[];for(let i=0;i<11;i++){const v=new T.Group();s.add(v);box(.5,.09,.5,'#e8b860',0,0,0,v,.03);for(const a of[-.12,.12])for(const b of[-.12,.12])box(.05,.03,.05,'#a87430',a,.05,b,v,.01);crk.push(v)}
// bedroom door (light behind) and night lamp
box(4.4,8.2,.4,'#f4eee2',10,4.1,-6.95,bed,.05);const glow=box(3.6,7.6,.44,M('#ffe0a0',{emissive:'#ffc860',emissiveIntensity:.9}),10,3.8,-6.93,bed,.03);const bdoor=new T.Group();bdoor.position.set(8.2,0,-6.6);bed.add(bdoor);box(3.6,7.6,.3,'#2f7a6a',1.8,3.8,0,bdoor,.08);box(.3,.3,.4,'#e8c050',3.2,3.7,.15,bdoor,.12);
const all=[];const ALLP=[N,G,BOY,...KD,NB,TE,CZ];
const DAD=person({top:'#4f9a78',sleeve:'#4f9a78',leg:'#5a6fa8',shoe:'#fff',hair:'short',hairC:'#4a2c1c',stache:'#4a2c1c',skin:'#e8b48c',scale:1.08});s.add(DAD.g);ALLP.push(DAD);DAD.lR.children[1].material=M('#e8b48c');
const NS=.84;
// sleeping dad on the sofa: breath 0..1
const br=T_=>.5+.5*Math.sin(T_*2.6);
function nap(T_,x=0,k=1){DAD.at(x,-.55,0,.42).sit();const b=br(T_);DAD.body.rotation.x=-.16-.04*b;DAD.head.rotation.x=-.2-.12*b*k;DAD.head.rotation.z=.13;DAD.arm(-1,.35,.28);DAD.arm(1,.75,-.35);DAD.leg(-1,1.4,.12);DAD.leg(1,1.4,.12);shut(DAD,b>.45?'talk':'soft');zz=1}
const headW=()=>{const v=new T3(.75,1.25,.4);DAD.g.updateMatrixWorld(true);return DAD.head.localToWorld(v)};
const faceAt=(x,y,z)=>{DAD.g.updateMatrixWorld(true);return DAD.head.localToWorld(new T3(x,y,z))};
function crackers(n,T_,fall=0){DAD.g.updateMatrixWorld(true);const spots=[[-.36,.82],[.36,.82],[0,1.02],[-.36,.3],[.36,.3],[0,.52]];for(let i=0;i<n;i++){const c=crk[i];const flat=i<6;const p=flat?faceAt(spots[i][0],spots[i][1],.7):faceAt((i%2-.5)*.08,1.42+(i-6)*.11,.1);c.visible=true;c.position.copy(p);DAD.head.getWorldQuaternion(c.quaternion);if(flat)c.rotateX(Math.PI/2);else c.rotateY(i*.5)}}
const wrem=()=>{ex(rem,1.55,2.35,.95,-.35)};
const rm=l=>{light(l);set(room)};
const SH=[];const sh=(k,f,fn)=>SH.push({k,f,fn});
sh('p0',0,(t,p,T)=>{rm('tv');nap(T);wrem();mv(p,[0,4.5,7.6],[0,4.5,6.4],[.05,4.45,-1],[.05,4.55,-1],42)});
sh('p1',0,(t,p,T)=>{rm('tv');nap(T,-1.3);nina(NS);N.at(1.35,2.6,-.12).idle(T);N.arm(-1,1.35,.55);N.face('neutral',T);mv(p,[.1,4.4,11.6],[.1,4.4,10.8],[0,3.7,0],[0,3.7,0],54)});
sh('p2',0,(t,p,T)=>{rm('tv');nap(T);zz=null;mv(p,[0,4.95,3.5],[0,4.95,2.7],[0,4.95,-1],[0,4.95,-1],38)});
sh('p3',0,(t,p,T)=>{rm('tv');nap(T);zz=null;shut(DAD,'talk');mv(p,[.1,5.0,3],[.05,5.0,2.1],[0,4.95,-1],[0,5.1,-1],36)});
sh('p4',0,(t,p,T)=>{rm('tv');nap(T,0,2.2);shake=.05*br(T);const b=br(T);sofa.rotation.z=.012*Math.sin(T*40)*b;tree.rotation.z=.05*Math.sin(T*33)*b;mv(p,[2.4,4.6,12.4],[1.6,4.4,11],[.4,3.6,-1],[.3,3.6,-1],44)});
sh('p4',.58,(t,p,T)=>{light('room');set(hall);door.rotation.y=-1.7;const z=lerp(1.6,-2.6,p);catAt(-3.6+(1-p)*.8,z,Math.PI+.2,T);ch.rotation.y=lerp(.5,2.5,ez((p-.25)*3.5));ch.rotation.x=-.1;ctl.rotation.set(-.5,0,1.1+.2*Math.sin(T*5));ex(suit,-2.3+(1-p)*.8,.35+.12*Math.abs(Math.sin(T*8)),z-.1,1.7);mv(p,[-1.2,2.8,7.4],[-1.8,2.6,6],[-3,1.7,-1],[-3.2,1.6,-3],42)});
sh('q0',0,(t,p,T)=>{rm('tv');nap(T,-.5);wrem();nina(NS);N.at(3.5,.9,-1.15);N.arm(-1,lerp(.6,1.2,ez(p*1.3)),-.1);N.body.rotation.x=.22;N.face('worried',T);mv(p,[1.6,4.8,10.6],[1.5,4.4,9.2],[1.2,3.7,-.2],[1.2,3.5,.2],50)});
sh('q0',.62,(t,p,T)=>{rm('tv');nap(T,-.5);zz=null;wrem();const hd=box0h;hd.visible=true;hd.position.set(lerp(3.2,2.05,ez(p*1.2)),2.75,1.15);hd.rotation.set(0,0,.12);mv(p,[2,3.9,5],[1.8,3.5,3.9],[1.6,2.4,.9],[1.6,2.4,.9],38)});
sh('da0',0,(t,p,T)=>{rm('tv');nap(T,-.3);zz=null;DAD.body.rotation.x=.06;DAD.head.rotation.x=.02;DAD.head.rotation.z=0;DAD.arm(1,2.5,.25+.1*Math.sin(T*18));wrem();shut(DAD,Math.sin(t*19)>-.2?'talk':'annoyed');if(t<.2)shake=.12;mv(clamp(t*3),[.2,4.7,6.4],[.1,4.8,4.9],[0,4.6,-.6],[0,4.9,-.6],40)});
sh('q1',0,(t,p,T)=>{rm('tv');sofa.visible=false;side.visible=false;ex(tv,0,0,-4.6,0,.62);tvd(T,0);mv(p,[0,3.8,9.8],[0,3.6,8.8],[0,3.2,-4],[0,3.2,-4],42)});
sh('q2',0,(t,p,T)=>{rm('tv');sofa.visible=false;side.visible=false;ex(tv,0,0,-4.6,0,.62);tvd(T,1);mv(p,[0,3.5,8.4],[0,3.5,7.9],[0,3.2,-4],[0,3.2,-4],42)});
sh('q3',0,(t,p,T)=>{rm('tv');nap(T,-1.2);nina(NS);N.at(1.35,-.35,0,.6).sit();N.head.rotation.x=0;N.arm(-1,.7,-.2);N.arm(1,.7,-.2);N.face('neutral',T);if(p>.45)N.head.rotation.y=-.5*ez((p-.45)*5)*(p<.8?1:0);mv(p,[0,4.6,10.6],[0,4.5,9.6],[0,3.9,-.5],[0,3.9,-.5],52)});
sh('q4',0,(t,p,T)=>{light('snow');set(street);fire(t+.6,-46,24);snow(T);mv(p,[0,5,18],[0,5,16],[0,13,-20],[0,12,-20],50)});
sh('q4',.5,(t,p,T)=>{rm('dim');nap(T);const c=['#ff6a5a','#ffd84a','#6ad0ff','#ff9ae0','#9aff9a'][Math.floor(T*5)%5];hemi.color.set(c);hemi.intensity=1.6+1.6*(1-(T*5%1));sun.color.set(c);shake=.06*(1-(T*5%1));mv(p,[1.6,4.6,10.4],[1,4.5,9],[.2,3.9,-1],[.1,4,-1],42)});
sh('q5',0,(t,p,T)=>{rm('dim');nap(T);mv(p,[0,4.7,6],[0,4.7,5],[0,4.6,-1],[0,4.65,-1],40)});
sh('q6',0,(t,p,T)=>{rm('tv');nap(T,0,.4);zz=null;shut(DAD,'soft');CZ.g.scale.setScalar(.8);CZ.at(2.5,.9,-.95);CZ.arm(-1,1.75+.2*Math.sin(T*16),-.1);CZ.body.rotation.x=.12;CZ.face('grin',T);crackers(Math.min(11,Math.floor(p*9)+1),T);mv(p,[1,5,10.4],[1,4.9,9.4],[1,4.2,-.4],[1,4.3,-.4],50)});
sh('q6',.62,(t,p,T)=>{rm('tv');nap(T,0,.4);zz=null;shut(DAD,'soft');crackers(Math.min(11,8+Math.floor(p*5)),T);mv(p,[.3,5.4,5.4],[.1,5.3,4],[0,5.1,-1],[0,5.15,-1],40)});
sh('q7',0,(t,p,T)=>{rm('tv');nap(T,0,1.4);crackers(11,T);if(t>.95){const q=t-.95;crk[10].position.y-=4*q*q;crk[10].position.x+=q*1.6;crk[10].rotation.z+=q*6}mv(clamp(t/1.8),[0,4.9,8],[0,4.9,6.6],[0,4.6,-1],[0,4.7,-1],42)});
const inBed=(T,up=1)=>{nina(NS);N.at(-2.5,-4.6,0,.92+.05).sit();N.leg(-1,1.55);N.leg(1,1.55);if(!up){N.r.rotation.x=-1.4}};
const bun=()=>{B.at(-.75,-4.5,-.05,2.55,1).sit()};
sh('s0',0,(t,p,T)=>{light('moon');set(bed);inBed(T);bun();const q=ez(clamp((t-.55)*5));N.body.rotation.x=-1.25*(1-q);N.head.rotation.x=0;N.face(q<.6?'worried':'scared',q<.6?((31-N.id*.37)%3.1+.02)/.9:T);N.arm(-1,.5,.05);N.arm(1,.5,.05);mv(p,[.6,7.6,7],[-.8,6.4,4.4],[-2.2,3.7,-4],[-2.2,4.4,-4.4],42)});
sh('s1',0,(t,p,T)=>{light('moon');set(bed);inBed(T);bun();N.arm(-1,1.5,-.6);N.arm(1,1.5,-.6);N.face('worried',T);mv(p,[-2.4,5.2,2.4],[-2.4,5.1,1.6],[-2.3,4.6,-4.5],[-2.3,4.65,-4.5],40)});
sh('s2',0,(t,p,T)=>{light('moon');set(bed);inBed(T);bun();N.face('sad',T);N.arm(-1,1.1,-.45);N.arm(1,1.1,-.45);mv(p,[-1.9,5.2,1],[-2.1,5.1,.4],[-2.4,4.55,-4.5],[-2.45,4.6,-4.5],38)});
sh('s3',0,(t,p,T)=>{light('moon');set(bed);inBed(T);small=1;N.face(t<.45?'talk':'sad',T);if(t<.45)N.face('talk',.9);mv(clamp(t/.8),[-2.5,5.1,.1],[-2.5,5.1,-.5],[-2.5,4.6,-4.5],[-2.5,4.65,-4.5],38)});
sh('u0',0,(t,p,T)=>{rm('dim');for(let i=0;i<11;i++){const q=Math.max(0,t-.02);ex(crk[i],(h1(i)-.5)*2.6*(1+q),Math.max(2.4,5.2+h1(i+9)*1.2+3.4*q-9*q*q),-.4+(h1(i+5)-.5),T*6+i,1);crk[i].rotation.set(T*7+i,i,T*5)}const n=Math.max(0,1-t*5);if(n>0){DAD.at(lerp(4,0,n),-.4,1.2,.4);DAD.face('shock',T)}smokeP(t);mv(p,[0,4.4,9.6],[0,4.2,9],[0,3.6,-1],[0,3.4,-1],42);if(t<.15)shake=.1});
sh('u0',.42,(t,p,T)=>{light('moon');set(bed);bdoor.rotation.y=-2.35;const q=ez(clamp(t*4.5));DAD.at(lerp(12.6,10,q),-5,-.18);DAD.r.rotation.z=.28*Math.sin(Math.min(1,t*3)*Math.PI);DAD.arm(-1,1.3,.12);DAD.arm(1,.5,.5);hold(T);DAD.face('shock',T);if(t<.25)shake=.12;mv(clamp(t*1.4),[8.6,5,8],[8.9,4.9,6.4],[9.8,3.9,-5],[9.7,4,-5],46)});
const hold=(T,a=.1)=>{DAD.g.updateMatrixWorld(true);const h=DAD.aL.children[1].getWorldPosition(new T3());ex(broom,h.x,h.y+.5,h.z+.1);broom.rotation.set(0,DAD.g.rotation.y,a)};
{const sk=DAD.lL.children[1];sk.geometry.computeBoundingBox();const q=sk.geometry.boundingBox,w=q.max.x-q.min.x,d=q.max.z-q.min.z,h=q.max.y-q.min.y;for(const k of[.25,-.05]){const b=box(w*1.04,h*.16,d*1.04,'#e0503c',sk.position.x,sk.position.y+h*k,sk.position.z,DAD.lL,.03)}}
const inDoor=()=>{light('moon');set(bed);bdoor.rotation.y=-2.35;DAD.at(10,-5,-.1);DAD.arm(-1,1.3,.12);DAD.arm(1,.15,.1)};
sh('u1',0,(t,p,T)=>{inDoor();hold(T);DAD.lR.rotation.x=-.12*Math.abs(Math.sin(T*11));DAD.face('determined',T);mv(p,[9.4,1.6,1.8],[9.5,1.4,.8],[10,.1,-5],[10,0,-5],38)});
sh('u2',0,(t,p,T)=>{inDoor();hold(T,.1+.05*Math.sin(T*8));DAD.face('determined',T);mv(p,[9.4,3.6,6.4],[9.5,3.7,5.4],[9.7,4,-5],[9.7,4.1,-5],48)});
sh('db0',0,(t,p,T)=>{inDoor();hold(T);DAD.face(Math.sin(t*19)>-.2?'talk':'shock',.7);mv(clamp(t*2),[9.8,5,2.2],[9.9,5,1],[10,4.95,-5],[10,5,-5],40)});
sh('db1',0,(t,p,T)=>{light('moon');set(bed);inBed(T);bun();N.head.rotation.y=.7;N.face(p<.6?'worried':'soft',T);DAD.at(2.6,-3.2,-.9+.75*Math.sin(T*6));DAD.arm(-1,1.3,.1);DAD.arm(1,.3,.15);hold(T);DAD.face('determined',T);mv(p,[.8,5.6,11.4],[.6,5.4,10.6],[.1,3.9,-3],[.1,3.9,-3],54)});
const byBed=(T)=>{DAD.at(1.15,-1.6,.12,-1.62).sit();DAD.leg(-1,1.5,.05);DAD.leg(1,1.5,.05);DAD.arm(-1,.55,.12);DAD.arm(1,.55,.12)};
sh('v0',0,(t,p,T)=>{light('moon');set(bed);inBed(T);bun();N.head.rotation.y=.3;talk(N,'soft',t);mv(p,[-1.3,5.4,3.4],[-1.7,5.2,2],[-2.1,4.5,-4.5],[-2.2,4.6,-4.5],40)});
sh('v1',0,(t,p,T)=>{light('moon');set(bed);inBed(T);bun();N.head.rotation.y=.6;N.face('soft',T);byBed(T);const q=ez(p*2.2);DAD.g.position.y=lerp(.2,-1.62,q);DAD.leg(-1,1.5*q);DAD.leg(1,1.5*q);DAD.head.rotation.y=-.35;DAD.face('soft',T);ex(broom,3.4,2.4,-4.5,0);broom.rotation.z=-.12;mv(p,[-.2,4.8,11.4],[-.3,4.4,10.4],[-.6,3.2,-2.4],[-.6,2.8,-2.4],50)});
sh('v1',.62,(t,p,T)=>{light('moon');set(bed);byBed(T);p<.45?DAD.face('soft',.6):shut(DAD,'soft');DAD.head.rotation.x=-.08*ez(p*2);mv(p,[1.1,2.9,5.6],[1.1,2.8,4.6],[1.15,2.5,-1.6],[1.15,2.5,-1.6],40)});
sh('dc0',0,(t,p,T)=>{light('moon');set(bed);byBed(T);shut(DAD,t<.4?'talk':'happy');DAD.head.rotation.x=-.08;mv(clamp(t/1.1),[1.1,2.8,4.4],[1.1,2.8,3.4],[1.15,2.55,-1.6],[1.15,2.55,-1.6],40)});
sh('dc1',0,(t,p,T)=>{light('moon');set(bed);inBed(T);B.at(-1.2,-4.3,-.2,2.55,1).sit();N.body.rotation.x=-.75;N.head.rotation.x=.25;N.head.rotation.y=.3;shut(N,'soft');N.arm(1,.8,-.1);byBed(T);const b=br(T);DAD.head.rotation.x=-.12-.1*b;DAD.head.rotation.z=-.12;if(t<.45)shut(DAD,'talk');else{shut(DAD,b>.45?'talk':'soft');zz=1}catAt(3.4,-.2,-1.0,0,0,-.42);clg.forEach(l=>l.rotation.x=1.5);ex(suit,4.6,0,-1.6,-.3);ch.rotation.x=.12+.05*b;ctl.rotation.set(-1.2,.5,.6);ex(broom,5.6,2.4,-5.6,0);broom.rotation.z=-.1;mv(clamp(t/2.6),[.5,4.2,10],[.3,4.4,12],[.4,2.8,-2],[.1,3,-2.4],54)});
const box0h=box(.8,.62,1.1,'#e8b48c',0,0,0,s,.1);const extras=[fbox,clk,duck,ring,poster,sg,fg,...cars,cat,suit,rem,tv,broom,...crk,box0h];
const smokeP=t=>{};
const K2=Object.fromEntries(TL.L.map(l=>[l.k,l]));SH.forEach(x=>{const l=K2[x.k];if(!l)console.log('NO',x.k);x.s=(l==TL.L[0]?0:l.s-.07)+x.f*(l.e-l.s)});SH.forEach((x,i)=>x.e=SH[i+1]?.s??TL.dur);
const words=[];TL.L.forEach(l=>l.w.forEach(([w,t],i)=>words.push({w,t,e:l.w[i+1]?.[1]??l.e+.12,c:l.clip})));words.forEach((w,i)=>{if(words[i+1])w.e=Math.min(w.e,words[i+1].t)});
const RED=/^(snoring|loud|fireworks|yell)$/i,GOLD=/^(dad|never|asleep|remote|spanish|eleven|whispered|sock|broom)$/i;
function outline(t,x,y,px,col,lw=.2){g.font=`700 ${px}px Fredoka`;g.textAlign='center';g.lineJoin='round';g.strokeStyle='#17120f';g.lineWidth=px*lw;g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=18;g.shadowOffsetY=6;g.strokeText(t,x,y);g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetY=0;g.fillStyle=col;g.fillText(t,x,y)}
window.INFO={dur:TL.dur,shots:SH.map(x=>[x.k,x.f,+x.s.toFixed(2),+x.e.toFixed(2)])};
window.frame=(T,q=.93,cap=1)=>{const x=SH.findLast(v=>T>=v.s)||SH[0];for(const c of[...ALLP,...toys])c.g.visible=false;for(const o of extras)o.visible=false;lamp.visible=false;pouf.visible=false;brief.visible=false;sofa.visible=side.visible=true;sofa.rotation.z=tree.rotation.z=0;door.rotation.y=0;bdoor.rotation.y=0;nina(NS);shake=0;label=null;zz=null;small=0;flash=0;
 const t=T-x.s;x.fn(t,clamp(t/(x.e-x.s)),T);
 if(shake){cam.position.x+=shake*Math.sin(T*83);cam.position.y+=shake*Math.sin(T*97+1)}
 cam.updateMatrixWorld();const d=new T3();cam.getWorldDirection(d);const f=cam.position.clone().addScaledVector(d,20);f.y=0;const wide=cam.position.y>12?34:24;Object.assign(sun.shadow.camera,{left:-wide,right:wide,top:wide,bottom:-wide,near:1,far:140});sun.shadow.camera.updateProjectionMatrix();sun.target.position.copy(f);sun.position.set(f.x+sunDir[0]*1.6,sunDir[1]*1.6,f.z+sunDir[2]*1.6);
 fill.position.copy(cam.position);fill.target.position.copy(cam.position).add(d);r.render(s,cam);g.drawImage(gl,0,0);
 const v=g.createRadialGradient(W/2,H/2,H*.38,W/2,H/2,H*.72);v.addColorStop(0,'rgba(20,10,0,0)');v.addColorStop(1,'rgba(20,10,0,.34)');g.fillStyle=v;g.fillRect(0,0,W,H);
 if(flash){g.fillStyle=`rgba(255,250,235,${flash})`;g.fillRect(0,0,W,H)}
 if(zz){const v=headW().project(cam),X=(v.x+1)*W/2,Y=(1-v.y)*H/2;for(let i=0;i<3;i++){const u=(T*.45+i/3)%1;g.save();g.globalAlpha=Math.min(1,u*5,(1-u)*3);g.translate(X+30+u*190+22*Math.sin(u*9+i),Y-u*330);g.rotate(.2*Math.sin(u*7+i));outline('Z',0,0,70+u*110,'#cfe6ff',.16);g.restore()}}
 if(cap){
 if(label){const k=ez(label[1]*6);g.save();g.translate(W/2,430);g.scale(k,k);outline(label[0],0,0,label[0].length>8?84:104,label[2],.18);g.restore()}
 const w=words.find(w=>T>=w.t-.03&&T<w.e);if(w){const a=clamp((T-w.t+.03)/.09),sc=.78+.22*a+.08*Math.sin(a*Math.PI);let tx=w.w.replace(/[.,!?:"]+$/,'').replace(/^"/,'').replace(/\.\.\.$/,'');const bare=tx.toLowerCase();const red=RED.test(bare),gd=GOLD.test(bare);if(red)tx=tx.toUpperCase();const col=red?'#ff4a3d':gd?'#ffd23e':w.c[0]=='d'?'#9fd4ff':'#fff';g.save();g.translate(W/2,1370);g.scale(sc,sc);outline(tx,0,0,red?142:small?92:124,col);g.restore()}}
 return c2.toDataURL('image/jpeg',q)};
window.ready=1;
