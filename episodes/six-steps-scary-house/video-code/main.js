import * as T from 'three';import * as W from './world.js';const V=W.V;
const TL=await (await fetch('tl.json')).json();const K=Object.fromEntries(TL.L.map(l=>[l.k,l]));
await document.fonts.load('80px SE');
const w=1080,h=1920,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),mix=(a,b,k)=>a+(b-a)*k,ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
const r=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});r.setSize(w,h,false);r.toneMapping=T.NoToneMapping;r.outputColorSpace=T.LinearSRGBColorSpace;r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;
const c2=document.getElementById('c');c2.width=w;c2.height=h;const g=c2.getContext('2d');
const load=(f,s)=>new Promise(ok=>new T.TextureLoader().load('tex/'+f+'.png',t=>{t.wrapS=t.wrapT=T.RepeatWrapping;t.anisotropy=4;if(s)t.colorSpace=T.SRGBColorSpace;ok(t)}));
const noise=await load('noise');const nd=(()=>{const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d');x.drawImage(noise.image,0,0);return x.getImageData(0,0,1024,1024).data})();
const nz=(u,v,c)=>nd[((((Math.floor((1-v)*1024)%1024)+1024)%1024)*1024+(((Math.floor(u*1024)%1024)+1024)%1024))*4+c]/255;
const U={T:{value:0},fl:{value:0},wet:{value:0},pud:{value:0},rain:{value:0},night:{value:0},refl:{value:null},tm:{value:new T.Matrix4()},noise:{value:noise},rs:{value:new T.Vector2(w,h)}};
// ---- sky
const s=new T.Scene();const skyM=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:{...U,mode:{value:0}},vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec3 d;uniform float T,fl,mode;uniform sampler2D noise;
void main(){vec3 n=normalize(d);float y=n.y;vec3 c;if(mode<.5){c=mix(vec3(.42,.66,.86),vec3(.16,.42,.78),smoothstep(0.,.55,y));gl_FragColor=vec4(c,1.);return;}
if(mode<1.5){c=mix(vec3(.62,.64,.66),vec3(.40,.43,.47),smoothstep(-.05,.6,y));gl_FragColor=vec4(c,1.);return;}
vec2 p=n.xz/(abs(y)+.22);float a=texture2D(noise,p*.075+vec2(T*.0035,T*.001)).r;float b=texture2D(noise,p*.21+vec2(T*.007,-T*.002)+a*.12).g;float q=smoothstep(.25,.85,a*.62+b*.42);
vec3 day=mix(vec3(.17,.19,.21),vec3(.46,.49,.51),q)*mix(1.25,.8,smoothstep(0.,.6,y));
vec3 m=normalize(vec3(.215,.335,-1.));float g=max(dot(n,m),0.);vec3 nt=mix(vec3(.007,.011,.017),vec3(.045,.062,.078),q)*mix(1.5,.75,smoothstep(0.,.5,y));nt+=vec3(.36,.45,.52)*pow(g,60.)*(.05+q*.4)+vec3(.8,.9,1.)*smoothstep(.99945,.99958,g)*(.75+.5*texture2D(noise,n.xy*2.3).g)*mix(1.05,.35,smoothstep(.35,.8,q));
c=mix(day,nt,mode-2.);c+=vec3(.55,.68,.95)*fl*(.25+q*1.1)*mix(1.,.45,smoothstep(.1,.8,y))*.42;gl_FragColor=vec4(c,1.);}`});
const sky=new T.Mesh(new T.SphereGeometry(180,32,24),skyM);sky.frustumCulled=false;s.add(sky);
const pm=new T.PMREMGenerator(r);const env=[0,1,2,3].map(m=>{const q=new T.Scene();const k=sky.clone();q.add(k);skyM.uniforms.mode.value=m;U.T.value=9;const e=pm.fromScene(q,0,.1,400).texture;return e});
// ---- materials
const FL={siding:'#a9aba6',trim:'#c9c9c4',plank:'#8d8278',shingle:'#62646c',stone:'#8b7f78',bark:'#6f665f',rust:'#4b4d52',glass:'#38434d',dark:'#1a1a1c',grass:'#76805f'};
const NS={siding:1,plank:1,shingle:1.3,stone:1.2,bark:1.3,rust:.8,trim:.7};
const M1={},M2={};for(const k in FL)M1[k]=new T.MeshStandardMaterial({color:FL[k],roughness:.95,side:k=='grass'?2:0});
for(const k of['siding','plank','shingle','stone','bark','rust']){const m=new T.MeshStandardMaterial({map:await load(k+'_c',1),normalMap:await load(k+'_n'),roughnessMap:await load(k+'_r'),metalness:k=='rust'?.35:0});m.normalScale.set(NS[k],NS[k]);M2[k]=m}
M2.trim=M2.plank.clone();M2.trim.color.set('#d9d6c8').multiplyScalar(2.1);M2.plank.color.multiplyScalar(1.35);M2.siding.color.multiplyScalar(1.12);M2.shingle.color.multiplyScalar(1.5);
M2.glass=new T.MeshStandardMaterial({color:'#05070a',roughness:.07,metalness:.0,envMapIntensity:2.2});M2.dark=new T.MeshStandardMaterial({color:'#020202',roughness:1});M2.grass=new T.MeshStandardMaterial({color:'#ffffff',roughness:.8,side:2,vertexColors:true});
for(const k in M2)if(k!='grass'&&k!='glass')M2[k].onBeforeCompile=q=>{q.uniforms.wet=U.wet;q.fragmentShader='uniform float wet;\n'+q.fragmentShader.replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,roughnessFactor*.42,wet);diffuseColor.rgb*=mix(1.,.62,wet);')};
// ---- geometry
W.house();W.tree(7.3,1.2,3.6,.52,41,-.14,'bark',6,9);W.tree(-8.4,4.5,3.3,.42,97,.16,'bark',6,8);W.tree(-6.2,17.2,2.9,.3,23,.22,'bark',5,8);
for(let i=0;i<26;i++){const a=i/25*2-1;W.tree(a*34+((i*37)%7-3),-13-((i*53)%17),2.6+((i*29)%10)*.16,.26,100+i*7,((i%5)-2)*.05,'bark',3,4)}W.fence();
const geo=W.merged(),meshes={};for(const k in geo){const m=new T.Mesh(geo[k],M1[k]);m.castShadow=k!='glass';m.receiveShadow=true;s.add(m);meshes[k]=m}
// ground
const pmask=(x,z)=>{const a=nz(x*.052+.31,z*.052+.12,0),b=nz(x*.21,z*.21,1);const path=Math.exp(-(((x-.35+Math.sin(z*.35)*.25)/1.15)**2));return a*.72+b*.28+path*.10*(z>3?1:0)};
const GL=`uniform sampler2D noise;float pm(vec2 p){float a=texture2D(noise,p*.052+vec2(.31,.12)).r,b=texture2D(noise,p*.21).g;float path=exp(-pow((p.x-.35+sin(p.y*.35)*.25)/1.15,2.));return a*.72+b*.28+path*.10*step(3.,p.y);}`;
const gmat=new T.MeshStandardMaterial({map:await load('ground_c',1),normalMap:await load('ground_n'),roughnessMap:await load('ground_r')});gmat.color.multiplyScalar(1.5);gmat.normalScale.set(1.2,1.2);
gmat.onBeforeCompile=q=>{Object.assign(q.uniforms,U);q.vertexShader='varying vec3 wp;\n'+q.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nwp=(modelMatrix*vec4(position,1.)).xyz;');
q.fragmentShader='varying vec3 wp;uniform float wet,pud,rain,T;uniform sampler2D refl;uniform mat4 tm;float P;vec2 rip;'+GL+`
float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
vec2 rings(vec2 p){vec2 o=vec2(0.);for(int k=0;k<2;k++){vec2 q=p*(k==0?1.5:2.3)+float(k)*7.7;vec2 c=floor(q);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){vec2 e=c+vec2(i,j);float a=h21(e+float(k)*3.),t=T*1.25+a*9.;float n=floor(t);t=fract(t);vec2 z=e+vec2(h21(e+n),h21(e+n+5.3));vec2 d=q-z;float l=length(d);float w=l-t*.95;o+=d/(l+.001)*sin(w*38.)*exp(-w*w*90.)*(1.-t)*(1.-t);}}return o;}

`+q.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
float mac=texture2D(noise,wp.xz*.031).b;diffuseColor.rgb*=mix(.6,1.35,mac);P=smoothstep(.625,.665,pm(wp.xz))*pud;float damp=mix(0.,mix(.75,1.,smoothstep(.48,.64,pm(wp.xz))),wet);diffuseColor.rgb*=mix(1.,.42,damp);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(.006,.006,.005),P*.93);`)
.replace('#include <roughnessmap_fragment>','#include <roughnessmap_fragment>\nroughnessFactor=mix(roughnessFactor,roughnessFactor*.5,wet);roughnessFactor=mix(roughnessFactor,.05,P);')
.replace('#include <normal_fragment_maps>',`#include <normal_fragment_maps>
rip=vec2(0.);if(P>.01&&rain>.01)rip=rings(wp.xz)*rain*exp(-length(wp-cameraPosition)*.05);{vec3 up=normalize((viewMatrix*vec4(rip.x*.25,1.,rip.y*.25,0.)).xyz);normal=normalize(mix(normal,up,P));}`)
.replace('#include <opaque_fragment>',`{vec4 q=tm*vec4(wp,1.);vec2 u=q.xy/q.w;vec3 vd=normalize(cameraPosition-wp);float fr=.03+.97*pow(1.-max(vd.y,0.),4.);vec2 dw=rip*vec2(.03,.05);vec3 a=texture2D(refl,u+dw).rgb;vec3 b=vec3(0.);for(int i=-3;i<=3;i++){float n=texture2D(noise,wp.xz*.9+float(i)*.13).g-.5;b+=texture2D(refl,u+vec2(n*.05,float(i)*.022+n*.05)).rgb;}b/=7.;
outgoingLight*=mix(1.,.05,P);outgoingLight+=a*P*clamp(fr*1.35+.12,0.,1.)+b*(1.-P)*wet*smoothstep(.40,.62,pm(wp.xz))*clamp(fr*.8,0.,.5);}
#include <opaque_fragment>`)};
const gg=new T.PlaneGeometry(160,160,1,1).rotateX(-Math.PI/2);{const u=gg.attributes.uv;for(let i=0;i<u.count;i++)u.setXY(i,u.getX(i)*160/3.2,u.getY(i)*160/3.2)}
const ground=new T.Mesh(gg,gmat);ground.receiveShadow=true;s.add(ground);const gflat=new T.MeshStandardMaterial({color:'#7d7a6c',roughness:1});
// grass
{const N=15000,a=[],nn=[],c=[];const q=new T.Object3D();let n=0;for(let t=0;t<60000&&n<N;t++){const z=22.5-W.R()**1.2*30,x=(W.R()-.5)*(26);const p=pmask(x,z);if(p>.60||(Math.abs(x-.35)<1.0&&z>0&&W.R()>.1)||(x>-5.4&&x<4.3&&z<3.2&&z>-8))continue;if(nz(x*.08,z*.08,2)<.36+W.R()*.25)continue;n++;const H=(.12+.38*W.R()**2)*(.6+nz(x*.08,z*.08,2)),b=.016+W.R()*.016,r0=W.R()*6.28,l=(W.R()-.5)*.6*H,l2=(W.R()-.5)*.6*H;const cx=Math.cos(r0)*b,cz=Math.sin(r0)*b;a.push(x-cx,0,z-cz,x+cx,0,z+cz,x+l,H,z+l2);nn.push(0,1,.25,0,1,.25,0,1,.25);const k=.35+W.R()*.8,y=W.R();for(const m of[.35,.35,1.25])c.push((.085+.09*y)*k*m,(.085+.055*y)*k*m,(.036+.02*y)*k*m)}
const G=new T.BufferGeometry();for(const [k,v] of[['position',a],['normal',nn],['color',c]])G.setAttribute(k,new T.Float32BufferAttribute(v,3));const m=new T.Mesh(G,M1.grass);m.receiveShadow=true;s.add(m);meshes.grass=m}
// swing on the right tree
const swing=new T.Group();{const rm=new T.MeshStandardMaterial({color:'#1c1814',roughness:1});for(const x of[-.3,.3]){const a=new T.Mesh(new T.CylinderGeometry(.018,.018,3.1,5),rm);a.position.set(x,-1.55,0);a.castShadow=true;swing.add(a)}const b=new T.Mesh(new T.BoxGeometry(.8,.05,.28),rm);b.position.y=-3.1;b.castShadow=true;swing.add(b);swing.position.set(5.25,3.75,3.2);s.add(swing)}
// lit window : room picture + figure
const cv=(a,b,f)=>{const c=document.createElement('canvas');c.width=a;c.height=b;f(c.getContext('2d'),a,b);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return t};
const roomT=cv(400,560,(x,a,b)=>{let q=x.createLinearGradient(0,0,0,b);q.addColorStop(0,'#7a4310');q.addColorStop(.5,'#d98a2e');q.addColorStop(1,'#8a4a14');x.fillStyle=q;x.fillRect(0,0,a,b);for(let i=0;i<14;i++){x.fillStyle='rgba(70,25,0,.13)';x.fillRect(i*30,0,14,b)}q=x.createRadialGradient(200,110,6,200,110,330);q.addColorStop(0,'rgba(255,236,180,1)');q.addColorStop(.14,'rgba(255,205,110,.85)');q.addColorStop(1,'rgba(255,170,60,0)');x.fillStyle=q;x.fillRect(0,0,a,b);x.strokeStyle='#2a1505';x.lineWidth=5;x.beginPath();x.moveTo(200,0);x.lineTo(200,80);x.stroke();x.fillStyle='rgba(60,28,8,.85)';x.fillRect(280,250,74,96);x.fillStyle='rgba(200,130,60,.7)';x.fillRect(289,259,56,78);
 for(const e of[0,1])for(let i=0;i<7;i++){const X=e?a-i*13:i*13;x.fillStyle=`rgba(${70+i%2*40},${30+i%2*18},${16+i%2*8},${.96-i*.05})`;x.beginPath();x.moveTo(X,0);x.lineTo(X+(e?-16:16),0);x.quadraticCurveTo(X+(e?-10:10)*(1+i*.3),b*.6,X+(e?4:-4),b);x.lineTo(X+(e?14:-14),b);x.fill()}});
