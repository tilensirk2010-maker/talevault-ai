SH.sort((a,b)=>a[0]-b[0]);
const COL={Mara:'#f6efdf',Ivo:'#ffd08a',Timo:'#a9dcff',Bruno:'#ffc6a0',Adele:'#ffe58a',Lena:'#c9f0b8',Man:'#ff5a4a'};
const put=(t,x,y,px,c,a=1,sp=0)=>{g.globalAlpha=a;g.font=px+'px SE';g.textAlign='center';g.letterSpacing=sp+'px';g.lineJoin='round';g.shadowColor='rgba(0,0,0,.95)';g.shadowBlur=18;g.strokeStyle='rgba(0,0,0,.85)';g.lineWidth=px*.12;g.strokeText(t,x,y);g.shadowBlur=0;g.fillStyle=c;g.fillText(t,x,y);g.globalAlpha=1;g.letterSpacing='0px'};
function words(t){for(const l of TL.L){if(t<l.s-.06||t>l.e+.5)continue;const p=l.p.findLast(q=>t>=q[0]-.06);if(!p)continue;const nx=l.p[l.p.indexOf(p)+1],end=nx?nx[0]-.07:p[1]+.4;if(t>end+.12)continue;const a=clamp((t-p[0]+.06)/.12)*(1-clamp((t-end)/.12));
  const px=l.who=='Man'?74:62;g.font=px+'px SE';const W_=p[2].split(' '),R=[''];const full=g.measureText(p[2]).width,mx=full>1300?Math.max(full/2+120,700):1400;for(const q of W_){const n=(R.at(-1)+' '+q).trim();if(g.measureText(n).width>mx&&R.at(-1))R.push(q);else R[R.length-1]=n}R.forEach((q,i)=>put(q,960,972-(R.length-1-i)*px*1.12+(R.length>1?20:0),px,COL[l.who],a,l.who=='Man'?3:0));return}}
window.INFO={dur:DU,shots:SH.map(([t],i)=>[String(i),0,t,SH[i+1]?.[0]??DU])};
const draw=(t)=>{const n=SWAY*FV/46;P.x+=(.020*Math.sin(t*1.1)+.009*Math.sin(t*2.7))*n;P.y+=.014*Math.sin(t*1.5+1)*n;Q.x+=.022*Math.sin(t*.9+2)*n;Q.y+=(.018*Math.sin(t*1.3)+.007*Math.sin(t*3.3))*n;if(SHAKE){P.x+=SHAKE*Math.sin(t*71);P.y+=SHAKE*Math.sin(t*63+1)}
 cam.position.copy(P);cam.up.set(0,1,0);cam.lookAt(Q);cam.fov=FV;cam.near=.05;cam.updateProjectionMatrix();cam.updateMatrixWorld();U.T.value=20+t;lights(P,Q);render(s,false)};
window.frame=(t,q=.93)=>{const i=Math.max(0,SH.findLastIndex(a=>t>=a[0]-1e-4)),S_=SH[i],e=SH[i+1]?.[0]??DU;
 reset();ST.sat=1.08;BLACK=0;FLASH=0;WHITE=0;TITLE=0;REFL=null;SWAY=1;SHAKE=0;TT=t;for(const n of names){const p=A[n];p.root.visible=false;p.root.scale.setScalar(1);p.smile=0}A.mara.scarf.visible=t<318.6;A.adele.scarf.visible=true;A.bruno.socks(0);A.timo.pot.visible=A.timo.band.visible=false;A.ivo.cap.visible=true;if(A.bruno.hat)A.bruno.hat.visible=true;
 TW.town(true);X.hide();X.WATCH.visible=false;X.rope.position.y=0;LOCAL.forEach(o=>o.visible=false);winch.visible=stool.visible=true;X.cat.eyes.forEach(e=>e.scale.y=1);X.baby.scale.setScalar(1);TW.gate(0);TW.doors(0);num(t);
 S_[1](t,clamp((t-S_[0])/(e-S_[0])));
 if(BLACK<1){draw(t);g.drawImage(r.domElement,0,0);if(REFL){const a=REFL.a;REFL.f();draw(t);g.globalCompositeOperation='screen';g.globalAlpha=a;g.drawImage(r.domElement,0,0);g.globalAlpha=1;g.globalCompositeOperation='source-over'}}else{g.fillStyle='#000';g.fillRect(0,0,w,h)}
 if(BLACK>0&&BLACK<1){g.fillStyle=`rgba(0,0,0,${BLACK})`;g.fillRect(0,0,w,h)}if(WHITE>0){g.fillStyle=`rgba(196,212,236,${WHITE})`;g.fillRect(0,0,w,h)}
 if(TITLE>0){g.fillStyle=`rgba(0,0,0,${.34*TITLE})`;g.fillRect(0,0,w,h);put('How Many People',960,500,164,'#f6e6c4',TITLE,6);put('Are Left?',960,690,176,'#ff6a50',TITLE,8)}
 if(t>N(110)+1.0){const a=clamp((t-N(110)-1.0)/.4)*(1-clamp((t-DU+.35)/.3));put('Tale Vault',960,570,96,'#d9cfb8',a,8)}
 const v=g.createLinearGradient(0,760,0,1080);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.42)');g.fillStyle=v;g.fillRect(0,760,w,320);words(t);if(t<.2){g.fillStyle=`rgba(0,0,0,${1-t/.2})`;g.fillRect(0,0,w,h)}return c2.toDataURL('image/jpeg',q)};
window.ready=1;
