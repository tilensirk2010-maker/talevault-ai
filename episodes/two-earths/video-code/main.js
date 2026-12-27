import * as T from 'three';
const W=1080,H=1920,cv=document.getElementById('c');cv.width=W;cv.height=H;const cx=cv.getContext('2d');
const gl=document.createElement('canvas');const R=new T.WebGLRenderer({canvas:gl,antialias:false,preserveDrawingBuffer:true});R.setSize(W,H,false);R.autoClear=false;R.outputColorSpace=T.LinearSRGBColorSpace;
const TL=await (await fetch('tl.json')).json();const DUR=TL.dur;
const TC=20.5,TB=22.35;                      // touch, boom
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t;
const ld=async(u,srgb)=>{const t=await new T.TextureLoader().loadAsync('tex/'+u);t.wrapS=T.RepeatWrapping;t.colorSpace=T.NoColorSpace;t.minFilter=T.LinearMipmapLinearFilter;t.anisotropy=8;return t};
const [day,night,water,topo]=await Promise.all(['earth-blue-marble.jpg','earth-night.jpg','earth-water.png','earth-topology.png'].map(ld));
const NOI=`
float h31(vec3 p){p=fract(p*.1031);p+=dot(p,p.zyx+31.32);return fract((p.x+p.y)*p.z);}
float h21(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float h11(float p){p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);}
float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(mix(h31(i),h31(i+vec3(1,0,0)),f.x),mix(h31(i+vec3(0,1,0)),h31(i+vec3(1,1,0)),f.x),f.y),mix(mix(h31(i+vec3(0,0,1)),h31(i+vec3(1,0,1)),f.x),mix(h31(i+vec3(0,1,1)),h31(i+vec3(1,1,1)),f.x),f.y),f.z);}
float n2(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h21(i),h21(i+vec2(1,0)),f.x),mix(h21(i+vec2(0,1)),h21(i+vec2(1,1)),f.x),f.y);}
float fb3(vec3 p,int o){float a=.5,s=0.;for(int i=0;i<o;i++){s+=a*n3(p);p=p*2.03+17.1;a*=.5;}return s;}
float fb2(vec2 p,int o){float a=.5,s=0.;mat2 m=mat2(.8,.6,-.6,.8);for(int i=0;i<o;i++){s+=a*n2(p);p=m*p*2.03+7.3;a*=.5;}return s;}
`;
const VS=`varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}`;
const qc=new T.OrthographicCamera(-1,1,1,-1,0,1),qg=new T.PlaneGeometry(2,2);
const pass=(fs,un)=>{const m=new T.ShaderMaterial({vertexShader:VS,fragmentShader:NOI+fs,uniforms:un||{},depthTest:false,depthWrite:false});const s=new T.Scene();const q=new T.Mesh(qg,m);q.frustumCulled=false;s.add(q);return{u:m.uniforms,go(rt,clear=1){R.setRenderTarget(rt);if(clear)R.clear();R.render(s,qc)}}};
const RT=(w,h,o={})=>new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,depthBuffer:false,...o});
// ---- baked textures
const cloudT=new T.WebGLRenderTarget(4096,2048,{minFilter:T.LinearMipmapLinearFilter,generateMipmaps:true,wrapS:T.RepeatWrapping,depthBuffer:false});
pass(`varying vec2 u;void main(){float a=(u.x-.5)*6.28318,b=(u.y-.5)*3.14159;vec3 n=vec3(cos(b)*cos(a),sin(b),cos(b)*sin(a));
 // cyclones
 vec3 q=n;float cy=0.;for(int i=0;i<7;i++){float f=float(i);float la=(h11(f*7.7+2.)>.5?1.:-1.)*(.25+.55*h11(f*3.1+5.)),lo=6.283*h11(f*9.7+1.);vec3 c=vec3(cos(la)*cos(lo),sin(la),cos(la)*sin(lo));float d=distance(n,c);float k=exp(-d*d*26.)*3.6*sign(la);vec3 v=q-c;q=c+v*cos(k)+cross(c,v)*sin(k)+c*dot(c,v)*(1.-cos(k));cy+=exp(-d*d*40.)*.16-exp(-d*d*3000.)*.5;}
 vec3 s=vec3(q.x,q.y*1.9,q.z);vec3 w=vec3(fb3(s*2.2+3.,5),fb3(s*2.2+19.,5),fb3(s*2.2+41.,5));
 float d=fb3(s*3.1+w*2.3,8);float band=.06*cos(n.y*9.)+.05*smoothstep(.5,.9,abs(n.y));
 float c=.95*smoothstep(.55,.84,d+band+cy);c=max(c,.42*smoothstep(.55,.84,fb3(s*9.+w*4.,6)+cy*.5)*smoothstep(.36,.5,d));gl_FragColor=vec4(c,d,0.,1.);}`).go(cloudT);
const galT=new T.WebGLRenderTarget(2560,2560,{type:T.HalfFloatType,minFilter:T.LinearMipmapLinearFilter,generateMipmaps:true,depthBuffer:false});
const galB=galT.clone();
const GAL=`varying vec2 u;uniform float sd;void main(){vec2 p=(u-.5)*2.;float r=length(p)+1e-4,a=atan(p.y,p.x);float tw=3.1*log(r*7.+.25);
 vec2 w=vec2(fb2(p*3.+sd,5),fb2(p*3.+9.+sd,5))-.5;float ph=a*2.-tw*2.+w.x*2.2;float arm=pow(.5+.5*cos(ph),1.7);float arm2=pow(.5+.5*cos(ph+1.05),7.);
 float ca=cos(tw),sa=sin(tw);vec2 q=mat2(ca,-sa,sa,ca)*p;                                   // unwound space, so detail follows the arms
 float f=fb2(q*vec2(13.,13.)+w*4.+sd,9),g=fb2(p*26.+w*9.+sd*2.,8),fil=1.-abs(2.*fb2(q*11.+w*6.+4.+sd,8)-1.);
 float env=exp(-r*2.5)*smoothstep(1.,.55,r);float den=env*(.10+1.35*arm)*smoothstep(.22,.78,f+.12)*2.1;den*=.12+2.6*g*g*1.3;
 float dust=arm2*smoothstep(.40,.62,f*.6+fil*.45)*smoothstep(.06,.2,r)*smoothstep(.95,.5,r);
 vec3 c1=vec3(1.,.70,.62),c2=vec3(.95,.20,.78),c3=vec3(.40,.16,1.),c4=vec3(.10,.30,1.);
 vec3 c=mix(c1,c2,smoothstep(.03,.17,r));c=mix(c,c3,smoothstep(.14,.36,r+w.y*.3));c=mix(c,c4,smoothstep(.36,.68,r+w.x*.45));
 vec3 e=c*den*3.4;e+=vec3(1.,.12,.42)*pow(smoothstep(.62,.86,g*.55+f*.55),2.)*arm*env*7.;                           // pink birth clouds
 e+=vec3(.25,.75,1.)*pow(smoothstep(.55,.8,fil*.6+g*.4),3.)*arm*env*1.6;
 e+=vec3(1.,.78,.62)*exp(-r*r*520.)*2.4+vec3(.95,.42,.62)*exp(-r*17.)*.8;
 e*=.8;e=max(e-.05,0.);e*=1.-.93*dust;float al=clamp(den*.5+dust*.85*env*2.2,0.,.92);gl_FragColor=vec4(e,al);}`;