const figDraw=(x,ox,oy,k,rot=0)=>{x.save();x.translate(ox,oy);x.scale(k,k);x.beginPath();x.moveTo(-95,400);x.bezierCurveTo(-92,250,-88,196,-22,176);x.lineTo(-19,120);x.lineTo(19,120);x.lineTo(22,176);x.bezierCurveTo(88,196,92,250,95,400);x.fill();x.save();x.translate(0,118);x.rotate(rot);x.beginPath();x.ellipse(0,-52,45,66,0,0,7);x.fill();x.restore();x.restore()};
const figC=document.createElement('canvas');figC.width=400;figC.height=560;const figT=new T.CanvasTexture(figC);figT.colorSpace=T.SRGBColorSpace;const drawFig=(rot,rise)=>{const x=figC.getContext('2d');x.clearRect(0,0,400,560);x.filter='blur(5px)';x.fillStyle='#040201';figDraw(x,205,150+rise,1.02,rot);x.filter='blur(2.5px)';x.beginPath();x.ellipse(316,395+rise,19,24,0,0,7);x.fill();x.lineWidth=9;x.lineCap='round';x.strokeStyle='#040201';for(const [a,l] of[[-.62,46],[-.24,62],[.06,66],[.36,58],[1.05,36]]){x.beginPath();x.moveTo(316,392+rise);x.lineTo(316+Math.sin(a)*l,392+rise-Math.cos(a)*l);x.stroke()}x.lineWidth=30;x.beginPath();x.moveTo(318,410+rise);x.lineTo(296,560);x.stroke();x.filter='none';figT.needsUpdate=true};drawFig(0,0);
const roomM=new T.MeshBasicMaterial({map:roomT}),figM=new T.MeshBasicMaterial({map:figT,transparent:true}),darkR=new T.MeshStandardMaterial({color:'#05070a',roughness:.07,envMapIntensity:2.2});
const room=new T.Mesh(new T.PlaneGeometry(W.WIN.w,W.WIN.h),roomM);room.position.set(W.WIN.x,W.WIN.y,.012);s.add(room);const fig=new T.Mesh(new T.PlaneGeometry(W.WIN.w,W.WIN.h),figM);fig.position.set(W.WIN.x,W.WIN.y,.02);s.add(fig);
// person outside
const blk=new T.MeshStandardMaterial({color:'#030303',roughness:1}),blk0=new T.MeshBasicMaterial({color:'#08080b'});const man=new T.Group(),head=new T.Group();{const c=(a,b,l,x,y,z,rz)=>{const m=new T.Mesh(new T.CylinderGeometry(a,b,l,14),blk);m.position.set(x,y,z);m.rotation.z=rz;m.castShadow=true;man.add(m)};c(.2,.27,1.5,0,.78,0,0);c(.1,.23,.32,0,1.66,0,0);c(.055,.05,1.05,-.29,1.2,0,-.07);c(.055,.05,1.05,.29,1.2,0,.07);c(.06,.06,.2,0,1.86,0,0);const q=new T.Mesh(new T.SphereGeometry(.15,18,14),blk);q.scale.set(1,1.4,1);q.position.y=.17;head.add(q);head.position.y=1.9;man.add(head);s.add(man)}
// ---- version 0 : ugly boxes
const G0=new T.Group();const f0=(col,geo,x,y,z,ry=0)=>{const m=new T.Mesh(geo,new T.MeshLambertMaterial({color:col,flatShading:true}));m.position.set(x,y,z);m.rotation.y=ry;G0.add(m);return m};const B=(...a)=>new T.BoxGeometry(...a);
f0('#58a03c',new T.PlaneGeometry(400,400).rotateX(-Math.PI/2),0,0,0);f0('#d9b777',new T.PlaneGeometry(2.4,34).rotateX(-Math.PI/2),.4,.02,17);f0('#c9beb0',B(6.6,6,7),.75,3,-3.5);{const q=new T.Shape([new T.Vector2(-3.9,0),new T.Vector2(3.9,0),new T.Vector2(0,3.4)]);f0('#8a4038',new T.ExtrudeGeometry(q,{depth:7.6,bevelEnabled:false}),.75,6,-7.3)}f0('#bdb1a4',new T.CylinderGeometry(1.65,1.65,7.7,6),-3.55,3.85,-1.6);f0('#6b3f6e',new T.ConeGeometry(2.15,3.5,6),-3.55,9.45,-1.6);f0('#8d5a34',B(1.2,2.3,.2),.8,1.15,.05);f0('#a55b4a',B(.9,3.2,.9),2.7,8.4,-3.2);
for(const [x,z,k] of[[7.6,-2,1.2],[-8.2,2,1],[-9,-9,1.5],[9.5,-10,1.6],[-13,-14,1.8],[14,-15,1.7]]){f0('#7a5230',B(.7*k,2.4*k,.7*k),x,1.2*k,z);f0('#3d8a35',B(2.6*k,2.8*k,2.6*k),x,3.6*k,z,.3)}for(const [x,y,z] of[[-14,24,-60],[11,29,-60]]){f0('#ffffff',B(13,3,3),x,y,z);f0('#ffffff',B(7,3,3),x+1,y+2.4,z)}
const man0=new T.Group(),head0=new T.Group();{const c=(a,b,d,x,y)=>{const m=new T.Mesh(B(a,b,d),blk0);m.position.set(x,y,0);man0.add(m)};c(.42,.85,.24,0,1.2);c(.18,.8,.2,-.12,.4);c(.18,.8,.2,.12,.4);c(.12,1.05,.16,-.29,1.08);c(.12,1.05,.16,.29,1.08);const q=new T.Mesh(B(.36,.42,.3),blk0);q.position.y=.21;head0.add(q);head0.position.y=1.66;man0.add(head0);man0.position.set(4.62,0,.6)}G0.add(man0);
const eyes=new T.Group();for(const x of[-.085,.085]){const m=new T.Mesh(B(.065,.065,.02),new T.MeshBasicMaterial({color:'#ffffff'}));m.position.set(x,.24,.16);eyes.add(m)}head0.add(eyes);s.add(G0);
const G1=new T.Group();for(const o of[...Object.values(meshes),ground,swing,room,fig,man])G1.add(o);s.add(G1);
// ---- lights
const key=new T.DirectionalLight(0xffffff,1);key.position.set(-15,19,21);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-16,right:16,top:17,bottom:-13,near:1,far:75});key.shadow.bias=-.0006;key.shadow.normalBias=.03;key.shadow.radius=3;s.add(key,key.target);
const rim=new T.DirectionalLight(0xffffff,0);rim.position.set(14,17,-30);s.add(rim);const hemi=new T.HemisphereLight(0xffffff,0x554433,1);s.add(hemi);
const wl=new T.PointLight(0xffa040,0,9,1.7);wl.position.set(W.WIN.x,W.WIN.y-.1,1.0);s.add(wl);
const ck=document.createElement('canvas');ck.width=ck.height=512;const ckT=new T.CanvasTexture(ck);const drawCk=f=>{const x=ck.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,512,512);x.filter='blur(3px)';x.fillStyle='#fff';const a=165,b=231;x.fillRect(256-a/2,256-b/2,a,b);x.fillStyle='#000';x.fillRect(251,130,10,252);x.fillRect(170,249,172,12);for(const q of[-.25,.25])x.fillRect(170,253+q*b,172,6);if(f){x.save();x.beginPath();x.rect(256-a/2,256-b/2,a,b);x.clip();figDraw(x,257,202,.42);x.restore()}x.filter='none';ckT.needsUpdate=true};
const sp=new T.SpotLight(0xffb060,0,60,.42,.4,1.1);sp.position.set(W.WIN.x,W.WIN.y+.75,-2.2);sp.target.position.set(W.WIN.x-.25,W.WIN.y-.62,2);sp.map=ckT;sp.castShadow=true;sp.shadow.mapSize.set(1024,1024);sp.shadow.camera.near=2.9;sp.shadow.bias=-.002;s.add(sp,sp.target);
// ---- rain
const RN=3400;const rg=new T.InstancedBufferGeometry();rg.setAttribute('position',new T.Float32BufferAttribute([-.5,0,0,.5,0,0,.5,1,0,-.5,1,0],3));rg.setIndex([0,1,2,0,2,3]);const ra=new Float32Array(RN*4);for(let i=0;i<RN;i++){ra[i*4]=W.R();ra[i*4+1]=W.R();ra[i*4+2]=W.R();ra[i*4+3]=W.R()}rg.setAttribute('a',new T.InstancedBufferAttribute(ra,4));rg.instanceCount=RN;
const rainM=new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{...U,cp:{value:V(0,0,0)},ra:{value:1}},vertexShader:`attribute vec4 a;uniform float T;uniform vec3 cp;varying float q;varying vec2 v;void main(){v=vec2(position.x*2.,position.y);float d=1.2+pow(a.z,1.3)*20.;vec3 p;p.z=cp.z-d;float sx=d*1.0+1.;p.x=cp.x+(a.x-.5)*sx;float sy=d*1.1+2.;float sp=(13.+a.w*4.);p.y=cp.y+sy*.62-mod(a.y*sy+T*sp,sy);float L=.42+.2*a.w;p.x+=position.y*L*.10;p.y+=position.y*L;q=(.25+.75*a.w)*smoothstep(.9,2.6,d)*(1.-.55*smoothstep(6.,21.,d));vec4 m=viewMatrix*vec4(p,1.);m.x+=position.x*(.0045+.0011*d);gl_Position=projectionMatrix*m;}`,fragmentShader:'varying float q;varying vec2 v;uniform float ra,fl;void main(){gl_FragColor=vec4(vec3(.62,.72,.8)*q*ra*(1.+fl*5.)*(1.-abs(v.x))*sin(v.y*3.14),1.);}'});const rain=new T.Mesh(rg,rainM);rain.frustumCulled=false;s.add(rain);
// ---- cameras + targets
const cam=new T.PerspectiveCamera(46,w/h,.1,400),vc=new T.PerspectiveCamera();
const RT=(a,b,o={})=>new T.WebGLRenderTarget(a,b,{type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,...o});
const rtS=RT(w,h,{samples:4});rtS.depthTexture=new T.DepthTexture(w,h,T.UnsignedIntType);const rtR=RT(540,960);U.refl.value=rtR.texture;const rtF=RT(540,960),rtA=RT(540,960),rtB=[2,3,4,5].map(k=>[RT(w>>k,h>>k),RT(w>>k,h>>k)]);
const qs=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qm=new T.Mesh(new T.PlaneGeometry(2,2));qm.frustumCulled=false;qs.add(qm);
const FS=(f,u)=>new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:u,vertexShader:'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',fragmentShader:'varying vec2 v;\n'+f});const pass=(m,t)=>{qm.material=m;r.setRenderTarget(t);r.render(qs,qc)};
const DEP=`uniform sampler2D dep;uniform mat4 ip,iv;vec3 vp(vec2 u){float d=texture2D(dep,u).r;vec4 p=ip*vec4(vec3(u,d)*2.-1.,1.);return p.xyz/p.w;}float hs(vec2 p){return fract(52.9829189*fract(dot(floor(p),vec2(.06711056,.00583715))));}`;
const D={dep:{value:rtS.depthTexture},ip:{value:cam.projectionMatrixInverse},iv:{value:cam.matrixWorld}};
const aoM=FS(DEP+`uniform float foc;void main(){vec3 p=vp(v);if(-p.z>90.){gl_FragColor=vec4(1.);return;}vec3 n=normalize(cross(dFdx(p),dFdy(p)));float a=hs(gl_FragCoord.xy)*6.28,o=0.;for(int i=0;i<14;i++){float k=(float(i)+.5)/14.;float t=a+float(i)*2.4;float R=.75*k;vec2 u=v+vec2(cos(t),sin(t)*.5625)*R*foc/(-p.z);vec3 d=vp(u)-p;float l=length(d)+1e-4;o+=max(dot(d/l,n)-.12,0.)*(1.-smoothstep(.4,1.3,l));}gl_FragColor=vec4(vec3(clamp(1.-o/14.*2.3,0.,1.)),1.);}`,{...D,foc:{value:1}});
const fogM=FS(DEP+`uniform mat4 sm;uniform sampler2D ck,noise;uniform vec3 sp;uniform float T,den,lit,fl,base;void main(){vec3 q=vp(v);vec3 e=(iv*vec4(q,1.)).xyz,o=iv[3].xyz;vec3 d=e-o;float L=min(length(d),60.);d=normalize(d);const int N=26;float st=L/float(N),t=st*hs(gl_FragCoord.xy);vec3 c=vec3(0.);float tr=1.;
for(int i=0;i<N;i++){vec3 p=o+d*t;t+=st;float a=texture2D(noise,p.xz*.035+vec2(T*.010,p.y*.05)).r,b=texture2D(noise,p.xy*.075+vec2(-T*.018,p.z*.04)).g;float n=smoothstep(.28,.85,a*.55+b*.5);float hh=exp(-max(p.y,0.)*.42);float k=den*(hh*n*1.9+.10+.22*n*exp(-max(p.y,0.)*.10));float ab=exp(-k*st);
vec3 li=vec3(.034,.050,.062)*base+vec3(.35,.45,.65)*fl*.16;vec4 s4=sm*vec4(p,1.);if(s4.w>0.&&p.z>.15){vec2 u=s4.xy/s4.w;if(all(greaterThan(u,vec2(0.)))&&all(lessThan(u,vec2(1.)))){float r2=length(p-sp);li+=vec3(1.,.50,.15)*texture2D(ck,u).r*lit*2.6/(1.+r2*r2*.10);}}
float r3=length(p-vec3(${W.WIN.x},${W.WIN.y},.4));li+=vec3(1.,.48,.14)*lit*.35/(1.+r3*r3*1.6);c+=tr*(1.-ab)*li;tr*=ab;}gl_FragColor=vec4(c,tr);}`,{...D,sm:{value:sp.shadow.matrix},ck:{value:ckT},noise:{value:noise},sp:{value:sp.position},T:U.T,fl:U.fl,den:{value:0},lit:{value:0},base:{value:1}});
const brM=FS('uniform sampler2D t;uniform float th;void main(){vec2 e=1./vec2(540.,960.);vec3 c=vec3(0.);for(int i=0;i<4;i++){vec3 q=min(texture2D(t,v+e*(vec2(i%2,i/2)-.5)).rgb,vec3(7.));float l=max(q.r,max(q.g,q.b));c+=q*max(l-th,0.)/(l+.001);}gl_FragColor=vec4(c/4.,1.);}',{t:{value:rtS.texture},th:{value:.6}});
const blM=FS('uniform sampler2D t;uniform vec2 d;void main(){vec3 c=texture2D(t,v).rgb*.2;float s=.2;for(int i=1;i<7;i++){float k=exp(-float(i*i)/14.)*.2;c+=(texture2D(t,v+d*float(i)).rgb+texture2D(t,v-d*float(i)).rgb)*k;s+=2.*k;}gl_FragColor=vec4(c/s,1.);}',{t:{value:null},d:{value:new T.Vector2()}});
const fin=FS(`uniform sampler2D t,ao,fg,b0,b1,b2,b3;uniform float ex,aoA,fogA,bl,grade,flat_,T,ca;float h(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}void main(){vec2 c=v-.5;vec3 a;if(ca>0.){a=vec3(texture2D(t,v+c*ca).r,texture2D(t,v).g,texture2D(t,v-c*ca).b);}else a=texture2D(t,v).rgb;if(flat_>.5){gl_FragColor=vec4(pow(clamp(a,0.,1.),vec3(.4545)),1.);return;}
vec2 e=1./vec2(540.,960.);float o=0.;vec4 f=vec4(0.);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){vec2 u=v+vec2(i,j)*e;o+=texture2D(ao,u).r;f+=texture2D(fg,u);}o/=9.;f/=9.;a*=mix(1.,o,aoA);if(fogA>0.)a=a*f.a+f.rgb;a+=(texture2D(b0,v).rgb*.5+texture2D(b1,v).rgb*.6+texture2D(b2,v).rgb*.7+texture2D(b3,v).rgb*.8)*bl;
a=aces(a*ex);if(grade>0.){float l=dot(a,vec3(.3,.59,.11));vec3 g=a;g=mix(vec3(l),g,1.18);vec3 sh=vec3(.80,1.05,1.14),hi=vec3(1.14,1.0,.80);g*=mix(sh,hi,smoothstep(.04,.55,l));g=mix(g,g*g*(3.-2.*g),.42);g+=vec3(-.002,.004,.008);a=mix(a,g,grade);float vg=1.-smoothstep(.32,.95,length(c*vec2(1.05,.92))*1.25);a*=mix(1.,.45+.55*vg,grade);}
a=pow(clamp(a,0.,1.),vec3(.4545));a+=(h(gl_FragCoord.xy+floor(T*30.)*17.3)-.5)*(.012+.05*grade);gl_FragColor=vec4(a,1.);}`,{t:{value:rtS.texture},ao:{value:rtA.texture},fg:{value:rtF.texture},b0:{value:rtB[0][0].texture},b1:{value:rtB[1][0].texture},b2:{value:rtB[2][0].texture},b3:{value:rtB[3][0].texture},ex:{value:1},aoA:{value:0},fogA:{value:0},bl:{value:0},grade:{value:0},flat_:{value:0},T:U.T,ca:{value:0}});
// ---- set one version
const col=(l,c,i)=>{l.color.set(c);l.intensity=i};let shadowL=-1;
function setL(L,T_,st){const n4=L>=4;G0.visible=L==0;G1.visible=L>0;for(const k in meshes)meshes[k].material=L<2?M1[k]:M2[k];ground.material=L<2?gflat:gmat;meshes.grass.visible=L>0;
 skyM.uniforms.mode.value=L==0?0:L==1?1:L<4?2:3;s.environment=env[skyM.uniforms.mode.value];s.environmentIntensity=[.0,.5,.75,.7,.85,.85,.85][L];
 U.wet.value=L>=3?1:0;U.pud.value=L>=3?1:0;U.rain.value=L>=3?1:0;rain.visible=L>=3;rainM.uniforms.ra.value=L==3?.2:.10;rainM.uniforms.cp.value.copy(cam.position);
 U.fl.value=L>=3?st.fl:0;const f=U.fl.value;
 if(L==0){col(key,'#ffffff',2.2);hemi.color.set('#fff');hemi.groundColor.set('#b0b0a0');hemi.intensity=1.5;rim.intensity=0}
 else if(L==1){col(key,'#ffffff',1.5);hemi.color.set('#dfe6ee');hemi.groundColor.set('#8a857c');hemi.intensity=.7;rim.intensity=0}
 else if(L<4){col(key,'#f1ead9',L==2?3.0:1.7+f*8);hemi.color.set('#cdd8e4');hemi.groundColor.set('#6a5d4e');hemi.intensity=L==2?.75:.7;col(rim,'#c9d8ea',.6)}
 else{col(key,'#8fb0d8',.72+f*4.5);hemi.color.set('#7f9cc0');hemi.groundColor.set('#1c1a18');hemi.intensity=.26+f*.35;col(rim,'#a9c6ee',.95+f*2)}
 key.castShadow=L>1;const lit=n4?st.lit:0;room.material=lit>.02?roomM:(L<2?M1.glass:darkR);roomM.color.setScalar(lit*1.35);wl.intensity=lit*1.5;sp.intensity=lit*42;sp.visible=n4;
 const F=L==5||(L==4&&st.figIn)||(st.forceFig&&L>=4);fig.visible=!!F&&lit>.02;drawCk(F);if(F)drawFig(st.tilt||0,st.rise||0);
 man.visible=L>0&&L<4;man.position.set(6.25,0,-1.0);man.rotation.y=-.2;swing.rotation.x=.16*Math.sin(T_*1.7);swing.rotation.z=.03*Math.sin(T_*1.1+1);
 head0.rotation.z=st.h0||0;eyes.visible=!!st.eyes;man0.scale.setScalar(1);
 const u=fin.uniforms;u.flat_.value=L==0?1:0;u.ex.value=[1,.95,1.15,1.25,1.75,1.75,1.95][L];u.aoA.value=L>=2?1:L==1?.35:0;u.fogA.value=L>=5?1:0;u.bl.value=L>=4?.3:0;u.grade.value=L==6?1:0;u.ca.value=L==6?.0035:0;fogM.uniforms.den.value=L>=5?.05:0;fogM.uniforms.lit.value=lit;fogM.uniforms.base.value=L==6?.62:.95}
