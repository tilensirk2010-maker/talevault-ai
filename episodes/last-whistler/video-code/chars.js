import * as T from 'three';import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export const mats={};export const M=(c,o={})=>{const k=c+JSON.stringify(o);return mats[k]??=new T.MeshStandardMaterial({color:c,roughness:.75,...o})};
const G={};export const rb=(w,h,d,r=.08)=>G[[w,h,d,r]]??=new RoundedBoxGeometry(w,h,d,3,Math.min(r,w/2.01,h/2.01,d/2.01));
export const box=(w,h,d,c,x=0,y=0,z=0,p,r=.08)=>{const m=new T.Mesh(rb(w,h,d,r),typeof c=='string'?M(c):c);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p&&p.add(m);return m};
export const cyl=(a,b,h,c,x=0,y=0,z=0,p,s=20)=>{const m=new T.Mesh(G['c'+[a,b,h,s]]??=new T.CylinderGeometry(a,b,h,s),typeof c=='string'?M(c):c);m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p&&p.add(m);return m};
// ---- faces
const F={};
function drawFace(n,blink){const c=document.createElement('canvas');c.width=c.height=256;const g=c.getContext('2d');g.lineCap='round';g.lineJoin='round';
 const eye=(x,y,rx,ry)=>{if(blink){g.lineWidth=9;g.strokeStyle='#221814';g.beginPath();g.arc(x,y-4,15,.25*Math.PI,.75*Math.PI);g.stroke();return}
  g.fillStyle='#1d1512';g.beginPath();g.ellipse(x,y,rx,ry,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+rx*.3,y-ry*.38,rx*.36,0,7);g.fill()};
 const line=(pts,w=9,col='#221814')=>{g.lineWidth=w;g.strokeStyle=col;g.beginPath();g.moveTo(pts[0],pts[1]);pts.length==4?g.lineTo(pts[2],pts[3]):g.quadraticCurveTo(...pts.slice(2));g.stroke()};
 const E=(rx=14,ry=21,y=112)=>{eye(84,y,rx,ry);eye(172,y,rx,ry)};
 const brow=(inn,out)=>{line([60,out,106,inn],10,'#3a241a');line([196,out,150,inn],10,'#3a241a')};
 const open=(w,h,y=186,t=1)=>{g.fillStyle='#5a1616';g.beginPath();g.ellipse(128,y,w,h,0,0,7);g.fill();if(t){g.fillStyle='#e2726e';g.beginPath();g.ellipse(128,y+h*.5,w*.6,h*.4,0,0,7);g.fill()}};
 const blush=()=>{g.fillStyle='rgba(235,110,100,.35)';for(const x of [50,206]){g.beginPath();g.ellipse(x,150,19,12,0,0,7);g.fill()}};
 ({happy(){E();brow(72,76);line([92,170,128,204,164,170],10);blush()},
 grin(){E();brow(68,74);g.fillStyle='#5a1616';g.beginPath();g.moveTo(84,166);g.quadraticCurveTo(128,176,172,166);g.quadraticCurveTo(166,218,128,218);g.quadraticCurveTo(90,218,84,166);g.fill();g.fillStyle='#fff';g.fillRect(96,170,64,12);blush()},
 neutral(){E();brow(78,78);line([102,182,154,182],10)},
 worried(){E();brow(66,84);line([98,192,128,172,158,192],10)},
 sad(){E(13,19);brow(62,86);line([92,198,128,166,164,198],10)},
 cry(){E(13,19);brow(60,88);open(24,17,190);g.fillStyle='#7fd0ff';for(const x of [84,172]){g.beginPath();g.ellipse(x+(x<128?-8:8),158,8,22,0,0,7);g.fill()}},
 scared(){E(19,27);brow(56,78);open(17,20,190)},
 shock(){g.fillStyle='#fff';for(const x of [84,172]){g.beginPath();g.arc(x,110,30,0,7);g.fill()}E(9,11,110);brow(56,60);open(20,26,194)},
 tired(){E(14,14,116);g.fillStyle='rgba(90,60,90,.28)';for(const x of [84,172]){g.beginPath();g.ellipse(x,140,23,9,0,0,7);g.fill()}line([66,100,104,102],9);line([190,100,152,102],9);brow(74,88);open(15,11,188)},
 annoyed(){E(14,15,116);brow(98,78);line([100,186,128,176,158,188],10)},
 determined(){E();brow(92,72);line([98,182,158,178],11)},
 think(){E(13,18,106);brow(80,66);line([112,186,150,178],10)},
 talk(){E();brow(74,78);open(20,16,186)},
 whistle(){E(12,17,112);brow(64,74);blush();g.fillStyle='#e39a8c';g.beginPath();g.ellipse(128,184,17,18,0,0,7);g.fill();g.fillStyle='#4a1414';g.beginPath();g.ellipse(128,184,9,10,0,0,7);g.fill()},
 puff(){line([64,112,84,122,104,112],10);line([152,112,172,122,192,112],10);brow(96,84);g.fillStyle='rgba(235,90,80,.5)';for(const x of[48,208]){g.beginPath();g.ellipse(x,162,30,26,0,0,7);g.fill()}g.fillStyle='#4a1414';g.beginPath();g.ellipse(128,184,11,9,0,0,7);g.fill()},
 old(){line([66,114,84,102,102,114],10);line([154,114,172,102,190,114],10);brow(74,80);line([96,172,128,200,160,172],10);blush()},soft(){E();brow(68,78);line([104,178,128,194,152,178],9);blush()}})[n]();
 if(n.wr){}const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return new T.MeshStandardMaterial({map:t,transparent:true,roughness:.8,polygonOffset:true,polygonOffsetFactor:-2})}
