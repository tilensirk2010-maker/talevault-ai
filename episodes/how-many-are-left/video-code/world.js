import * as T from 'three';import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export const V=(x,y,z)=>new T.Vector3(x,y,z);
let sd=7;export const R=()=>{sd=(sd*16807)%2147483647;return sd/2147483647};export const rr=(a,b)=>a+R()*(b-a);
const TILE={siding:1.6,trim:1,plank:1,shingle:2.2,stone:1.5,bark:1.1,rust:.7,glass:1,dark:1,grass:1,concrete:3.2,panel:3.2,asphalt:4,wallp:1.6,tiles:1.8,wood:1,paintR:1.6,cream:2.2,metal:.8,stone2:1.2,beam:.9,snow:1,iron:.7,ply:2,pl1:3.4,pl2:3.4,pl3:3.4,pl4:3.4,pl5:3.4,trim2:.9,gbar:.7,gbrs:1};
export const parts={};
export const M=(x=0,y=0,z=0,rx=0,ry=0,rz=0)=>new T.Matrix4().compose(V(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(rx,ry,rz)),V(1,1,1));
export function put(key,g,m,par,noUV){g=g.index?g.toNonIndexed():g;const p=g.attributes.position,n=g.attributes.normal,uv=new Float32Array(p.count*2),t=TILE[key]||({bw:1.7,stw:3,brick:1.8,stf:1.6,cf:1.6,shelf:1.2,panel2:1.2}[key]||1.4);
 if(noUV)uv.set(g.attributes.uv.array.map(v=>v/t));else{g.computeBoundingBox();const s=g.boundingBox.getSize(V());const ox=R()*9,oy=R()*9;const swap=key!='siding'&&key!='shingle'&&key!='stone'&&key!='stone2'&&key!='snow'&&!key.startsWith('pl')&&key!='concrete'&&key!='panel'&&key!='wallp'&&key!='tiles'&&key!='cream'&&key!='bw'&&key!='stw'&&key!='brick'&&key!='panel2'&&s.y<Math.max(s.x,s.z);
 for(let i=0;i<p.count;i++){const X=p.getX(i),Y=p.getY(i),Z=p.getZ(i),a=Math.abs(n.getX(i)),b=Math.abs(n.getY(i)),c=Math.abs(n.getZ(i));let u,v;if(a>b&&a>c){u=Z;v=Y;if(swap&&s.z>s.y){u=Y;v=Z}}else if(b>c){u=X;v=Z;if(swap&&s.x>s.z){u=Z;v=X}}else{u=X;v=Y;if(swap&&s.x>s.y){u=Y;v=X}}
  uv[i*2]=u/t+(key=='siding'?0:ox);uv[i*2+1]=v/t+(key=='siding'?0:oy)}}
 const o=new T.BufferGeometry();o.setAttribute('position',p);o.setAttribute('normal',n);o.setAttribute('uv',new T.BufferAttribute(uv,2));o.applyMatrix4(m);if(par)o.applyMatrix4(par);(parts[key]??=[]).push(o)}
