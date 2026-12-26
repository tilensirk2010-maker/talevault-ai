// ==== THE FILM
s.add(car);const S=k=>K[k].s,E=k=>K[k].e,wd=(k,i)=>K[k].w[i][1],DU=TL.dur;const eo=x=>1-(1-clamp(x))**4;
const LV=S('c3')+.75;                                   // the window turns on
const FLS=[[.12,1],[S('a2')+.55,.8],[S('a3')+.25,1],[S('a7')+.5,.7],[S('b5')-.05,1],[S('b7')+.35,.7],[S('c1')+.05,.6],[S('c5')+.2,.5],[DU-2.05,1]];
const FC=[['d1',-1.12],['e0',-.36],['b4',.36],['f0',.98]];  // one flash for every number
const pulse=(q,a)=>q>=0&&q<.9?a*(q<.06?1:q<.12?.25:q<.2?.95:.95*Math.exp(-(q-.2)*6)):0;
let UPX=0;let P=V(0,0,0),Q_=V(0,0,0),FV=46,IN=0,lit=1,fig=0,wave=0,fill=0,torch=null,smokeA=0,door=0,lampL=1,sway=0,showCar=0,TF=.3;
const cam_=(p,l,f)=>{P.set(...p);Q_.set(...l);FV=f};const line4=(z,ry,o=[-1.05,-.38,.88,.28],T_=0)=>{dad.rest().at(o[0],z,ry).idle(T_);mom.rest().at(o[1],z+.12,ry).idle(T_);me.rest().at(o[2],z+.05,ry).idle(T_);sam.rest().at(o[3],z-.05,ry).idle(T_)};
const hold=(a,b,x,y,z,ia,ib_)=>{a.reach(ia,x,y,z);b.reach(ib_,x,y,z)};
const SH=[
[0,(T_,u)=>{ // they walk to the house
  const z=13.4-T_*.95;line4(z,Math.PI,[.95,.35,-.95,-.42]);[dad,mom,me,sam].forEach((p,i)=>p.walk(T_*(i==3?7.4:5.6)+i*1.7,i==3?.5:.42));cam_([.55,1.35,mix(20.2,18.9,u)],[.15,3.5,0],50);torch=[dad,-1]}],
[S('a1')-.14,(T_,u)=>{const t=T_-S('a1');const z=12.2+t*1.05;line4(z,0,[-.98,-.36,.92,.42]);[dad,mom,me,sam].forEach((p,i)=>p.walk(T_*(i==3?7.4:5.6)+i*1.7,i==3?.5:.42));sam.root.visible=false;it.rest().at(.42,z-.05,0).walk(T_*7.4+5,.5);cam_([.0,1.05,19.4+t*.5],[.02,2.35,8],50);fill=.6}],
[S('a2')-.12,(T_,u)=>{line4(13.4,0,[-1.3,-.7,.62,9]);sam.root.visible=false;it.rest().at(.05,13.5,0).idle(T_);hold(me,it,.32,.62,13.5,0,1);it.hd.rotation.x=mix(.30,-.12,ss(.2,1,u));cam_([.05,.95,mix(16.2,15.1,eo(u))],[.05,1.0,13.5],34);fill=.42}],
[S('a3')-.2,(T_,u)=>{showCar=1;smokeA=1;ALL.forEach(p=>p.root.visible=false);const q=T_-S('a3');lampL=q<.7?1:q<.8?.1:q<.95?.8:q<1.1?.05:q<1.2?.5:0;cam_([mix(4.2,3.7,u),.75,mix(19.6,19.0,u)],[.25,1.9,12],52);fill=.5}],
[S('a4')-.12,(T_,u)=>{ // one after the other
  showCar=0;const X=[-1.6,-.55,.42,1.42];dad.rest().at(X[0],13,.55).idle(T_);mom.rest().at(X[1],13.05,.1).idle(T_);sam.rest().at(X[2],13.1,0).idle(T_);me.rest().at(X[3],13,-.25).idle(T_);
  const w_=[wd('a4',0),wd('a4',1),wd('a4',5),wd('a4',7)];let k=0;for(let i=1;i<4;i++)k+=ss(w_[i]-.3,w_[i]+.12,T_);const i=Math.min(2,Math.floor(k)),f=k-i,x=mix(X[i],X[i+1],f),y=mix([1.52,1.42,1.02,1.36][i],[1.52,1.42,1.02,1.36][i+1],f);cam_([x+.1,y+.02,15.75],[x,y-.06,13],38);dad.hd.rotation.y=-.2;me.hd.rotation.x=.1;mom.hd.rotation.y=.35;sam.hd.rotation.x=.1;fill=.55}],
[S('a5')-.12,(T_,u)=>{showCar=0;ALL.forEach(p=>p.root.visible=false);const k=eo(u*1.7);cam_([.35,1.75,20.5],[mix(.2,1.35,k),mix(3.8,4.4,k),0],mix(44,15,k)-u)}],
[S('a6')-.35,(T_,u)=>{ // knock knock
  const t0=S('a6')+.38;let a=0;for(const q of[0,.24,.48]){const d=T_-t0-q;if(d>-.12&&d<.12)a=Math.max(a,1-Math.abs(d)/.12)}dad.rest().at(.55,.95,Math.PI-.12,.7).idle(T_);dad.arms[0].A.rotation.set(-1.25-.10*a,0,-.12);dad.arms[0].e.rotation.x=-.95+.45*a;mom.rest().at(1.6,1.75,Math.PI+.35,.7).idle(T_);me.root.visible=sam.root.visible=false;cam_([-.15,1.95,mix(3.9,3.5,u)],[.85,1.88,.4],44);torch=[mom,1];fill=1.1}],
[S('a7')-.2,(T_,u)=>{dad.rest().at(.45,1.45,Math.PI,.7).idle(T_);mom.rest().at(1.25,1.5,Math.PI,.7).idle(T_);sam.rest().at(1.02,4.3,Math.PI).idle(T_);me.rest().at(.32,4.4,Math.PI).idle(T_);const q=T_-S('a8');door=1.35*ss(.25,1.5,q)+.02*Math.sin(T_*3)*(q>1.5?1:0);if(q>.4){dad.b.rotation.x=-.05;sam.hd.rotation.x=-.12}cam_([.75,1.05,mix(9.0,6.9,ss(0,1,u))],[.78,1.75,0],42);torch=[dad,-1];fill=.7}],
[S('b0')-.2,(T_,u)=>{IN=1;dad.rest().at(-.74,1.2,Math.PI-.2).idle(T_);mom.rest().at(.78,1.05,Math.PI+.25).idle(T_);me.root.visible=sam.root.visible=false;cam_([0,1.95,mix(4.5,3.6,u)],[0,1.0,-1.6],44);sway=.02}],
[S('b1')-.14,(T_,u)=>{IN=1;UPX=1;lampG.children.forEach(c=>{if(c.isMesh)c.visible=false});cam_([.22,mix(2.92,2.72,u),TZ+.001],[.22,0,TZ],72)}],
[S('b2')-.14,(T_,u)=>{IN=1;cam_([mix(.44,.52,u),1.27,mix(TZ+1.12,TZ+1.02,u)],[.62,.90,TZ+.36],30);ALL.forEach(p=>p.root.visible=false);sway=.02}],
[S('b3')-.2,(T_,u)=>{IN=1;const q=T_-S('b3');line4(.55,Math.PI,[-1.0,-.35,.98,.38],T_);sway=.05+.22*ss(0,.5,q);const o=wd('b3',4);lampL=T_<o-.2?1:T_<o-.12?.15:T_<o-.03?.8:0;cam_([.0,1.3,mix(5.6,5.2,u)],[0,1.35,-1.6],46)}],
[S('d0')-.35,(T_,u)=>{IN=1;lampL=0;line4(-.35,0,[-1.12,-.36,.36,.98],T_);dad.hd.rotation.y=.5*Math.sin(T_*1.7);cam_([-1.0,1.5,mix(2.9,2.6,u)],[-1.0,1.52,-1],36);}],
...FC.map(([k,x],i)=>[S(k)-.16,(T_,u)=>{IN=1;lampL=0;line4(-.35,0,[-1.12,-.36,.36,.98],T_);const y=[1.55,1.45,1.38,1.08][i];if(i==3)u=clamp((T_-S('f0')+.16)/1.1);cam_([x*.9,y,mix(2.3,2.1,u)],[x,y,-.4],i==3?33:30)}]),
[S('f0')+1.15,(T_,u)=>{IN=1;lampL=0;line4(-.35,0,[-1.12,-.62,-.16,.26],T_);it.rest().at(1.30,-2.55,-.1).idle(T_);if(T_<S('f1')+.5)cam_([.08,1.4,mix(5.5,5.0,u)],[.08,1.32,-2],45);else{ALL.forEach(p=>p.root.visible=p===it);cam_([1.22,1.12,mix(.2,-.5,u)],[1.30,1.0,-2.55],34)}}],
[S('b5')-.18,(T_,u)=>{ // run
  const t=T_-S('b5');const z=5.6+t*4.6;dad.rest().at(1.15,z-.7,0);mom.rest().at(-.75,z-.1,0);me.rest().at(.2,z+.3,0);sam.rest().at(-.2,z-.25,0);[dad,mom,me,sam].forEach((p,i)=>p.walk(T_*(i==3?15:12)+i*1.9,.85,1));hold(me,sam,.0,.68,z+.02,0,1);door=1.35;cam_([.1+.05*Math.sin(T_*19),.85+.05*Math.sin(T_*23),z+5.4],[.1,1.5,z-3],50);fill=.8}],
[S('b6')-.1,(T_,u)=>{ // the hand
  const t=T_-S('b6');const z=6+t*2.6;const g_=1.0;ALL.forEach(p=>p.root.visible=false);me.rest().at(.34,z,Math.PI*0);sam.rest().at(-.26,z-.12,0);me.walk(T_*11,.7,1);sam.walk(T_*13,.7,1);const hy=.66+.03*Math.sin(T_*22);hold(me,sam,.02,hy,z+.02,0,1);door=1.35;const c=t>S('b7')-S('b6')-.1?1:0;cam_(c?[-.05,.80,z+1.75]:[-.25+.03*Math.sin(T_*17),.85,z+2.3],[.02,hy+.02,z],c?25:32);fill=1.2}],
[S('c0')-.15,(T_,u)=>{ // counting again
  dad.rest().at(-.42,15.2,Math.PI-.3).idle(T_);const q=(T_-S('c0'))*1.6;dad.arms[1].A.rotation.set(-1.28,0,-.10+.22*Math.sin(q*3.1));dad.arms[1].e.rotation.x=-.2;mom.rest().at(.04,13.2,.05).idle(T_);me.rest().at(1.02,13.25,-.1).idle(T_);sam.rest().at(.52,13.2,0).idle(T_);sam.hd.rotation.x=.3;hold(me,sam,.77,.64,13.25,0,1);cam_([.1,1.55,mix(18.7,18.2,u)],[.16,1.95,12],46);door=1.35;fill=.6;lit=0}],
[S('c3')-.2,(T_,u)=>{const k=eo((T_-LV-.12)/.4);const z=13.2;dad.rest().at(-.75,z,Math.PI).idle(T_);mom.rest().at(-.15,z,Math.PI).idle(T_);me.rest().at(.98,z,Math.PI).idle(T_);it.rest().at(.46,z,Math.PI).idle(T_);sam.root.visible=false;hold(me,it,.73,.64,z,1,0);door=1.35;lit=T_<LV?0:T_<LV+.07?.8:T_<LV+.14?.05:T_<LV+.2?.7:T_<LV+.27?.1:1;cam_([.35,1.55,19.4],[mix(.25,.9,k*.5),mix(3.3,3.7,k),0],mix(50,42,k))}],
[S('c4')-.22,(T_,u)=>{ALL.forEach(p=>p.root.visible=false);fig=1;door=1.35;wave=T_>S('c5')-.1?ss(S('c5')-.1,S('c5')+.35,T_):0;const k=eo((T_-S('c4')+.22)/.5);cam_([.35,1.75,20.5],[1.35,mix(4.2,4.33,k),0],mix(24,9.5,k)-1.6*ss(S('c4'),S('c6'),T_))}],
[S('c6')-.16,(T_,u)=>{ // whose hand
  const z=13.4,t=T_-S('c6');ALL.forEach(p=>p.root.visible=false);me.rest().at(.52,z,.05).idle(T_);it.rest().at(-.06,z,0).idle(T_);hold(me,it,.225,.62,z+.03,0,1);door=1.35;fig=0;const k=ss(1.15,2.15,t);const e=DU-2.05;it.hd.rotation.x=mix(.42,-.10,ss(1.7,2.5,t));it.hd.rotation.y=mix(.9,.0,ss(1.7,2.5,t));me.b.rotation.z=0;
  const n=ss(e+.1,DU,T_);cam_([mix(.24,.0,k),mix(.72,1.0,k),mix(z+1.7,z+1.95,k)-n*.55],[mix(.2,-.06,k),mix(.62,1.06,k),z],mix(26,27,k));it.eyes.visible=T_>e+.02;fill=mix(1.3,1.0,k)*(T_>e+.7?.25:1);lit=T_>e+.7?0:1}]];