const face=(n,b)=>F[n+(b?1:0)]??=drawFace(n,b);
// ---- people
let N=0;
export function person(o={}){const c={g:new T.Group(),id:N++,o};const S=o.skin||'#f0c39c',s=o.scale||1;
 const root=c.g;c.r=new T.Group();root.add(c.r);c.body=new T.Group();c.body.position.y=2;c.r.add(c.body);
 const top=o.top||'#4a78b8',leg=o.leg||'#5b4630',sl=o.sleeve||top;
 box(2,2,1,top,0,1,0,c.body,.1);
 if(o.belt)box(2.06,.24,1.06,o.belt,0,.3,0,c.body,.04);
 if(o.apron){box(1.3,1.15,.08,o.apron,0,.85,.54,c.body,.04)}
 if(o.vest){box(.55,2.02,1.08,o.vest,-.75,1,0,c.body,.08);box(.55,2.02,1.08,o.vest,.75,1,0,c.body,.08)}
 if(o.collar)box(1.1,.22,1.1,o.collar,0,1.95,0,c.body,.06);
 if(o.skirt){const k=new T.Mesh(G['s'+!!o.robe]??=new T.CylinderGeometry(1.32,o.robe?1.75:1.95,o.robe?1.95:1.45,4,1).rotateY(Math.PI/4),M(o.skirt,{flatShading:true}));k.scale.z=.66;k.position.y=o.robe?-.85:-.55;k.castShadow=k.receiveShadow=true;c.body.add(k);c.skirt=k;if(o.apron){const a=box(1.35,1.3,.07,o.apron,0,-.5,.87,c.body,.03);a.rotation.x=-.2}}
 const limb=(x,y,p,cu,cl,w=.96)=>{const v=new T.Group();v.position.set(x,y,0);p.add(v);box(w,1.35,w,cu,0,-.6,0,v,.1);box(w*.98,.78,w*.98,cl,0,-1.62,0,v,.1);return v};
 c.aL=limb(-1.49,1.5+.05,c.body,sl,o.hand||S);c.aR=limb(1.49,1.55,c.body,sl,o.hand||S);for(const a of[c.aL,c.aR])a.children.forEach(m=>m.position.y+=.08);
 c.lL=limb(-.5,2,c.r,leg,o.shoe||'#3b2a1e');c.lR=limb(.5,2,c.r,leg,o.shoe||'#3b2a1e');
 c.head=new T.Group();c.head.position.y=2;c.body.add(c.head);box(1.28,1.22,1.2,S,0,.61,0,c.head,.24);
 c.f=new T.Mesh(G.f??=new T.PlaneGeometry(1.2,1.2),face('happy'));c.f.position.set(0,.6,.606);c.head.add(c.f);
 const h=o.hairC||'#5a3520',H=c.head;const st=o.hair||'short';
 if(st!='bald'){box(1.42,.46,1.36,h,0,1.12,-.03,H,.16);box(1.42,.95,.36,h,0,.72,-.52,H,.14);box(1.34,.2,.2,h,0,1.0,.56,H,.09);for(const x of[-.66,.66])box(.16,.6,.8,h,x,.86,-.1,H,.07)}
 if(st=='braids'){c.br=[];for(const x of[-.72,.72]){const v=new T.Group();v.position.set(x,.55,.1);H.add(v);for(let i=0;i<3;i++)box(.36-.03*i,.42,.36-.03*i,h,0,-.2-.36*i,0,v,.14);box(.26,.14,.26,o.bow||'#d23c3c',0,-1.12,0,v,.05);c.br.push(v)}}
 if(st=='long'){box(1.46,1.5,.4,h,0,.35,-.55,H,.14);for(const x of[-.68,.68])box(.22,1.25,.75,h,x,.45,-.15,H,.1)}
 if(st=='bun')box(.7,.7,.7,h,0,1.1,-.8,H,.3);
 const ht=o.hat;if(ht=='coif'){const w=o.hatC||'#f4efe2';box(1.52,.62,1.4,w,0,1.1,-.08,H,.2);box(1.5,1.05,.6,w,0,.72,-.46,H,.18);for(const x of[-.71,.71])box(.14,.85,.7,w,x,.72,-.1,H,.06)}
 if(ht=='band')box(1.5,.2,1.42,o.hatC||'#f1c642',0,1.14,0,H,.08);
 if(ht=='straw'){cyl(1.25,1.3,.1,'#e0bd6a',0,1.3,0,H,24);cyl(.62,.7,.5,'#e6c878',0,1.55,0,H,24);cyl(.71,.72,.14,o.hatC||'#a8322a',0,1.4,0,H,24)}
 if(ht=='beret'){const b=cyl(1.02,.8,.34,o.hatC||'#1d1b22',.1,1.42,0,H,20);b.rotation.z=-.12}
 if(ht=='baker'){cyl(.72,.7,.35,'#fff',0,1.4,0,H);const b=cyl(.98,.85,.55,'#fff',0,1.8,0,H);}
 if(ht=='cap'){box(1.46,.42,1.4,o.hatC||'#7a4a2a',0,1.28,0,H,.18);box(1.2,.1,.5,o.hatC||'#7a4a2a',0,1.14,.8,H,.04)}
 if(o.beard){box(1.1,.5,.18,o.beard,0,.12,.6,H,.08);box(.8,.35,.16,o.beard,0,-.1,.58,H,.08)}
 if(o.stache)for(const x of[-.2,.2]){const b=box(.42,.13,.12,o.stache,x,.36,.64,H,.05);b.rotation.z=x>0?-.2:.2}
 if(o.glasses)for(const x of[-.21,.21]){const t=new T.Mesh(new T.TorusGeometry(.19,.03,8,20),M('#caa23a',{metalness:.4}));t.position.set(x,.68,.68);H.add(t)}
 root.scale.setScalar(s);root.visible=false;
 c.arm=(sd,fwd,out,tw=0)=>{const a=sd<0?c.aL:c.aR;a.rotation.set(-fwd,tw,sd*out)};
 c.leg=(sd,fwd,out=0)=>{const a=sd<0?c.lL:c.lR;a.rotation.set(-fwd,0,sd*out)};
 c.face=(n,t=0)=>{const b=n!='shock'&&((t*.9+c.id*.37)%3.1)<.12;c.f.material=face(n,b)};
 c.at=(x,z,ry=0,y=0)=>{root.visible=true;root.position.set(x,y,z);root.rotation.set(0,ry,0);c.r.position.set(0,0,0);c.r.rotation.set(0,0,0);c.body.rotation.set(0,0,0);c.body.position.y=2;c.head.rotation.set(0,0,0);for(const q of[c.aL,c.aR,c.lL,c.lR])q.rotation.set(0,0,0);c.aL.rotation.z=-.06;c.aR.rotation.z=.06;return c};
 c.idle=t=>{const p=t*2+c.id;c.body.rotation.x=.015*Math.sin(p);c.arm(-1,.05*Math.sin(p),.07);c.arm(1,.05*Math.sin(p+1),.07);c.head.rotation.y+=.05*Math.sin(p*.6);return c};
 c.walk=(t,f=1)=>{const p=t*8*f+c.id;c.leg(-1,.6*Math.sin(p));c.leg(1,-.6*Math.sin(p));c.arm(-1,-.5*Math.sin(p),.08);c.arm(1,.5*Math.sin(p),.08);c.r.position.y=.08*Math.abs(Math.cos(p));return c};
 c.sit=()=>{c.leg(-1,1.45);c.leg(1,1.45);c.body.position.y=2;c.arm(-1,.55,.05);c.arm(1,.55,.05);return c};
 c.dance=(t,st=c.id%5,e=1,tired=0,sp=1)=>{const p=t*Math.PI*2.2*sp+c.id*.9*(tired?1:.15),s=Math.sin(p),k=Math.cos(p),a=Math.abs(s);const up=1-tired*.75;
  if(st==0){c.r.position.y=a*.55*e;c.leg(-1,Math.max(0,s)*1.1*e,.1);c.leg(1,Math.max(0,-s)*1.1*e,.1);c.arm(-1,.2,(2.3+.45*s)*up);c.arm(1,.2,(2.3-.45*s)*up);c.body.rotation.z=.13*s*e}
  if(st==1){c.body.rotation.y=.55*s*e;c.r.rotation.y=-.25*s*e;c.r.position.y=.25*a*e;c.arm(-1,1.3*s*up,.35);c.arm(1,-1.3*s*up,.35);c.leg(-1,-.45*s*e,.12);c.leg(1,.45*s*e,.12)}
  if(st==2){c.r.position.y=.4*a*e;c.leg(-1,0,Math.max(0,s)*.85*e);c.leg(1,0,Math.max(0,-s)*.85*e);c.arm(-1,.15,(1.45+.3*k)*up);c.arm(1,.15,(1.45-.3*k)*up);c.body.rotation.z=-.2*s*e}
  if(st==3){c.r.rotation.y=t*3.3*sp+c.id;c.r.position.y=.3*a*e;c.arm(-1,.2,2.7*up);c.arm(1,.2,2.7*up);c.leg(-1,.5*s*e);c.leg(1,-.5*s*e)}
  if(st==4){c.r.position.y=.35*a*e;c.arm(-1,(2.6+.4*s)*up,.2);c.arm(1,(2.6-.4*s)*up,.2);c.leg(-1,Math.max(0,s)*.9*e);c.leg(1,Math.max(0,-s)*.9*e);c.r.rotation.y=.4*Math.sin(p/2)*e}
  c.head.rotation.z=.14*k*e+tired*.22*Math.sin(p*.5);c.head.rotation.x=tired*.45;c.body.rotation.x=tired*.28;if(c.skirt){c.skirt.rotation.z=.09*s*e}if(c.br)c.br.forEach((b,i)=>{b.rotation.z=(i?1:-1)*(.15+.35*a*e);b.rotation.x=.2*k*e});return c};
 return c}
