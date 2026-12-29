import * as E from './eng.js';import * as C from './car.js';import * as K from './trk.js';const {T,V,s,cam,P,W,H,g,clamp,lerp,ez,outline,paint,seed,rr,R}=E;const pi=Math.PI,sin=Math.sin,cos=Math.cos,M=K.M;
const WET={top:'#66747e',bot:'#aeb9bf',sun:'#f2f6f8',sp:1.05,hs:'#d6e0e6',hg:'#5a625e',hp:1.0,ep:1.0,fill:.12,dir:[.45,.9,.5],haze:'#98a5ac',hk:.0040,ex:.70,cloud:.9,sat:1.08,con:.34,vig:.34,bl:.22,sh:[.93,1,1.05],hi:[1.0,1,.99]};
export const DUR=54.5,N=Math.round(DUR*30);window.INFO={dur:DUR,shots:[]};
// my distance along the lap
const Q0=-150,dt=1/240,S0=[Q0];for(let i=1;i<=(DUR+14)/dt;i++)S0.push(S0[i-1]+K.vel(S0[i-1])*dt);const s0=t=>{if(t<0)return Q0+t*K.vel(Q0);const i=Math.min(S0.length-2,Math.floor(t/dt));return lerp(S0[i],S0[i+1],t/dt-i)};
export const FIN=S0.findIndex(q=>q>=M)*dt;
export const PT=[1.7,4.6,7.3,9.6,12.3,13.9,17.0,20.0,22.6,25.4,28.6,31.4,34.6,37.9,41.4,45.6];const LV=['ha','sa','wi','al','sa','as','ha','me','fe','vc','wi','mc','as','me','fe','al'];const SD=[-1,1,1,-1,1,-1,1,1,-1,1,-1,1,-1,1,-1,-1];
const smooth=(n,k)=>{const a=[];for(let i=0;i<M;i++){let v=0,w=0;for(let j=-n*2;j<=n*2;j+=2){const e=Math.exp(-j*j/(2*n*n/2));v+=K.kv(i+j)*e;w+=e}a.push(v/w*k)}return a};const ka=smooth(12,1),kb=smooth(55,1);const ln=q=>{const m=((q%M)+M)%M,i=Math.floor(m),f=m-i,j=(i+1)%M;const v=a=>lerp(a[i],a[j],f);return clamp(3.0*Math.tanh(70*v(ka))-3.2*Math.tanh(60*v(kb)),-3.4,3.4)};
const bump=(u,w=1.05)=>Math.exp(-((u/w)**4));
const mylat=t=>{let a=ln(s0(t)),w=0,b=0;PT.forEach((p,i)=>{const k=bump(t-p,1.15);b+=k*SD[i]*1.75;w=Math.max(w,k)});return a*(1-.75*w)+b};
const rv=PT.map((p,i)=>({p,sd:SD[i],lv:LV[i]}));const rpos=(o,t)=>{const u=o.p-t;const tau=u>0?u*.155:u*.19;const q=s0(t+tau);const k=bump(u,1.4);return [q,ln(q)*(1-.75*k)-o.sd*1.75*k]};
// cars
const me=C.make('rb',{own:true});me.rotation.order='YXZ';s.add(me);const helm=new T.Mesh(new T.SphereGeometry(.137,24,16),new T.MeshStandardMaterial({color:'#ffc50a',roughness:.2}));helm.scale.set(1,1.02,1.15);helm.position.set(0,.74,.10);me.add(helm);
const pool={};const cars=rv.map(o=>{const c=C.make(o.lv);c.rotation.order='YXZ';c.visible=false;s.add(c);return c});
const place=(c,q,lat,dl,t,sp)=>{const p=K.pt(q,lat,0),h=K.head(q),sl=K.slope(q);c.position.set(...p);c.rotation.set(-Math.atan(sl)+.0015*sin(t*41+q),h+Math.atan2(dl,Math.max(12,sp)),clamp(-K.kv(q)*sp*sp*.0009,-.03,.03)+.002*sin(t*37+lat*9));const roll=-q/.36;c.wh.forEach((w,i)=>{w.rotation.y=i<2?clamp(K.kv(q+2)*3.6*1.6+dl*.01,-.35,.35):0;w.children[0].rotation.set(0,0,pi/2);w.children[0].rotateY(roll)})};
// ---- wheel and hands
const SW=new T.Group();SW.position.set(0,.590,.61);SW.rotation.x=.52;me.add(SW);const st=new T.Group();SW.add(st);{const c=(x,y,w,h,d,col,m)=>{const e=new T.Mesh(new E.RoundedBoxGeometry(w,h,d,3,Math.min(w,h,d)*.42),new T.MeshStandardMaterial({color:col,roughness:.5,...m}));e.position.set(x,y,0);st.add(e);return e};c(0,0,.23,.135,.03,'#101114');for(const q of[1,-1]){const h=c(q*.128,-.005,.034,.13,.04,'#1c1d20');h.rotation.z=q*-.12;
  // gloves
  const f=new T.Group();f.position.set(q*.132,-.005,-.012);st.add(f);const G='#0d1633',Y='#ffc50a';const bx=(x,y,z,w,h,d,col)=>{const e=new T.Mesh(new E.RoundedBoxGeometry(w,h,d,3,Math.min(w,h,d)*.45),new T.MeshStandardMaterial({color:col,roughness:.8}));e.position.set(x,y,z);e.castShadow=true;f.add(e);return e};bx(q*.012,-.005,-.030,.062,.090,.045,G);for(let i=0;i<4;i++)bx(q*.006,.030-i*.023,.026,.058,.021,.032,i==1?Y:G);const th=bx(-q*.022,.030,-.034,.050,.022,.024,G);th.rotation.z=q*.5;bx(q*.028,-.055,-.072,.066,.066,.075,Y).rotation.x=.5;const ar=new T.Mesh(new T.CapsuleGeometry(.043,.30,6,14),new T.MeshStandardMaterial({color:'#0d1430',roughness:.85}));ar.position.set(q*.060,-.135,-.225);ar.rotation.set(1.05,0,q*-.18);f.add(ar)}
 let k=0;for(const[x,y,cl]of[[-.085,.045,'#e0203a'],[.085,.045,'#22b04a'],[-.085,.012,'#ffd23a'],[.085,.012,'#2a7ae0'],[-.085,-.045,'#ff8a1a'],[.085,-.045,'#e8ecf0']]){const e=new T.Mesh(new T.CylinderGeometry(.0085,.0085,.012,14).rotateX(pi/2),new T.MeshStandardMaterial({color:cl,emissive:cl,emissiveIntensity:.35,roughness:.4}));e.position.set(x,y,-.02);st.add(e)}for(const x of[-.045,0,.045]){const e=new T.Mesh(new T.CylinderGeometry(.013,.013,.014,18).rotateX(pi/2),new T.MeshStandardMaterial({color:'#2c2e34',roughness:.4,metalness:.4}));e.position.set(x,-.045,-.02);st.add(e)}}
