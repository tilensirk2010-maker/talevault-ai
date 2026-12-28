// pause game: stop the video when the key fits the red shape. 144 frames, loops.
import * as E from './eng.js';const {T,V,W,H,s,cam,U,P,R,rr,pick,clamp,lerp,ez,box,cyl,M,mood,look,draw,g,outline,paint}=E;const pi=Math.PI,sin=Math.sin,cos=Math.cos;
const MO={top:'#1a1440',bot:'#4a3a7a',sun:'#fff0d8',sp:2.6,hs:'#a79cff',hg:'#4a3050',hp:.9,ep:.8,fill:.4,dir:[-.4,.7,.7],haze:'#3a2348',hk:.0001,ex:1.08,cloud:0,sat:1.2,bl:.2,vig:.45};
const add=(ge,m,x,y,z,p)=>{const q=new T.Mesh(ge,m);q.position.set(x,y,z);q.castShadow=q.receiveShadow=true;(p||s).add(q);return q};
const steel=new T.MeshStandardMaterial({color:'#8d9cc4',metalness:.55,roughness:.38}),dark=new T.MeshStandardMaterial({color:'#2a2f52',metalness:.3,roughness:.55}),gold=new T.MeshStandardMaterial({color:'#ffc23a',metalness:.8,roughness:.25,emissive:'#7a3a00',emissiveIntensity:.4}),wall=M('#4b4488',{roughness:.8});
const RD=2.42;{const q=new T.Shape();q.moveTo(-9,-9);q.lineTo(9,-9);q.lineTo(9,9);q.lineTo(-9,9);const h=new T.Path();h.absarc(0,0,RD,0,2*pi,true);q.holes.push(h);add(new T.ExtrudeGeometry(q,{depth:.6,bevelEnabled:false,curveSegments:64}),wall,0,0,-.75);
 const t=add(new T.TorusGeometry(RD+.10,.15,16,90),gold,0,0,-.1);for(let i=0;i<16;i++){const a=i/16*2*pi+.196;add(new T.SphereGeometry(.10,14,10),steel,cos(a)*(RD+.42),sin(a)*(RD+.42),-.12)}
 for(const y of[-4.2,-3.3,3.3,4.2])box(9,.06,.05,'#38326c',0,y,-.13,s,.02)}
const HALF=[1,-1].map(d=>{const c=new T.Group();s.add(c);const sh=(r,a)=>{const q=new T.Shape();q.absarc(0,0,r,d>0?-pi/2:pi/2,d>0?pi/2:pi*1.5,false);q.closePath();return new T.ExtrudeGeometry(q,{depth:a,bevelEnabled:true,bevelSize:.02,bevelThickness:.02,curveSegments:40})};add(sh(RD-.03,.3),steel,0,0,-.75,c);add(sh(1.86,.06),dark,0,0,-.44,c);
 for(let i=0;i<5;i++){const a=(i-2)/5*pi+(d<0?pi:0);add(new T.CylinderGeometry(.11,.11,.12,16).rotateX(pi/2),gold,cos(a)*2.13,sin(a)*2.13,-.38,c)}return c});