pass(GAL,{sd:{value:0}}).go(galT);pass(GAL,{sd:{value:0}}).go(galB);
const nebT=new T.WebGLRenderTarget(1024,1024,{type:T.HalfFloatType,minFilter:T.LinearFilter,magFilter:T.LinearFilter,wrapS:T.MirroredRepeatWrapping,wrapT:T.MirroredRepeatWrapping,depthBuffer:false});
pass(`varying vec2 u;void main(){vec2 p=u*3.;vec2 w=vec2(fb2(p*1.3,6),fb2(p*1.3+7.,6));float f=fb2(p+w*1.8,8);float b=pow(smoothstep(.36,.85,f),1.6);float k=fb2(p*2.+w*2.+3.,6);gl_FragColor=vec4(mix(vec3(.05,.08,.30),vec3(.34,.07,.42),smoothstep(.35,.65,k))*b*(.4+k),1.);}`).go(nebT);
// ---- the look of the Earth (used in space and seen from the hill)
const EARTH=`
uniform sampler2D tDay,tNight,tWater,tTopo,tCloud;uniform float uCl;
const float PI=3.14159265;
vec2 suv(vec3 n){return vec2(atan(n.z,-n.x)/6.2831853+.5,asin(clamp(n.y,-1.,1.))/PI+.5);}
vec3 lin(vec3 c){return pow(c,vec3(2.2));}
// n,V,L all in map space
vec3 earth(vec3 n,vec3 V,vec3 L,float lod,float pw){
 vec2 q=suv(n);q.x=1.-q.x;vec3 E=normalize(cross(vec3(0,1,0),n)+1e-5),N=cross(n,E);
 float e=1./1400.*exp2(lod*.6);float h0=textureLod(tTopo,q,lod-1.).r,hx=textureLod(tTopo,q+vec2(e,0),lod-1.).r,hy=textureLod(tTopo,q+vec2(0,e),lod-1.).r;
 float wa=textureLod(tWater,q,max(lod-1.3,0.)).r;vec3 bn=normalize(n-(E*(hx-h0)*-1.+N*(hy-h0))*5.*(1.-wa));
 vec2 cq=q+vec2(uCl,0.);float c=textureLod(tCloud,cq,lod).r;vec2 so=vec2(-dot(L,E),dot(L,N))*.0035;float cs=textureLod(tCloud,cq+so,lod+.5).r;
 float nl=dot(n,L),d=smoothstep(-.03,.22,nl)*max(dot(bn,L),0.)*1.0;
 vec3 al=lin(textureLod(tDay,q,lod).rgb);al=mix(al*vec3(1.25,1.15,1.),vec3(.010,.045,.14)+al*.55,wa*.7);
 vec3 sun=mix(vec3(1.,.42,.16),vec3(1.,.96,.9),smoothstep(-.02,.35,nl))*2.0;
 vec3 col=al*sun*d*(1.-.62*cs);
 vec3 Hh=normalize(L+V);float sp=pow(max(dot(n,Hh),0.),70.)*.55+pow(max(dot(n,Hh),0.),14.)*.10;col+=sun*sp*wa*(1.-c)*smoothstep(0.,.2,nl);
 float cb=textureLod(tCloud,cq-so*1.2,lod).r;float cd=smoothstep(-.10,.35,nl)*(.62+.38*clamp(1.+(c-cb)*-2.2,0.,1.6));
 vec3 ni=lin(textureLod(tNight,q,lod).rgb);ni=vec3(1.,.9,.8)*max(ni.r-ni.b*.75-.012,0.)*1.6;col+=ni*vec3(1.6,1.0,.5)*3.6*pw*(1.-.75*c)*smoothstep(.10,-.12,nl);
 col=mix(col,(sun*cd*.50+vec3(.004,.006,.014)),c*.93);
 float fr=pow(1.-max(dot(n,V),0.),3.2);vec3 at=mix(vec3(1.,.36,.12),vec3(.16,.42,1.),smoothstep(-.12,.28,nl))*smoothstep(-.22,.35,nl);
 col=mix(col,at*1.15,fr*.8);col+=at*.055;col+=vec3(.004,.007,.018);return col;}
`;
const eu={tDay:{value:day},tNight:{value:night},tWater:{value:water},tTopo:{value:topo},tCloud:{value:cloudT.texture},uCl:{value:0}};
// ---- planet that can break: every triangle belongs to one rock
function planetGeo(){const g=new T.IcosahedronGeometry(1,70);const P=g.attributes.position.array,n=P.length/9;let s=7;const rn=()=>{s=(s*16807)%2147483647;return s/2147483647};
 const S=SEEDS;for(let i=0;i<150;i++){let v;do{v=new T.Vector3(rn()*2-1,rn()*2-1,rn()*2-1)}while(v.lengthSq()>1||v.lengthSq()<.01);v.normalize();if(i<70){v.x=Math.abs(v.x)+.9*rn()+.35;v.normalize()}S.push(v)}
 const ns=(x,y,z)=>Math.sin(x*11+Math.sin(y*7)*2)*Math.sin(y*13+Math.sin(z*9)*2)*.055+Math.sin(z*29+x*17)*Math.sin(y*31)*.022;
 const near=(x,y,z)=>{let a=9,b=9,k=0;for(let i=0;i<S.length;i++){const q=S[i],d=Math.sqrt((x-q.x)**2+(y-q.y)**2+(z-q.z)**2)+ns(x+i*.7,y-i*.3,z)*.55;if(d<a){b=a;a=d;k=i}else if(d<b)b=d}return[k,a,b]};
 const cache=new Map(),key=(i)=>P[i].toFixed(4)+','+P[i+1].toFixed(4)+','+P[i+2].toFixed(4);
 const V=(i)=>{const k=key(i);let c=cache.get(k);if(!c){const d=S.map((q,j)=>Math.sqrt((P[i]-q.x)**2+(P[i+1]-q.y)**2+(P[i+2]-q.z)**2)+ns(P[i]+j*.7,P[i+1]-j*.3,P[i+2])*.55);cache.set(k,c=d)}return c};
 const id=new Uint8Array(n);for(let t=0;t<n;t++){const i=t*9;id[t]=near((P[i]+P[i+3]+P[i+6])/3,(P[i+1]+P[i+4]+P[i+7])/3,(P[i+2]+P[i+5]+P[i+8])/3)[0]}
 const pos=[],cen=[],ex=[];const add=(x,y,z,k,e,w)=>{pos.push(x,y,z);const c=S[k];cen.push(c.x,c.y,c.z);ex.push(e,w,k)};
 const ed=(i,k)=>{const d=V(i);let m=9;for(let j=0;j<d.length;j++)if(j!=k&&d[j]<m)m=d[j];return Math.max(0,m-d[k])};
 const E=new Map();
 for(let t=0;t<n;t++){const i=t*9,k=id[t];for(let v=0;v<3;v++)add(P[i+v*3],P[i+v*3+1],P[i+v*3+2],k,ed(i+v*3,k),0);
  const I=.62;for(const v of[0,2,1]){const a=i+v*3,m=I+.07*Math.sin(P[a]*23+k)*Math.sin(P[a+1]*19)*Math.sin(P[a+2]*21);add(P[a]*m,P[a+1]*m,P[a+2]*m,k,0,1)}
  for(let v=0;v<3;v++){const a=i+v*3,b=i+((v+1)%3)*3,ka=key(a),kb=key(b),kk=ka<kb?ka+'|'+kb:kb+'|'+ka;const o=E.get(kk);if(o){if(o[0]!=k)for(const [kj,f] of [[k,0],[o[0],1]]){const [p,q]=f?[b,a]:[a,b];const J=(z)=>I+.07*Math.sin(P[z]*23+kj)*Math.sin(P[z+1]*19)*Math.sin(P[z+2]*21),mp=J(p),mq=J(q);
    add(P[q],P[q+1],P[q+2],kj,0,.02);add(P[p],P[p+1],P[p+2],kj,0,.02);add(P[p]*mp,P[p+1]*mp,P[p+2]*mp,kj,0,1);add(P[q],P[q+1],P[q+2],kj,0,.02);add(P[p]*mp,P[p+1]*mp,P[p+2]*mp,kj,0,1);add(P[q]*mq,P[q+1]*mq,P[q+2]*mq,kj,0,1)}}else E.set(kk,[k])}}
 const G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(pos,3));G.setAttribute('cen',new T.Float32BufferAttribute(cen,3));G.setAttribute('ex',new T.Float32BufferAttribute(ex,3));return G}