export const box=(k,w,h,d,x,y,z,rx,ry,rz,par)=>put(k,new T.BoxGeometry(w,h,d),M(x,y,z,rx,ry,rz),par);
export const cyl=(k,a,b,h,seg,x,y,z,rx,ry,rz,par)=>{const g=new T.CylinderGeometry(a,b,h,seg);const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*Math.max(.12,Math.round(6.28*b/TILE[k])*TILE[k]),u.getY(i)*h);put(k,g,M(x,y,z,rx,ry,rz),par,1)};
export const tri=(k,w,h,d,x,y,z,par)=>{const s=new T.Shape([new T.Vector2(-w/2,0),new T.Vector2(w/2,0),new T.Vector2(0,h)]);put(k,new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:false}),M(x,y,z),par)};
export const WIN={x:1.35,y:4.35,z:.02,w:1.25,h:1.75};
function win(x,y,z,w,h,o={},par){const f=.13;if(!o.lit)box('glass',w,h,.03,x,y,z+.02,0,0,0,par);
 box('trim',w+f*2.6,f*1.3,.16,x,y+h/2+f/2,z+.06,0,0,0,par);box('trim',w+f*3.2,f*.8,.26,x,y-h/2-f/2,z+.1,0,0,0,par);for(const s of[-1,1])box('trim',f,h,.13,x+s*(w/2+f/2),y,z+.06,0,0,0,par);
 box('trim',.05,h,.06,x,y,z+.05,0,0,0,par);box('trim',w,.075,.08,x,y,z+.06,0,0,0,par);if(!o.plain)for(const q of[-.25,.25])box('trim',w,.035,.05,x,y+h*q,z+.05,0,0,0,par);
 box('trim',w+f*3.4,.06,.24,x,y+h/2+f*1.35,z+.1,0,0,0,par);
 if(o.sh)for(const s of[-1,1]){if(o.sh==2&&s==1)continue;const r=o.sh==3&&s==1?.16:0,X=x+s*(w*.75+f*1.1);for(const e of[-1,1])box('plank',.06,h,.06,X+e*w*.2,y-r*.5,z+.07,0,0,r,par);for(let i=0;i<11;i++)box('plank',w*.4,.1,.03,X+Math.sin(-r)*((i/10-.5)*h),y-r*.5+(i/10-.5)*h*.96,z+.07,.5,0,r,par)}
 if(o.bd)for(let i=0;i<o.bd;i++)box('plank',w*1.35,.2,.05,x+rr(-.05,.05),y+(i-(o.bd-1)/2)*h/o.bd*.8,z+.17,0,0,rr(-.28,.28),par)}
