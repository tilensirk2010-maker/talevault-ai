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
const all=[];const mk=o=>{const c=person(o);s.add(c.g);all.push(c);return c};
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
const extras=[fbox,clk,duck,ring,poster,sg,fg,...cars];
// ---- helpers
let shake=0,label=null,big=null,flash=0;
function look(p,t,f=42){cam.position.set(...p);cam.fov=f;cam.up.set(0,1,0);cam.lookAt(...t);cam.updateProjectionMatrix()}
const mv=(p,a,b,ta,tb=ta,f=42,f2=f,e=ez)=>look(L3(a,b,e(p)),L3(ta,tb,e(p)),lerp(f,f2,e(p)));
const SETS=[street,room,bed,kitchen,hall,cls];const set=g=>{for(const x of SETS)x.visible=x==g};
const h1=i=>{const x=Math.sin(i*127.1)*43758.5453;return x-Math.floor(x)};
const ex=(o,x,y,z,ry=0,sc=1)=>{o.visible=true;o.position.set(x,y,z);o.rotation.set(0,ry,0);o.scale.setScalar(sc)};
const talk=(c,n,t)=>c.face(Math.sin(t*19)>-.2?'talk':n,t);
const party=(T,spots,o={})=>spots.forEach(([i,x,z,ry=0,y=0],j)=>{const c=TY[i];c.at(x,z,ry+(h1(j)-.5)*.7,y,o.sc||1);c.dance(T)});
const RP=[[0,-3.6,-1.5],[1,3.4,-2],[2,-1.8,-3.6],[3,1.7,-3.8],[4,-4.4,1.6],[5,4.3,1.5],[6,-.1,-5],[7,3.9,-4.8],[8,-3.9,-4.7]];
const SP=[[1,-1.7,7],[0,1.8,6.6],[2,0,4],[4,-3.2,4],[5,3.2,3.4],[6,-1.5,1],[7,1.7,.6],[3,-4.4,.6],[8,4.6,0],[9,0,-2.4],[10,-3,-3],[11,3.1,-3.2],[12,-5,-5],[13,1.4,-6],[14,-1.8,-6.6],[15,4.8,-7]];
const duckAt=(x,y,z,ry,sc,op)=>{ex(duck,x,y,z,ry,sc);bk1.rotation.x=-.45*op;bk2.rotation.x=.4*op;mo.visible=op>.1;dh.rotation.x=-.25*op};
const pBtn=(f='open',sc=1.15)=>{B.at(0,0,0,.98,sc).sit();B.face(f);return B};
const rm=(l='room')=>{light(l);set(room);pouf.visible=true;pouf.position.set(0,0,0)};
const NS=.84;
function hug(x,z,ry,y=0,turn=2.3,face='happy',sc=NS){nina(sc);N.at(x,z,ry,y);const k=sc/NS,o=[0,1.18*k,1.05*k];B.at(x+Math.sin(ry)*o[2],z+Math.cos(ry)*o[2],ry+Math.PI,y+o[1],1);B.arm(-1,1.75,.12);B.arm(1,1.75,.12);B.leg(-1,.9,.45);B.leg(1,.9,.45);B.h.rotation.y=turn;B.h.rotation.x=-.05;B.face(face);N.arm(-1,1.15,-.5);N.arm(1,1.0,-.5)}
const carry=(up=0)=>{const ry=N.g.rotation.y,p=N.g.position;B.at(p.x+Math.sin(ry)*1.9,p.z+Math.cos(ry)*1.9,ry+Math.PI,p.y+.95+up);N.arm(-1,1.45+up*.25,-.22);N.arm(1,1.45+up*.25,-.22);return B};
const gr=(x,z,ry)=>G.at(x,z,ry);
const lampAt=()=>ex(lamp,-9.4+9.2,0,-.4,0,1);
const dinoAsk=(T,x=-1.9,z=.2)=>{lamp.visible=true;lamp.position.set(x+2.5,0,z);DIN.at(x,z,Math.PI/2-.35);DIN.r.position.y=-.3;DIN.leg(-1,1.5);DIN.leg(1,-.9);DIN.arm(1,1.55,-.1);DIN.arm(-1,1.35,-.1);DIN.h.rotation.x=-.12;DIN.h.rotation.z=.08*Math.sin(T*6);ex(ring,x+1.28,1.62+.05*Math.sin(T*7),z+.05,.6,1)};
const SH=[];const sh=(k,f,fn)=>SH.push({k,f,fn});
const box0=(x,z,ry=0,y=0,sc=1,st=1,f='open')=>{ex(fbox,x,y,z,ry,sc);if(st){B.at(x,z,ry,y+.42*sc,sc).sit();B.r.position.y=-.1;B.face(f)}};
// ---- SHOTS
sh('hook0',0,(t,p,T)=>{light('snow');set(street);party(T,SP);DIN.at(-1.45,8,.2,0,1.15);DIN.dance(T,3);ROB.at(1.6,7.6,-.15,0,1.15);ROB.dance(T,0);TY[2].at(.1,5.6,0,0,1.1);TY[2].dance(T,3);mv(p,[0,3.7,17.4],[0,3.5,16.8],[0,1.9,5],[0,1.8,5],42);snow(T)});
sh('hook0',.56,(t,p,T)=>{light('room');set(room);[[2,-1.25],[0,0],[5,1.25]].forEach(([i,x],j)=>{const c=TY[i];c.at(x,j==1?.4:0,0);const o=t>.12+j*.1;c.face(o?'happy':'closed');c.h.rotation.x=o?-.08:.3;if(o){c.arm(-1,.2,2.2);c.arm(1,.2,2.2);c.r.position.y=.25*Math.abs(Math.sin(t*9+j))}});mv(p,[0,2.6,8.4],[0,2.4,7],[0,1.7,0],[0,1.6,0],40)});
sh('hook1',0,(t,p,T)=>{rm();party(T,RP);pBtn();mv(p,[0,3.8,11],[0,3.4,7.4],[0,2,0],[0,2.05,0],42)});
sh('hook2',0,(t,p,T)=>{light('snow');set(street);nina(NS);const z=lerp(-3,5,p);N.at(0,z,0).walk(T,1.8);N.body.rotation.x=.18;N.face('scared',T);mv(p,[.8,3.8,z+9],[.2,3.6,z+8],[0,3.1,z],[0,3.1,z],42,42,x=>x);snow(T)});
sh('hook2',.5,(t,p,T)=>{light('room');set(room);cl(0,6.4,-6.6,1.5,11*60+59,t*6);mv(p,[0,6.4,3.5],[0,6.4,.5],[0,6.2,-6.6],[0,6.2,-6.6],42)});
sh('a0',0,(t,p,T)=>{light('snow');set(street);mv(p,[3,15,30],[1,10,24],[0,3,-10],[0,5,-14],50);snow(T)});
sh('a0',.55,(t,p,T)=>{light('snow');set(street);nina(NS);N.at(.6,2,.25).idle(T);N.arm(1,2.3,.2);N.head.rotation.x=-.25;N.face('happy',T);G.at(-1.5,1.4,.2).idle(T);G.head.rotation.x=-.2;G.face('soft',T);mv(p,[0,3.4,13],[0,3.6,11.6],[-.3,3.6,1.6],[-.3,3.8,1.6],42);snow(T)});
sh('a1',0,(t,p,T)=>{light('room');set(room);cl(0,6.4,-6.6,1.5,660,t*6);mv(p,[.6,6.2,4],[.2,6.3,2.4],[0,6.2,-6.6],[0,6.2,-6.6],42)});
sh('a1',.4,(t,p,T)=>{light('room');set(room);[[0,-7.7,4.75],[4,-6.2,4.75],[8,-4.7,4.75],[7,-7.7,7.55],[3,-6.2,7.55],[6,-4.7,7.55]].forEach(([i,x,y],j)=>{const c=TY[i];c.at(x,-5.6,.05,y).sit();const o=t>.2+j*.12;c.face(o?'open':'closed');c.h.rotation.x=o?0:.25});mv(p,[-6,7.8,5.2],[-6,7.6,3.2],[-6.2,7.1,-6],[-6.2,7.1,-6],42)});
const FZ=17.35;
sh('a2',0,(t,p,T)=>{light('room');set(room);const q=p<.62?FZ-(.62-p)*1.5:FZ;party(q,RP.map(r=>[r[0],r[1]*.62,r[2]+3]));if(p>=.62&&p<.72)flash=.35*(1-(p-.62)/.1);mv(p,[0,4.6,13.4],[0,4,11.4],[0,1.7,1],[0,1.8,1],42)});
sh('a3',0,(t,p,T)=>{light('dim');set(room);const c=TY[2],d=DIN,e=TY[4];d.at(-.2,0,.2);d.r.position.y=0;d.arm(-1,3,.2);d.arm(1,3,.2);d.face('happy');c.at(-.2,0,.2,2.15);c.r.rotation.z=.12;c.leg(-1,1.2);c.arm(-1,0,1.7);c.arm(1,0,2.4);c.face('joy');e.at(1.75,.2,-.4);e.b.rotation.x=.3;e.h.rotation.x=-.2;e.face('shock');mv(p,[-1.6,2.8,8.6],[1,2.6,8],[.4,2.2,0],[.4,2.2,0],42)});
const robFr=()=>{ROB.at(3,-2.42,Math.PI,3.9,1.25);ROB.arm(-1,2.7,.35);ROB.arm(1,3,.2);ROB.leg(-1,.9,.7);ROB.leg(1,.2,.5);ROB.h.rotation.y=2.5;ROB.h.rotation.x=.1;ROB.face('shock')};
sh('a4',0,(t,p,T)=>{light('mem');set(kitchen);robFr();mv(p,[1,5.4,10],[2,5.4,6.4],[3,4.4,-3],[3,4.9,-3],42)});
sh('a5',0,(t,p,T)=>{light('mem');set(kitchen);robFr();NB.at(-.6,-1.5,Math.PI-.75).idle(T);NB.arm(1,1.2+.1*Math.sin(T*8),-.3+.25*Math.cos(T*8));NB.head.rotation.y=-1.15;NB.face('neutral',T);mv(p,[.4,5.4,12],[.9,5.2,10],[1.2,4.1,-2.5],[1.4,4.1,-2.5],44)});
const army=(T,z0,look_)=>GR.forEach((c,i)=>{c.at(-2.2+(i%3)*2.2,z0-Math.floor(i/3)*2.4+(i%2)*.4,0).walk(T,.7);c.arm(1,.12+.12*Math.sin(T*4+i),.15);c.h.rotation.y=.6*Math.sin(T*2.2+i*1.7);c.face('open')});
sh('b0',0,(t,p,T)=>{light('dim');set(room);army(T,lerp(-3,1.5,p));mv(p,[0,3.4,12],[0,2.6,9.6],[0,1.3,0],[0,1.3,1.5],42)});
sh('b0',.42,(t,p,T)=>{light('dim');set(room);const c=GR[0];c.at(-2.8,.4,1.1);c.b.rotation.x=.55;c.arm(1,.3);c.h.rotation.z=.2*Math.sin(T*4);c.face('sad');const d=GR[1];d.at(-1,1.4,-1.2);d.arm(1,.2+.2*Math.sin(T*5),.3);d.h.rotation.y=.5*Math.sin(T*3);d.arm(-1,2.4,-.4);d.face('open');mv(p,[-1.6,2.4,9],[-1.8,2,7.6],[-1.8,1.2,.4],[-1.8,1.2,.4],42)});
sh('b0',.72,(t,p,T)=>{light('dim');set(room);const c=GR[2];c.at(.75,0,-.5);c.arm(-1,1.5,.5);c.arm(1,-.2,.9);c.aR.children.at(-1).visible=false;c.h.rotation.y=-.2;c.face('sad');ex(poster,-.72,1.35,.55,.1,1);mv(p,[0,1.9,7],[-.1,1.8,5.6],[0,1.4,0],[-.1,1.4,0],42)});
sh('b1',0,(t,p,T)=>{light('room');set(room);DOL.at(-.1,0,.35,0,1.15);brief.visible=true;DOL.arm(1,.7,.5);DOL.arm(-1,1.5+.2*Math.sin(T*10),.1);DOL.face(Math.sin(T*18)>0?'scream':'open');CZ.at(1.75,-1.8,-.35).idle(T);CZ.face('worried',T);mv(p,[-.4,2.6,8.4],[-.1,2.5,7.4],[.5,1.9,0],[.5,1.9,0],42)});
sh('b2',0,(t,p,T)=>{light('room');set(room);CZ.at(0,0,0).idle(T);CZ.arm(-1,.1,.5);CZ.arm(1,.1,.5);CZ.head.rotation.y=.55*Math.sin(t*5);CZ.face('scared',T);mv(p,[0,3.2,7],[0,3.1,5],[0,2.9,0],[0,2.9,0],40)});
sh('b3',0,(t,p,T)=>{light('cls');set(cls);TE.at(-1.6,-4.4,.25).idle(T);TE.arm(1,1.6+.1*Math.sin(T*8),.2);talk(TE,'happy',T);duckAt(.9,3.2,-2.4,-.1,.85,0);mv(p,[0,5.4,9],[.3,5,7],[-.2,4.3,-3],[.1,4.2,-3],42)});
sh('b3',.6,(t,p,T)=>{light('cls');set(cls);TE.at(-1.6,-4.6,.25);TE.arm(-1,2.7,-.5);TE.arm(1,2.7,-.5);TE.face('shock',T);duckAt(.7,3.2,-2.4,-.1,1.05,1);duck.rotation.z=.05*Math.sin(T*60);shake=.07;mv(clamp(t/1),[.3,4.7,5.2],[.6,4.4,2.2],[.2,4.3,-3],[.6,4.35,-3],44)});
sh('c0',0,(t,p,T)=>{rm();nina(NS);N.at(-.1,-.2,.05).idle(T);N.arm(1,2.7,.2+.25*Math.sin(T*12));talk(N,'happy',t);pouf.visible=false;label=['Nina',t,'#ffd27a'];mv(p,[0,4,9],[0,3.9,8],[0,3.5,0],[0,3.6,0],40)});
sh('c0',.56,(t,p,T)=>{rm();nina(NS);pouf.visible=false;N.at(0,0,.0);carry(.1);B.g.rotation.y=0;N.face('grin',T);label=['Button',t,'#ffb070'];mv(p,[0,3.9,9.4],[0,3.4,7.6],[0,3,1],[0,3,1],42)});
sh('c1',0,(t,p,T)=>{rm();pBtn();mv(p,[0,2.9,5.4],[0,2.8,3.5],[0,2.4,0],[0,2.45,0],38)});
sh('c1',.52,(t,p,T)=>{rm();pBtn();B.h.rotation.y=0;mv(p,[1.2,4,4.6],[1.0,3.8,3.6],[.1,2.8,0],[.15,2.9,0],36)});
const waitN=(T,x=0,z=4.6,sc=NS,ry=Math.PI)=>{nina(sc);N.at(x,z,ry,-1.5*sc).sit();N.arm(-1,1.1,-.35);N.arm(1,1.1,-.35)};
sh('c2',0,(t,p,T)=>{rm();pBtn();waitN(T,0,4.4);N.head.rotation.y=0;mv(p,[4.6,3.4,10.5],[3.4,3,9.6],[0,1.9,1.8],[0,1.9,1.8],44)});
sh('c2',.5,(t,p,T)=>{rm();waitN(T,0,3.6,NS,0);pouf.visible=false;N.head.rotation.x=-.05;N.face(p<.5?'happy':'neutral',T);mv(p,[0,2.6,10],[0,2.5,8.8],[0,2.1,3],[0,2.1,3],40)});
sh('c3',0,(t,p,T)=>{light('room');set(room);cl(0,6.4,-6.6,1.5,660,t*6);mv(p,[0,6.3,2],[0,6.3,1],[0,6.2,-6.6],[0,6.2,-6.6],42)});
sh('c4',0,(t,p,T)=>{rm();pBtn();mv(p,[0,2.7,6.4],[0,2.7,6],[0,2.1,0],[0,2.1,0],40)});
sh('c5',0,(t,p,T)=>{light('room');set(room);cl(0,6.4,-6.6,1.5,690,t*6);mv(p,[0,6.3,1.4],[0,6.3,.4],[0,6.2,-6.6],[0,6.2,-6.6],42)});
sh('c6',0,(t,p,T)=>{rm();pBtn();waitN(T,1.7,2.4,NS,-Math.PI/2-.25);N.head.rotation.y=.35;N.head.rotation.x=.12;N.body.rotation.x=.15;N.face('sad',T);mv(p,[-.9,2.8,9],[-.6,2.7,8.4],[.6,2,1],[.6,2,1],42)});
sh('c7',0,(t,p,T)=>{light('snow');set(street);party(T,SP);duckAt(-.2,0,9.4,.2+Math.sin(T*6)*.3,.9,.6);cars.forEach((c,i)=>ex(c,-4+i*2,0,lerp(9,-9,(p+i*.2)%1),Math.PI/2,1));mv(p,[-6,6,18],[5,6,18],[0,1.8,2],[0,1.8,2],44,44,x=>x);snow(T)});
sh('c8',0,(t,p,T)=>{rm();party(T,RP);pBtn();mv(p,[0,3.6,10.4],[0,3,5.6],[0,2.1,0],[0,2.25,0],42)});
sh('d0',0,(t,p,T)=>{light('cls');set(cls);KD.forEach((k,i)=>{k.at(-1.9+i*1.9,i==1?.6:0,.1-i*.1).idle(T);i!=1&&k.arm(i==2?-1:1,1.25,.05);k.face(['grin','talk','annoyed'][i],T)});mv(p,[0,4.4,14],[0,4.2,12],[0,3.4,0],[0,3.4,0],42)});
sh('d1',0,(t,p,T)=>{light('cls');set(cls);nina(NS);N.at(1.3,.2,-.6).idle(T);N.face('worried',T);KD[0].at(-1.2,.4,.7).idle(T);KD[0].body.rotation.x=.2*ez(p*2);KD[0].face('annoyed',T);mv(p,[0,4,10],[-.2,3.9,8.6],[0,3.4,0],[-.1,3.4,0],42)});
sh('kid0',0,(t,p,T)=>{light('cls');set(cls);const k=KD[0];k.at(0,0,.1).idle(T);k.arm(1,1.4+.15*Math.sin(T*9),-.1);k.arm(-1,.2,.7);talk(k,'grin',t);mv(p,[.4,3.9,7.2],[.1,3.8,5.4],[0,3.7,0],[0,3.8,0],40)});
sh('d2',0,(t,p,T)=>{light('cls');set(cls);nina(NS);N.at(0,0,0).idle(T);N.body.rotation.x=-.12+.08*Math.sin(T*22);N.arm(-1,1,-.5);N.arm(1,1,-.5);N.face('grin',T);mv(p,[0,3.9,7],[0,3.8,6.4],[0,3.5,0],[0,3.5,0],40)});
sh('d3',0,(t,p,T)=>{light('snow');set(street);nina(NS);const z=lerp(0,3,p);N.at(0,z,0).walk(T,.6);N.head.rotation.x=.3;N.face('worried',T);mv(p,[2,5,z+15],[1.4,4.6,z+13],[0,3,z],[0,3,z],42);snow(T)});
sh('d3',.52,(t,p,T)=>{light('dim');set(bed);nina(NS);N.at(-3.3,.6,.15,1).sit();N.head.rotation.x=.22;N.face('cry',T);N.arm(-1,.7,-.3);N.arm(1,.7,-.3);B.at(-1.3,.9,-.05,2.55,1).sit();mv(clamp(t/2),[-1.6,5,10.6],[-2,4.6,8.6],[-2.4,3.8,0],[-2.4,3.9,0],42)});
sh('e0',0,(t,p,T)=>{light('room');set(hall);nina(NS);N.at(-3.6,lerp(-2,2.4,p),0).walk(T,1.1);carry();B.g.rotation.y=0;N.face('determined',T);label=t<1.6?['12 years old',t,'#ffd27a']:null;mv(p,[-3.4,4,10.4],[-3.6,3.8,10],[-3.6,3,-1],[-3.6,3,2],42)});
sh('e1',0,(t,p,T)=>{light('room');set(hall);nina(NS);const q=ez(p*1.5);box0(-3.6,-3,0,0,1,0);N.at(-3.6,-5.2,0);N.body.rotation.x=.45*q;N.arm(-1,1.4-.3*q,-.2);N.arm(1,1.4-.3*q,-.2);N.face('determined',T);B.at(-3.6,-3.1,0,lerp(2.6,.42,q)).sit();B.r.position.y=-.1;mv(p,[-1.6,4.8,6.4],[-2.4,4,5.2],[-3.6,2.4,-3.6],[-3.6,2,-3.4],42)});
sh('e2',0,(t,p,T)=>{light('room');set(hall);box0(-3.6,-3);mv(p,[-3.6,2.2,4.4],[-3.6,1.9,2.6],[-3.6,1.2,-3],[-3.6,1.2,-3],40)});
sh('e3',0,(t,p,T)=>{light('room');set(hall);cl(.2,8,-6.5,1.5,660,t*6);mv(p,[.2,7.9,1.6],[.2,7.9,.6],[.2,7.8,-6.6],[.2,7.8,-6.6],42)});
sh('e4',0,(t,p,T)=>{light('snow');set(street);party(T,SP.slice(0,14).map(([i,x,z],j)=>[i,x+(x<0?-1:1)*lerp(5,0,ez(p*1.7)),z,(x<0?1:-1)*.5]));duckAt(0,0,10,0,.9,1);mv(p,[0,9,22],[0,6,18],[0,1.5,1],[0,1.6,3],46);snow(T)});
sh('e5',0,(t,p,T)=>{light('room');set(hall);cars.forEach((c,i)=>{const u=clamp(.7-p*1.15+i*.17,-.4,1.1),x=2+u*12;const st=(x-1.8)/1.25;const y=u<=0?0:Math.max(0,st*.8);ex(c,x,y+.15*Math.abs(Math.sin(T*16+i)),-3.9+(i%2)*.9-.8,0,1);c.rotation.z=u>0?.55:0});mv(p,[5.6,6,10],[2.4,3.8,9],[6.6,4.2,-4],[2,1.4,-3.4],46)});
sh('e6',0,(t,p,T)=>{light('room');set(hall);dinoAsk(T);DIN.face('happy');mv(p,[-.8,2.8,9.8],[-.6,2.5,8.6],[-.6,1.5,0],[-.6,1.5,0],42)});
sh('e7',0,(t,p,T)=>{light('room');set(hall);dinoAsk(T);DIN.face('open');mv(p,[-.3,2.1,6.4],[.1,2.1,5.6],[.5,1.7,0],[.6,1.7,0],38)});
sh('e7',.5,(t,p,T)=>{light('room');set(hall);dinoAsk(T);DIN.r.position.y=-.3+.2*Math.abs(Math.sin(T*9));DIN.face(Math.sin(T*20)>0?'scream':'happy');mv(p,[-1.2,2.4,6.6],[-1.3,2.3,5.6],[-1.4,1.7,0],[-1.4,1.7,0],38)});
sh('x0',0,(t,p,T)=>{light('room');set(hall);box0(-3.6,-3);nina(NS);N.at(-1.7,.4,Math.PI+.5).idle(T);mv(p,[-5.6,4.8,7.4],[-5,4.4,6.6],[-3,2.3,-2],[-3.1,2.2,-2],42)});
sh('x1',0,(t,p,T)=>{light('room');set(hall);box0(-3.6,-3);mv(clamp(t/1.2),[-3.6,2.6,3],[-3.6,2.5,1.4],[-3.6,1.9,-3],[-3.6,1.95,-3],38)});
const pair=(T)=>{light('room');set(hall);nina(NS);N.at(-1.5,0,.55).idle(T);gr(1.35,-.4,-.45).idle(T)};
sh('x2',0,(t,p,T)=>{pair(T);N.arm(-1,1.4,.9);N.face('annoyed',T);G.face('soft',T);mv(p,[0,4.2,12.4],[-.1,4.1,11.4],[0,3.3,0],[0,3.3,0],42)});
sh('x3',0,(t,p,T)=>{pair(T);G.g.visible=false;N.at(-1.5,0,.15);N.arm(-1,1,-.5);N.arm(1,1,-.5);talk(N,'sad',t);mv(p,[-1.3,3.8,6.6],[-1.4,3.7,5.8],[-1.5,3.5,0],[-1.5,3.55,0],40)});
sh('x4',0,(t,p,T)=>{light('room');set(hall);gr(0,0,-.1).idle(T);G.face(p<.45?'soft':'worried',T);if(t<1.2)label=['Grandma',t,'#d8b0ff'];mv(clamp(t/1.8),[0,4.5,8],[0,4.4,5.6],[0,4.2,0],[0,4.3,0],40)});
sh('gr0',0,(t,p,T)=>{pair(T);G.arm(-1,1.3,.2);G.body.rotation.x=.16;talk(G,'worried',t);N.face('worried',T);N.at(-1.5,0,.9);mv(p,[-.2,4.2,10.8],[0,4.1,10],[.1,3.4,0],[.1,3.4,0],42)});
sh('gr1',0,(t,p,T)=>{light('room');set(hall);nina(NS);N.at(0,0,.15).idle(T);N.head.rotation.z=.12;N.face('worried',T);mv(clamp(t/1.4),[0,3.8,6.4],[0,3.8,5.4],[0,3.55,0],[0,3.6,0],40)});
const baby=(T,f)=>{nina(.52);N.at(-1.2,2.6,.0,-.72).sit();N.face(f,T)};
sh('gr2',0,(t,p,T)=>{light('mem');set(bed);B.at(2.6,-1,-.2).sit();const o=t>.95;B.face(o?'alive':'closed');B.h.rotation.x=o?-.1:.3;if(o){B.arm(-1,.2,2);B.arm(1,.2,2)}if(t<1.5)label=['9 years ago',t,'#ffe0a0'];mv(p,[2,2.6,7],[2.4,2.2,4.6],[2.6,1.4,-1],[2.6,1.4,-1],42)});
sh('gr3',0,(t,p,T)=>{light('mem');set(bed);baby(T,'neutral');N.g.rotation.y=.7;const x=lerp(4.4,.3,p),z=lerp(-1.6,2.9,p);B.at(x,z,-1.0).walk(T,1.3);B.arm(-1,1.9,.3);B.arm(1,1.9,.3);B.face('alive');mv(p,[1.2,3,11.5],[.2,2.6,9.8],[.8,1.3,1.5],[0,1.3,2.4],42)});
sh('gr4',0,(t,p,T)=>{light('mem');set(bed);B.at(0,2,0);B.r.position.y=.6*Math.abs(Math.sin(t*8));B.arm(-1,.3,2.3+.3*Math.sin(t*16));B.arm(1,.3,2.3-.3*Math.sin(t*16));B.face('alive');mv(p,[0,1.7,7.2],[0,1.7,6],[0,1.6,2],[0,1.6,2],42)});
sh('gr5',0,(t,p,T)=>{light('mem');set(bed);baby(T,'cry');N.arm(-1,.6,1.6);N.arm(1,.6,1.6);N.body.rotation.x=-.15;N.head.rotation.x=-.2+.05*Math.sin(T*40);shake=.05;mv(p,[-1.2,1.9,6.8],[-1.2,1.8,5.4],[-1.2,1.55,2.6],[-1.2,1.6,2.6],40)});
sh('gr6',0,(t,p,T)=>{light('mem','dim',p);set(bed);baby(T,'cry');gr(.7,1.4,-.9);G.body.rotation.x=.35;G.arm(-1,1.1,-.1);G.face('worried',T);B.at(3,-1.6,-.5);B.face('sad');mv(p,[-.1,3.4,14.4],[-.2,3.3,13.4],[-.2,2.4,1],[-.2,2.4,1],42)});
sh('gr7',0,(t,p,T)=>{light('dim');set(bed);B.at(2.8,lerp(1.6,.4,ez(p*1.5)),0);B.arm(-1,1.6,-.4);B.arm(1,1.6,-.4);B.h.rotation.x=.2*p;B.face(p<.35?'shock':'sad');mv(clamp(t/2),[2.8,1.9,6.6],[2.8,1.7,5],[2.8,1.5,1],[2.8,1.4,.6],42)});
sh('gr8',0,(t,p,T)=>{light('dim');set(bed);nina(.52);N.at(-2.5,-3.2,0,2.35);N.r.rotation.x=-1.45;N.face('soft',.05);B.at(1.6,.2,Math.PI+.75);B.arm(1,1.5,-.75);B.arm(-1,.1,.1);B.h.rotation.y=1.2;B.face('sad');mv(p,[3.6,4.6,9.6],[3,3.6,8],[0,2.2,-1],[.4,1.9,-1],42)});
sh('gr9',0,(t,p,T)=>{light('dim');set(room);pouf.visible=true;B.at(0,0,0,.98,1.15).sit();const q=ez(t*1.2);B.h.rotation.x=.3*(1-q);B.arm(-1,.6*(1-q),.25);B.arm(1,.6*(1-q),.25);B.face(t<.5?'sad':t<.65?'blink':'open');mv(clamp(t/2.4),[0,2.9,7.6],[0,2.7,4.2],[0,2,0],[0,2.3,0],40)});
sh('f0',0,(t,p,T)=>{light('dim');set(hall);nina(NS);N.at(0,0,0);N.head.rotation.x=-.04;N.face('shock',T);N.arm(-1,1.3,-.55);N.arm(1,1.3,-.55);mv(clamp(t/1.3),[0,3.8,7],[0,3.7,4.6],[0,3.55,0],[0,3.65,0],40)});
sh('f1',0,(t,p,T)=>{light('dim');set(hall);box0(-3.6,-3);mv(clamp(t/1),[-3.6,2.4,.8],[-3.6,2.4,-.1],[-3.6,2,-3],[-3.6,2.05,-3],36)});
sh('f2',0,(t,p,T)=>{rm('mem');pBtn();waitN(T,1.6,2.4,.52,-Math.PI/2-.3);N.head.rotation.y=.3;N.face('happy',T);label=['5 years old',t+.3,'#ffe0a0'];mv(p,[-.4,2.8,9],[-.3,2.7,8.6],[.6,1.7,1],[.6,1.7,1],42)});
sh('f2',.36,(t,p,T)=>{rm('room');pBtn();waitN(T,1.6,2.4,.66,-Math.PI/2-.3);N.head.rotation.y=.3;N.face('neutral',T);label=['8 years old',t+.3,'#ffe0a0'];mv(p,[-.4,2.8,9],[-.3,2.7,8.6],[.6,1.8,1],[.6,1.8,1],42)});
sh('f2',.7,(t,p,T)=>{rm('dim');pBtn();waitN(T,1.6,2.4,.8,-Math.PI/2-.3);N.head.rotation.y=.3;N.head.rotation.x=.15;N.face('sad',T);label=['11 years old',t+.3,'#ffe0a0'];mv(clamp(t/1),[-.4,2.8,9],[-.3,2.7,8.6],[.6,1.9,1],[.6,1.9,1],42)});
sh('f3',0,(t,p,T)=>{rm();party(T,RP);pBtn();mv(p,[-5,3.4,9],[-3.4,3.2,8],[0,1.9,0],[0,2,0],42)});
sh('f3',.52,(t,p,T)=>{rm('dim');pBtn();B.face(p>.62&&p<.72?'blink':'open');mv(p,[0,2.7,4.8],[0,2.7,3.4],[0,2.35,0],[0,2.45,0],38)});
sh('f4',0,(t,p,T)=>{light('dim');set(hall);nina(NS);N.at(0,0,0).idle(T);N.head.rotation.x=.08;N.face('cry',T);mv(clamp(t/1.3),[0,3.8,5.6],[0,3.75,4.6],[0,3.6,0],[0,3.65,0],40)});
sh('g0',0,(t,p,T)=>{light('room');set(hall);nina(NS);N.at(0,0,lerp(-.5,.4,ez(p*3)));N.head.rotation.x=-.25;N.face('shock',T);mv(p,[.3,3.6,7],[.1,3.6,6.2],[0,3.5,0],[0,3.5,0],40)});
sh('g1',0,(t,p,T)=>{light('room');set(hall);cl(.2,8,-6.5,1.5,719,t*6);mv(ez(p*3),[.2,7.9,3.5],[.2,7.9,-.4],[.2,7.8,-6.6],[.2,7.8,-6.6],42)});
sh('g2',0,(t,p,T)=>{light('room');set(hall);dinoAsk(T,-1.6,2.4);DIN.face('happy');nina(NS);const x=lerp(3.4,-4.4,p);N.at(x,-.8,-Math.PI/2+.25).walk(T,1.9);N.body.rotation.x=.25;N.face('scared',T);mv(p,[.4,3.8,14],[-.8,3.6,14],[.2,2.5,0],[-1,2.5,0],42)});
sh('g3',0,(t,p,T)=>{light('room');set(hall);dinoAsk(T);DIN.face(Math.sin(T*20)>0?'scream':'happy');mv(p,[-.6,2,7],[-.6,2,6.2],[-.6,1.6,0],[-.6,1.6,0],42)});
sh('g4',0,(t,p,T)=>{light('room');set(hall);door.rotation.y=-1.7*ez(p*2);nina(NS);N.at(-3.6,-3.4,Math.PI).walk(t<.5?T:0,1.4);mv(p,[-3.4,4.4,8],[-3.6,4.2,6.6],[-3.6,3.6,-5],[-3.6,3.6,-5],42)});
sh('g5',0,(t,p,T)=>{light('dim');set(hall);door.rotation.y=-1.7;box(.1,.1,.1,'#fff',0,-9,0,hall);nina(NS);N.at(-3.6,-2.6,0);N.head.rotation.x=.35;N.face('shock',T);N.arm(-1,.3,.6);N.arm(1,.3,.6);mv(clamp(t/1.2),[-3.6,5,7],[-3.6,4.4,5.2],[-3.6,2.4,-3],[-3.6,2.9,-3],42)});
const boyC=(T,x,z,ry,w=1)=>{BOY.at(x,z,ry);if(w)BOY.walk(T,.9);BOY.arm(-1,1.35,.12);BOY.arm(1,1.35,.12);BOY.face('happy',T);box0(x+Math.sin(ry)*1.75,z+Math.cos(ry)*1.75,ry,1.05,.85)};
sh('g6',0,(t,p,T)=>{light('snow');set(street);{const x=lerp(-2.6,-.2,p);boyC(T,x,x*.6+1,1.02);BOY.head.rotation.y=-.5}mv(p,[0,3.4,14],[.3,3.1,12.6],[-1,2.1,0],[.5,2.1,1],42);snow(T)});
sh('g6',.6,(t,p,T)=>{light('snow');set(street);boyC(T,0,lerp(-8,-11,p),Math.PI);nina(NS);N.at(.6,4,Math.PI+.1).walk(T,1.6);N.arm(1,2.2,.2);mv(p,[1.4,5,13.4],[1,4.8,12.4],[.1,2.8,0],[.1,2.8,0],44);snow(T)});
sh('g7',0,(t,p,T)=>{light('snow');set(street);nina(NS);const z=lerp(-4,3,p);N.at(0,z,0).walk(T,1.9);N.body.rotation.x=.2;N.face('scared',T);mv(p,[-1,3.6,z+9.6],[.6,3.4,z+9],[0,2.9,z],[0,2.9,z],42,42,x=>x);snow(T)});
sh('g7',.44,(t,p,T)=>{light('snow');set(street);nina(NS);const z=lerp(0,3.4,p);N.at(0,z,0).walk(T,1.7);mv(p,[2.6,1.2,z+7.6],[2,1.1,z+7],[0,.95,z],[0,.95,z],42,42,x=>x);snow(T)});
sh('g8',0,(t,p,T)=>{light('snow');set(street);nina(NS);N.at(0,0,0).walk(T,1.4);N.arm(1,2.4+.2*Math.sin(T*12),.1);N.face('talk',.5);if(Math.sin(T*18)<-.4)N.face('scared',.5);mv(p,[0,3.7,7.4],[0,3.6,6.4],[0,3.5,0],[0,3.5,0],40);snow(T)});
sh('g8',.5,(t,p,T)=>{light('snow');set(street);boyC(T,0,0,1.05,0);BOY.head.rotation.y=lerp(0,-1.0,ez(p*2.5));BOY.face('shock',T);mv(p,[.6,3,11],[.6,2.9,10],[.6,2,.3],[.6,2,.3],42);snow(T)});
sh('h0',0,(t,p,T)=>{light('room');set(hall);cl(.2,8,-6.5,1.5,719.83,50+t*2);mv(ez(p*2),[.2,7.9,1],[.2,7.9,-1],[.2,7.8,-6.6],[.2,7.8,-6.6],42)});
sh('h1',0,(t,p,T)=>{light('snow');set(street);const q=ez(p*1.4);BOY.at(1.7,-1.4,-.4);BOY.face('shock',T);ex(fbox,0,0,1,0,1);nina(NS);N.at(0,-1.1,0);N.body.rotation.x=.35*(1-q);N.arm(-1,1.35+.2*q,-.2);N.arm(1,1.35+.2*q,-.2);B.at(0,.95,0,lerp(.4,2.5,q));B.face('open');N.face('determined',T);mv(p,[.6,3.6,10.6],[.3,3.6,9.8],[.2,2.5,0],[.2,2.8,0],42);snow(T)});
const hold=(T,ry,f='open',y=2.5,g=1.75)=>{nina(NS);N.at(0,0,ry);N.arm(-1,1.55,-.18);N.arm(1,1.55,-.18);N.head.rotation.x=-.03;B.at(Math.sin(ry)*g,Math.cos(ry)*g,ry+Math.PI,y);B.arm(-1,.1,.25);B.arm(1,.1,.25);B.face(f)};
sh('h1',.55,(t,p,T)=>{light('snow');set(street);hold(T,1.0,'open',lerp(2.1,2.5,ez(p*1.5)));N.face('worried',T);mv(p,[.6,3.6,10.4],[.7,3.6,9.4],[.7,3.2,.4],[.7,3.3,.4],42);snow(T)});
sh('h2',0,(t,p,T)=>{light('snow');set(street);hold(T,0,'open',.75,1.5);talk(N,'soft',t);mv(p,[.3,4.5,7.4],[.1,4.4,6.2],[0,3.4,0],[0,3.5,0],40);snow(T)});
sh('h2',.62,(t,p,T)=>{light('snow');set(street);B.at(0,0,.35,2.4,1.1);B.arm(-1,.1,.25);B.arm(1,.1,.25);B.face('open');mv(clamp(t/1.2),[-.9,4.2,5.6],[-.6,4.1,4.4],[0,3.8,0],[0,3.85,0],40);snow(T)});
sh('h3',0,(t,p,T)=>{light('room');set(hall);cl(.2,8,-6.5,1.5,719.9,t<1?55:56);mv(p,[.2,7.9,-.6],[.2,7.9,-1.6],[.2,7.8,-6.6],[.2,7.8,-6.6],42)});
sh('h4',0,(t,p,T)=>{light('snow');set(street);B.at(0,0,0,2.4,1.1);B.arm(-1,.1,.25);B.arm(1,.1,.25);B.face(t<.62?'open':t<.82?'blink':'alive');if(t>.82)B.h.rotation.z=.12*Math.sin((t-.82)*7);mv(clamp(t/1.6),[0,4.1,4.6],[0,4.05,3.3],[0,3.95,0],[0,4,0],38);snow(T)});
sh('h5',0,(t,p,T)=>{light('snow');set(street);hold(T,1.0,'alive');B.h.rotation.x=-.1;B.arm(-1,1.2*ez(p*2),.3);B.arm(1,1.2*ez(p*2),.3);N.face(p<.4?'shock':'cry',T);mv(p,[.7,3.6,9.4],[.7,3.6,8.2],[.7,3.3,.4],[.7,3.35,.4],42);snow(T)});
sh('h6',0,(t,p,T)=>{light('snow');set(street);const ry=1.0;const q=ez(t/.6);if(q<1){nina(NS);N.at(0,0,ry);N.arm(-1,1.4,.35);N.arm(1,1.4,.35);N.face('shock',T);const a=lerp(2.1,.95,q);B.at(Math.sin(ry)*a,Math.cos(ry)*a,ry+Math.PI,lerp(2.5,1.18,q)+1.1*Math.sin(q*Math.PI));B.arm(-1,2,.5);B.arm(1,2,.5);B.leg(-1,-.4,.4);B.leg(1,.7,.4);B.h.rotation.y=2.3*q*.5;B.face('alive')}else{hug(0,0,ry,0,2.2,'joy');N.face('cry',T);if(t>1)N.face('soft',.05);N.r.position.y=0}mv(clamp(t/2),[.4,3.6,10],[.4,3.4,7.4],[.6,3.1,.4],[.5,2.9,.4],42);snow(T)});
sh('i0',0,(t,p,T)=>{light('snow');set(street);fire(t+.35,-50,30);hug(0,2,.35,0,2.3,'joy');N.face('soft',.05);if(t<.18)flash=.8*(1-t/.18);mv(clamp(t/1.4),[0,2.6,15],[0,2.4,16.5],[0,6,0],[0,7,0],50);snow(T,FZ)});
sh('i1',0,(t,p,T)=>{light('snow');set(street);party(FZ,SP);mv(p,[-4.6,3.4,15],[3,3.2,15],[0,1.7,2],[0,1.7,2],44,44,x=>x);fire(t+1.5,-50,26);snow(0,FZ)});
sh('i1',.5,(t,p,T)=>{light('dim');set(hall);dinoAsk(1.57/1);DIN.face('happy');ring.position.y=1.62;mv(clamp(t/2),[-.4,2.4,8.6],[-.6,2.2,7],[-.6,1.6,0],[-.6,1.6,0],42)});
sh('i2',0,(t,p,T)=>{light('cls');set(cls);hug(0,0,.15,0,2.3,'joy',.94);N.face('grin',T);KD.forEach((k,i)=>{k.at([-2.6,2.7,3.9][i],[-2.2,-1.8,-3][i],[.8,-.8,-.7][i]).idle(T);k.face('shock',T)});label=t<1.5?['2 years later',t,'#ffd27a']:null;mv(p,[0,4.8,12.6],[0,4.2,10.6],[0,3.3,0],[0,3.3,0],42)});
sh('i2',.56,(t,p,T)=>{light('snow','morning',.9);set(street);hug(-.6,lerp(0,1.4,p),.2,0,2.3,'joy',.94);const k=T;N.leg(-1,.5*Math.sin(k*8));N.leg(1,-.5*Math.sin(k*8));N.face('happy',T);G.at(2.2,lerp(-.6,.8,p),-.1).walk(T,.9);G.face('soft',T);mv(p,[.6,4.4,14],[.6,4.2,13.4],[.6,3.2,0],[.6,3.2,1],42);snow(T)});
sh('i3',0,(t,p,T)=>{light('room');set(room);party(T,RP.map(r=>[r[0],r[1]*1.05,r[2]-.4]));cl(0,8.2,-6.6,1.1,665+t,t*6);nina(.94);hug(0,1.6,0,0,2.3,'joy',.94);N.face('soft',T);mv(p,[0,5,13],[0,4.6,11],[0,3.8,0],[0,3.5,0],44)});
sh('i3',.52,(t,p,T)=>{light('room');set(room);party(T,RP.slice(0,4).map(r=>[r[0],r[1]*1.1,r[2]-1.4]));hug(0,1,-.2,0,2.45,t<.5?'open':t<.66?'blink':'joy',.94);N.face('soft',.05);if(t>1)B.r.position.y=.05*Math.abs(Math.sin(t*5));mv(clamp(t/2.2),[-.3,3.7,9],[-.5,3.5,6.9],[0,3.1,1.4],[-.05,3.05,1.6],40)});
// ---- timing
const KL=Object.fromEntries(TL.L.map(l=>[l.k,l]));
const kf=x=>{const l=KL[x.k];if(!l)console.log('NO LINE',x.k);const st=l==TL.L[0]?0:l.s-.07;return st+x.f*(l.e-l.s)};
SH.forEach(x=>x.s=kf(x));SH.forEach((x,i)=>x.e=SH[i+1]?.s??TL.dur);
const words=[];TL.L.forEach(l=>l.w.forEach(([w,t],i)=>words.push({w,t,e:l.w[i+1]?.[1]??l.e+.12,c:l.clip})));words.forEach((w,i)=>{if(words[i+1])w.e=Math.min(w.e,words[i+1].t)});
const RED=/^(screams|screamed|worse|gone|never|freeze|froze|scared|wait|nothing|broken|lawyer)$/i,GOLD=/^(button|nina|toy|toys|promise|jumped|blinked|awake|midnight|free|hugging|happy|me|year)$/i;
function outline(t,x,y,px,col,lw=.2){g.font=`700 ${px}px Fredoka`;g.textAlign='center';g.lineJoin='round';g.strokeStyle='#17120f';g.lineWidth=px*lw;g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=18;g.shadowOffsetY=6;g.strokeText(t,x,y);g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetY=0;g.fillStyle=col;g.fillText(t,x,y)}
window.INFO={dur:TL.dur,shots:SH.map(x=>[x.k,x.f,+x.s.toFixed(2),+x.e.toFixed(2)])};
window.frame=(T,q=.93,cap=1)=>{const x=SH.findLast(v=>T>=v.s)||SH[0];for(const c of[...all,...toys])c.g.visible=false;for(const o of extras)o.visible=false;lamp.visible=false;cls.txt.visible=TL.dur-T>15;GR[2].aR.children.at(-1).visible=true;pouf.visible=false;brief.visible=false;door.rotation.y=0;ring.rotation.set(0,0,0);duck.rotation.z=0;nina(NS);shake=0;label=null;big=null;flash=0;
 const t=T-x.s;x.fn(t,clamp(t/(x.e-x.s)),T);
 if(shake){cam.position.x+=shake*Math.sin(T*83);cam.position.y+=shake*Math.sin(T*97+1)}
 cam.updateMatrixWorld();const d=new T3();cam.getWorldDirection(d);const f=cam.position.clone().addScaledVector(d,20);f.y=0;const wide=cam.position.y>12?34:24;Object.assign(sun.shadow.camera,{left:-wide,right:wide,top:wide,bottom:-wide,near:1,far:140});sun.shadow.camera.updateProjectionMatrix();sun.target.position.copy(f);sun.position.set(f.x+sunDir[0]*1.6,sunDir[1]*1.6,f.z+sunDir[2]*1.6);
 fill.position.copy(cam.position);fill.target.position.copy(cam.position).add(d);r.render(s,cam);g.drawImage(gl,0,0);
 const v=g.createRadialGradient(W/2,H/2,H*.38,W/2,H/2,H*.72);v.addColorStop(0,'rgba(20,10,0,0)');v.addColorStop(1,'rgba(20,10,0,.34)');g.fillStyle=v;g.fillRect(0,0,W,H);
 if(flash){g.fillStyle=`rgba(255,250,235,${flash})`;g.fillRect(0,0,W,H)}
 if(cap){
 if(label){const k=ez(label[1]*6);g.save();g.translate(W/2,430);g.scale(k,k);outline(label[0],0,0,label[0].length>8?84:104,label[2],.18);g.restore()}
 const w=words.find(w=>T>=w.t-.03&&T<w.e);if(w){const a=clamp((T-w.t+.03)/.09),sc=.78+.22*a+.08*Math.sin(a*Math.PI);let tx=w.w.replace(/[.,!?:"]+$/,'').replace(/^"/,'').replace(/\.\.\.$/,'');const bare=tx.toLowerCase();const red=RED.test(bare),gd=GOLD.test(bare);if(red)tx=tx.toUpperCase();const col=red?'#ff4a3d':gd?'#ffd23e':w.c=='gr'?'#e2c0ff':w.c=='kid'?'#bfe8ff':'#fff';g.save();g.translate(W/2,1370);g.scale(sc,sc);outline(tx,0,0,red?142:124,col);g.restore()}}
 return c2.toDataURL('image/jpeg',q)};
const T3=T.Vector3;window.ready=1;