const SEEDS=[];const PG=planetGeo();
// every rock gets a place in the galaxy
const NR=300,rkA=new Float32Array(NR*2*4),RKT=[];{let s=5;const rn=()=>{s=(s*16807)%2147483647;return s/2147483647};for(let j=0;j<NR;j++){const c=SEEDS[j%150];rkA.set([c.x,c.y,c.z,0],j*4);const r=.20+2.55*Math.pow((j*.618034)%1,.80),p=r/3,arm=(j%4<2?0:Math.PI),a=arm+3.1*Math.log(p*7+.25)+(rn()+rn()-1)*(.35+.25/(.3+r)),z=(rn()+rn()-1)*.07;rkA.set([r,a,z,0],(NR+j)*4);RKT.push([r*Math.cos(a),r*Math.sin(a)])}}
const RK=new T.DataTexture(rkA,NR,2,T.RGBAFormat,T.FloatType);RK.needsUpdate=true;
const ROCK=`uniform sampler2D rk;uniform vec3 gx,gy;
 float hh(float p){p=fract(p*.1031);p*=p+33.33;p*=p+p;return fract(p);}
 mat3 rot(vec3 a,float t){float c=cos(t),s=sin(t),o=1.-c;return mat3(o*a.x*a.x+c,o*a.x*a.y+a.z*s,o*a.x*a.z-a.y*s,o*a.x*a.y-a.z*s,o*a.y*a.y+c,o*a.y*a.z+a.x*s,o*a.x*a.z+a.y*s,o*a.y*a.z-a.x*s,o*a.z*a.z+c);}
 vec3 toGal(vec3 b,vec3 g,float f,float tb,vec3 ga){float z=dot(b,ga);vec2 q=vec2(dot(b,gx),dot(b,gy));float r0=length(q),a0=atan(q.y,q.x);float a1=g.y+tb*.10;float d=mod(a1-a0,6.28318);if(d<2.2)d+=6.28318;float fr=smoothstep(0.,1.,f);float a=a0+d*(1.-pow(1.-f,1.7));float r=mix(r0,g.x,fr);return (gx*cos(a)+gy*sin(a))*r+ga*mix(z,g.z,fr);}
 vec3 rockC(float j,float sg,float tb,float te,mat4 pm,mat3 rm,vec3 ga,out float f){vec3 cen=texture2D(rk,vec2((j+sg*150.+.5)/300.,.25)).xyz,g=texture2D(rk,vec2((j+sg*150.+.5)/300.,.75)).xyz;float k=j+sg*200.;float near=smoothstep(.1,1.,cen.x);float lift=te*near*(.03+.10*hh(k+3.));float dl=.55*(1.-near)*(.5+hh(k+9.));float t=max(tb-dl*.5,0.);float go=1.-exp(-t*(1.1+.8*hh(k+1.)));vec3 dir=normalize(cen+vec3(.55*(hh(k+11.)-.5),.9*(hh(k+12.)-.5),.9*(hh(k+13.)-.5)));vec3 q=cen*.82+dir*(lift+go*(1.1+2.3*hh(k+6.))-near*go*1.5*vec3(1,0,0));vec3 b=(pm*vec4(rm*q,1.)).xyz;float r=length(b);b-=ga*dot(b,ga)*.7*smoothstep(.6,3.4,t);float sw=.40*t*t/(1.+t)*(1.4/(.6+r));b=rot(ga,sw)*b;f=smoothstep(.9+.8*hh(k+21.),7.2+1.6*hh(k+22.),tb);return toGal(b,g,f,tb,ga);}`;
const scene=new T.Scene(),cam=new T.PerspectiveCamera(32,W/H,.05,200);
const AX=new T.Vector3(Math.cos(1.02),Math.sin(1.02),0),GA=new T.Vector3(.22,.52,.83).normalize(); // line of the crash, axis of the galaxy
const SUN=new T.Vector3(.72,.30,.62).normalize();
const PVS=`attribute vec3 cen,ex;uniform mat4 pm;uniform mat3 rm,tm;uniform float te,tb,sg,sq;uniform vec3 ga;varying vec3 vP,vW,vN;varying mat3 vR;varying vec3 vE,vC;varying float vS;
 varying float vF,vG;`+ROCK+`
 void main(){vec3 p=position;float k=ex.z+sg*200.;float x=p.x;p.x+=sq*.16*pow(max(x,0.),4.);p.yz*=1.-sq*.05;
  // slabs near the touch lift first
  float near=smoothstep(.1,1.,cen.x);float lift=te*near*(.03+.10*hh(k+3.));
  float dl=.55*(1.-near)*(.5+hh(k+9.));float t=max(tb-dl*.5,0.);float go=1.-exp(-t*(1.1+.8*hh(k+1.)));
  vec3 c0=cen*.82;mat3 rr=rot(normalize(vec3(hh(k)-.5,hh(k+5.)-.5,hh(k+7.)-.5)+.01),(1.6*(1.-exp(-t*.9))*(.5+2.2*hh(k+2.))+t*(.15+.5*hh(k+2.))+lift*1.2)*smoothstep(0.,.3,t+lift));
  float t0=3.0+2.6*hh(k+4.);float sc=mix(1.,.74,smoothstep(0.,.6,t))*(1.-smoothstep(t0,t0+3.6,tb));float f;vec3 C=rockC(ex.z,sg,tb,te,pm,rm,ga,f);vF=f;vG=length(C);
  vec4 w=vec4(C+rm*(rr*(p-c0)*sc),1.);
  vR=rr;vC=cen;vP=position;vN=rm*rr*normalize(position);vW=w.xyz;vE=vec3(ex.x,ex.y,k);vS=t;gl_Position=projectionMatrix*viewMatrix*w;}`;
const PFS=NOI+EARTH+`uniform mat3 rm,tm;uniform vec3 L,cp;uniform float te,tb,lod,pw,heat,T;varying vec3 vP,vW,vN;varying mat3 vR;varying vec3 vE,vC;varying float vS,vF,vG;
 vec3 fire(float x){x=min(x,1.5);return vec3(1.,.17,.02)*x*1.1+vec3(1.,.42,.08)*x*x*.8+vec3(.8,.7,.6)*x*x*x*x*.35;}
 void main(){vec3 V=normalize(cp-vW);float w=vE.y;if(w>=.01&&te<.001)discard;float dc=distance(normalize(vP),vec3(1,0,0));vec3 col;
  float rn=n3(vP*9.+vE.z);
  if(w<.01){vec3 n=normalize(vP);mat3 M=tm*transpose(vR)*transpose(rm);col=earth(tm*n,M*V,M*L,lod,pw);
   // cracks run from the touch
   float reach=te*2.3;float on=smoothstep(reach,reach-.45,dc+.25*(n3(vP*5.)-.5));float wd=(.006+.030*te)*(1.4-.5*dc)*(.5+n3(vP*14.));float cr=smoothstep(wd,wd*.1,vE.x)*on;float gl=exp(-vE.x*(30.-9.*te))*on;
   float cool=exp(-vS*.9);col+=fire(cr*1.4)*cool*1.5+vec3(1.,.16,.06)*gl*.5*cool;
   float hz=heat*exp(-dc*dc*(16.-9.*te));float mo=fb3(vP*16.+T*.4,4);col=mix(col,vec3(.03,.012,.01),clamp(hz*1.3,0.,.9));col+=fire(hz*smoothstep(.32,.7,mo)*2.1);
   col*=mix(1.,.62,smoothstep(0.,.3,vS));
  }else{vec3 pn=normalize(vP);vec3 o=pn-vC*dot(pn,vC);o=normalize(o+1e-4)*(1.-smoothstep(.985,1.,w))-vC*.35;vec3 bq=vP*13.+vE.z;float b0=fb3(bq,5);vec3 bg_=vec3(fb3(bq+vec3(.25,0,0),5),fb3(bq+vec3(0,.25,0),5),fb3(bq+vec3(0,0,.25),5))-b0;vec3 g=normalize(rm*vR*normalize(o-bg_*7.));if(dot(g,V)<-.2)g=reflect(g,V);float d=max(dot(g,L),0.);float r=length(vP);float hot=smoothstep(.93,.60,r+.16*(fb3(vP*7.,4)-.5));float cool=exp(-vS*.34);
   vec3 rock=mix(vec3(.060,.045,.042),vec3(.17,.12,.095),rn)*(.25+1.3*b0*b0*2.);col=rock*(d*2.4+.05)+vec3(.25,.12,.5)*.05;
   float ve=smoothstep(.42,.6,fb3(vP*10.+vE.z,4));col+=fire(hot*(.10+1.05*ve)*cool*1.05);}
  // light from the heart of the crash
  float cor=exp(-vS*.5)*smoothstep(0.,.05,tb);vec3 cl=normalize(-vW);col+=(w<.01?vec3(.035):vec3(.09))*vec3(1.,.55,.8)*max(dot(vN,cl),0.)*cor*2.4/(1.+dot(vW,vW));
  {vec3 gc=mix(mix(vec3(1.,.55,.62),vec3(.85,.28,1.),smoothstep(.15,.8,vG)),vec3(.24,.40,1.),smoothstep(.8,2.1,vG));vec3 nn=normalize(vN);float rim=pow(1.-abs(dot(nn,V)),2.);float nb=fb3(vP*7.+vE.z,4);float g=smoothstep(.10,.75,vF);col=mix(col,gc*(.05+.30*nb+rim*.7+smoothstep(.50,.62,nb)*.9),g*.90);}
  gl_FragColor=vec4(col,1.);}`;
