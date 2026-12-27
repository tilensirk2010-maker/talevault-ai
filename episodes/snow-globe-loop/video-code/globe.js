// The snow globe : one flight without a cut. the last picture is the first picture
import * as T from 'three';
// light rules : rooms get lamps, streets get the moon, the street in the globe gets its own moon
{const C=T.ShaderChunk;C.lights_pars_begin+=`
float dsel(int i){
#if defined(INDOOR)
 return 0.;
#elif defined(MINI)
 return i==0?0.:1.;
#else
 return i==1?0.:1.;
#endif
}
float psel(){
#ifdef INDOOR
 return 1.;
#else
 return 0.;
#endif
}
`;const f=(a,b)=>{const q=C.lights_fragment_begin,n=q.replace(a,m=>m+b);if(n==q)console.log('ERROR light rule '+a);C.lights_fragment_begin=n};f(/getDirectionalLightInfo\([^;]*;/,'\n directLight.color*=dsel(UNROLLED_LOOP_INDEX);');f(/getPointLightInfo\([^;]*;/,'\n directLight.color*=psel();');f(/getSpotLightInfo\([^;]*;/,'\n directLight.color*=psel();')}
const E=await import('./eng.js');const {V,W,H,s,cam,U,P,rr,R,pick,clamp,lerp,ez,eo,person,box,cyl,M,Bld,mood,draw,g,paint}=E;const pi=Math.PI;
const TL=await(await fetch('tl.json')).json(),TT=TL.dur,K=Object.fromEntries(TL.L.map(l=>[l.k,l])),wt=(k,i)=>K[k].w.at(i)[1];
const NIGHT={top:'#101c4e',bot:'#4a62b4',sun:'#b4ccff',sp:2.3,hs:'#7f9cf0',hg:'#4a5a92',hp:.95,ep:.45,fill:.35,dir:[-.55,.68,.50],haze:'#4a5fae',hk:0,ex:1.22,cloud:.45,star:1.1,sat:1.2,bl:.34,vig:.35};
const WC=V(0,14,0),RW=48,KK=.025,G=V(0,5.0,-15.1),HZ=-8;
const IN=new Map(),toIn=o=>{o.traverse(m=>{if(m.isMesh&&!m.material.isShaderMaterial){const a=m.material;if(!IN.has(a)){const b=a.clone();b.defines={...b.defines,INDOOR:''};IN.set(a,b)}m.material=IN.get(a)}});return o};
// ================= the street
const S=new T.Group(),glowM=[];E.seed(7);const b=new Bld();
const hy=(x,z)=>.30*Math.sin(x*.21+z*.13)*Math.cos(z*.19)+.35;const inStreet=z=>clamp(1-Math.abs(z-4.5)/6.4)*1;
{const ge=new T.RingGeometry(.01,47,90,34).rotateX(-pi/2),p=ge.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),q=ez(inStreet(z)*3),ed=clamp((Math.hypot(x,z)-36)/10);p.setY(i,hy(x,z)*(1-q)-.1*q+ed*ed*2.2)}ge.computeVertexNormals();b.at();b.add(ge,'#eef3ff',0,0,0,0,0,0,0)}
for(let i=0;i<330;i++){const x=rr(-44,44),z=rr(-.6,9.6);if(Math.hypot(x,z)>43)continue;b.at(x,-.02,z,R()*6);b.box(rr(1.2,1.9),.22,rr(1,1.5),pick(['#8f9cc0','#a3aecd','#7e8bb2','#b9c3dd']),0,0,0,0,0,0,.09)}
for(let i=0;i<9;i++){b.at((i%2?.8:-.6),.5,-1.6-i*.72,rr(-.2,.2));b.box(1.7,.2,.95,'#a3aecd',0,0,0,0,0,0,.08)}
const gl=(w,h,x,y,z,c,k=1,ry=0)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(k)}));m.position.set(x,y,z);m.rotation.y=ry;S.add(m);return m};
const heap=(w,h,d,x,y,z,rz=0,rx=0)=>b.box(w,h,d,'#f4f7ff',x,y,z,rx,0,rz,Math.min(w,h,d)*.48);
const roof=(w,h,d,y0,rc,z0=0)=>{const rh=w*.46,L=Math.hypot(w/2+1.3,rh*(w/2+1.3)/(w/2)),an=Math.atan2(rh,w/2);const sh=new T.Shape([new T.Vector2(-w/2,0),new T.Vector2(w/2,0),new T.Vector2(0,rh)]);for(const z of[-d/2,d/2-.5])b.add(new T.ExtrudeGeometry(sh,{depth:.5,bevelEnabled:false}),h,0,y0,z0+z);
 for(const e of[-1,1]){const mx=e*(w/2+1.3)/2,my=y0+rh-rh*(w/2+1.3)/w;b.box(L,.6,d+2.2,rc,mx,my+.25,z0,0,0,-e*an,.2);b.box(L-.25,.75,d+1.9,'#f1f5ff',mx-e*.1,my+.82,z0,0,0,-e*an,.36);for(let i=0;i<9;i++)b.add(new T.ConeGeometry(.13,rr(.5,1.3),6).rotateX(pi),'#cfe2ff',e*(w/2+1.15),y0-.62,z0-d/2+.6+i*(d-.6)/8)}b.box(1.1,.9,d+1.8,'#f4f7ff',0,y0+rh+.95,z0,0,0,0,.42);return rh};