const cp=new T.Plane(V(0,1,0),.02);
function render(L,T_,st){U.T.value=T_+20;setL(L,T_,st);r.shadowMap.autoUpdate=false;r.shadowMap.needsUpdate=true;
 if(L>=3){vc.fov=cam.fov;vc.projectionMatrix.copy(cam.projectionMatrix);vc.position.set(cam.position.x,-cam.position.y,cam.position.z);const d=new T.Vector3();cam.getWorldDirection(d);const up=V(0,1,0).applyQuaternion(cam.quaternion);vc.up.set(-up.x,up.y,-up.z);
  // mirrored view = view * reflect(y); winding fixed by flipping x of the picture
  const R=new T.Matrix4().makeScale(1,-1,1),F=new T.Matrix4().makeScale(-1,1,1);const wv=new T.Matrix4().multiplyMatrices(F,new T.Matrix4().multiplyMatrices(cam.matrixWorldInverse,R));vc.matrixAutoUpdate=false;vc.matrixWorldAutoUpdate=false;vc.matrixWorldInverse.copy(wv);vc.matrixWorld.copy(wv).invert();vc.projectionMatrixInverse.copy(vc.projectionMatrix).invert();
  U.tm.value.set(-.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(cam.projectionMatrix).multiply(cam.matrixWorldInverse);U.tm.value.set(-.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1);U.tm.value.multiply(vcP(cam)).multiply(new T.Matrix4().multiplyMatrices(cam.matrixWorldInverse,R));
  ground.visible=false;meshes.grass.visible=false;rain.visible=false;r.clippingPlanes=[cp];r.setRenderTarget(rtR);r.clear();r.render(s,vc);r.clippingPlanes=[];ground.visible=meshes.grass.visible=rain.visible=true;r.shadowMap.needsUpdate=false}
 r.setRenderTarget(rtS);r.clear();r.render(s,cam);
 if(L>0){aoM.uniforms.foc.value=.5/Math.tan(cam.fov*Math.PI/360);pass(aoM,rtA);if(L>=5)pass(fogM,rtF)}
 if(L>=4){let src=brM;pass(brM,rtB[0][0]);rtB.forEach(([a,b],i)=>{if(i){blM.uniforms.t.value=rtB[i-1][0].texture;blM.uniforms.d.value.set(0,0);pass(blM,a)}for(const [f,t,x,y] of[[a,b,1,0],[b,a,0,1]]){blM.uniforms.t.value=f.texture;blM.uniforms.d.value.set(x*1.3/a.width,y*1.3/a.height);pass(blM,t)}})}
 pass(fin,null)}
const vcP=c=>c.projectionMatrix;
// ---- the film
const S=k=>K[k].s,E=k=>K[k].e,wd=(k,i)=>K[k].w[i][1];const DU=TL.dur;
// wipes: [time of the middle, version after, direction]
const WD=.62,WP=[[S('a1')-.02,0,1],[S('a2')+.02,1,1],[S('a4')+.02,2,-1],[S('b0')+.02,3,1],[S('b2')+.02,4,-1],[S('c0')+.02,5,1],[S('c3')+.05,6,-1],[S('d3')+.55,0,1]];
const LON=wd('b3',2)+.05,ZIN=S('c1')-.08,ZOUT=S('d0')-.12,ZF=S('d4')-.05;
const flash=[[.55,1],[S('b0')+.75,.8],[S('b4')+.35,.55],[S('c4')-.05,1],[S('d1')+.35,1],[S('d2')+.95,.7]];
const eo=x=>1-(1-clamp(x))**4;
function camera(T_){const t=T_;let p=V(.35+.25*Math.sin(t*.21),1.75,mix(26.5,19.6,ss(0,ZIN+3,t))),l=V(.1,mix(5.15,4.75,ss(0,ZIN,t)),0),f=46;
 const a=[W.WIN.x,W.WIN.y];if(t>=ZIN&&t<ZOUT){const k=eo((t-ZIN)/.38);l.lerp(V(a[0],a[1]+.12,0),k);f=mix(46,14.5-2.2*ss(ZIN,ZOUT,t),k)}
 if(t>=ZOUT){const k=ss(ZOUT,S('d2'),t);p.set(mix(-1.3,.2,k),mix(.62,.8,k),mix(17.6,16.4,k));l.set(.25,mix(3.7,3.9,k),0);f=56}
 if(t>=S('d2')-.08){const k=ss(S('d2')-.1,S('d3')+.3,t);p.set(.5,1.75,mix(23.5,20.5,k));l.set(.15,4.8,0);f=46}
 if(t>=S('d3')-.0){const k=ss(S('d3'),ZF,t);p.set(.5,1.75,mix(21.9,21.2,k));l.set(.15,4.8,0);f=46;if(t>ZF){const z=eo((t-ZF)/.55);l.lerp(V(4.62,1.62,.6),z);f=mix(46,9.5-2.6*ss(ZF,DU,t),z)}}
 const n=f/46;p.x+=.035*Math.sin(t*1.9)+.02*Math.sin(t*3.1);p.y+=.03*Math.sin(t*2.6+1);l.x+=(.05*Math.sin(t*1.3)+.03*Math.sin(t*2.9))*n;l.y+=.05*Math.sin(t*1.7+2)*n;cam.position.copy(p);cam.lookAt(l);cam.fov=f;cam.updateProjectionMatrix();cam.updateMatrixWorld()}
function state(T_){let fl=0;for(const [t,a] of flash){const q=T_-t;if(q>=0&&q<.75)fl+=a*(q<.06?1:q<.12?.25:q<.18?.9:.9*Math.exp(-(q-.18)*8))}
 let lit=1;if(T_>S('b2')-.5&&T_<LON)lit=0;else if(T_>=LON&&T_<LON+.55){const q=T_-LON;lit=q<.07?.8:q<.14?.05:q<.2?.6:q<.3?.08:1}else lit=1-.06*(Math.sin(T_*31)*Math.sin(T_*7.3)>.55?1:0);
 if(T_>S('d2')+.95&&T_<S('d3')+1.2){const q=T_-S('d2')-.95;lit=q<.07?.1:q<.13?.8:0}
 return{fl,lit,tilt:.42*ss(S('c2')+.1,S('c2')+.95,T_),rise:0,h0:.5*ss(DU-1.05,DU-.55,T_),eyes:T_>DU-.42}}
const lvl=T_=>{let a=6,b=6,k=1,d=1;for(const [t,L,q] of WP){if(T_>=t-WD/2){a=b;b=L;d=q;k=clamp((T_-t+WD/2)/WD)}}return{a,b,k:k*k*(3-2*k),d}};
// ---- words
const TT=[['a2',1,'Details','a3'],['a4',2,'Textures','a7'],['b0',3,'Rain','b1'],['b2',4,'Light','b4'],['c0',5,'Fog','c0'],['c3',6,'Movie colors','c4']];
const txt=(t,x,y,px,c='#fff',al='left')=>{g.font=px+'px SE';g.textAlign=al;g.shadowColor='rgba(0,0,0,.85)';g.shadowBlur=22;g.shadowOffsetY=3;g.fillStyle=c;g.fillText(t,x,y);g.shadowBlur=6;g.fillText(t,x,y);g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetY=0};
const say=(l,T_,x,y,px,max,hl)=>{g.font=px+'px SE';let X=x,Y=y;for(const [q,t] of l.w){const m=g.measureText(q+' ').width;if(X+m>x+max&&X>x){X=x;Y+=px*1.22}const k=clamp((T_-t+.05)/.1);if(k>0){g.globalAlpha=k;txt(q,X,Y+(1-k)*14,px,hl&&hl.test(q)?'#ffb648':'#fff');g.globalAlpha=1}X+=m}};
function words(T_){const X=96,Y=330;const l=TL.L.findLast(q=>T_>=q.s-.06);if(!l||T_>l.e+.5&&l.k!='d4')return;const st=TT.find(q=>T_>=S(q[0])-.06&&T_<E(q[3])+.4);
 if(st){const t0=S(st[0]);txt('STEP '+st[1]+' OF 6',X,Y-140,38,'#ffb648');const n=Math.floor(clamp((T_-t0-.25)/.45)*st[2].length+.001);txt(st[2].slice(0,n)+(T_<t0+.9&&Math.floor(T_*8)%2?'_':''),X,Y,104);if(l.k!=st[0])say(l,T_,X,Y+84,54,880);for(let i=0;i<6;i++){g.fillStyle=i<st[1]?'#ffb648':'rgba(255,255,255,.35)';g.fillRect(X+i*62,Y-118,50,6)}return}
 say(l,T_,X,Y-20,l.k=='c1'||l.k=='c2'?116:86,900,/shadow|there|started|story/)}
window.INFO={dur:DU,shots:[]};
window.frame=(T_,q=.94,cap=1,force)=>{camera(T_);const st=state(T_),L=force!=null?{a:force,b:force,k:1,d:1}:lvl(T_);
 if(L.k<1&&L.a!=L.b){const x=(L.d>0?L.k:1-L.k)*w;render(L.a,T_,st);g.drawImage(r.domElement,0,0);render(L.b,T_,st);g.save();g.beginPath();if(L.d>0)g.rect(0,0,x,h);else g.rect(x,0,w-x,h);g.clip();g.drawImage(r.domElement,0,0);g.restore();const e=g.createLinearGradient(x-46,0,x+46,0);e.addColorStop(0,'rgba(255,190,90,0)');e.addColorStop(.5,'rgba(255,205,120,.55)');e.addColorStop(1,'rgba(255,190,90,0)');g.fillStyle=e;g.fillRect(x-46,0,92,h);g.fillStyle='#fff8e8';g.fillRect(x-3,0,6,h)}
 else{render(L.b,T_,st);g.drawImage(r.domElement,0,0)}
 if(cap){const v=g.createLinearGradient(0,0,0,640);v.addColorStop(0,'rgba(0,0,0,.42)');v.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=v;g.fillRect(0,0,w,640);words(T_)}
 return c2.toDataURL('image/jpeg',q)};
window.ready=1;