SH.sort((a,b)=>a[0]-b[0]);
const col=(l,c,i)=>{l.color.set(c);l.intensity=i};for(const k in meshes)meshes[k].material=M2[k];ground.material=gmat;U.wet.value=1;skyM.uniforms.mode.value=3;s.environment=env[3];s.environmentIntensity=.85;
key.castShadow=true;sp.visible=true;col(rim,'#a9c6ee',1);hemi.color.set('#7f9cc0');hemi.groundColor.set('#1c1a18');
const fillL=new T.DirectionalLight(0x8fb0d0,0);s.add(fillL,fillL.target);const tL=new T.SpotLight(0xfff0d0,0,22,.34,.55,1.1);s.add(tL,tL.target);const tB=new T.Mesh(ball(.03),new T.MeshBasicMaterial({color:'#ffffff'}));tB.material.color.setScalar(3);s.add(tB);
const samDraw=(x,ox,oy,k,wv,T_)=>{x.save();x.translate(ox,oy);x.scale(k,k);x.beginPath();x.moveTo(-88,400);x.bezierCurveTo(-84,190,-66,150,-40,120);x.bezierCurveTo(-78,70,-64,-22,0,-52);x.bezierCurveTo(64,-22,78,70,40,120);x.bezierCurveTo(66,150,84,190,88,400);x.fill();if(wv>0){const a=(-.15+.34*Math.sin(T_*6.2))*wv;x.lineCap='round';x.lineWidth=34;x.beginPath();x.moveTo(58,190);x.lineTo(112,150-40*wv);x.stroke();x.translate(112,150-40*wv);x.rotate(a);x.beginPath();x.moveTo(0,0);x.lineTo(6,-74);x.stroke();x.beginPath();x.ellipse(7,-104,17,20,0,0,7);x.fill();x.lineWidth=8.5;for(const [q,l] of[[-.62,40],[-.24,52],[.06,55],[.36,49],[1.05,32]]){x.beginPath();x.moveTo(7,-106);x.lineTo(7+Math.sin(q)*l,-106-Math.cos(q)*l);x.stroke()}}x.restore()};
const drawSam=T_=>{const x=figC.getContext('2d');x.clearRect(0,0,400,560);x.filter='blur(3px)';x.fillStyle=x.strokeStyle='#050302';samDraw(x,165,250,1.0,wave,T_);x.filter='none';
 x.globalCompositeOperation='source-atop';const q=x.createLinearGradient(100,0,290,0);q.addColorStop(0,'rgba(200,120,20,.35)');q.addColorStop(.28,'rgba(200,120,10,.16)');q.addColorStop(.7,'rgba(200,120,10,.12)');q.addColorStop(1,'rgba(160,90,10,.10)');x.fillStyle=q;x.fillRect(0,0,400,560);x.fillStyle='#030202';x.filter='blur(4px)';x.beginPath();x.ellipse(165,308,40,50,0,0,7);x.fill();x.filter='none';x.globalCompositeOperation='source-over';figT.needsUpdate=true};
