
const K2=Object.fromEntries(TL.L.map(l=>[l.k,l]));SH.forEach(x=>{const l=K2[x.k];if(!l)console.log('NO',x.k);x.s=(l==TL.L[0]&&!x.f?0:l.s-(x.f?0:.07))+x.f*(l.e-l.s)});SH.forEach((x,i)=>x.e=SH[i+1]?.s??TL.dur);
const words=[];TL.L.forEach(l=>l.w.forEach(([w,t],i)=>words.push({w,t,e:l.w[i+1]?.[1]??l.e+.12,c:l.who,l})));words.forEach((w,i)=>{if(words[i+1])w.e=Math.min(w.e,words[i+1].t)});
function outline(t,x,y,px,col,lw=.2){g.font=`700 ${px}px Fredoka`;g.textAlign='center';g.lineJoin='round';g.strokeStyle='#17120f';g.lineWidth=px*lw;g.shadowColor='rgba(0,0,0,.45)';g.shadowBlur=18;g.shadowOffsetY=6;g.strokeText(t,x,y);g.shadowColor='transparent';g.shadowBlur=0;g.shadowOffsetY=0;g.fillStyle=col;g.fillText(t,x,y)}
window.INFO={dur:TL.dur,shots:SH.map(x=>[x.k,x.f,+x.s.toFixed(2),+x.e.toFixed(2)])};
window.frame=(T,q=.93,cap=1)=>{const x=SH.findLast(v=>T>=v.s)||SH[0];for(const c of[...ALLP,...toys])c.g.visible=false;for(const o of extras)o.visible=false;lamp.visible=false;pouf.visible=false;brief.visible=false;sofa.visible=side.visible=true;sofa.rotation.z=tree.rotation.z=0;door.rotation.y=0;bdoor.rotation.y=0;nina(NS);shake=0;label=null;zz=null;hud=null;post=null;googly.visible=false;tdesk.visible=true;cls.txt.visible=false;night.material=NM;dhd.scale.setScalar(1);small=0;flash=0;
 const t=T-x.s;x.fn(t,clamp(t/(x.e-x.s)),T);
 if(shake){cam.position.x+=shake*Math.sin(T*83);cam.position.y+=shake*Math.sin(T*97+1)}
 cam.updateMatrixWorld();const d=new T3();cam.getWorldDirection(d);const f=cam.position.clone().addScaledVector(d,20);f.y=0;const wide=cam.position.y>12?34:24;Object.assign(sun.shadow.camera,{left:-wide,right:wide,top:wide,bottom:-wide,near:1,far:140});sun.shadow.camera.updateProjectionMatrix();sun.target.position.copy(f);sun.position.set(f.x+sunDir[0]*1.6,sunDir[1]*1.6,f.z+sunDir[2]*1.6);
 fill.position.copy(cam.position);fill.target.position.copy(cam.position).add(d);r.render(s,cam);g.drawImage(gl,0,0);
 const v=g.createRadialGradient(W/2,H/2,H*.38,W/2,H/2,H*.72);v.addColorStop(0,'rgba(20,10,0,0)');v.addColorStop(1,'rgba(20,10,0,.34)');g.fillStyle=v;g.fillRect(0,0,W,H);
 if(flash){g.fillStyle=`rgba(255,250,235,${flash})`;g.fillRect(0,0,W,H)}
 if(zz){const v=headW().project(cam),X=(v.x+1)*W/2,Y=(1-v.y)*H/2;for(let i=0;i<3;i++){const u=(T*.45+i/3)%1;g.save();g.globalAlpha=Math.min(1,u*5,(1-u)*3);g.translate(X+30+u*190+22*Math.sin(u*9+i),Y-u*330);g.rotate(.2*Math.sin(u*7+i));outline('Z',0,0,70+u*110,'#cfe6ff',.16);g.restore()}}
 if(cap){
 if(label){const k=ez(label[1]*6);g.save();g.translate(W/2,label[3]||430);g.scale(k,k);outline(label[0],0,0,label[4]||(label[0].length>8?84:104),label[2],.18);g.restore()}
 if(post)post(T);if(hud)hud(T);
 if(style.phrase){const l=TL.L.find(l=>T>=l.s-.05&&T<l.e+.18);if(l){const full=l.t.replace(/"/g,'');const ws=full.split(' ');const rows=[];let c='';g.font='700 66px Fredoka';for(const w of ws){if(g.measureText(c+' '+w).width>860&&c){rows.push(c);c=w}else c=c?c+' '+w:w}rows.push(c);g.save();g.globalAlpha=clamp((T-l.s+.05)*7);rows.forEach((q,i)=>outline(q,W/2,style.y+i*84-(rows.length-1)*42,66,(style.who||{})[l.who]||'#fff',.13));g.restore()}}
 else{const w=words.find(w=>T>=w.t-.03&&T<w.e);if(w){const a=clamp((T-w.t+.03)/.09),sc=.78+.22*a+.08*Math.sin(a*Math.PI);let tx=w.w.replace(/[.,!?:"]+$/,'').replace(/^"/,'').replace(/\.\.\.$/,'');const bare=tx.toLowerCase();const red=(style.red||/^$/).test(bare),gd=(style.gold||/^$/).test(bare);if(red||style.caps)tx=tx.toUpperCase();const col=red?'#ff4a3d':gd?(style.gc||'#ffd23e'):(style.who||{})[w.c]||style.col||'#fff';g.save();g.translate(W/2,style.y||1370);g.scale(sc,sc);if(style.tilt)g.rotate(style.tilt*(words.indexOf(w)%2?1:-1));outline(tx,0,0,(style.size||124)*(red?1.12:1)*(small||1),col);g.restore()}}}
 return c2.toDataURL('image/jpeg',q)};
window.ready=1;