// ---------- house : main block x -2.6..4 , z -7..0 ; tower left
export function house(){const cx=.75,W=6.6,H=5.4,D=7;
 box('stone',W+.2,.6,D+.2,cx,.3,-D/2);box('siding',W,H,D,cx,.6+H/2,-D/2);
 const gh=3.15,ey=.6+H;tri('siding',W,gh,D,cx,ey,-D);
 const L=Math.hypot(W/2+.55,gh*(W/2+.55)/(W/2)),an=Math.atan2(gh,W/2);
 for(const s of[-1,1]){const mx=cx+s*(W/2+.55)/2,my=ey+gh-(gh*(W/2+.55)/(W/2))/2;const g=new T.BoxGeometry(D+1.1,L,.14);put('shingle',g,new T.Matrix4().makeTranslation(mx,my+.1,-D/2).multiply(new T.Matrix4().makeRotationZ(-s*an)).multiply(new T.Matrix4().makeRotationY(s*Math.PI/2)).multiply(new T.Matrix4().makeRotationX(-Math.PI/2)).multiply(new T.Matrix4()));
  // slab above is laid flat then tilted; barge boards on the front edge
  box('trim',L+.05,.3,.1,mx,my+.0,.58,0,0,-s*an);for(let i=0;i<9;i++){const q=(i+.5)/9;box('trim',.16,.16,.06,cx+s*(W/2+.5)*q,ey+gh-gh*(W/2+.5)/(W/2)*q-.32,.6,0,0,Math.PI/4)}}
 cyl('trim',.02,.07,1.1,6,cx,ey+gh+.55,.5);box('trim',.07,1.25,.08,cx,ey+gh-.75,.6);box('trim',1.55,.09,.08,cx,ey+gh-1.15,.6);
 for(let i=0;i<9;i++)box('shingle',.3,.16,.05,cx,ey+gh+.12,-i*.8,0,0,.785);
 for(const s of[-1,1])box('trim',.2,H,.2,cx+s*W/2,.6+H/2,0);box('trim',W+.3,.22,.14,cx,3.32,.04);box('trim',W+.5,.26,.2,cx,ey,.06);
 for(let i=0;i<14;i++)box('trim',.1,.24,.22,cx-W/2+.3+i*(W-.6)/13,ey-.24,.12);
 win(cx-1.75,4.35,0,1.05,1.65,{bd:2,sh:2});win(WIN.x,WIN.y,0,WIN.w,WIN.h,{lit:1,sh:3});win(3.2,4.35,0,.8,1.65,{});
 cyl('trim',.62,.62,.12,28,cx,ey+1.25,.05,Math.PI/2);cyl('glass',.5,.5,.14,28,cx,ey+1.25,.06,Math.PI/2);box('trim',1,.05,.05,cx,ey+1.25,.15);box('trim',.05,1,.05,cx,ey+1.25,.15);
 win(2.9,1.95,0,1.2,1.5,{bd:3});win(cx-2.1,1.95,0,1.0,1.5,{sh:0});
 // chimney
 box('stone',.9,3.4,.9,2.7,8.3,-3.2);box('stone',1.1,.25,1.1,2.7,9.9,-3.2);cyl('stone',.17,.2,.5,10,2.55,10.2,-3.2);
 // porch
 const px=cx+.05,pw=6.2,pd=2.2;box('plank',pw,.16,pd,px,.62,pd/2);box('stone',pw,.5,.1,px,.28,pd-.06);
 for(let i=0;i<4;i++)box('plank',2,.09,.36,px,.56-i*.155,pd+.16+i*.33,0,0,i==1?.03:0);for(const s of[-1,1])box('plank',.08,.5,1.5,px+s*1,.22,pd+.6,.42);
 const post=[-pw/2+.15,-1.15,1.15,pw/2-.15];for(const q of post){box('trim',.17,2.35,.17,px+q,1.85,pd-.15,0,0,q>2?.025:0);box('trim',.27,.12,.27,px+q,.78,pd-.15);box('trim',.27,.1,.27,px+q,2.95,pd-.15);for(const s of[-1,1])box('trim',.5,.07,.07,px+q+s*.2,2.78,pd-.15,0,0,s*.75)}
 const rail=(a,b)=>{const l=b-a,m=(a+b)/2;box('trim',l,.08,.1,px+m,1.55,pd-.15);box('trim',l,.06,.07,px+m,.9,pd-.15);const n=Math.round(l/.17);for(let i=1;i<n;i++)if(R()>.12)box('trim',.045,.62,.045,px+a+i*l/n,1.22,pd-.15,0,0,rr(-.04,.04))};rail(post[0],post[1]);rail(post[2],post[3]);
 for(let i=0;i<1;i++){const g=new T.BoxGeometry(pw+.5,.1,pd+.65);const mm=M(px,3.28,pd/2+.05,.24);put('shingle',new T.BoxGeometry(pw+.5,pd+.65,.1),mm.clone().multiply(M(0,0,0,-Math.PI/2)))}box('trim',pw+.5,.2,.08,px,2.98,pd+.42,0,0,-.012);
 // door
 box('dark',1.25,2.3,.05,px,1.85,.03);box('plank',1.1,2.2,.08,px+.05,1.82,.12,0,.12);for(const y of[1.35,2.35])for(const x of[-.24,.24])box('trim',.36,.72,.04,px+.05+x,y,.18,0,.12);for(const s of[-1,1])box('trim',.16,2.5,.14,px+s*.72,1.9,.08);box('trim',1.75,.2,.18,px,3.02-.02,.08);cyl('rust',.04,.04,.1,8,px+.45,1.7,.26,1.57);
 // tower
 const tx=-3.55,tz=-1.6,tr=1.62,th=7.1;cyl('stone',tr+.1,tr+.15,.6,8,tx,.3,tz,0,Math.PI/8);{const g=new T.CylinderGeometry(tr,tr,th,8,1);const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*9.6,u.getY(i)*th);put('siding',g,M(tx,.6+th/2,tz,0,Math.PI/8),null,1)}
 {const g=new T.CylinderGeometry(.03,tr+.42,3.5,8,6);const u=g.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*13.2,u.getY(i)*4);const p=g.attributes.position;for(let i=0;i<p.count;i++){const v=(p.getY(i)+1.75)/3.5,k=1-.32*Math.sin(v*Math.PI);p.setX(i,p.getX(i)*k);p.setZ(i,p.getZ(i)*k)}g.computeVertexNormals();put('shingle',g,M(tx,.6+th+1.75,tz,0,Math.PI/8,.0),null,1)}
 cyl('rust',.015,.03,1.3,6,tx+.02,.6+th+3.9,tz);cyl('rust',.09,.09,.18,8,tx+.02,.6+th+3.5,tz);box('rust',.7,.03,.03,tx+.02,.6+th+4.15,tz,0,.5);
 cyl('trim',tr+.25,tr+.14,.25,8,tx,.6+th-.05,tz,0,Math.PI/8);cyl('trim',tr+.08,tr+.08,.16,8,tx,3.4,tz,0,Math.PI/8);cyl('trim',tr+.08,tr+.08,.14,8,tx,5.65,tz,0,Math.PI/8);
 const ap=tr*Math.cos(Math.PI/8);for(const a of[-Math.PI/4,0,Math.PI/4]){const m=new T.Matrix4().makeTranslation(tx,0,tz).multiply(new T.Matrix4().makeRotationY(a)).multiply(new T.Matrix4().makeTranslation(0,0,ap));win(0,6.65,0,.62,1.2,{plain:1},m);win(0,4.5,0,.6,1.35,{plain:1,bd:a?1:0},m);win(0,1.9,0,.6,1.5,{plain:1},m)}
 for(let i=0;i<8;i++){const a=Math.PI/8+i*Math.PI/4+Math.PI/8*0;box('trim',.13,th,.13,tx+Math.sin(a)*tr,.6+th/2,tz+Math.cos(a)*tr,0,a)}
}
const Q=(d)=>new T.Matrix4().makeRotationFromQuaternion(new T.Quaternion().setFromUnitVectors(V(0,1,0),d));
export function tree(x,z,h,r,seed,lean=0,key='bark',dep=6,seg=8){sd=seed;const go=(p,d,l,r,n)=>{const S=n>=dep-1?5:3;let q=p.clone(),dd=d.clone(),r0=r;const a=[];for(let i=0;i<S;i++){dd=dd.clone().add(V(rr(-.2,.2),rr(-.05,.14),rr(-.2,.2))).normalize();const e=q.clone().addScaledVector(dd,l/S),r1=r0*(1-.32/S*1.0);const g=new T.CylinderGeometry(r1,r0*1.02,l/S*1.06,Math.max(4,n>=dep-2?seg:n>2?5:4),1,true);const u=g.attributes.uv;for(let j=0;j<u.count;j++)u.setXY(j,u.getX(j)*Math.max(.3,6.28*r0),u.getY(j)*l/S+i);put(key,g,new T.Matrix4().makeTranslation(...q.clone().add(e).multiplyScalar(.5)).multiply(Q(dd)),null,1);a.push([e,dd,r1]);q=e;r0=r1}
  if(n<=0)return;const K=n>=dep-1?4:3;for(let i=0;i<K;i++){const [e,dd,rq]=a[i==0?S-1:Math.max(S>3?2:1,Math.floor(R()*S))];const an=R()*6.28,sp=i==0?.35:rr(.65,1.15);const o=V(Math.cos(an),0,Math.sin(an));const nd=dd.clone().multiplyScalar(Math.cos(sp)).addScaledVector(o,Math.sin(sp)).add(V(0,-.05*(dep-n),0)).normalize();go(e,nd,l*rr(.55,.8),rq*(i==0?.8:rr(.42,.62)),n-1)}};
 go(V(x,-.1,z),V(lean,1,0).normalize(),h,r,dep);if(seg>6)for(let i=0;i<7;i++){const a=i*.9+R();put(key,new T.CylinderGeometry(.05,r*.55,r*4,6),M(x+Math.cos(a)*r*1.1,.12,z+Math.sin(a)*r*1.1,Math.sin(a)*1.15,0,-Math.cos(a)*1.15))}}