// treasure behind the door
const TR=new T.Group();s.add(TR);{E.seed(4);const n=420,c=new T.InstancedMesh(new T.CylinderGeometry(.2,.2,.06,18),gold,n),O=new T.Object3D();for(let i=0;i<n;i++){O.position.set(rr(-2.6,2.6),rr(-2.6,2.6),rr(-2.6,-1.9));O.rotation.set(rr(.6,2.4),R()*6,rr(-.6,.6));O.updateMatrix();c.setMatrixAt(i,O.matrix)}c.material=new T.MeshStandardMaterial({color:'#b0521a',metalness:.5,roughness:.4});TR.add(c);['#ff3a5a','#38c8ff','#4ae08a','#b86aff'].forEach((k,i)=>{for(let j=0;j<4;j++)add(new T.OctahedronGeometry(.2),M(k,{roughness:.15,emissive:k,emissiveIntensity:.5}),rr(-2,2),rr(-2,2),-1.75,TR)})}
const TL=new T.PointLight('#ffd060',0,14,1.1);TL.position.set(0,0,-.9);s.add(TL);
const CO=new T.InstancedMesh(new T.CylinderGeometry(.17,.17,.05,18),gold,46);CO.frustumCulled=false;s.add(CO);{E.seed(12);const O=new T.Object3D();for(let i=0;i<46;i++){const a=R()*2*pi,r=rr(1.9,3.9);O.position.set(cos(a)*r*.8,sin(a)*r,rr(.3,1.4));O.rotation.set(R()*3,R()*6,R()*3);O.updateMatrix();CO.setMatrixAt(i,O.matrix)}}
// the key, with a face
const KS=1.95,KEY=new T.Group();s.add(KEY);const IN=new T.Group();IN.position.y=-.34;KEY.add(IN);KEY.scale.setScalar(KS);
const km=new T.MeshStandardMaterial({color:'#ffd24a',metalness:.6,roughness:.22,emissive:'#ff9a10',emissiveIntensity:.25});
const LOOPS=[[-.2,.60],[.2,.60],[0,.90]],RL=.2,TT=.072;for(const[x,y]of LOOPS)add(new T.TorusGeometry(RL,TT,14,32),km,x,y,0,IN);add(new T.CylinderGeometry(.075,.075,.95,18),km,0,.03,0,IN);const TE=[[-.34,.32],[-.12,.24]];for(const[y,w]of TE)box(w,.12,.10,km,w/2+.02,y,0,IN,.02);
const face=['#fff','#fff'].map((c,i)=>{const e=add(new T.SphereGeometry(.15,20,14),M('#ffffff',{roughness:.3}),i?.2:-.2,.60,.02,IN);const p=add(new T.SphereGeometry(.07,14,10),M('#1a1020'),0,0,.115,e);return p});
const mouth=[0,1].map(i=>{const q=paint(128,96,x=>{x.fillStyle='#3a1408';if(i){x.beginPath();x.arc(64,20,42,0,pi);x.fill();x.fillStyle='#ff6a7a';x.beginPath();x.arc(64,46,16,0,pi);x.fill()}else{x.lineWidth=12;x.lineCap='round';x.strokeStyle='#3a1408';x.beginPath();x.arc(64,14,34,.5,pi-.5);x.stroke()}});const m=new T.Mesh(new T.PlaneGeometry(.26,.195),new T.MeshBasicMaterial({map:q,transparent:true}));m.position.set(0,.34,.10);IN.add(m);return m});
const pv=new T.Vector3(),px=p=>{pv.copy(p).project(cam);return[(pv.x*.5+.5)*W,(-pv.y*.5+.5)*H]};
// the empty shape the key has to hit
const oc=document.createElement('canvas');oc.width=W;oc.height=H;const o=oc.getContext('2d');
const shape=(col,win)=>{const[x0,y0]=px(V(0,0,.55)),[x1]=px(V(1,0,.55)),k=(x1-x0)*KS;const parts=(gr)=>{o.beginPath();for(const[x,y]of LOOPS){o.moveTo(x*k+(RL+TT)*k+gr,-y*k);o.arc(x*k,-y*k,(RL+TT)*k+gr,0,7)}o.fill();const b=(x,y,w,h)=>o.fillRect(x*k-gr,-(y+h)*k-gr,w*k+2*gr,h*k+2*gr);b(-.075,-.445,.15,1.0);for(const[y,w]of TE)b(0,y-.06,w+.02,.12)};o.setTransform(1,0,0,1,0,0);o.clearRect(0,0,W,H);o.translate(x0,y0+.34*k);o.globalCompositeOperation='source-over';o.fillStyle=col;parts(win?24:17);o.globalCompositeOperation='destination-out';parts(6);g.save();g.shadowColor=col;g.shadowBlur=win?60:26;g.drawImage(oc,0,0);g.restore()};
const word=(tx,x,y,p,c,f='Baloo',ln=.2)=>{g.font=`${f=='Bangers'?400:800} ${p}px ${f}`;const m=g.measureText(tx).width;g.save();g.translate(x,y);const k=Math.min(1,960/m);g.scale(k,k);outline(tx,0,0,p,c,f,ln,'#170b2a');g.restore()};
const N=144,B=48,OFF=17;window.INFO={dur:N/30,shots:[['a','',0,N/30]]};
const MSG=[["THE KEY IS LAUGHING AT YOU","TOO EARLY!","SO CLOSE!","TOO LATE!","HELLO? WAKE UP!"],["MY GRANDMA IS FASTER","NOT YET!","SO CLOSE!","JUST MISSED IT!","BYE BYE, KEY!"],["LOOK UP!","TOO EARLY!","SO CLOSE!","TOO LATE!","ONE MORE TRY?"]];
window.frame=(t,q=.93)=>{const f=(Math.round(t*30)+OFF)%N,pa=Math.floor(f/B),c=f%B-24;const a=c-.5,d=Math.sign(a)*(Math.abs(a)-.5),win=d==0,ad=Math.abs(d);U.T.value=0;mood('V',MO);P.ss=6;P.ao=.7;
 look([0,0,14],[0,0,0],36);const v=.2*d;let x=0,y=0,r=0;if(pa==0){x=v;y=.10*sin(d*.35);r=-.045*d}else if(pa==1){x=-v;y=-.10*sin(d*.35);r=.05*d}else{y=-.32*d;r=.03*d}KEY.position.set(x,y,.55);KEY.rotation.set(0,win?0:.25*sin(d*.25),win?0:r);
 HALF.forEach((h,i)=>h.position.x=win?(i?-1:1)*1.7:0);TL.intensity=win?5:0;TR.visible=CO.visible=win;const lau=ad>9||win;mouth[1].visible=lau;mouth[0].visible=!lau;face.forEach(p=>p.position.set(win?0:clamp(-x*.03,-.05,.05),win?0:clamp(-y*.03,-.05,.05),.115));
 s.updateMatrixWorld(true);draw(0);
 if(win){g.save();g.globalCompositeOperation='screen';const G=g.createRadialGradient(540,960,60,540,960,900);G.addColorStop(0,'rgba(255,200,70,.16)');G.addColorStop(1,'rgba(255,150,20,0)');g.fillStyle=G;g.fillRect(0,0,W,H);g.restore()}
 shape(win?'#3dff7a':'#ff2438',win);
 if(win){word('YOU DID IT!',W/2,365,190,'#ffd62e','Bangers');word('SEND US THE SCREENSHOT',W/2,1470,96,'#3dff7a','Bangers');word('and we will give you a guide on',W/2,1560,64,'#fff');word('how to make these videos!',W/2,1636,64,'#fff')}
 else{word('CAN YOU PAUSE',W/2,290,128,'#ffffff','Bangers');word('WHEN THE KEY FITS?',W/2,415,128,'#ffd62e','Bangers');const i=ad==1?2:d<0?(ad>9?0:1):(ad>9?4:3);word(MSG[pa][i],W/2,1530,ad==1?150:104,ad==1?'#ffd62e':ad>9?'#8fe3ff':'#ff7a5a','Bangers')}
 return E.jpg(q)};window.ready=1;