const scr=paint(512,288,()=>{});const sq=new T.Mesh(new T.PlaneGeometry(.125,.070),new T.MeshBasicMaterial({map:scr,color:new T.Color(1.25,1.25,1.25)}));sq.rotation.y=pi;sq.position.set(0,.022,-.0165);st.add(sq);
export const vels=t=>(s0(t+.02)-s0(t-.02))/.04;const BL=K.D.v;const gearOf=v=>v<30?2:v<38?3:v<47?4:v<56?5:v<65?6:v<74?7:8;
const CT=PT.map(p=>p-Math.min(1,4.6/(.155*vels(p-.5))));const posAt=t=>17-CT.filter(p=>t>=p).length;
const CK=(t)=>t<2.7?0:t<3.75?ez((t-2.7)/1.05):t<FIN+.55?1:1-ez((t-FIN-.55)/1.1);
seed(3);const drops=[...Array(58)].map(()=>({x:R(),y:R(),r:4+R()**3*17,ph:R(),sp:.25+R()*.9}));
const tmp=document.createElement('canvas');tmp.width=W/4;tmp.height=H/4;const tg=tmp.getContext('2d');
const txt=(a,x,y,p,c,f='Bangers',lw=.16,al='center')=>{g.save();if(al!='center'){g.font=`${f=='Bangers'?400:f=='Baloo'?800:700} ${p}px ${f}`;x+=g.measureText(a).width/2*(al=='left'?1:-1)}outline(a,x,y,p,c,f,lw,'#0a0d14');g.restore()};
window.frame=(t,q=.93)=>{const sd=s0(t),sp=vels(t),lat=mylat(t),dl=(mylat(t+.04)-mylat(t-.04))/.08;const k=CK(t),ins=k>.985;
 E.mood('w',WET);P.ss=ins?17:20;P.ao=.22;if(t>PT[15]){const c=ez((t-PT[15])/3);P.hk=lerp(.0040,.0024,c);P.ex=lerp(.70,.84,c)}
 place(me,sd,lat,dl,t,sp);helm.visible=!ins;const pos=posAt(t);
 st.rotation.z=clamp(K.kv(sd+3)*17+dl*.06,-1.15,1.15)*-1+.02*sin(t*23);
 scr.redraw((x,w,h)=>{x.fillStyle='#04060a';x.fillRect(0,0,w,h);const rv=((sp-26)%9.5)/9.5;for(let i=0;i<12;i++){x.fillStyle=i/12<clamp(rv<0?0:rv)?(i<5?'#28e05a':i<9?'#ff2a3a':'#4a7aff'):'#1a1e26';x.beginPath();x.arc(28+i*41,22,13,0,7);x.fill()}x.textAlign='center';x.textBaseline='middle';x.fillStyle='#fff';x.font='800 170px Baloo';x.fillText(gearOf(sp),256,170);x.font='800 66px Baloo';x.fillStyle='#ffd23a';x.fillText('P'+pos,92,120);x.fillStyle='#8ff0ff';x.fillText(Math.round(sp*3.6),420,120);x.font='800 34px Baloo';x.fillStyle='#8a94a0';x.fillText('POS',92,196);x.fillText('KM/H',420,196)});
 cars.forEach((c,i)=>{const[qq,la]=rpos(rv[i],t);const d=qq-sd;c.visible=d<175&&d>(k<.98?-60:-9);if(c.visible){const[,l2]=rpos(rv[i],t+.04);const[q2]=rpos(rv[i],t+.05);place(c,qq,la,(l2-la)/.04,t,(q2-qq)/.05);c.rl.visible=Math.floor(t*8+i)%2==0}});me.rl.visible=Math.floor(t*8)%2==0;
 // camera: behind the car, then through the airbox into the helmet
 me.updateMatrixWorld(true);const brake=clamp(-(vels(t+.12)-vels(t-.12))/.24/50,-.4,1);const vib=(ins?.0018:.012)*Math.min(1,sp/60);const vx=vib*sin(t*97)+vib*.7*sin(t*61+1),vy=vib*sin(t*113+2)+vib*sin(t*47);
 const back=V(.75*sin(t*.5)+.35,1.62,-6.1),mid=V(0,1.75,-1.2),eye=V(.045+vx,.805+vy-.012*brake,.20+.03*brake);let cp;const out=t>FIN;
 if(!out)cp=k<.5?back.clone().lerp(mid,ez(k*2)):mid.clone().lerp(eye,ez(k*2-1));else{const e=1-k;cp=eye.clone().lerp(V(0,2.6,-3.2),ez(e*1.4)).lerp(V(1.6,2.5,-8.2),ez(e*1.6-.6))}
 if(!ins){cp.x+=vx;cp.y+=vy}const wp=cp.applyMatrix4(me.matrixWorld);const la=lerp(16,11+sp*.22,k);const tl=lerp(.7,1,k);const aim=V(...K.pt(sd+la,lat*(1-.55*k)+ln(sd+la)*.4*k,lerp(.6,.88,k)));if(ins)aim.lerp(wp.clone().add(V(sin(me.rotation.y),K.slope(sd),cos(me.rotation.y)).multiplyScalar(la)),.72);if(out)aim.lerp(V(0,1.35,5).applyMatrix4(me.matrixWorld),.85*(1-k));
 const roll=clamp(K.kv(sd)*sp*sp*.0011,-.05,.05);E.look(wp.toArray(),aim.toArray(),lerp(50+3*sin(t*2),64,k),roll*k);cam.near=ins?.05:.15;cam.updateProjectionMatrix();
 // spray behind every car
 const L=[];const sprayOf=(f,now,id,n,al,own)=>{for(let i=0;i<n;i++){const tau=((i+((t*30/ (own?1:1))%1))/n)*1.5+.02;const kk=Math.floor(t*n/1.5-i);const tt=t-tau;const[q1,l1]=f(tt);const h1=Math.abs(sin(kk*127.1+id*31.7))*43758.5%1,h2=Math.abs(sin(kk*269.5+id*11.3))*24634.6%1,h3=Math.abs(sin(kk*71.7+id*5.1))*9234.7%1;const s1=(h1<.5?-1:1)*(.62+.3*h3)+(h2-.5)*tau*1.6;const p=K.pt(q1-1.9,l1+s1,.25+.35*h2+tau*(1.35+.9*h3)-tau*tau*.32);const d=Math.hypot(p[0]-wp.x,p[1]-wp.y,p[2]-wp.z);const v=clamp((now-25)/45);L.push({p,d,s:.55+tau*3.0+h2*.5,a:al*v*Math.max(0,1-tau/1.5)**1.2*clamp((d-1.2)/3.5),r:h3*6})}};
 cars.forEach((c,i)=>{const[qq]=rpos(rv[i],t);const d=qq-sd;if(d>-8&&d<150)sprayOf(tt=>rpos(rv[i],tt),sp,i,d<60?64:26,.62)});if(!ins)sprayOf(tt=>[s0(tt),mylat(tt)],sp,99,70,.30);K.spray(L);
 const hh=K.head(sd);K.rain(t,[sin(hh)*sp,0,cos(hh)*sp]);K.GU.TT.value=t;K.GU.mb.value=sp/30;
 s.updateMatrixWorld(true);sunFix();K.reflect(sd+(ins?14:3),[K.RAIN,SW,...(ins?[me]:[])]);const c=V(...K.pt(sd+(ins?9:2),0,0));E.draw(t,c);
 // drops on the visor
 if(k>.9){tg.save();tg.translate(tmp.width,tmp.height);tg.rotate(pi);tg.drawImage(g.canvas,0,0,tmp.width,tmp.height);tg.restore();const a=clamp((k-.9)*10);for(const d of drops){const life=((t*d.sp*.5+d.ph)%1),kk=Math.floor(t*d.sp*.5+d.ph);const x=((d.x+kk*.377)%1)*W,cx=(x-W/2)*(1+life*.5)+W/2,y0=((d.y+kk*.619)%1)*H*.80,y=y0-life*life*160*(sp/60),r=d.r*(life<.08?life/.08:1)*(1-Math.max(0,life-.75)*3);if(r<1.5||y<0)continue;g.save();g.globalAlpha=.80*a;g.beginPath();g.ellipse(cx,y,r,r*1.18,0,0,7);g.clip();g.drawImage(tmp,cx/4-r*1.6,(H-y)/4-r*1.6,r*3.2,r*3.2,cx-r*1.3,y-r*1.4,r*2.6,r*2.8);g.restore();g.save();g.globalAlpha=.5*a;g.strokeStyle='rgba(20,28,34,.55)';g.lineWidth=Math.max(1,r*.14);g.beginPath();g.ellipse(cx,y,r,r*1.18,0,.3,2.8);g.stroke();g.fillStyle='rgba(255,255,255,.75)';g.beginPath();g.arc(cx-r*.32,y-r*.42,r*.17,0,7);g.fill();g.restore()}}
 if(location.search.includes('nt=1'))return E.jpg(.95);
 // words
 const G=g.createLinearGradient(0,0,0,430);G.addColorStop(0,'rgba(8,12,20,.50)');G.addColorStop(1,'rgba(8,12,20,0)');g.fillStyle=G;g.fillRect(0,0,W,430);
 txt('POV: What Verstappen',W/2,225,82,'#ffffff','Baloo',.17);txt('saw in Brazil',W/2,312,82,'#ffd23a','Baloo',.17);
 let lp=-9;CT.forEach(p=>{if(t>=p)lp=p});const pop=Math.exp(-(t-lp)*6);const fin=t>FIN+.9;
 if(!fin){g.save();g.translate(160,505);g.scale(1+.45*pop,1+.45*pop);txt('P'+pos,0,0,150,pop>.12?'#3dff7a':pos==1?'#ffd23a':'#ffffff','Bangers',.17);g.restore();txt(Math.round(sp*3.6)+' km/h',62,570,46,'#ffffff','Baloo',.2,'left')}
 else{const a=ez((t-FIN-.9)/.35);g.save();g.globalAlpha=a;txt('Started 17th.',W/2,500,120,'#ffffff','Bangers');if(t>FIN+1.8)txt('Finished 1st.',W/2,640,150,'#ffd23a','Bangers');g.restore();if(t>FIN+2.5)txt('Who is your favourite driver?',W/2,775,62,'#ffffff','Baloo',.18)}
 return E.jpg(q)};
const sunFix=()=>{};window.ready=1;