const mkP=(sg)=>{const m=new T.ShaderMaterial({vertexShader:PVS,fragmentShader:PFS,side:T.DoubleSide,uniforms:{...eu,rk:{value:RK},gx:{value:null},gy:{value:null},pm:{value:new T.Matrix4()},rm:{value:new T.Matrix3()},tm:{value:new T.Matrix3()},te:{value:0},tb:{value:0},sg:{value:sg},sq:{value:0},ga:{value:GA},L:{value:SUN},cp:{value:cam.position},lod:{value:0},pw:{value:1},heat:{value:0},T:{value:0}}});const q=new T.Mesh(PG,m);q.frustumCulled=false;scene.add(q);
 const am=new T.ShaderMaterial({side:T.BackSide,transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:{L:{value:SUN},c:{value:new T.Vector3()},cp:{value:cam.position},k:{value:1}},vertexShader:`varying vec3 w;void main(){vec4 q=modelMatrix*vec4(position,1.);w=q.xyz;gl_Position=projectionMatrix*viewMatrix*q;}`,fragmentShader:`uniform vec3 L,c,cp;uniform float k;varying vec3 w;void main(){vec3 d=normalize(w-cp);float b=length(cross(c-cp,d));vec3 n=normalize(cp+d*dot(c-cp,d)-c);float a=smoothstep(1.10,1.,b);a=a*a*a*smoothstep(.94,1.,b);float s=smoothstep(-.35,.5,dot(n,L));gl_FragColor=vec4(mix(vec3(1.,.35,.12),vec3(.20,.50,1.),smoothstep(-.1,.4,dot(n,L)))*a*s*1.5*k,1.);}`});
 const at=new T.Mesh(new T.SphereGeometry(1.1,96,64),am);scene.add(at);return{q,u:m.uniforms,at,au:am.uniforms}};
const PA=mkP(0),PB=mkP(1);
// ---- star dust: fire first, a galaxy later
const NP=190000;{let s=11;var rnd=()=>{s=(s*16807)%2147483647;return s/2147483647}}
const gg=new T.BufferGeometry(),a1=new Float32Array(NP*4),a2=new Float32Array(NP*4);
for(let i=0;i<NP;i++){const bul=rnd()<.16;let r=bul?.34*Math.pow(rnd(),1.6):.10+2.95*Math.pow(rnd(),1.15);const arm=Math.floor(rnd()*2)*Math.PI;const sp=(rnd()+rnd()+rnd()-1.5)*(bul?4:rnd()<.3?2.6:.62);const p=r/3.0,tw=3.1*Math.log(p*7+.25);a1.set([r,arm+tw+sp,(rnd()+rnd()-1)*(bul?.24*(1-r/.45):.07+.05*rnd()),rnd()],i*4);
 let x,y,z,l;do{x=rnd()*2-1;y=rnd()*2-1;z=rnd()*2-1;l=x*x+y*y+z*z}while(l>1||l<.02);l=Math.sqrt(l);a2.set([x/l,y/l,z/l,Math.pow(rnd(),1.4)],i*4)}
gg.setAttribute('position',new T.BufferAttribute(new Float32Array(NP*3),3));gg.setAttribute('a1',new T.BufferAttribute(a1,4));gg.setAttribute('a2',new T.BufferAttribute(a2,4));
const GX=new T.Vector3(1,0,0).addScaledVector(GA,-GA.x).normalize(),GY=new T.Vector3().crossVectors(GA,GX);
const a3=new Float32Array(NP);for(let i=0;i<NP;i++){const r=a1[i*4],a=a1[i*4+1],x=r*Math.cos(a),y=r*Math.sin(a);let b=9,k=0;for(let j=0;j<NR;j++){const d=(RKT[j][0]-x)**2+(RKT[j][1]-y)**2;if(d<b){b=d;k=j}}a3[i]=k}gg.setAttribute('a3',new T.BufferAttribute(a3,1));for(const P of[PA,PB]){P.u.gx.value=GX;P.u.gy.value=GY}
const pu={rk:{value:RK},pA:PA.u.pm,pB:PB.u.pm,rA:PA.u.rm,rB:PB.u.rm,tb:{value:0},gx:{value:GX},gy:{value:GY},gz:{value:GA},gt:{value:0},T:{value:0}};
const pts=new T.Points(gg,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:pu,vertexShader:`attribute vec4 a1,a2;attribute float a3;uniform float tb,gt,T;uniform vec3 gz;uniform mat4 pA,pB;uniform mat3 rA,rB;varying vec3 c;varying float al;`+ROCK+`
 void main(){float r=a1.x;float spark=step(a2.w,.16);float sg=step(149.5,a3),j=a3-sg*150.,k=j+sg*200.;float fr;vec3 C=sg<.5?rockC(j,0.,tb,1.,pA,rA,gz,fr):rockC(j,1.,tb,1.,pB,rB,gz,fr);
  float t0=3.0+2.6*hh(k+4.);float rel=mix(1.1,t0+3.4,pow(hh(a1.w*997.+a2.w*131.),.62));float f=smoothstep(rel,rel+mix(2.2,3.6,a1.w),tb);float sc=.74*(1.-smoothstep(t0,t0+3.6,tb));
  vec3 x=C+a2.xyz*(.10+.22*sc);x+=a2.zxy*.16*sin(3.14*f)*a1.w;float e=1.-exp(-tb*(1.6+2.*a2.w*6.));vec3 y=a2.xyz*(.25+4.6*a1.w)*e;y-=gz*dot(y,gz)*.35;y=rot(gz,.6*tb*tb/(1.+tb)/(.6+length(y)))*y;x=mix(x,y,spark);f=mix(f,smoothstep(1.2+1.5*a1.w,6.5+2.*a1.w,tb),spark);
  vec3 p=toGal(x,vec3(r,a1.y,a1.z),f,gt,gz);{vec3 dq=vec3(r*cos(a1.y+gt*.10),r*sin(a1.y+gt*.10),a1.z);vec3 lin=mix(x,gx*dq.x+gy*dq.y+gz*dq.z,f*f*(3.-2.*f));p=mix(lin,p,spark);}
  float born=mix(smoothstep(rel-.5,rel+.5,tb),1.,spark);vec4 v=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*v;float big=pow(a1.w,26.);
  vec3 g1=r<.32?vec3(1.,.74,.60):mix(mix(vec3(1.,.42,.80),vec3(.56,.32,1.),smoothstep(.35,1.1,r)),vec3(.34,.58,1.),smoothstep(.9,2.1,r+a2.w*.5));g1=mix(g1,vec3(1.),big*.7+.12);
  float ag=clamp(tb*mix(.30,.42,spark)+a2.w*.3,0.,1.);vec3 h1=mix(vec3(1.,.52,.20),vec3(1.,.20,.26),ag);h1=mix(h1,vec3(.62,.22,1.),smoothstep(.35,1.,ag));
  c=mix(h1,g1,f);float s=mix(1.9+2.*a2.w,1.25+big*7.5,f);s*=9./-v.z;gl_PointSize=clamp(s,1.,26.);
  al=mix(.50*exp(-tb*.25),mix(.62,2.6,big)*(.75+.25*sin(T*2.+a1.w*90.)),f)*smoothstep(0.,.05,tb)*min(1.,s*s)*born;}`,
 fragmentShader:`varying vec3 c;varying float al;void main(){float d=length(gl_PointCoord-.5)*2.;float a=exp(-d*d*4.5)-.011;if(a<=0.)discard;gl_FragColor=vec4(c*a*al,1.);}`}));pts.frustumCulled=false;scene.add(pts);
