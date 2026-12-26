// ==== words
const COL={Leo:'#f3ecdc',Ana:'#ffd98a',Tomas:'#b9d3ee',Them:'#ff4a3d'};
const put=(t,x,y,px,c,a=1,sp=0)=>{g.globalAlpha=a;g.font=px+'px SE';g.textAlign='center';g.letterSpacing=sp+'px';g.lineJoin='round';g.shadowColor='rgba(0,0,0,.95)';g.shadowBlur=18;g.strokeStyle='rgba(0,0,0,.85)';g.lineWidth=px*.12;g.strokeText(t,x,y);g.shadowBlur=0;g.fillStyle=c;g.fillText(t,x,y);g.globalAlpha=1;g.letterSpacing='0px'};
function words(t){for(const l of TL.L){if(t<l.s-.06||t>l.e+.5)continue;const pp=l.p.findLast(q=>t>=q[0]-.06);if(!pp)continue;const nx=l.p[l.p.indexOf(pp)+1],end=nx?nx[0]-.07:pp[1]+.4;if(t>end+.12)continue;const a=clamp((t-pp[0]+.06)/.12)*(1-clamp((t-end)/.12));
  if(l.who=='Them'){const k=eo((t-pp[0]+.05)/.5);put(pp[2].replace('.',''),960+2.5*Math.sin(t*47),900,mix(150,128,k),COL.Them,a,4);return}
  const px=62;g.font=px+'px SE';const W_=pp[2].split(' '),R=[''];const full=g.measureText(pp[2]).width,mx=full>1300?Math.max(full/2+120,700):1400;for(const q of W_){const n=(R.at(-1)+' '+q).trim();if(g.measureText(n).width>mx&&R.at(-1))R.push(q);else R[R.length-1]=n}R.forEach((q,i)=>put(q,960,972-(R.length-1-i)*px*1.12+(R.length>1?20:0),px,COL[l.who],a));return}}
window.INFO={dur:DU,shots:SH.map(([t],i)=>[String(i),0,t,SH[i+1]?.[0]??DU])};

window.frame=(t,q=.93)=>{const i=Math.max(0,SH.findLastIndex(a=>t>=a[0]-1e-4)),S_=SH[i],e=SH[i+1]?.[0]??DU;
 // everything back to its place
 L_=[];BLACK=0;FLASH=0;RM=null;DUST=0;SWAY=1;FA=0;FO=null;EX=1;red=0;TITLE=0;EYES=0;SKIP=0;SHAKE=0;ALL.forEach(a=>{a.root.visible=false;a.root.rotation.set(0,0,0)});crowd.forEach(m=>m.count=0);car.visible=false;watch.visible=false;X.photo.visible=false;X.photo.on=0;CL=1;X.key.visible=true;X.RD.rotation.y=0;X.cdoor.rotation.y=0;X.FING.visible=false;X.candle.f.visible=true;levA(.18);X.spin(.35+t*.05);X.BLAMP.forEach(b=>b.on(0));
 TT=t;S_[1](t,clamp((t-S_[0])/(e-S_[0])));
 X.carOn(CL);if(SC===B&&RM)X.BLAMP.forEach((b,j)=>b.on(Math.min(1,RM.pt[j][3]/4.5)));
 const n=SWAY*FV/46,kd=SC===K?.12:1;P.x+=((.022*Math.sin(t*1.1)+.010*Math.sin(t*2.7))*n)*kd;P.y+=.016*Math.sin(t*1.5+1)*n*kd;Q.x+=.025*Math.sin(t*.9+2)*n*kd;Q.y+=(.02*Math.sin(t*1.3)+.008*Math.sin(t*3.3))*n*kd;if(SHAKE){P.x+=SHAKE*Math.sin(t*71);P.y+=SHAKE*Math.sin(t*63+1)}
 cam.position.copy(P);cam.up.set(0,1,0);cam.lookAt(Q);cam.fov=FV;cam.near=SC===K?.02:.08;cam.updateProjectionMatrix();cam.updateMatrixWorld();U.T.value=20+t;U.wet.value=1;U.kind.value=SC===D?1:0;
 if(!SKIP&&BLACK<1){lights(t);fin.uniforms.fa.value=FA;fin.uniforms.fo.value=FO??P.distanceTo(Q);const out=SC===s||SC===D;fin.uniforms.bl.value=out?.30:.24;
  if(SC===D&&!D.userData.skyC){D.userData.skyC=1;const c=D.userData.sky.clone();D.add(c);D.userData.sk=c}if(SC===D)D.userData.sk.position.copy(P);
  if(out){if(dust.parent!==SC)SC.add(dust);dust.visible=true;const m=MOOD[MO];dustU.cp.value.copy(P);dustU.c.value.setRGB(...(MO=='eve'?[.9,.55,.28]:MO=='dawn'?[1,.8,.5]:MO=='grey'?[.35,.36,.38]:[.10,.095,.085]))}else dust.visible=false;
  render(SC,out);g.drawImage(r.domElement,0,0)}else{g.fillStyle='#000';g.fillRect(0,0,w,h)}
 if(BLACK>0&&BLACK<1){g.fillStyle=`rgba(0,0,0,${BLACK})`;g.fillRect(0,0,w,h)}if(FLASH>0){g.fillStyle=`rgba(255,244,224,${FLASH*.96})`;g.fillRect(0,0,w,h)}
 if(EYES>0){for(const k of[-1,1]){const x=960+k*47,y=470,R=g.createRadialGradient(x,y,1,x,y,34);R.addColorStop(0,`rgba(255,255,250,${EYES})`);R.addColorStop(.25,`rgba(235,240,245,${EYES*.95})`);R.addColorStop(.4,`rgba(120,130,150,${EYES*.25})`);R.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=R;g.fillRect(x-40,y-40,80,80)}}
 if(TITLE>0){g.fillStyle=`rgba(0,0,0,${.38*TITLE})`;g.fillRect(0,0,w,h);put('Who Turns On',960,500,168,'#f6e6c4',TITLE,6);put('The Lights?',960,690,168,'#ffb14e',TITLE,6)}
 if(t>N(98)+1.0){const a=clamp((t-N(98)-1.0)/.4)*(1-clamp((t-DU+.35)/.3));put('Tale Vault',960,570,96,'#d9cfb8',a,8)}
 const v=g.createLinearGradient(0,760,0,1080);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.42)');g.fillStyle=v;g.fillRect(0,760,w,320);words(t);if(t<.35){g.fillStyle=`rgba(0,0,0,${1-t/.35})`;g.fillRect(0,0,w,h)}return c2.toDataURL('image/jpeg',q)};
window.ready=1;
