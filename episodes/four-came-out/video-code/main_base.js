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