// ---- galaxy cloud: thin layers one above the other
const gm=[];for(let i=0;i<5;i++){const m=new T.ShaderMaterial({transparent:true,depthWrite:false,depthTest:false,side:T.DoubleSide,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,uniforms:{t:{value:galT.texture},k:{value:0},g:{value:0}},vertexShader:`varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:`varying vec2 u;uniform sampler2D t;uniform float k,g;void main(){vec2 p=(u-.5)*2.;float r=length(p);if(r>1.)discard;float rv=smoothstep(g*1.5,g*1.5-.6,r);float an=(1.-g)*2.2/(.25+r);p=mat2(cos(an),-sin(an),sin(an),cos(an))*p;vec4 c=textureGrad(t,p*.5+.5,dFdx(u),dFdy(u));gl_FragColor=c*k*rv;}`});
 const q=new T.Mesh(new T.PlaneGeometry(6.4,6.4),m);q.renderOrder=-5+i*.1;const o=new T.Group();o.quaternion.setFromUnitVectors(new T.Vector3(0,0,1),GA);{const e=new T.Matrix4().makeBasis(GX,GY,GA);o.quaternion.setFromRotationMatrix(e)}q.position.z=(i-2)*.045;o.add(q);scene.add(o);gm.push({o,q,u:m.uniforms,w:[.13,.22,.30,.22,.13][i]})}
// ---- sprites: core light, shock rings, the two lamps
const spr=(fs,un={})=>{const m=new T.ShaderMaterial({transparent:true,depthTest:false,depthWrite:false,blending:T.AdditiveBlending,uniforms:{s:{value:1},c:{value:new T.Vector3()},k:{value:0},T:{value:0},...un},vertexShader:`uniform vec3 c;uniform float s;varying vec2 u;void main(){u=uv*2.-1.;vec4 v=viewMatrix*vec4(c,1.);v.xy+=u*s;gl_Position=projectionMatrix*v;}`,fragmentShader:NOI+'varying vec2 u;uniform float k,T;'+fs});const q=new T.Mesh(new T.PlaneGeometry(2,2),m);q.frustumCulled=false;q.renderOrder=9;scene.add(q);return{q,u:m.uniforms}};
const core=spr(`uniform vec3 col;void main(){float r=length(u);float a=atan(u.y,u.x);float ry=.5+.5*n2(vec2(a*7.+3.,T*.7))*n2(vec2(a*17.,2.-T*.5))*2.;float g=exp(-r*9.)*2.2+exp(-r*r*140.)*5.+exp(-r*4.2)*.42*ry;g*=smoothstep(1.,.6,r);gl_FragColor=vec4((col*g+vec3(1.)*exp(-r*r*200.)*3.)*k,1.);}`,{col:{value:new T.Vector3(1,.6,.5)}});
const ringM=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,uniforms:{p:{value:0},k:{value:0}},vertexShader:`varying vec2 u;void main(){u=uv*2.-1.;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}`,fragmentShader:NOI+`varying vec2 u;uniform float p,k;void main(){float r=length(u),a=atan(u.y,u.x);float w=.012+.05*p;float d=r-p*.9-.02*n2(vec2(a*4.,p*3.));float g=exp(-d*d/(w*w))+.35*exp(-abs(d)/(w*3.))*step(d,0.);g*=.55+.9*fb2(vec2(a*9.,r*7.-p*4.),4);gl_FragColor=vec4(mix(vec3(1.,.55,.35),vec3(.55,.35,1.),smoothstep(.1,.8,p))*g*k*smoothstep(1.,.85,r),1.);}`});
const ring=new T.Mesh(new T.PlaneGeometry(15,15),ringM);ring.quaternion.setFromUnitVectors(new T.Vector3(0,0,1),AX);scene.add(ring);
const lamp=[0,1].map(()=>spr(`void main(){float r=length(u);float st=exp(-abs(u.x)*34.)*exp(-abs(u.y)*4.5)+exp(-abs(u.y)*34.)*exp(-abs(u.x)*4.5);float g=exp(-r*r*260.)*7.+exp(-r*8.)*.9+st*.9;gl_FragColor=vec4(vec3(1.,.78,.36)*g*k*smoothstep(1.,.7,r),1.);}`));
// ---- stars
{const n=9000,p=new Float32Array(n*3),q=new Float32Array(n*2);for(let i=0;i<n;i++){const z=rnd()*2-1,a=rnd()*6.283,r=Math.sqrt(1-z*z);p.set([r*Math.cos(a)*90,z*90,r*Math.sin(a)*90],i*3);q.set([Math.pow(rnd(),9),rnd()],i*2)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(p,3));g.setAttribute('q',new T.BufferAttribute(q,2));var stU={T:{value:0},k:{value:1}};
 const s=new T.Points(g,new T.ShaderMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,uniforms:stU,vertexShader:`attribute vec2 q;uniform float T;varying vec3 c;void main(){gl_Position=projectionMatrix*viewMatrix*vec4(position+cameraPosition,1.);gl_PointSize=2.2+q.x*9.;c=mix(vec3(1.,.8,.62),vec3(.62,.76,1.),q.y)*(.22+q.x*2.4)*(.8+.2*sin(T*3.+q.y*80.));}`,fragmentShader:`uniform float k;varying vec3 c;void main(){float d=length(gl_PointCoord-.5)*2.;gl_FragColor=vec4(c*k*max(exp(-d*d*5.)-.007,0.),1.);}`}));s.frustumCulled=false;s.renderOrder=-20;scene.add(s)}
const bg=pass(`uniform sampler2D t;uniform vec2 o;uniform float k;varying vec2 u;void main(){vec3 c=texture2D(t,vec2(u.x*.5625,u.y)*.62+o).rgb;gl_FragColor=vec4(vec3(.0016,.002,.006)+c*k*.28,1.);}`,{t:{value:nebT.texture},o:{value:new T.Vector2()},k:{value:.35}});
// ---- the hill: what the child sees
const hill=pass(EARTH+`varying vec2 u;uniform float T,fz,pr,an,wv,lt,storm;uniform vec2 pc;uniform mat3 tm;uniform vec3 L;
 float ridge(float x,float s,float f){return fb2(vec2(x*f+s*13.7,s*5.1),6);}
 float seg(vec2 p,vec2 a,vec2 b,float r){vec2 q=p-a,d=b-a;return length(q-d*clamp(dot(q,d)/dot(d,d),0.,1.))-r;}
 vec3 sky(vec2 p){ // p: x -.5625..5625, y 0 bottom ..1 top
  float hy=clamp((p.y-.30)/.7,0.,1.);vec3 c=mix(vec3(.085,.052,.13),vec3(.006,.010,.040),pow(hy,.55));c+=vec3(.30,.10,.10)*exp(-hy*9.)*(.35+storm*1.6);
  vec2 g=p*230.;vec2 id=floor(g);float h=h21(id);float s=step(.985,h)*exp(-dot(fract(g)-.5,fract(g)-.5)*26.);c+=s*vec3(.7,.8,1.)*(.25+1.2*fract(h*917.))*(.75+.25*sin(T*4.+h*900.))*smoothstep(.02,.3,hy);
  vec2 d=(p-pc)/pr;float r=length(d);
  if(r<1.){vec3 n=vec3(d,sqrt(1.-r*r));vec3 e=earth(tm*n,tm*vec3(0,0,1),tm*L,1.2-pr*1.4,2.4);float ed=smoothstep(1.002,1.-.003/pr,r);c=mix(c,c*.35+e*1.05,ed);
   if(an>0.){vec2 q=p-(pc+vec2(-.30,-.36)*pr);float l=length(q);float st=exp(-abs(q.x)*190.)*exp(-abs(q.y)*36.)+exp(-abs(q.y)*190.)*exp(-abs(q.x)*36.);c+=vec3(1.,.75,.32)*an*(exp(-l*l*60000.)*9.+exp(-l*60.)*1.1+st*1.5);}
  }
  vec3 nn=vec3(d/max(r,1e-3),0.);float li=smoothstep(-.5,.7,dot(nn,L));c+=vec3(.16,.42,1.)*exp(-max(r-1.,0.)*pr*46.)*smoothstep(1.-.004/pr,1.,r)*li*.42+vec3(.10,.16,.42)*exp(-max(r-1.,0.)*pr*6.)*.22*li;
  // thin clouds
  vec2 q=vec2(p.x*1.6/(.25+hy),4.2/(.25+hy));float cl_=smoothstep(.46,.82,fb2(q*1.5+vec2(T*(.03+.10*storm),0.),7))*smoothstep(1.2,.0,hy)*(.55+.45*storm);vec3 lc=mix(vec3(.10,.10,.20),vec3(.32,.14,.16),exp(-hy*4.));lc+=vec3(.18,.26,.5)*exp(-abs(r-1.)*pr*7.)*.6;c=mix(c,lc,cl_*.8);
  // falling fire
  for(int i=0;i<7;i++){float f=float(i);float tt=T*(.55+.35*h11(f+2.))+h11(f*5.+1.)*9.;float k=floor(tt),x=fract(tt);if(h11(k*3.7+f)>storm*.85+.02)continue;vec2 a=vec2(h11(k*7.+f*3.)*1.5-.45,1.05-h11(k+f*9.)*.25),dr=normalize(vec2(-.55,-.8));vec2 hd=a+dr*x*1.1;vec2 q2=p-hd;float al=dot(q2,-dr),pe=length(q2+dr*al);float aa=max(al,0.);float tr=step(0.,al)*exp(-aa*11.)*exp(-pe*pe*120000./(1.+aa*20.));c+=(vec3(1.,.55,.25)*tr*2.2+vec3(1.,.9,.7)*exp(-dot(q2,q2)*70000.)*5.)*smoothstep(0.,.1,x)*smoothstep(1.,.6,x);}
  return c;}
 vec3 land(vec2 p){vec3 c=sky(p);float pl=smoothstep(.1,.6,pr)*.6+.25;
  for(int i=0;i<4;i++){float f=float(i);float y=.415-.026*f+(.115-.018*f)*ridge(p.x+f*.37,f+2.,2.6+f*.9)-.03;if(p.y<y){float dp=(y-p.y);float e=ridge(p.x+f*.37+.002,f+2.,2.6+f*.9)-ridge(p.x+f*.37,f+2.,2.6+f*.9);vec3 m=mix(vec3(.040,.042,.085),vec3(.008,.010,.022),f/3.);float sn=smoothstep(.045,.0,dp+.03*(fb2(p*70.,4)-.4))*(1.-f*.3);m+=vec3(.16,.22,.42)*sn*pl*(.25+clamp(e*70.,0.,1.));m*=.7+.6*fb2(p*vec2(60.,90.),4);c=mix(m,vec3(.10,.065,.13)*(1.+storm),exp(-f*.75)*.45*smoothstep(0.,.05,dp));}}
  return c;}
 void main(){vec2 p=vec2((u.x-.5)*.5625,u.y);p=(p-vec2(0.,fz*0.+.45))/ (1.+fz)+vec2(0.,.45);vec3 c;float hz=.352;
  if(p.y>hz)c=land(p);else{float d=(hz-p.y);float w1=fb2(vec2(p.x*26./(d*9.+.18),(1.6/(d+.012))+T*.55),5)-.47,w2=n2(vec2(p.x*120./(d*9.+.2),9./(d+.02)-T*1.3))-.5;vec2 q=vec2(p.x+w1*.05*(.3+d*5.),hz+d*1.25+w1*(.02+d*.55)+w2*.006);c=land(max(q,vec2(-2.,hz+.002)));c*=vec3(.52,.60,.78)*(.92-.9*d);c+=vec3(.20,.30,.55)*pow(max(w1*2.+.1,0.),3.)*.35;}
  // the near hill and the grass
  float gy=.155+.055*cos((p.x-.06)*5.2)+.012*fb2(vec2(p.x*7.,3.),4);vec2 ft=vec2(.045,.206);
  vec2 lh=ft+vec2(-.060+.055*sin(wv),.150-.020*abs(sin(wv)));
  float gr=0.;for(int i=0;i<3;i++){float f=float(i);float X=p.x*(150.-f*36.)+f*17.;float id=floor(X);float h=h11(id+f*31.);float sway=(sin(T*2.2+id*.35)*.25+storm*.8)*(p.y-gy)*(30.-f*6.);float x=fract(X+sway)-.5;float hh_=(.012+.026*h)*(1.+f*.5);float y=p.y-gy+f*.012;gr=max(gr,step(abs(x),.42*(1.-y/hh_))*step(y,hh_));}
  float dl=distance(p,lh);float lg=exp(-dl*13.)*lt;
  if(p.y<gy||gr>.5){vec3 g=vec3(.004,.006,.010)+vec3(.012,.018,.030)*smoothstep(-.05,.02,p.y-gy)*(1.+pr);g+=vec3(1.,.55,.18)*lg*.42*(.35+.9*fb2(p*vec2(260.,60.),3));c=g;}
  // the child (dark, seen from behind) with a lamp
  vec2 q=(p-ft);float s=9.;q*=s;float b=seg(q,vec2(-.055,0.),vec2(-.040,.40),.052);b=min(b,seg(q,vec2(.075,0.),vec2(.045,.40),.052));float coat=seg(q,vec2(0.,.42),vec2(0.,.80),.125-.05*(q.y-.42));b=min(b,coat);b=min(b,length((q-vec2(0.,1.06))*vec2(1.,.92))-.118);b=min(b,seg(q,vec2(0.,.86),vec2(0.,.96),.045));
  vec2 lq=(lh-ft)*s;b=min(b,seg(q,vec2(-.10,.84),mix(vec2(-.10,.84),lq,.5)+vec2(-.05,-.03),.045));b=min(b,seg(q,mix(vec2(-.10,.84),lq,.5)+vec2(-.05,-.03),lq+vec2(0,-.04),.036));b=min(b,seg(q,vec2(.11,.82),vec2(.20,.46),.042));
  float sc=seg(q,vec2(.02,.93),vec2(.30+.05*sin(T*5.),.90+.05*sin(T*6.3)+.05*storm),.032);
  float m=smoothstep(.012,-.006,b),ms=smoothstep(.012,-.006,sc);vec2 gn=vec2(dFdx(b),dFdy(b));gn/=length(gn)+1e-6;float tl=max(dot(gn,normalize(lq-q)),0.),tp=max(dot(gn,normalize(pc-p)),0.);vec3 rim=vec3(1.,.50,.17)*lt*exp(-length(q-lq)*1.5)*smoothstep(-.055,.0,b)*tl*tl*1.1+vec3(.16,.26,.6)*smoothstep(-.03,.0,b)*tp*tp*.5*(.3+pr);
  c=mix(c,vec3(.006,.006,.010)+rim,m);c=mix(c,vec3(.10,.012,.015)+rim*.4,ms);
  float l=dl;c+=vec3(1.,.68,.28)*lt*(exp(-l*l*52000.)*9.+exp(-l*75.)*.9+exp(-l*16.)*.10);
  // small stones rise
  if(storm>.6){for(int i=0;i<16;i++){float f=float(i);float t=fract(T*.10*(1.+h11(f))+h11(f*3.));vec2 a=vec2((h11(f*7.+2.)-.5)*.62+.02*sin(T+f),.10+t*.42);float r=.0022+.0042*h11(f+.5);vec2 z=p-a;float an_=atan(z.y,z.x)+T*(h11(f)-.5)*2.;float dd=length(z)-r*(1.+.3*sin(an_*3.+f)+.15*sin(an_*7.));c=mix(c,vec3(.012,.010,.014)+vec3(.22,.14,.14)*smoothstep(-.0016,0.,dd),smoothstep(.0008,-.0004,dd)*smoothstep(0.,.1,t)*smoothstep(1.,.8,t)*(storm-.6)*2.5);}}
  gl_FragColor=vec4(c,1.);}`,{...eu,T:{value:0},fz:{value:0},pr:{value:.1},an:{value:0},wv:{value:0},lt:{value:1},storm:{value:0},pc:{value:new T.Vector2()},tm:{value:new T.Matrix3()},L:{value:new T.Vector3()}});
// ---- lens and film
const main=RT(W,H,{depthBuffer:true,samples:4}),B=[];for(let i=1;i<=6;i++)B.push([RT(W>>i,H>>i),RT(W>>i,H>>i)]);
const down=pass(`uniform sampler2D t;uniform vec2 px;uniform float th;varying vec2 u;void main(){vec3 c=vec3(0.);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++)c+=min(texture2D(t,u+vec2(x,y)*px).rgb,vec3(14.));c/=9.;float l=max(c.r,max(c.g,c.b));c*=th>0.?smoothstep(th*.4,th*1.6,l):1.;gl_FragColor=vec4(c,1.);}`,{t:{value:null},px:{value:new T.Vector2()},th:{value:0}});
const blur=pass(`uniform sampler2D t;uniform vec2 d;varying vec2 u;void main(){vec3 c=texture2D(t,u).rgb*.2;float w=.2;for(int i=1;i<5;i++){float f=float(i),g=.2*exp(-f*f*.13);c+=(texture2D(t,u+d*f).rgb+texture2D(t,u-d*f).rgb)*g;w+=2.*g;}gl_FragColor=vec4(c/w,1.);}`,{t:{value:null},d:{value:new T.Vector2()}});
const comp=pass(`uniform sampler2D t,b0,b1,b2,b3,b4,b5;uniform float T,ex,fl,bl,sh;uniform vec3 fc;varying vec2 u;
 vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 void main(){vec2 v=u-.5;vec2 q=u;vec2 o=v*dot(v,v)*.006*sh;vec3 c=vec3(texture2D(t,q+o).r,texture2D(t,q).g,texture2D(t,q-o).b);
  vec3 b=texture2D(b0,q).rgb*.8+texture2D(b1,q).rgb*.8+texture2D(b2,q).rgb*.9+texture2D(b3,q).rgb*1.+texture2D(b4,q).rgb*1.+texture2D(b5,q).rgb*1.1;c+=b*bl;
  c*=ex;c*=1.-.55*smoothstep(.25,.85,length(v*vec2(.9,1.)));c+=fc*fl;c=aces(c);c=pow(c,vec3(1./2.2));c+=(h21(u*vec2(1080.,1920.)+fract(T)*517.)-.5)*.022;gl_FragColor=vec4(c,1.);}`,{t:{value:main.texture},b0:{value:null},b1:{value:null},b2:{value:null},b3:{value:null},b4:{value:null},b5:{value:null},T:{value:0},ex:{value:1},fl:{value:0},bl:{value:.10},sh:{value:1},fc:{value:new T.Vector3(1,1,1)}});
// ---- pictures over time
const qA=new T.Quaternion(),X=new T.Vector3(1,0,0),m4=new T.Matrix4(),v3=new T.Vector3();
const N1=(t,s)=>Math.sin(t*1.7+s)*.5+Math.sin(t*3.1+s*2.3)*.3+Math.sin(t*7.3+s*5.1)*.2;
const eul=(x,y,z)=>new T.Matrix3().setFromMatrix4(new T.Matrix4().makeRotationFromEuler(new T.Euler(x,y,z,'YXZ')));
function setP(P,s,d,spin,o){const c=AX.clone().multiplyScalar(s*d);qA.setFromUnitVectors(X,AX.clone().multiplyScalar(-s));P.u.pm.value.makeTranslation(c.x,c.y,c.z);const r3=new T.Matrix3().setFromMatrix4(m4.makeRotationFromQuaternion(qA));P.u.rm.value.copy(r3);
 // map turned so that a known side of the Earth looks at us
 const inv=r3.clone();P.u.tm.value.copy(new T.Matrix3().multiplyMatrices(spin,inv));for(const k in o)P.u[k].value=o[k];P.at.position.copy(c);P.au.c.value.copy(c);P.at.visible=P.q.visible=true}
function space(t){const sh=t<4.05?0:t<13.1?1:2;let d,cd,cy=0,cx_=0,roll=0,f=32;
 const te=ss(TC,TB+.2,t),tb=Math.max(0,t-TB);
 if(sh==0){d=mix(2.3,2.12,t/4);cd=mix(13.8,12.9,ss(0,4.2,t))}
 else if(sh==1){const k=(t-9.9)/3.2;d=mix(1.62,1.30,k);cd=mix(8.8,7.6,k)}
 else{d=t<TC?mix(1.17,1.0,Math.pow(cl((t-18.4)/(TC-18.4)),1.3)):mix(1.,.84,cl((t-TC)/(TB-TC)));cd=t<TC?mix(6.9,6.0,(t-18.4)/2.1):t<TB?mix(6.0,6.6,ss(TC,TB,t)):6.6+7.2*(1-Math.exp(-tb*.75))-2.2*ss(30,41,t)}
 const an=sh==0?mix(-.10,.02,t/4):sh==1?mix(.14,.04,(t-9.9)/3.2):t<TB?mix(-.12,.0,(t-18.4)/4):0+.0*tb;
 const el=sh==2&&t>TB?.0+.0*tb+.20*ss(24,40,t):.05;cam.position.set(Math.sin(an)*Math.cos(el)*cd,Math.sin(el)*cd,Math.cos(an)*Math.cos(el)*cd);cam.up.set(Math.sin(.02),1,0);
 let k=sh==2?ss(TC-.1,TC+.5,t)*(1-ss(TB+.3,TB+2.5,t))*.05+.30*Math.exp(-tb*2.2)*(t>TB?1:0):0;cam.lookAt(N1(t*9,1)*k,N1(t*9,4)*k+(t>27?.0:0)-.0,0);cam.rotateZ(N1(t*7,8)*k*.12);cam.fov=f;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 eu.uCl.value=t*.0016;const vis=t<TB+10;
 const o={te,tb,sq:ss(TC-.8,TB,t),heat:ss(TC-.25,TC+.7,t),T:t,lod:Math.max(0,Math.log2(cd/5.2)),pw:1};
 setP(PA,-1,d,eul(.25,-1.75+t*.018,.12),o);setP(PB,1,d,eul(-.05,.35+t*.018,-.1),o);
 PA.q.visible=PB.q.visible=vis;PA.at.visible=PB.at.visible=t<TB+.25;PA.au.k.value=PB.au.k.value=1-ss(TB,TB+.2,t);
 pts.visible=tb>0;pu.tb.value=tb;pu.gt.value=tb;pu.T.value=t;
 const gk=ss(TB+3.6,TB+10.2,t);for(const g of gm){g.o.visible=gk>0;g.u.k.value=g.w*gk*.62;g.u.g.value=mix(.35,1,ss(TB+3.4,TB+9.6,t));g.q.rotation.z=tb*.10}
 const pre=ss(TC-.2,TC+.25,t)*(t<TB?1:0);core.q.visible=t>TC-.3;core.u.T.value=t;core.u.s.value=t<TB?mix(1.2,2.6,te):mix(7,3.0,1-Math.exp(-tb*1.0));core.u.k.value=t<TB?pre*(.55+.65*te+.18*N1(t*11,2)):mix(.10,2.0,Math.exp(-tb*1.3));
 const cc=ss(TB,TB+3.2,t);core.u.col.value.set(1,mix(.62,.50,cc),mix(.42,.80,cc));
 ring.visible=t>TB;ringM.uniforms.p.value=1-Math.exp(-tb*.75);ringM.uniforms.k.value=1.5*Math.exp(-tb*.95);
 const lk=ss(34.2,35.4,t);lamp.forEach((l,i)=>{l.q.visible=lk>0;const a=.9+i*2.5+tb*.10,r=.98+i*.12;v3.copy(GX).multiplyScalar(Math.cos(a)*r).addScaledVector(GY,Math.sin(a)*r);l.u.c.value.copy(v3);l.u.s.value=1.25;l.u.k.value=lk*(.35+2.2*Math.pow(.5+.5*Math.sin(t*4.4+i*Math.PI),2.2))});
 stU.T.value=t;stU.k.value=.8;bg.u.o.value.set(t*.0008,.1+sh*.17);bg.u.k.value=mix(.55,.9,gk);
 bg.go(main);R.setRenderTarget(main);R.clearDepth();R.render(scene,cam);
 comp.u.ex.value=1.05;comp.u.bl.value=t<TC?.035:mix(.05,.045,gk);comp.u.fl.value=t>TB?2.6*Math.exp(-tb*7):.5*Math.exp(-Math.abs(t-TC)*13)*(t>=TC?1:0);comp.u.fc.value.set(1,.62,.50);comp.u.sh.value=1+4*Math.exp(-tb*1.5)*(t>TB?1:0)}
function hillF(t){const h=hill.u,two=t>13;h.T.value=t;
 if(!two){const k=(t-4.05)/5.85;h.pr.value=mix(.150,.158,k);h.pc.value.set(-.055,.695);h.fz.value=mix(0,.10,ss(0,1,k));h.wv.value=t>4.7&&t<7.6?t*6.2:(t>8.6?t*5.5:.6);h.storm.value=0;const a=t-7.75;h.an.value=a<0?0:ss(0,.25,a)*(.12+.88*Math.pow(.5+.5*Math.cos(a*6.2),1.5));h.lt.value=t<7.6&&t>4.7?.55+.6*Math.pow(.5+.5*Math.sin(t*6.2),1.):1;h.L.value.set(.86,.38,-.12).normalize();h.tm.value.copy(eul(.35,1.30+t*.004,.1))}
 else{const k=(t-13.1)/5.3;h.pr.value=mix(.44,.53,k);h.pc.value.set(-.03,mix(.90,.86,k));h.fz.value=mix(.0,.07,k)+N1(t*6,1)*.0015;h.wv.value=t>15.4?t*5.2:.5;h.storm.value=mix(.75,1,k);h.an.value=t>16.2?.12+.88*Math.pow(.5+.5*Math.cos((t-16.2)*5.2),1.5):0;h.lt.value=1;h.L.value.set(.70,.62,.12).normalize();h.tm.value.copy(eul(.30,1.35+t*.012,.1))}
 eu.uCl.value=t*.0016;hill.go(main);comp.u.ex.value=1.25;comp.u.bl.value=.055;comp.u.fl.value=0;comp.u.sh.value=1}
// ---- words
const wrap=(c,ws,max)=>{const L=[];let l=[];for(const w of ws){if(l.length&&c.measureText([...l,w].map(x=>x[0]).join(' ')).width>max){L.push(l);l=[]}l.push(w)}if(l.length)L.push(l);return L};
const HL=t=>(t>=4.05&&t<9.9)||(t>=13.1&&t<18.4);const up=(s)=>s.toUpperCase();
function words(t){for(const [i,l] of TL.L.entries()){if(t<l.s-.05||t>l.e+.45)continue;
  // one sentence at a time
  const S=[];let q=[];for(const w of l.w){q.push(w);if(/[.!?]$/.test(w[0])){S.push(q);q=[]}}if(q.length)S.push(q);let k=0;S.forEach((s,j)=>{if(t>=s[0][1]-.05)k=j});const s=S[k],nx=S[k+1]?S[k+1][0][1]:l.e+.45;
  const al=cl((t-s[0][1]+.05)/.12)*cl((nx-t)/.15);const f=58;cx.font=`600 ${f}px CZ`;cx.letterSpacing='3px';const ws=s.map(w=>[up(w[0].replace(/\.$/,'').replace(/,$/,'')),w[1]]);const L=wrap(cx,ws,860);const y0=(HL(t)?1120:1395)-(L.length-1)*39;
  L.forEach((ln,j)=>{let x=W/2-cx.measureText(ln.map(w=>w[0]).join(' ')).width/2;for(const w of ln){const a=cl((t-w[1]+.04)/.14)*al;const y=y0+j*80+(1-cl((t-w[1]+.04)/.2))*8;cx.globalAlpha=a;cx.shadowColor='rgba(0,0,0,.95)';cx.shadowBlur=22;cx.fillStyle=/GALAXY|TOUCHED|SECOND|WAVED|LIGHTS|GOODBYE|END/.test(w[0])?'#ffd98f':'#ffffff';cx.fillText(w[0],x,y);cx.shadowBlur=6;cx.fillText(w[0],x,y);x+=cx.measureText(w[0]+' ').width}});cx.globalAlpha=1;cx.shadowBlur=0}}
await Promise.all(['600 40px CZ','700 40px CZ','40px OF'].map(f=>document.fonts.load(f)));
window.INFO={dur:DUR,n:Math.round(DUR*30),shots:[]};
window.frame=(t,q)=>{const sp=t<4.05||(t>=9.9&&t<13.1)||t>=18.4;sp?space(t):hillF(t);
 let s=main.texture,w=W,h=H;B.forEach(([a,b],i)=>{down.u.t.value=s;down.u.px.value.set(1/w,1/h);down.u.th.value=i?0:.85;down.go(a);w=a.width;h=a.height;blur.u.t.value=a.texture;blur.u.d.value.set(1/w,0);blur.go(b);blur.u.t.value=b.texture;blur.u.d.value.set(0,1/h);blur.go(a);comp.u['b'+i].value=a.texture;s=a.texture});
 comp.u.T.value=t;comp.go(null);R.setRenderTarget(null);cx.drawImage(gl,0,0);const f=Math.max(1-cl(t/.25),cl((t-DUR+.35)/.35));if(f>0){cx.globalAlpha=f;cx.fillStyle='#000';cx.fillRect(0,0,W,H);cx.globalAlpha=1}
 return cv.toDataURL('image/jpeg',q)};
window.ready=1;