const figMesh=new T.Mesh(new T.PlaneGeometry(W.WIN.w,W.WIN.h),figM);figMesh.position.set(W.WIN.x,W.WIN.y,.02);s.add(figMesh);room.position.z=.012;drawCk(false);
let SC=s;const D_=new T.Vector3();
function setL(L,T_,st){const f=st.fl;U.fl.value=f;SC=IN?sI:s;const u=fin.uniforms;u.flat_.value=0;u.aoA.value=1;u.fogA.value=1;u.grade.value=1;u.ca.value=.0035;const M_=IN?sI:s;ALL.forEach(p=>{if(p.root.parent!==M_)M_.add(p.root)});
 if(IN){U.rain.value=0;U.wet.value=0;U.pud.value=0;const l=lampL*(1-.05*(Math.sin(T_*31)*Math.sin(T_*7.3)>.5?1:0));lampG.rotation.z=sway*Math.sin(T_*3.1);lampG.rotation.x=sway*.5*Math.sin(T_*2.3+1);lS.intensity=4.2*l;lP.intensity=3.2*l;bulbM.color.setScalar(.02+l*9);bulbM.color.g*=.72;bulbM.color.b*=.4;lF.intensity=.10+f*7;hI.intensity=.10+f*.5;sI.environmentIntensity=.10+f*.55+.05*l;u.ex.value=1.7;u.bl.value=.28;fogM.uniforms.den.value=.05;fogM.uniforms.lit.value=0;fogM.uniforms.base.value=.25+l*.5;
  flow(steamG,T_,.62,TYY+.10,TZ+.40,.42,.32,.06,.26,.30*l+.02);return}
 U.wet.value=1;U.pud.value=1;U.rain.value=1;rainM.uniforms.ra.value=.11;rainM.uniforms.cp.value.copy(cam.position);col(key,'#8fb0d8',.72+f*4.5);hemi.intensity=.26+f*.35;rim.intensity=1.1+f*2;
 room.material=lit>.02?roomM:darkR;roomM.color.setScalar(lit*1.35);wl.intensity=lit*1.5;sp.intensity=lit*42;figMesh.visible=!!fig&&lit>.02;if(fig)drawSam(T_);swing.rotation.x=.16*Math.sin(T_*1.7);
 doorG.visible=true;leaf.rotation.y=door;car.visible=!!showCar;lampM.color.setScalar(.05+lampL*9);carL.intensity=showCar?lampL*60:0;smokeG.visible=smokeA>0;if(smokeA)flow(smokeG,T_,1.2,1.05,13.2,2.4,.33,.4,2.0,.34,-.5);
 fillL.position.copy(cam.position).add(V(-2.2,2.4,.5));fillL.target.position.copy(Q_);fillL.intensity=fill*(.55+f*1.6);
 if(torch){const [p,sd_]=torch;p.root.updateMatrixWorld(true);const a=p.arms[sd_<0?0:1];a.A.rotation.x=-.75;a.e.rotation.x=-.75;p.root.updateMatrixWorld(true);a.h.getWorldPosition(D_);tB.position.copy(D_);const d=V(0,-.02,1).applyQuaternion(p.root.getWorldQuaternion(new T.Quaternion())).normalize();tB.position.addScaledVector(d,.1);tL.position.copy(tB.position);tL.target.position.copy(tB.position).addScaledVector(d,6).add(V(.3*Math.sin(T_*1.1),.35+.2*Math.sin(T_*.8),0));tL.intensity=26}else tL.intensity=0;tB.visible=!!torch;
 u.ex.value=1.95;u.bl.value=.3;fogM.uniforms.den.value=.05;fogM.uniforms.lit.value=lit;fogM.uniforms.base.value=.62}
