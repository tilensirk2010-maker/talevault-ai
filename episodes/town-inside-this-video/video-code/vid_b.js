church.position.set(0,0,-62);bak.position.set(-15.5,0,-26);bak.rotation.y=PI/2;
// ground, hills, more houses far out
{const g0=new T.Mesh(new T.CircleGeometry(900,60).rotateX(-PI/2),new T.MeshStandardMaterial({color:'#6fae4a',roughness:1}));g0.position.y=-.3;g0.receiveShadow=true;s.add(g0);
const k=new Bld();E.seed(4);for(let i=0;i<34;i++){const a=i/34*6.28,d=rr(330,430);k.ball(rr(60,110),pick(['#5f9e44','#70b04c','#549040','#7aba58']),cos(a)*d,-30,sin(a)*d,.55)}s.add(k.mesh());b.a=[];for(let i=0;i<46;i++){const a=R()*6.28,d=rr(98,190),x=cos(a)*d,z=sin(a)*d;if(abs(x)<12)continue;house(x,z,-a-PI/2)}for(let i=0;i<70;i++){const a=R()*6.28,d=rr(92,240);if(abs(cos(a)*d)<12)continue;tree(cos(a)*d,sin(a)*d,rr(1,1.8))}b.at();s.add(b.mesh())}
// ============ THE BAR IN THE SKY: rail from left to right, red where we have been, the ball is now
const RAD=150,RY=78,RZ=-170;const sky_=new T.Group();s.add(sky_);
const arc=u=>{const a=lerp(-1,1,u);return V(a*RAD,RY+26*(1-a*a),RZ+34*a*a)};
const pathG=(a,b_,r)=>new T.TubeGeometry(new T.CatmullRomCurve3([...Array(25)].map((_,i)=>arc(lerp(a,b_,i/24)))),90,r,14);
const rail=new T.Mesh(pathG(0,1,2.6),new T.MeshStandardMaterial({color:'#f4f4fa',roughness:.5,transparent:true,opacity:.72}));sky_.add(rail);
const redM=new T.MeshStandardMaterial({color:'#ff1f2a',emissive:'#ff1020',emissiveIntensity:.85,roughness:.35});const red_=new T.Mesh(pathG(0,.5,3.2),redM);sky_.add(red_);let lastU=-1;
const ball=new T.Mesh(new T.SphereGeometry(13,48,32),redM);sky_.add(ball);const halo=new T.Mesh(new T.PlaneGeometry(1,1),new T.MeshBasicMaterial({transparent:true,depthWrite:false,blending:T.AdditiveBlending,map:paint(256,256,q=>{const c=q.createRadialGradient(128,128,20,128,128,128);c.addColorStop(0,'rgba(255,70,50,.75)');c.addColorStop(.45,'rgba(255,50,40,.22)');c.addColorStop(1,'rgba(255,40,40,0)');q.fillStyle=c;q.fillRect(0,0,256,256)})}));halo.scale.setScalar(78);sky_.add(halo);
const glow=new T.PointLight('#ff4030',0,0,0);s.add(glow);
const setU=u=>{u=clamp(u,.004,1);if(abs(u-lastU)>1e-5){red_.geometry.dispose();red_.geometry=pathG(0,u,3.2);lastU=u}const p=arc(u);ball.position.copy(p);halo.position.copy(p)};
// the whole bar in one picture: squeeze it sideways, keep the ball round
const skyS=(sx,k)=>{sky_.scale.set(sx,k,k);ball.scale.set(k/sx,1,1);halo.scale.set(78*k/sx,78,1)};
const end=new T.Group();sky_.add(end);{const m=new T.MeshBasicMaterial({transparent:true,depthWrite:false,map:paint(256,256,q=>{const c=q.createRadialGradient(128,128,20,128,128,128);c.addColorStop(0,'rgba(8,4,16,1)');c.addColorStop(.5,'rgba(10,6,20,.9)');c.addColorStop(1,'rgba(20,10,40,0)');q.fillStyle=c;q.fillRect(0,0,256,256)})});const e=new T.Mesh(new T.PlaneGeometry(130,150),m);e.position.copy(arc(1)).add(V(20,0,-6));end.add(e)}
// ============ THE PHONE: a ring glued to the camera, we look through it
const phone=new T.Group();cam.add(phone);s.add(cam);{const hole=(w,h,r)=>{const q=new T.Path();const x=-w/2,y=-h/2;q.moveTo(x+r,y);q.lineTo(x+w-r,y);q.quadraticCurveTo(x+w,y,x+w,y+r);q.lineTo(x+w,y+h-r);q.quadraticCurveTo(x+w,y+h,x+w-r,y+h);q.lineTo(x+r,y+h);q.quadraticCurveTo(x,y+h,x,y+h-r);q.lineTo(x,y+r);q.quadraticCurveTo(x,y,x+r,y);return q};
 const S1=new T.Shape(hole(1.13,1.93,.16).getPoints(20));S1.holes.push(hole(1.03,1.83,.11));const fr=new T.Mesh(new T.ExtrudeGeometry(S1,{depth:.05,bevelEnabled:true,bevelSize:.012,bevelThickness:.012,bevelSegments:4}),new T.MeshStandardMaterial({color:'#15151c',roughness:.3,metalness:.5}));phone.add(fr);
 const S2=new T.Shape();S2.moveTo(-6,-9);S2.lineTo(6,-9);S2.lineTo(6,9);S2.lineTo(-6,9);S2.closePath();S2.holes.push(hole(1.1,1.9,.15));const t=paint(1200,1800,(q,w,h)=>{const c=q.createLinearGradient(0,0,0,h);c.addColorStop(0,'#20244a');c.addColorStop(.55,'#34305e');c.addColorStop(.72,'#8a5a3c');c.addColorStop(1,'#5a3626');q.fillStyle=c;q.fillRect(0,0,w,h);E.seed(6);q.filter='blur(14px)';for(let i=0;i<16;i++){q.fillStyle=['rgba(255,200,120,.5)','rgba(255,140,90,.4)','rgba(130,170,255,.4)'][i%3];q.beginPath();q.arc(R()*w,R()*h*.6,18+R()*36,0,7);q.fill()}q.filter='none'});t.wrapS=t.wrapT=T.ClampToEdgeWrapping;const ge=new T.ShapeGeometry(S2,20),uv=ge.attributes.uv,po=ge.attributes.position;for(let i=0;i<uv.count;i++)uv.setXY(i,clamp(po.getX(i)/3.2+.5),clamp(po.getY(i)/4.8+.5));const bg=new T.Mesh(ge,new T.MeshBasicMaterial({map:t}));bg.position.z=-.08;phone.add(bg);
}
const txt=(w,h,bg,lines,W_=900,H_=Math.round(900*h/w),brd)=>{const t=paint(W_,H_,q=>{if(bg){q.fillStyle=bg;q.fillRect(0,0,W_,H_)}q.textAlign='center';for(const [a,y,p,c] of lines){q.font=`700 ${p}px Fredoka`;q.fillStyle=c;q.fillText(a,W_/2,y)}});return new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,roughness:1,transparent:!bg,side:T.DoubleSide}))};
// ============ PEOPLE
const ALL=[];const X=o=>{const c=person(o);s.add(c.g);ALL.push(c);return c};
const MI=X({top:'#ffc82e',leg:'#3a5a9a',hair:'short',hairC:'#7a3a1e',skin:'#f4c8a4',shoe:'#e8483c',scale:.86});
const MAY=X({top:'#8a2a3a',leg:'#3a3a5a',collar:'#fff',hair:'short',hairC:'#9a9aa4',stache:'#9a9aa4',skin:'#f0c39c',scale:1.05});{const k=new T.Mesh(new T.TorusGeometry(.95,.11,10,30,PI),M('#f0b832',{metalness:.4,roughness:.4}));k.rotation.z=PI;k.position.set(0,1.75,.56);k.scale.set(1,1.1,1);MAY.body.add(k);cyl(.34,.34,.12,'#f0b832',0,.68,.6,MAY.body).rotation.x=PI/2}
const CR=[{top:'#4a9ad8',leg:'#5b4630',hairC:'#3a241a'},{top:'#58b06a',skirt:'#3f8a54',leg:'#f0c39c',hair:'long',hairC:'#6a3a22'},{top:'#f08a4a',leg:'#4a5a6a',hat:'straw',hairC:'#8a5a30',beard:'#8a5a30'},{top:'#e87aa8',skirt:'#c85a8a',leg:'#c08a62',hair:'braids',hairC:'#1e1a1e',skin:'#c08a62',scale:.84},{top:'#fff',leg:'#5a6a8a',hat:'baker',stache:'#8a5a30',apron:'#f6e8d0',hairC:'#8a5a30',skin:'#f0c39c'},{top:'#5ab8b0',leg:'#5b4630',hat:'beret',hatC:'#2a2a3a',hairC:'#4a3020',skin:'#e8b48c'}].map(X);
// the man who sunbathes under the wrong sun
const SB=X({top:'#f0c39c',sleeve:'#f0c39c',leg:'#f0c39c',hair:'bald',stache:'#5a3520',skin:'#f0c39c',shoe:'#f0c39c'});box(1.04,.8,1.04,'#3a9ad8',0,-.25,0,SB.lL,.1);box(1.04,.8,1.04,'#3a9ad8',0,-.25,0,SB.lR,.1);const gl=new T.Group();SB.head.add(gl);for(const x of[-.3,.3])box(.5,.34,.12,'#15151c',x,.72,.66,gl,.08);box(.2,.08,.1,'#15151c',0,.78,.66,gl,.03);
const tow=new T.Group();s.add(tow);{const k=new Bld();for(let i=0;i<7;i++)k.box(.72,.12,8.4,i%2?'#fff':'#ff6a5a',-2.16+i*.72,.1,0,0,0,0,.03);k.box(3,.5,1.3,'#ffd23e',0,.45,-3.2,0,0,0,.2);tow.add(k.mesh())}
// ============ SHOTS
const SH=[],sh=(k,f,fn)=>SH.push({k,f,fn});let label=null,shk=0;
const mv=(p,a,b,c,d,f=44)=>look(L3(a,b,ez(p)),L3(c,d,ez(p)),f);const near=(ss=34)=>{P.ss=ss;P.ao=1.4;P.hy=-60},wide=(ss=150,ao=4)=>{P.ss=ss;P.ao=ao;P.hy=-60};
const talk=(c,T_,f='happy')=>c.face(sin(T_*19)>-.2?'talk':f,.7);
const w=(i,n)=>K[i].w[n][1];
const RD={...DAY,top:'#2a7ae0',bot:'#ffd9c0',haze:'#ffe0d0'};
const ph=z=>{phone.visible=true;phone.position.set(0,0,-z)};
// 1: the red ball comes up behind the church, big. people look up
sh(0,0,(t,p,T_)=>{mood('rd',RD);wide(120);setU(.5);sky_.position.set(0,lerp(-34,-12,eo(t/1.6)),70);CR.forEach((c,i)=>{c.at([-4.6,4.4,-1.9,2.0,-6.3,6.4][i],[6,5,-4,-6,-9,-10][i],PI+[-.1,.1,.05,-.05,-.2,.2][i]).idle(T_+i);c.head.rotation.x=-.45;if(i%2==0)c.arm(i?1:-1,2.5,.2)});mv(p,[0,4.6,24],[0,5.6,21],[0,17,-40],[0,21,-40],60)});
// 2: out of the glass: it is a phone
sh(0,.52,(t,p,T_)=>{mood('rd',RD);wide(150);setU(.16+.1*p);skyS(.3,.55);sky_.position.set(0,26,0);end.visible=true;ph(lerp(.9,2.75,eo(t/1.1)));phone.rotation.z=lerp(0,-.05,ez(p));mv(1,[0,40,150],[0,40,150],[0,38,-60],[0,38,-60],62)});
// 3: a man sunbathes under it
sh(1,0,(t,p,T_)=>{mood('rd',RD);near(30);setU(.5);sky_.position.set(24,-38,40);tow.visible=true;tow.position.set(0,0,8);SB.at(0,10.2,0,-1.35);SB.r.rotation.x=0;SB.g.rotation.set(0,0,0);SB.leg(-1,1.5,.1);SB.leg(1,1.5,.1);const a=T_>w(1,4)-.1?eo((T_-w(1,4)+.1)*5):0;SB.arm(-1,lerp(.3,2.1,a),.3);SB.arm(1,.3,.35);gl.position.y=.62*a;gl.rotation.x=-.5*a;SB.face(a>.4?'shock':'happy',.7);SB.head.rotation.x=-.15-.2*a;mv(p,[-2.2,3.2,27],[-1.4,3.4,23.5],[1.2,5.6,0],[1.2,5.2,0],56)});
// 4: Milo points: the whole sky is a bar
sh(2,0,(t,p,T_)=>{mood('rd',RD);wide(120);setU(.07+.02*t);skyS(.235,.5);sky_.position.set(0,18,-20);end.visible=true;MI.at(-.9,7.5,PI+.25).idle(T_);MI.arm(1,2.25+.12*sin(T_*6),.35);MI.head.rotation.x=-.4;MI.head.rotation.y=.5;mv(p,[1.2,4.0,20],[.6,4.2,17.5],[0,15,-40],[0,17,-40],60)});
SH.sort((a,b)=>a.k-b.k||a.f-b.f);SH.forEach(x=>{const l=K[x.k];x.s=(x.k==0&&!x.f?0:l.s-(x.f?0:.08))+x.f*(l.e-l.s)});SH.forEach((x,i)=>x.e=SH[i+1]?.s??K[3].s);
const words=[];TL.L.forEach(l=>{if(l.o=='N')l.w.forEach(([w,t],i)=>words.push({w,t,e:l.w[i+1]?.[1]??l.e+.12}))});words.forEach((w,i)=>{if(words[i+1])w.e=min(w.e,words[i+1].t)});
const gold=/^(town|sun|left)$/i,red=/^(inside|red|ball|video|not|end)$/i;
const objs=[phone,tow,end];
window.INFO={dur:K[3].s,shots:SH.map(x=>[x.k,x.f,+x.s.toFixed(2),+x.e.toFixed(2)])};
window.frame=(T_,q=.93,cap=1)=>{const x=SH.findLast(v=>T_>=v.s)||SH[0];for(const c of ALL){c.g.visible=false;c.g.scale.setScalar(c.o.scale||1);c.body.scale.set(1,1,1)}for(const o of objs)o.visible=false;sky_.position.set(0,0,0);skyS(1,1);gl.position.y=0;gl.rotation.x=0;label=null;shk=0;P.dof=0;
 const t=T_-x.s;x.fn(t,clamp(t/(x.e-x.s)),T_);halo.quaternion.copy(cam.quaternion);if(shk){cam.position.x+=shk*sin(T_*83)}cam.updateMatrixWorld();draw(T_);
 if(cap){const w_=words.find(w=>T_>=w.t-.03&&T_<w.e);if(w_){const a=clamp((T_-w_.t+.03)/.09),sc=.78+.22*a+.08*sin(a*PI);let tx=w_.w.replace(/[.,!?:"]+$/,'');const b=tx.toLowerCase(),rd=red.test(b);if(rd)tx=tx.toUpperCase();g.save();g.translate(W/2,1395);g.scale(sc,sc);outline(tx,0,0,rd?134:120,rd?'#ff4a3d':gold.test(b)?'#ffd23e':'#fff');g.restore()}}
 return E.jpg(q)};
window.ready=1;