export function fence(){const Z=10.5;for(const s of[-1,1]){box('stone',.72,2.3,.72,s*1.85,1.15,Z);box('stone',.95,.16,.95,s*1.85,2.36,Z);put('stone',new T.SphereGeometry(.26,14,10),M(s*1.85,2.68,Z));
  for(let k=0;k<4;k++){const x0=s*(2.25+k*2.75);const tl=(k==1&&s>0)?.12:rr(-.025,.025);const m=M(x0,0,Z,k==1&&s>0?-.12:0,0,tl*s);box('rust',2.7,.06,.06,s*1.35,1.62,0,0,0,0,m);box('rust',2.7,.06,.06,s*1.35,.28,0,0,0,0,m);for(let i=0;i<14;i++){if(R()<.05)continue;const X=s*(.1+i*.193),hh=1.95+(i%2)*.12;cyl('rust',.018,.018,hh,6,X,hh/2,0,rr(-.01,.01),0,rr(-.012,.012),m);cyl('rust',.001,.045,.2,4,X,hh+.1,0,0,.78,0,m)}box('rust',.09,2.35,.09,s*2.72,1.17,0,0,0,0,m)}
  const g=new T.Matrix4().makeTranslation(s*1.45,0,Z).multiply(new T.Matrix4().makeRotationY(s*(s>0?-1.15:-.85)*-1)).multiply(new T.Matrix4().makeRotationZ(s>0?.05:-.02));for(let i=0;i<8;i++){const X=-s*(.06+i*.17),hh=1.75+.45*Math.sin(i/7*1.5);cyl('rust',.018,.018,hh,6,X,hh/2+.08,0,0,0,0,g);cyl('rust',.001,.045,.18,4,X,hh+.16,0,0,.78,0,g)}for(const y of[.25,1.0,1.65])box('rust',1.25,.055,.05,-s*.62,y,0,0,0,0,g);put('rust',new T.TorusGeometry(.2,.02,6,20),M(-s*.62,1.32,0),g)}
 // mailbox, lamp post
 box('plank',.12,1.25,.12,2.95,.6,12.2,0,0,.13);{const m=M(2.86,1.3,12.2,0,-.3,.13);box('rust',.3,.24,.52,0,0,0,0,0,0,m);const g=new T.CylinderGeometry(.15,.15,.52,14,1,false,0,Math.PI);put('rust',g,M(0,.12,0,Math.PI/2,0,Math.PI/2*0+Math.PI/2),m)}
 // graves
 for(const [x,z,r,h] of[[-4.6,7.6,.09,1],[-6.3,6.4,-.12,.85],[5.4,7.4,-.08,.95]]){box('stone',.75,h,.17,x,h/2-.05,z,-.06,.1,r);put('stone',new T.CylinderGeometry(.375,.375,.17,18,1),M(x-Math.sin(r)*(h-.05),h-.06,z-.05,Math.PI/2,0,r))}
 // path stones
 for(let i=0;i<26;i++){const z=3.8+i*.62;put('stone',new T.CylinderGeometry(rr(.22,.4),rr(.25,.42),.07,7),M(rr(-.55,.7)+.4*(1-z/20),.012,z,rr(-.03,.03),R()*6,rr(-.03,.03)))}}
export const merged=()=>Object.fromEntries(Object.entries(parts).map(([k,a])=>[k,mergeGeometries(a)]));

export const seed=n=>{sd=n};export const take=()=>{const o=merged();for(const k in parts)delete parts[k];return o};