/*RENDER*/
// ==== WORDS : old book letters, low in the picture
const F_='SE';const RED='#ff3b30',who={me:'#f4efe4',dad:'#a9d0ff',mom:'#ffc3c9',sam:'#ffd75e'};
const put_=(t,x,y,px,c,a=1)=>{g.globalAlpha=a;g.font=px+'px '+F_;g.textAlign='center';g.lineJoin='round';g.strokeStyle='rgba(0,0,0,.9)';g.lineWidth=px*.13;g.shadowColor='rgba(0,0,0,.95)';g.shadowBlur=26;g.strokeText(t,x,y);g.shadowBlur=0;g.fillStyle=c;g.fillText(t,x,y);g.globalAlpha=1};
const BIG={d1:'One.',e0:'Two.',b4:'Three.',f0:'Four.',f1:'Five.',c1:'Four.'};
function words(T_){const l=TL.L.findLast(q=>T_>=q.s-.05);if(!l)return;const last=l.k=='c6';if(T_>l.e+(last?.5:.42))return;const out=1-ss(l.e+(last?.35:.25),l.e+(last?.5:.42),T_);
 if(BIG[l.k]){const k=eo((T_-l.s+.05)/.18),r_=l.k=='f1';put_(BIG[l.k],540+(r_?5*Math.sin(T_*61):0),1420,mix(230,r_?250:180,k),r_?RED:who[l.who]||'#fff',k*out);return}
 const px=92;g.font=px+'px '+F_;const R_=[[]];let W_=0;for(const [q,t] of l.w){const m=g.measureText(q+' ').width;if(W_+m>900){R_.push([]);W_=0}R_.at(-1).push([q,t,m]);W_+=m}
 R_.forEach((row,i)=>{const tw=row.reduce((a,b)=>a+b[2],0)-g.measureText(' ').width;let x=540-tw/2;for(const [q,t,m] of row){g.font=px+'px '+F_;const sw=g.measureText(q).width,k=clamp((T_-t+.05)/.1);if(k>0)put_(q,x+sw/2,1420+i*px*1.12+(1-k)*10,px,/problem|Five|hot|Sam|hand|waving|out\./.test(q)&&l.who=='me'&&l.k!='a4'&&l.k!='b6'?'#ffcf5a':who[l.who],k*out);x+=m}})}