const lite=(x,y,z,w=2.2,h=2.6,on)=>{b.box(w+.5,h+.5,.3,'#e9e2d4',x,y,z,0,0,0,.06);b.box(w,h,.34,on?'#ffce6a':'#26366e',x,y,z+.02,0,0,0,.03);b.box(.16,h,.42,'#e9e2d4',x,y,z,0,0,0,0);b.box(w,.16,.42,'#e9e2d4',x,y,z,0,0,0,0);heap(w+.8,.5,.8,x,y-h/2-.35,z+.35)};
const house=(x,z,ry,o)=>{const {w=14,h=15,d=14,c,rc}=o;b.at(x,.2,z,ry);b.box(w,h,d,c,0,h/2,-d/2,0,0,0,.12);b.box(w+.5,1,d+.5,'#6f7aa0',0,.4,-d/2);roof(w,c,d,h,rc,-d/2);b.box(1.7,5,1.7,'#a4574a',w*.27,h+w*.36,-d*.6);heap(2,.7,2,w*.27,h+w*.36+2.7,-d*.6);b.box(3,5,.4,o.dc||'#6a3f2c',0,3,.05);b.box(3.6,.4,1.6,rc,0,5.9,.7);heap(3.6,.5,1.5,0,6.3,.7);b.ball(.2,'#f2c230',.95,3,.35);for(const [X,Y]of[[-w*.31,3.6],[w*.31,3.6],[-w*.31,h*.68],[0,h*.68],[w*.31,h*.68]])lite(X,Y,.05);for(const e of[-1,1])b.box(.5,h,.5,'#e9e2d4',e*w/2,h/2,0,0,0,0,.05)};
house(-20.5,-8.6,.10,{c:'#c96f5e',rc:'#5a3a62',h:14,dc:'#2f6b58'});house(20.5,-8.6,-.10,{c:'#5f8fc0',rc:'#8a3f3a',h:16,dc:'#7a3a2c'});house(20,17.5,pi+.12,{c:'#7fae7c',rc:'#4a4f86',h:12,w:13,d:11,dc:'#8a3f3a'});house(-20,17.5,pi-.12,{c:'#d9a24e',rc:'#3f5f6e',h:12,w:13,d:11,dc:'#3f5f8e'});
const HB=[];const fir=(x,z,k,sn=1)=>{b.at(x,.2,z,R()*6,k);b.cyl(.5,.7,2.4,'#6a4632',0,1.1,0,8);for(let i=0;i<4;i++){const r=3.3-i*.72,y=3+i*2.15;b.cone(r,3.4,pick(['#2f7a62','#2a6e5c','#37866a']),0,y,0,9,i*.4);b.cone(r*.80,2.1,'#eef4ff',0,y+.78,0,9,i*.4)}};
for(let i=0;i<46;i++){const a=i/46*2*pi+rr(-.04,.04),r=rr(36,42.5),x=Math.cos(a)*r,z=Math.sin(a)*r;if(Math.abs(z-4.5)<7||(z>18&&Math.abs(x)<19))continue;fir(x,z,rr(.95,1.55))}for(const[x,z,k]of[[-11.2,-12,.95],[11.3,-13,1.05],[-10,14,.8],[10.4,15,.75],[-10.5,29,.55],[-6,33,.6],[5.5,32,.62],[10,28,.5],[1,36,.5],[0,-31,1.6],[-9,-31,1.3],[9,-30,1.5]])fir(x,z,k);
// lamps
const LP=[[-9.6,-3.4],[10,-3.4],[-14,11.8],[14,11.8],[-29,-2],[30,-2]];const pool=paint(256,256,(x)=>{const q=x.createRadialGradient(128,128,4,128,128,126);q.addColorStop(0,'rgba(255,196,96,.85)');q.addColorStop(.35,'rgba(255,170,70,.32)');q.addColorStop(1,'rgba(255,150,50,0)');x.fillStyle=q;x.fillRect(0,0,256,256)});const poolM=new T.MeshBasicMaterial({map:pool,transparent:true,depthWrite:false,blending:T.AdditiveBlending});
for(const[x,z]of LP){b.at(x,0,z);b.cyl(.16,.26,7,'#28304c',0,3.5,0,10);b.cyl(.5,.62,.7,'#28304c',0,.5,0,10);b.box(1.25,.2,1.25,'#28304c',0,7,0);b.box(1.5,.3,1.5,'#28304c',0,8.7,0);heap(1.5,.5,1.5,0,9.05,0);const m=new T.Mesh(new T.BoxGeometry(.95,1.5,.95),new T.MeshBasicMaterial({color:new T.Color('#ffbe5c').multiplyScalar(2.1)}));m.position.set(x,7.85,z);S.add(m);const q=new T.Mesh(new T.PlaneGeometry(15,15).rotateX(-pi/2),poolM);q.position.set(x,.95,z);S.add(q)}
// light that falls out of the window on the snow
{const q=new T.Mesh(new T.PlaneGeometry(15,13).rotateX(-pi/2),poolM);q.position.set(0,.98,-2.6);S.add(q)}
// fence, snowman, post box, sled
for(const e of[-1,1])for(let i=0;i<8;i++){const x=e*(3+i*.95);if(Math.abs(x)>9.2)continue;b.at(x,.2,-3.6);b.box(.5,1.9,.22,'#e9e2d4',0,.95,0,0,0,0,.08);heap(.6,.3,.4,0,1.98,0)}for(const e of[-1,1]){b.at(e*6.1,.2,-3.7);b.box(6.4,.22,.16,'#d8d0c2',0,.7,0);b.box(6.4,.22,.16,'#d8d0c2',0,1.4,0)}
b.at(6.2,.3,-5.6,-.35,.8);b.ball(1.5,'#f7faff',0,1.2,0);b.ball(1.1,'#f7faff',0,3.2,0);b.ball(.8,'#f7faff',0,4.7,0);b.add(new T.ConeGeometry(.13,.8,8).rotateX(pi/2),'#ff8a2a',0,4.7,1);for(const e of[-1,1])b.ball(.11,'#1a1a22',e*.28,4.95,.72);b.cyl(.62,.62,.8,'#2a2a3a',0,5.7,0);b.cyl(1,1,.14,'#2a2a3a',0,5.35,0);b.box(1.9,.4,1.9,'#d8443c',0,4.0,0,0,.2,0,.15);
b.at(-3.4,.2,-2.6);b.box(.22,1.9,.22,'#6a4632',0,.9,0);b.box(.9,.7,1.2,'#d8443c',0,2.1,0);heap(1,.35,1.3,0,2.55,0);
// the house of the boy : hollow, with one big open window (x -3..3, y 4..9.2)
const wc='#8f6fc0',rc='#3a3f78',hw=8.4,hh=11,zb=-25;b.at();b.box(hw-3,hh,.55,wc,-(hw+3)/2,hh/2+.2,HZ-.27,0,0,0,.05);b.box(hw-3,hh,.55,wc,(hw+3)/2,hh/2+.2,HZ-.27,0,0,0,.05);b.box(6.02,3.9,.55,wc,0,2.05,HZ-.27,0,0,0,.03);b.box(6.02,2.05,.55,wc,0,10.2,HZ-.27,0,0,0,.03);for(const e of[-1,1])b.box(.5,hh,17,wc,e*(hw-.25),hh/2+.2,(HZ+zb)/2,0,0,0,.04);b.box(hw*2,hh,.5,wc,0,hh/2+.2,zb,0,0,0,.04);b.box(hw*2+.6,.9,17.6,'#6f7aa0',0,.35,(HZ+zb)/2);b.box(hw*2,.4,17,wc,0,hh+.1,(HZ+zb)/2);roof(hw*2,wc,17,hh+.2,rc,(HZ+zb)/2);b.box(2,6,2,'#a4574a',5,hh+6.4,-19);heap(2.3,.8,2.3,5,hh+9.6,-19);
for(const e of[-1,1]){b.box(.45,6,.8,'#f2ead9',e*3.15,6.6,HZ+.05);b.box(1.7,5.9,.3,'#d8543a',e*4.35,6.6,HZ+.18);for(let i=0;i<6;i++)b.box(1.3,.22,.4,'#f0745a',e*4.35,4.4+i*.88,HZ+.2);b.box(.55,hh,.55,'#f2ead9',e*hw,hh/2+.2,HZ,0,0,0,.05)}b.box(7,.45,.8,'#f2ead9',0,9.45,HZ+.05);b.box(7.4,.4,1.3,'#f2ead9',0,3.75,HZ+.25);heap(7.3,.6,1.2,0,4.02,HZ+.45);for(let i=0;i<10;i++)b.add(new T.ConeGeometry(.12,rr(.4,1.1),6).rotateX(pi),'#cfe2ff',-3.1+i*.69,8.9,HZ+.42);lite(0,14.6,HZ+.1,2.4,2.4);b.box(5,1.3,.7,'#c98f4e',0,2.7,HZ+.4);for(let i=0;i<6;i++)heap(.9,.7,.8,-2+i*.8,3.4,HZ+.45);
const out=b.mesh({roughness:.78});S.add(out);
// ================= the room
const RM=new T.Group();const q=new Bld();E.seed(5);const zz=(HZ+zb)/2;q.at();for(let i=0;i<13;i++)q.box(1.3,.2,16.4,pick(['#b67a46','#a86d3c','#c08650']),-7.8+i*1.3,.9,zz,0,0,0,.04);
for(const e of[-1,1]){q.box(.16,10.2,16.4,'#3f8f8a',e*7.95,6,zz,0,0,0,0);for(let i=0;i<9;i++)q.box(.2,10.2,.75,'#4aa39c',e*7.93,6,HZ-1.4-i*1.85,0,0,0,0);q.box(.35,1.1,16.4,'#f2ead9',e*7.85,1.5,zz)}q.box(16,10.2,.16,'#3f8f8a',0,6,zb+.35,0,0,0,0);q.box(16,.2,16.4,'#efe6d6',0,10.9,zz,0,0,0,0);for(const z of[-11,-16,-21])q.box(16,.55,.6,'#8a5a38',0,10.55,z);
for(const e of[-1,1]){q.box(5,10,.14,'#3f8f8a',e*5.55,6,HZ-.62,0,0,0,0);q.box(1.2,6.4,.35,'#e8b23c',e*3.55,6.5,HZ-.8,0,0,0,.15);q.box(.5,6.4,.5,'#f2c552',e*3.15,6.5,HZ-.85,0,0,0,.2);q.box(.5,6.4,.5,'#d89f2c',e*3.95,6.5,HZ-.85,0,0,0,.2)}q.box(6.2,3,.14,'#3f8f8a',0,2.4,HZ-.62,0,0,0,0);q.box(6.2,1.8,.14,'#3f8f8a',0,10.1,HZ-.62,0,0,0,0);q.box(9.4,.28,1.2,'#8a5a38',0,9.62,HZ-1.2);q.box(6.8,.3,1.1,'#f2ead9',0,3.85,HZ-.75);
q.cyl(4.6,4.6,.12,'#d8543a',0,1.06,-14,40);q.cyl(3.6,3.6,.14,'#f2c98a',0,1.07,-14,40);q.cyl(2.6,2.6,.16,'#d8543a',0,1.08,-14,40);
q.box(6.4,.36,3.0,'#9a6236',0,3.16,-16.0,0,0,0,.1);for(const x of[-2.9,2.9])for(const z of[-14.9,-17.1])q.box(.36,2.2,.36,'#7e4e2a',x,2.0,z);// desk
q.box(3.6,1.6,7,'#7e4e2a',-6,1.9,-19.5);q.box(3.4,.9,6.7,'#f4f7ff',-6,2.9,-19.5,0,0,0,.35);q.box(3.6,.8,4.6,'#4a78d0',-6,3.25,-18.6,0,0,0,.35);q.box(2.6,.8,1.6,'#ffffff',-6,3.6,-22,0,0,0,.35);
for(const y of[5.2,7.6]){q.box(1.3,.25,7,'#8a5a38',7.1,y,-13.4)}const BC=['#e0503c','#f2c230','#58b06a','#5aa0e0','#a86ad8','#f08a4a','#f4f0e8'];for(let i=0;i<9;i++)q.box(.95,rr(1.2,1.75),.38,BC[i%7],7.15,6.15,-16.5+i*.45,0,0,i==8?.18:0,.05);
q.box(.14,2.6,3.4,'#f2ead9',-7.8,7.4,-12.6);q.box(.16,2.2,3.0,'#5aa0e0',-7.74,7.4,-12.6);q.ball(.7,'#f2c230',-7.6,7.5,-12.2,1);
RM.add(q.mesh({roughness:.7}));toIn(RM);
const things=new T.Group();const fall=[];for(let i=0;i<5;i++){const m=box(.95,1.6,.42,BC[(i+2)%7],-2.3+i*1.05,10.45,HZ-1.25,things,.05);m.scale.set(.42,.85,2);fall.push(m)}for(const[c,x]of[['#e0503c',.35],['#5aa0e0',-.1]]){}const mug=new T.Group();cyl(.34,.3,.7,'#e0503c',0,.35,0,mug);mug.position.set(-2.3,3.34,-15.4);things.add(mug);const pens=[0,1,2].map(i=>{const m=cyl(.07,.07,1.1,['#f2c230','#58b06a','#a86ad8'][i],1.9+i*.22,3.42,-15.8,things,6);m.rotation.set(pi/2,0,.3*i);return m});
const chair=new T.Group();cyl(.18,.18,1.9,'#4a4f6a',0,2.1,0,chair);cyl(1.1,1.25,.2,'#4a4f6a',0,1.12,0,chair);box(2.3,.42,2.1,'#d8543a',0,3.2,0,chair,.18);chair.position.set(0,0,-12.4);things.add(chair);
const lamp=new T.Group();lamp.position.set(0,10.6,-15.6);cyl(.04,.04,.6,'#2a2a34',0,-.2,0,lamp,6);const shade=cyl(.35,1.15,.8,'#d8543a',0,-.75,0,lamp,24);shade.castShadow=false;const bulb=new T.Mesh(new T.SphereGeometry(.42,16,12),new T.MeshBasicMaterial({color:new T.Color('#ffd890').multiplyScalar(2.2)}));bulb.position.y=-1.08;lamp.add(bulb);things.add(lamp);toIn(things);
const spot=new T.SpotLight('#ffcf8c',40,30,1.15,.75,1.2);spot.castShadow=true;spot.shadow.mapSize.set(1536,1536);spot.shadow.camera.near=.5;spot.shadow.bias=-.0006;spot.shadow.normalBias=.2;spot.shadow.radius=3;s.add(spot,spot.target);
const pt1=new T.PointLight('#ffb466',58,26,1.5),pt2=new T.PointLight('#ff9a5a',34,24,1.5),ms=new T.SpotLight('#ffcf8c',0,30*KK,1.15,.75,1.2),m1=new T.PointLight('#ffb466',0,26*KK,1.5),m2=new T.PointLight('#ff9a5a',0,24*KK,1.5);ms.castShadow=true;ms.shadow.mapSize.set(1024,1024);ms.shadow.camera.near=.5*KK;ms.shadow.bias=-.0006;ms.shadow.normalBias=.2*KK;ms.shadow.radius=2;pt1.position.set(-3.6,8.2,-20.5);pt2.position.set(4.4,7.6,-11.4);s.add(pt1,pt2,ms,ms.target,m1,m2);
// ================= the boy. his eye is drawn by the same hand as the eye in the sky
const eye=(x,cx,cy,r,op,px,py)=>{x.save();const h=r*op;x.beginPath();x.ellipse(cx,cy,r*.84,Math.max(h,.01),0,0,7);x.fillStyle='#fff';x.fill();x.clip();const ix=cx+px*r*.34,iy=cy+py*r*.36;const q=x.createRadialGradient(ix,iy,r*.05,ix,iy,r*.54);q.addColorStop(0,'#b8f060');q.addColorStop(.6,'#3fae4a');q.addColorStop(1,'#14603a');x.fillStyle=q;x.beginPath();x.arc(ix,iy,r*.54,0,7);x.fill();x.strokeStyle='rgba(225,255,150,.55)';x.lineWidth=r*.022;for(let i=0;i<26;i++){const a=i/26*2*pi;x.beginPath();x.moveTo(ix+Math.cos(a)*r*.27,iy+Math.sin(a)*r*.27);x.lineTo(ix+Math.cos(a+.05)*r*.47,iy+Math.sin(a+.05)*r*.47);x.stroke()}x.fillStyle='#0d120f';x.beginPath();x.arc(ix,iy,r*.26,0,7);x.fill();x.fillStyle='#fff';x.beginPath();x.arc(ix+r*.19,iy-r*.2,r*.13,0,7);x.arc(ix-r*.16,iy+r*.2,r*.06,0,7);x.fill();x.restore();x.strokeStyle='#4a1c10';x.lineWidth=r*.12;x.lineCap='round';x.beginPath();if(op>.12)x.ellipse(cx,cy,r*.86,h,0,pi*1.04,pi*1.96);else x.ellipse(cx,cy-r*.1,r*.8,r*.3,0,pi*.15,pi*.85);x.stroke()};
const fc=(x,o)=>{x.clearRect(0,0,512,512);eye(x,158,222,64,o.op,o.px,o.py);eye(x,354,222,64,o.op,o.px,o.py);x.strokeStyle='#a83c18';x.lineWidth=22;x.lineCap='round';for(const e of[-1,1]){x.beginPath();x.moveTo(256+e*148,128-o.br*26+(e*0));x.lineTo(256+e*56,128-o.br*26-o.wo*26);x.stroke()}x.fillStyle='#c8743c';for(const[a,c]of[[96,300],[126,318],[84,330],[416,300],[386,318],[428,330]]){x.beginPath();x.arc(a,c,7,0,7);x.fill()}
 x.lineWidth=18;x.strokeStyle='#5a2018';if(o.mo=='o'){x.fillStyle='#5a1616';x.beginPath();x.ellipse(256,382,30+o.mk*14,14+o.mk*40,0,0,7);x.fill();x.fillStyle='#e2726e';x.beginPath();x.ellipse(256,392+o.mk*26,20+o.mk*8,5+o.mk*11,0,0,7);x.fill()}else{x.beginPath();x.moveTo(206,o.mo=='s'?368:380);x.quadraticCurveTo(256,o.mo=='s'?410:o.mo=='w'?356:380,306,o.mo=='s'?368:380);x.stroke()}};