window.INFO={dur:DU,shots:SH.map(([t],i)=>[String(i),0,t,SH[i+1]?.[0]??DU])};
window.frame=(T_,q=.94,cap=1)=>{let fl=0;for(const [t,a] of FLS)fl+=pulse(T_-t,a);for(const [k] of FC)fl+=pulse(T_-S(k)+.02,1.1);fl+=pulse(T_-S('f1')+.05,1.3)+pulse(T_-S('f1')-.55,.8);
 const i=SH.findLastIndex(q=>T_>=q[0]-1e-4),sh=SH[i],e=SH[i+1]?.[0]??DU;IN=0;UPX=0;lampG.children.forEach(c=>{if(c.isMesh)c.visible=true});lit=1;fig=0;wave=0;fill=.3;torch=null;smokeA=0;door=0;lampL=1;sway=0;showCar=0;ALL.forEach(p=>{p.rest();p.b.scale.setScalar(p.k);p.root.visible=false});it.root.visible=false;
 sh[1](T_,clamp((T_-sh[0])/(e-sh[0])));const n=FV/46;P.x+=(.02*Math.sin(T_*1.9)+.012*Math.sin(T_*3.1))*n;P.y+=.016*Math.sin(T_*2.6+1)*n;cam.position.copy(P);cam.up.set(UPX?1:0,UPX?0:1,0);cam.lookAt(Q_.clone().add(V((.03*Math.sin(T_*1.3)+.015*Math.sin(T_*2.9))*n,.03*Math.sin(T_*1.7+2)*n,0)));cam.fov=FV;cam.updateProjectionMatrix();cam.updateMatrixWorld();
 render(6,T_,{fl});g.drawImage(r.domElement,0,0);const b=T_>DU-.28?1:0;if(b){g.fillStyle='#000';g.fillRect(0,0,w,h)}
 if(cap){const v=g.createLinearGradient(0,1150,0,1920);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.5)');g.fillStyle=v;g.fillRect(0,1150,w,770);words(T_)}return c2.toDataURL('image/jpeg',q)};
window.ready=1;