const BOY={skin:'#f6cfa8',hairC:'#d4582a',top:'#f0b23c',belt:'#d89a2a',leg:'#33457c',shoe:'#f4f0e8',collar:'#fff3dc'};
const mkBoy=()=>{const c=person(BOY);for(const[x,y,z,a]of[[-.35,1.42,.3,.4],[.1,1.48,.35,-.2],[.42,1.4,.2,-.6],[0,1.45,-.25,.3]]){const m=box(.42,.42,.42,'#d4582a',x,y,z,c.head,.14);m.rotation.set(a,a*2,a)}const tx=paint(512,512,x=>{});c.f.material=new T.MeshStandardMaterial({map:tx,transparent:true,roughness:.8,polygonOffset:true,polygonOffsetFactor:-2});c.f.position.z=.612;toIn(c.g);c.fd=o=>{const k=JSON.stringify(o);if(k!=c.fk){c.fk=k;tx.redraw(x=>fc(x,o))}};c.g.visible=true;return c};
const A=mkBoy(),B=mkBoy();
const sit=(c,ry=pi)=>{c.at(0,-12.4,ry,1.65);c.lL.rotation.set(-1.05,0,-.04);c.lR.rotation.set(-1.05,0,.04);c.arm(-1,1.36,.13);c.arm(1,1.36,.13)};
// ================= the snow globe
const GG=new T.Group();s.add(GG);const mg=new T.Group();mg.scale.setScalar(KK);mg.position.copy(WC).multiplyScalar(-KK);GG.add(mg);
const SM=S.clone(true);SM.traverse(m=>{if(m.isMesh&&m.material==out.material){m.material=out.material.clone();m.material.defines={...m.material.defines,MINI:''}}});mg.add(SM);const RMm=RM.clone(true);mg.add(RMm);s.add(S,RM,things,A.g);mg.add(B.g);
const thM=things.clone(true);mg.add(thM);
const skyIn=new T.Mesh(new T.SphereGeometry(1.2,64,40),new T.ShaderMaterial({side:T.BackSide,uniforms:E.skyM.uniforms,vertexShader:'varying vec3 d;void main(){vec4 w=modelMatrix*vec4(position,1.);d=w.xyz-cameraPosition;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:E.skyM.fragmentShader}));GG.add(skyIn);
{const a=Math.acos(-14/48);const m=new T.Mesh(new T.SphereGeometry(47.7,60,16,0,2*pi,a,pi-a),new T.MeshStandardMaterial({color:'#dfe8ff',roughness:.8,defines:{STANDARD:'',MINI:''}}));m.position.copy(WC);mg.add(m)}
const glassU={near:{value:1}};const glass=new T.Mesh(new T.SphereGeometry(1.215,64,40),new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:glassU,vertexShader:'varying vec3 n,p;void main(){vec4 w=modelMatrix*vec4(position,1.);n=normalize(mat3(modelMatrix)*normal);p=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}',fragmentShader:`varying vec3 n,p;uniform float near;void main(){vec3 e=normalize(cameraPosition-p),N=normalize(n);float f=pow(1.-max(dot(N,e),0.),2.6);vec3 r=reflect(-e,N);vec3 k=mat3(viewMatrix)*N;float ra=length(k.xy),an=atan(k.y,k.x);float w=smoothstep(.0,.05,.075-abs(ra-.80))*smoothstep(.0,.16,.42-abs(an-2.35));w=max(w,smoothstep(.0,.05,.06-abs(ra-.80))*smoothstep(.0,.10,.12-abs(an-1.55)));float w2=0.;vec3 c=vec3(.62,.80,1.)*f*1.15+vec3(1.,.86,.6)*(w*.8);gl_FragColor=vec4(c*near,clamp(f*.55+w*.45,0.,1.)*near);}`}));glass.renderOrder=9;GG.add(glass);
const base=new T.Group();{const pr=[[0,-1.66],[1.12,-1.66],[1.16,-1.60],[1.16,-1.46],[1.02,-1.38],[.98,-1.12],[1.06,-1.04],[1.06,-.92],[.98,-.86],[.80,-.86]].map(a=>new T.Vector2(...a));const m=new T.Mesh(new T.LatheGeometry(pr,48),M('#a4402e',{roughness:.45}));m.castShadow=m.receiveShadow=true;base.add(m);for(const y of[-1.42,-1.0]){const t=new T.Mesh(new T.TorusGeometry(1.07,.045,10,60).rotateX(pi/2),M('#f2c552',{metalness:.5,roughness:.35}));t.position.y=y;base.add(t)}toIn(base)}GG.add(base);
const minG=new T.Group();{const m=new T.Mesh(new T.SphereGeometry(1.2,24,16),new T.MeshBasicMaterial({color:new T.Color('#7f9cf0').multiplyScalar(1.1)}));minG.add(m,base.clone(true));minG.position.copy(G);mg.add(minG)}
// main small globe picture for the first frames : same simple ball far away
const farG=minG.clone(true);s.add(farG);
// ================= second moon only for the street in the globe
const sunM=new T.DirectionalLight('#fff',1);sunM.castShadow=true;sunM.shadow.mapSize.set(3072,3072);sunM.shadow.radius=2.5;{const i=s.children.indexOf(E.sun);s.add(sunM,sunM.target);s.remove(sunM);s.children.splice(i+1,0,sunM);sunM.parent=s}
// ================= falling snow (every flake falls a whole number of times in one round)
const NF=1500,fl=[];E.seed(99);for(let i=0;i<NF;i++){const a=R()*2*pi,r=Math.sqrt(R())*45;fl.push([Math.cos(a)*r,Math.sin(a)*r,R(),3+Math.floor(R()*3),R()*6.3,rr(.10,.24)])}
const flG=new T.IcosahedronGeometry(1,1),flM=new T.MeshBasicMaterial({color:new T.Color('#eaf1ff').multiplyScalar(1.0)});const F1=new T.InstancedMesh(flG,flM,NF),F2=new T.InstancedMesh(flG,flM,NF);F1.frustumCulled=F2.frustumCulled=false;s.add(F1);mg.add(F2);const O=new T.Object3D();
const flakes=(t,sw,near,near2)=>{for(let i=0;i<NF;i++){const f=fl[i],w=2*pi*t/TT;let x=f[0]+1.6*Math.sin(w*4+f[4]),z=f[1]+1.4*Math.sin(w*3+f[4]*2),y=44*(1-((f[2]+t/TT*f[3])%1));if(sw>0){const a=sw*(1.2+f[2]*3)*(1+.4*Math.sin(f[4]*3)),c=Math.cos(a),s_=Math.sin(a),X=x*c-z*s_;z=x*s_+z*c;x=X;const k=Math.min(1,sw);y=lerp(y,(y*1.7+30*Math.sin(f[4]*5+sw*2.2)+44)%44,k*.55)}const rr_=Math.hypot(x,z,y-14);let k=f[5]*clamp((46-rr_)/3)*clamp(y/.8);if(Math.abs(x)<9.6&&z<-7.0&&z>-26.2&&y<20)k=0;O.position.set(x,y,z);O.scale.setScalar(Math.max(k*clamp((O.position.distanceTo(near2)-4)/8),.0001));O.updateMatrix();F2.setMatrixAt(i,O.matrix);const d=O.position.distanceTo(near);O.scale.setScalar(Math.max(k*clamp((d-4)/8),.0001));O.updateMatrix();F1.setMatrixAt(i,O.matrix)}F1.instanceMatrix.needsUpdate=F2.instanceMatrix.needsUpdate=true};
// ================= the giant eye behind the houses
const gt=paint(1024,1024,x=>{});const giant=new T.Mesh(new T.PlaneGeometry(80,80),new T.MeshBasicMaterial({map:gt,transparent:true}));giant.position.set(-.2,11.5,48);giant.rotation.y=pi;s.add(giant);let gk='';
const drawG=(op,px,py)=>{const k=[op,px,py].map(v=>v.toFixed(3)).join();if(k==gk)return;gk=k;gt.redraw(x=>{x.clearRect(0,0,1024,1024);x.fillStyle='#e2a884';x.fillRect(0,0,1024,1024);const q=x.createRadialGradient(512,520,200,512,520,640);q.addColorStop(0,'rgba(255,225,190,.5)');q.addColorStop(1,'rgba(40,30,90,.65)');x.fillStyle=q;x.fillRect(0,0,1024,1024);x.save();x.shadowColor='rgba(90,30,30,.55)';x.shadowBlur=44;eye(x,512,512,165,op,px,py);x.restore();eye(x,512,512,165,op,px,py);x.strokeStyle='#b8431c';x.lineWidth=46;x.lineCap='round';x.beginPath();x.moveTo(350,312);x.quadraticCurveTo(515,262,690,300);x.stroke();x.fillStyle='#c8743c';for(const[a,c,r]of[[330,690,17],[400,735,20],[300,765,15],[640,720,17],[705,680,19]]){x.beginPath();x.arc(a,c,r,0,7);x.fill()}})};
// ================= the flight : place and look point, in one smooth line through the loop
const w0=p=>WC.clone().add(p.clone().sub(G).divideScalar(KK)),w1=p=>G.clone().add(p.clone().sub(WC).multiplyScalar(KK));
const e0=K.l0.e,s2=K.l2.s,s3=K.l3.s,s4=K.l4.s,s6=K.l6.s,s7=K.l7.s,s8=K.l8.s,s9=K.l9.s,wl=wt('l9',4);
const KA=[[0,[6.5,25,37.5],[0,7,-8]],[e0*.55,[4.6,18.5,25],[0,7,-8]],[e0+.35,[1.5,9.6,5],[0,6.3,-11]],[e0+1.45,[1.0,8.0,-6.6],[0,5.6,-15]],[e0+2.5,[2.5,7.9,-10.9],[0,5.1,-15.1]]].map(k=>[k[0],V(...k[1]),V(...k[2])]);
const KB=[[s2+.1,[2.05,6.9,-12.7],[0,5.0,-15.1]],[s2+1.7,[1.15,5.85,-13.45],[0,4.87,-15.1]],[s3-1.05,[1.4,5.95,-13.3],[0,4.87,-15.1]],[s3-.4,[4.7,7.0,-16.4],[0,5.2,-14.2]],[s3+.35,[2.1,7.7,-21.4],[0,5.7,-13.4]],[s4-.1,[.35,8.5,-22.3],[0,5.7,-13]],[s6-.2,[.1,8.3,-21.6],[0,5.85,-13]],[s6+1.5,[1.25,7.5,-20.6],[.62,7.0,-9]],[s7+.1,[1.4,7.45,-19.9],[.85,7.25,-8]],[s7+2.2,[1.5,7.4,-19.0],[.95,7.4,-8]],[s8+.15,[1.45,7.35,-19.7],[.85,7.2,-8.6]],[s8+1.0,[1.35,7.35,-21.1],[.66,6.9,-10]],[s9-.15,[1.4,7.4,-21.4],[.6,6.8,-11]],[s9+.65,[5.0,7.9,-17.6],[0,5.3,-14.6]],[s9+1.25,[4.9,8.5,-13.4],[0,5.1,-15.1]],[s9+1.8,[2.75,8.6,-11.2],[0,5.0,-15.1]]].map(k=>[k[0],V(...k[1]),V(...k[2])]);
const d0=w0(KB.at(-1)[1]),l0_=w0(KB.at(-1)[2]),td=KB.at(-1)[0];const KD=[.45,.8].map(u=>{const a=d0.clone().sub(WC),z=KA[0][1].clone().sub(WC);const L=Math.exp(lerp(Math.log(a.length()),Math.log(z.length()),u));return[lerp(td,TT,u),a.clone().normalize().lerp(z.clone().normalize(),u).normalize().multiplyScalar(L).add(WC),l0_.clone().lerp(KA[0][2],ez(u))]});
const sh=(k,d)=>[k[0]+d,k[1],k[2]],inW=k=>[k[0],w1(k[1]),w1(k[2])],inS=k=>[k[0],w0(k[1]),w0(k[2])];
const N1=[...KD.map(k=>sh(k,-TT)),...KA,...KB,...KD.map(inW),...KA.map(k=>inW(sh(k,TT)))],N2=[...KB.slice(-3).map(inS),...KD,...KA.map(k=>sh(k,TT))];
const spl=(N,t,j)=>{let i=N.findIndex(k=>k[0]>t)-1;if(i<0)i=N.length-2;const a=N[i],c=N[i+1],h=c[0]-a[0],u=clamp((t-a[0])/h);const tg=n=>{const p=N[Math.max(0,n-1)],q=N[n],r=N[Math.min(N.length-1,n+1)];if(p==q||q==r)return V(0,0,0);const v1=q[j].clone().sub(p[j]).divideScalar(q[0]-p[0]),v2=r[j].clone().sub(q[j]).divideScalar(r[0]-q[0]);const h1=q[0]-p[0],h2=r[0]-q[0];return v1.multiplyScalar(h2/(h1+h2)).add(v2.multiplyScalar(h1/(h1+h2)))};const m0=tg(i).multiplyScalar(h),m1=tg(i+1).multiplyScalar(h),u2=u*u,u3=u2*u;return a[j].clone().multiplyScalar(2*u3-3*u2+1).add(m0.multiplyScalar(u3-2*u2+u)).add(c[j].clone().multiplyScalar(-2*u3+3*u2)).add(m1.multiplyScalar(u3-u2))};
// ================= words : small groups, the spoken word lit up
const caps=[];TL.L.forEach((l,li)=>{let c=[];const push=()=>{if(c.length)caps.push({w:c,s:c[0][1]});c=[]};l.w.forEach((w,i)=>{const n=c.reduce((a,x)=>a+x[0].length+1,0);if(c.length&&(n+w[0].length>15||c.length>=4))push();c.push(w);if(/[.,!?]$/.test(w[0]))push()});push();const q=caps.at(-1);q.end=l.e+.25});caps.forEach((c,i)=>{c.e=Math.min(c.end??1e9,caps[i+1]?.s??TT)});
const hot=/^(eye|giant|shake|shakes|own)$/i;
const word=(t)=>{const c=caps.find(c=>t>=c.s-.02&&t<c.e-.02)||(t>TT-.02?caps[0]:null);if(!c)return;const a=clamp((t-c.s+.02)/.10);g.save();g.translate(W/2,1440);const k=.86+.14*eo(a);g.scale(k,k);let px=104;g.font=`800 ${px}px Baloo`;const w=c.w.map(x=>x[0].replace(/[.,]+$/,'').replace(/^And$/,'And'));const sp=26;let L=w.reduce((a,x)=>a+g.measureText(x).width,0)+sp*(w.length-1);if(L>940){px*=940/L;g.font=`800 ${px}px Baloo`;L=w.reduce((a,x)=>a+g.measureText(x).width,0)+sp*(w.length-1)}g.textAlign='left';g.lineJoin='round';let x=-L/2;const X=w.map(q=>{const y=x;x+=g.measureText(q).width+sp;return y});g.shadowColor='rgba(4,8,40,.55)';g.shadowBlur=22;g.shadowOffsetY=6;g.strokeStyle='#18265e';g.lineWidth=px*.24;w.forEach((q,i)=>g.strokeText(q,X[i],0));g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetY=0;w.forEach((q,i)=>{const now=t>=c.w[i][1]-.03&&(i==w.length-1||t<c.w[i+1][1]-.03);g.fillStyle=now?(hot.test(q.replace(/!/,''))?'#ff8a5c':'#ffd95a'):'#fff';g.fillText(q,X[i],0)});g.restore()};
// ================= one picture
const blink=(t,L)=>{let o=1;for(const x of L){const d=Math.abs(t-x);if(d<.11)o=Math.min(o,clamp(d/.09))}return o};
const tS=wt('l3',1),tH=wt('l4',5)-.45,tE=wt('l5',1)+.12,tU=wt('l6',2)-.1,tG=wt('l7',6)-.12,tO=wt('l8',3),tb=[1.6,6.1,10.6];
window.INFO={dur:TT,shots:[]};
window.frame=(t,Q=.93,cap=1,force=window.FORCE)=>{t=((t%TT)+TT)%TT;const dive=t>td,ka=KA.length-1;let P0,L0,lv=1;
 let p=spl(N1,t,1),l=spl(N1,t,2);if(dive){const a=spl(N2,t,1);if(force!=null?force==0:a.distanceTo(WC)<RW*.985){lv=0;p=a;l=spl(N2,t,2)}}else if(t<KA[2][0]){p=spl(N2,t+TT,1);l=spl(N2,t+TT,2)}
 const st=lv==0||t<KA[3][0]-.3,far=lv==0;// far away we show the start state
 mood('n',NIGHT);sunM.color.copy(E.sun.color);sunM.intensity=E.sun.intensity;
 // how much the picture has gone into the globe
 const dg=p.distanceTo(G),zoom=lv==0?0:dive?clamp(Math.log(dg/3.2)/Math.log(48*KK/3.2)):0;P.ao=far||t<KA[2][0]?1.1:Math.exp(lerp(Math.log(1.1*KK),Math.log(.9),clamp(Math.log(Math.max(dg-1.0,.2)/.2)/Math.log(6/.2))));cam.near=lv==0?.25:clamp(dg*.04,.008,.12);if(lv==0)cam.near=.25;cam.far=700;
 // the shaking
 const sk=t>tS&&t<tH+.7?ez((t-tS)*5)*(1-ez((t-tH-.1)*2)):0,q=clamp((t-tH)*3)*(1-ez((t-tE)*7))*(t>tH&&t<tE+.2?1:0);const sw=t>tS?Math.max(0,(clamp((t-tS)/1.2)*(1-ez((t-tE-.2)/5.5)))):0;
 const sx=Math.sin(t*31)*.24*sk+Math.sin(t*47)*.10*q,sy=Math.abs(Math.sin(t*27))*.16*sk+Math.sin(t*53)*.06*q;
 GG.position.set(G.x+sx,G.y+sy,G.z);GG.rotation.set(0,0,-sx*.75);
 // room
 const jr=(a,f)=>q*a*Math.sin(t*f);RM.position.set(jr(.05,61),jr(.05,73),0);things.position.copy(RM.position);
 const sg=t>tH?Math.sin((t-tH)*5.2)*.42*clamp((t-tH)*1.5)*Math.exp(-Math.max(0,t-tE)*.55)*(1-ez((t-(tE+4))/1.5)):0;lamp.rotation.set(sg*.35,0,far?0:sg);
 fall.forEach((m,i)=>{const o=[2,0,4,1,3][i],d=far?-1:t-(tH+.25+o*.24),y0=10.45,X=-2.3+i*1.05+(i==2?.5:0);m.rotation.set(0,0,far?0:jr(.09,47+i*5));m.position.set(X,y0,HZ-1.25);if(d>0){const f=Math.min(d,.88),y=Math.max(1.3,y0+.8*f-12.5*f*f);m.position.set(X,y,HZ-1.25-1.6*f);m.rotation.set(f*6+i,f*3,f*(i%2?5:-5))}});
 mug.position.x=-2.3+(far?0:jr(.10,57));mug.rotation.z=far?0:jr(.16,43);pens.forEach((m,i)=>m.position.x=1.9+i*.22+(far?0:jr(.12,39+i*7)));
 // the boy
 const br=Math.sin(2*pi*t/TT*9)*.018;const pose=(c,real)=>{const T0=real?t:0;const turn=real?ez((t-tU)/1.0)-ez((t-(s8-.05))/.62):0;const ry=pi-pi*turn;sit(c,ry);const lean=real&&t>s9?ez((t-s9-.3)/1.6):0;c.body.rotation.x=.05+br+.10*lean;c.head.rotation.x=.20-.0*lean+.05*lean;c.head.rotation.y=.05*Math.sin(2*pi*t/TT*4);
  if(real){c.g.position.x=jr(.05,61);c.g.position.y+=jr(.05,73);if(sk>0){c.arm(-1,1.36+sy*.6,.13-sx*.35);c.arm(1,1.36+sy*.6,.13+sx*.35);c.body.rotation.z=sx*.25;c.head.rotation.z=-sx*.3}
   if(q>0){c.head.rotation.z+=jr(.05,47)}const lf=ez((t-tH-.3)*3)*(1-ez((t-(s9-.1))*2.2));if(lf>0){c.arm(-1,lerp(1.36,.55,lf),lerp(.13,.32,lf));c.arm(1,lerp(1.36,.55,lf),lerp(.13,.32,lf))}
   c.head.rotation.x-=.20*ez((t-tH)*3)*(1-ez((t-s9)*2));c.head.rotation.x-=.34*turn;const jp=t>tO-.1&&t<tO+.5?Math.sin(clamp((t-tO+.1)/.4)*pi)*.35:0;c.g.position.y+=jp;if(t>s8+.4&&t<s9+.3){const k=ez((t-s8-.4)*4)*(1-ez((t-s9+.1)*3));c.arm(-1,lerp(.55,2.3,k),lerp(.32,.55,k));c.arm(1,lerp(.55,2.3,k),lerp(.32,.55,k));c.head.rotation.x+=.1*k}}
  return turn};
 const turn=pose(A,!far);pose(B,false);chair.rotation.y=far?0:pi*turn;
 const bl=blink(t,[...tb,tE+.75,tG+1.55,tO+.55]);let f={op:bl,px:0,py:.55,br:0,wo:0,mo:'s',mk:0};if(!far){if(t>tS&&t<tH)f={op:bl,px:0,py:.35,br:.5,wo:0,mo:'o',mk:.25+.2*Math.abs(Math.sin(t*13))};if(t>=tH&&t<tE){const u=.6*Math.sin((t-tH)*5);f={op:1.08,px:u,py:-.25,br:1.1,wo:.8,mo:'o',mk:.75+.2*Math.sin(t*23)}}if(t>=tE&&t<s8-.1)f={op:bl,px:lerp(0,.8,ez((t-tE-.9)*3))*(1-ez((t-tU)*3)),py:-.1,br:.5,wo:.9,mo:'w',mk:0};if(t>=s8-.1&&t<s9+.35)f={op:1.12*blink(t,[tO+.55]),px:0,py:0,br:1.3,wo:.9,mo:'o',mk:t>tO?1:.45};if(t>=s9+.35)f={op:bl,px:0,py:.5,br:.4,wo:.6,mo:'w',mk:0}}
 A.fd(f);B.fd({op:1,px:0,py:.55,br:0,wo:0,mo:'s',mk:0});
 // eye in the sky : opens on the word giant
 const gv=!far&&t>tU&&t<s9+1.5?ez((t-tU-.5)/1.4)*(1-ez((t-s9-.7)/.7)):0;giant.visible=gv>.01;if(giant.visible){giant.material.opacity=gv;const o=t<tG?0:eo((t-tG)/.30)*blink(t,[tG+1.55,tO+.55]);const lk=t>tG+.45?.55*Math.sin((t-tG-.45)*2.1)*(1-ez((t-s8+.2)*2)):0;drawG(o,lk,.05+.05*Math.sin(t*3));giant.material.color.set('#8f9ccc').lerp(new T.Color('#ffffff'),clamp((t-tG)*2)*.55)}
 // who is there
 const lv1=lv==1;GG.visible=lv1&&!st||dive&&lv1;farG.visible=!GG.visible;glassU.near.value=lv1?clamp((dg/KK-RW*1.02)/40):0;F1.visible=true;flakes(t,far?0:sw,p,lv1?w0(p):p);
 // roof snow slides past the window while the house shakes
 slide.forEach((m,i)=>{const d=t-(tH+.25+i*.16);m.visible=!far&&d>0&&d<1.3;m.position.set(-3.6+((i*37)%72)/10,11.5-11*d*d-1.5*d,HZ+1.1+(i%3)*.3);m.rotation.set(d*3+i,d*2,i)});
 // lamps
 const off=lv1&&dive?ez((clamp(dg/KK,48,130)-52)/70):1;lamp.updateMatrixWorld(true);bulb.getWorldPosition(spot.position);spot.position.z+=.5;spot.target.position.set(Math.sin(far?0:sg)*3,3,-14.6);spot.intensity=(36)*off*(1+(far?0:jr(.10,29)));pt1.intensity=40*off;pt2.intensity=26*off;
 {const q=lv1&&GG.visible?lerp(.7,1,1-off):0;ms.position.copy(w1(V(0,10.6-1.08,-15.1)));ms.target.position.copy(w1(V(0,3,-14.6)));ms.intensity=36*KK**1.2*q;m1.position.copy(w1(pt1.position));m1.intensity=40*KK**1.5*q;m2.position.copy(w1(pt2.position));m2.intensity=26*KK**1.5*q}
 E.hemi.intensity=NIGHT.hp;
 // the moons
 const sd=V(...NIGHT.dir).normalize();sunM.target.position.copy(G);sunM.position.copy(G).addScaledVector(sd,2.6);const kk=1.28;Object.assign(sunM.shadow.camera,{left:-kk,right:kk,top:kk,bottom:-kk,near:1.35,far:4.2});sunM.shadow.camera.updateProjectionMatrix();sunM.shadow.bias=-.0004;sunM.shadow.normalBias=55*.0012*KK;sunM.visible=true;P.ss=50;
 // camera
 const cs=q*.10+(sk>0?.012:0);p.x+=cs*Math.sin(t*67);p.y+=cs*Math.sin(t*83+1);const roll=q*.018*Math.sin(t*41);cam.position.copy(p);cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.lookAt(l);cam.fov=52;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 P.dof=0;s.updateMatrixWorld(true);draw(6*Math.sin(2*pi*t/TT),V(0,6,0));if(cap)word(t);return E.jpg(Q)};
const slide=[];for(let i=0;i<14;i++){const m=box(rr(.7,1.5),rr(.5,.9),rr(.6,1.1),'#f1f5ff',0,-99,0,s,.25);slide.push(m)}
window.ready=1;
