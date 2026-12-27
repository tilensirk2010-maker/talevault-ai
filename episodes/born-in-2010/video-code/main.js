const W=1080,H=1920,cv=document.getElementById('c');cv.width=W;cv.height=H;const c=cv.getContext('2d');
const TL=await (await fetch('tl.json')).json(),DUR=TL.dur,PI=Math.PI;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)},mix=(a,b,t)=>a+(b-a)*t,sin=Math.sin,cos=Math.cos;
const bk=x=>{x=cl(x);const k=1.9;return 1+(k+1)*Math.pow(x-1,3)+k*Math.pow(x-1,2)};             // pop with a small bounce
const rnd=i=>{const x=sin(i*127.1+3.7)*43758.5;return x-Math.floor(x)};const INK='#1b1a22';
const rr=(x,y,w,h,r)=>{c.beginPath();c.roundRect(x,y,w,h,r)};const fs=(f,lw=8,s=INK)=>{if(f){c.fillStyle=f;c.fill()}if(lw){c.lineWidth=lw;c.strokeStyle=s;c.lineJoin='round';c.lineCap='round';c.stroke()}};
const poly=(p,close=1)=>{c.beginPath();p.forEach((q,i)=>i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1]));if(close)c.closePath()};
const ci=(x,y,r,f,lw=8)=>{c.beginPath();c.ellipse(x,y,r,r,0,0,7);fs(f,lw)},el=(x,y,a,b,f,lw=8,ro=0)=>{c.beginPath();c.ellipse(x,y,a,b,ro,0,7);fs(f,lw)};
const at=(x,y,r,s,f)=>{c.save();c.translate(x,y);c.rotate(r);if(Array.isArray(s))c.scale(s[0],s[1]);else c.scale(s,s);f();c.restore()};
const gr=(y0,y1,a,b)=>{const g=c.createLinearGradient(0,y0,0,y1);g.addColorStop(0,a);g.addColorStop(1,b);return g};
const txt=(s,x,y,z,f='#fff',o={})=>{c.save();c.translate(x,y);c.rotate(o.r||0);c.scale(o.s??1,o.s??1);c.globalAlpha*=o.a??1;c.font=(o.w||900)+' '+z+'px '+(o.f||'MO');c.textAlign=o.al||'center';c.textBaseline='middle';c.lineJoin='round';if(o.lw!==0){c.lineWidth=o.lw||z*.2;c.strokeStyle=INK;c.strokeText(s,0,o.dy||z*.03)}c.fillStyle=f;c.fillText(s,0,0);c.restore()};
const tag=(s,x,y,z,bg,fg='#fff',o={})=>{c.save();c.translate(x,y);c.rotate(o.r||0);c.scale(o.s??1,o.s??1);c.font='800 '+z+'px MO';const w=c.measureText(s).width+z*1.1;rr(-w/2,-z*.85,w,z*1.7,o.rd??z*.35);c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=14;c.shadowOffsetY=8;fs(bg,6);c.shadowColor='transparent';c.fillStyle=fg;c.textAlign='center';c.textBaseline='middle';c.fillText(s,0,z*.04);c.restore()};
// ---- people: round paper head, thick lines. grows with age
const HAIR={
 kid(r,col){c.beginPath();c.moveTo(-r*1.02,-r*.05);c.bezierCurveTo(-r*1.25,-r*1.0,-r*.5,-r*1.42,0,-r*1.30);c.bezierCurveTo(r*.6,-r*1.42,r*1.25,-r*.95,r*1.02,-r*.05);c.quadraticCurveTo(r*.86,-r*.42,r*.52,-r*.55);c.quadraticCurveTo(r*.36,-r*.34,r*.12,-r*.56);c.quadraticCurveTo(-r*.12,-r*.32,-r*.36,-r*.54);c.quadraticCurveTo(-r*.72,-r*.5,-r*1.02,-r*.05);fs(col,7);c.beginPath();c.moveTo(-r*.1,-r*1.28);c.quadraticCurveTo(-r*.02,-r*1.62,r*.26,-r*1.6);c.quadraticCurveTo(r*.06,-r*1.45,r*.16,-r*1.27);fs(col,7)},
 long(r,col){c.beginPath();c.moveTo(-r*1.05,r*.95);c.bezierCurveTo(-r*1.5,-r*.4,-r*.9,-r*1.35,0,-r*1.32);c.bezierCurveTo(r*.9,-r*1.35,r*1.5,-r*.4,r*1.05,r*.95);c.quadraticCurveTo(r*.8,r*.5,r*.96,-r*.1);c.quadraticCurveTo(r*.3,-r*.35,-r*.15,-r*.72);c.quadraticCurveTo(-r*.5,-r*.3,-r*.96,-r*.1);c.quadraticCurveTo(-r*.8,r*.5,-r*1.05,r*.95);fs(col,7)},
 bun(r,col){ci(0,-r*1.42,r*.42,col,7);c.beginPath();c.moveTo(-r*1.03,-r*.02);c.bezierCurveTo(-r*1.15,-r*1.1,-r*.5,-r*1.3,0,-r*1.28);c.bezierCurveTo(r*.5,-r*1.3,r*1.15,-r*1.1,r*1.03,-r*.02);c.quadraticCurveTo(r*.6,-r*.62,0,-r*.66);c.quadraticCurveTo(-r*.6,-r*.62,-r*1.03,-r*.02);fs(col,7)},
 curl(r,col){for(let i=0;i<9;i++){const a=PI+(i/8)*PI;ci(cos(a)*r*.92,sin(a)*r*.95-r*.08,r*.34,col,7)}c.beginPath();c.ellipse(0,-r*.55,r*.85,r*.5,0,PI,0);c.fillStyle=col;c.fill()},
 bald(r,col){for(const s of[-1,1]){c.beginPath();c.ellipse(s*r*.98,-r*.12,r*.17,r*.36,0,0,7);fs(col,7)}}};
function face(f,r,t,o){const bl=((t*1+(o.b||0))%3.1)<.11;c.strokeStyle=INK;c.lineCap='round';const ey=-r*.02,ex=r*.36,L=o.lx||0,Ly=o.ly||0;
 const dot=(x,k=1)=>{if(bl&&f!='shock'){c.lineWidth=7;c.beginPath();c.moveTo(x-r*.12,ey);c.lineTo(x+r*.12,ey);c.stroke();return}el(x,ey,r*.19*k,r*.23*k,'#fff',5);ci(x+L*r*.08,ey+Ly*r*.08,r*.09*k,INK,0)};
 const arc=(x,y,w,h,u)=>{c.beginPath();c.moveTo(x-w,y);c.quadraticCurveTo(x,y+h*u,x+w,y);c.lineWidth=7;c.stroke()};
 const open=(y,w,h,tn=1)=>{c.beginPath();c.moveTo(-w,y);c.quadraticCurveTo(0,y-h*.16,w,y);c.quadraticCurveTo(w*.9,y+h,0,y+h);c.quadraticCurveTo(-w*.9,y+h,-w,y);fs('#5b1620',6);if(tn){c.save();c.clip();el(0,y+h*1.0,w*.7,h*.45,'#ff7d86',0);c.restore()}};
 if(f=='happy'){dot(-ex);dot(ex);arc(0,r*.38,r*.32,r*.30,1)}
 else if(f=='laugh'){arc(-ex,ey+4,r*.18,r*.34,-1);arc(ex,ey+4,r*.18,r*.34,-1);open(r*.26,r*.38,r*.42)}
 else if(f=='wow'){dot(-ex,1.2);dot(ex,1.2);el(0,r*.5,r*.15,r*.2,'#5b1620',6);arc(-ex,-r*.42,r*.16,r*.14,-1);arc(ex,-r*.42,r*.16,r*.14,-1)}
 else if(f=='shock'){dot(-ex,1.35);dot(ex,1.35);open(r*.34,r*.26,r*.42)}
 else if(f=='sad'){dot(-ex);dot(ex);arc(0,r*.52,r*.26,r*.26,-1);c.lineWidth=7;c.beginPath();c.moveTo(-ex-r*.2,-r*.32);c.lineTo(-ex+r*.14,-r*.44);c.moveTo(ex+r*.2,-r*.32);c.lineTo(ex-r*.14,-r*.44);c.stroke()}
 else if(f=='flat'){dot(-ex);dot(ex);c.lineWidth=9;c.beginPath();c.moveTo(-ex-r*.2,ey-r*.22);c.lineTo(-ex+r*.2,ey-r*.18);c.moveTo(ex+r*.2,ey-r*.22);c.lineTo(ex-r*.2,ey-r*.18);c.moveTo(-r*.2,r*.44);c.lineTo(r*.2,r*.42);c.stroke()}
 else if(f=='sing'){arc(-ex,ey,r*.17,r*.2,1);arc(ex,ey,r*.17,r*.2,1);el(0,r*.42,r*.2,r*(.12+.18*Math.abs(sin(t*9+(o.b||0)*5))),'#5b1620',6)}
 else if(f=='cool'){rr(-r*.72,-r*.24,r*.62,r*.42,r*.14);fs(INK,5);rr(r*.10,-r*.24,r*.62,r*.42,r*.14);fs(INK,5);c.lineWidth=8;c.beginPath();c.moveTo(-r*.95,-r*.12);c.lineTo(r*.95,-r*.12);c.stroke();arc(r*.05,r*.40,r*.26,r*.2,1)}
 if(o.ck!==0&&f!='cool'){c.globalAlpha*=.5;el(-r*.66,r*.28,r*.13,r*.09,'#ff9d9d',0);el(r*.66,r*.28,r*.13,r*.09,'#ff9d9d',0);c.globalAlpha*=2}}
// hands are given from the shoulder, in units of the body
function man(x,y,s,o,t){const b=o.big||1,h=o.h||1,tw=78*b,th=(150*h),R=o.R||74,leg=(o.leg||105)*h;const bob=o.bob??sin(t*3+(o.b||0))*3;c.save();c.translate(x,y);c.scale(s*(o.flip?-1:1),s);if(o.lean)c.rotate(o.lean);
 const limb=(p,w,f)=>{c.lineCap='round';c.lineJoin='round';c.beginPath();c.moveTo(p[0][0],p[0][1]);c.quadraticCurveTo(p[1][0],p[1][1],p[2][0],p[2][1]);c.lineWidth=w+12;c.strokeStyle=INK;c.stroke();c.lineWidth=w;c.strokeStyle=f;c.stroke()};
 const hp=o.hip||0,w=o.walk!=null?o.walk:0;const yb=-leg+bob;
 for(const k of[-1,1]){const fx=k*26*b+(o.walk!=null?sin(w+(k>0?PI:0))*62:0),fy=o.walk!=null?-Math.max(0,cos(w+(k>0?PI:0)))*34:0;limb([[k*24*b+hp,yb-6],[k*28*b+hp*.5+(o.walk!=null?20:0),yb*.5],[fx,fy-8]],20,o.pants||'#33364a');rr(fx-20,fy-20,46,24,12);fs(o.shoe||'#fff',6)}
 const S=[[-tw*.60,yb-th*.80],[tw*.60,yb-th*.80]];const arm=(i)=>{const a=i?o.aR:o.aL,k=i?1:-1;const d=a||[k*30,96];const px=S[i][0]+hp*.4,py=S[i][1];const e=(i?o.eR:o.eL)||[k*34,20];limb([[px,py],[px+d[0]*.5+e[0],py+d[1]*.5+e[1]],[px+d[0],py+d[1]]],22,o.sl||o.top);ci(px+d[0],py+d[1],17,'#fff6ea',6);return[px+d[0],py+d[1]]};
 if(o.back)arm(0),arm(1);
 c.beginPath();c.moveTo(-tw*.62+hp*.4,yb-th*.93);c.quadraticCurveTo(hp*.4,yb-th*1.06,tw*.62+hp*.4,yb-th*.93);c.lineTo(tw*.66+hp,yb+8);c.quadraticCurveTo(hp,yb+20,-tw*.66+hp,yb+8);c.closePath();fs(o.top,8);if(o.deco){c.save();c.clip();o.deco(tw,th,yb,hp);c.restore();fs(null,8)}
 let q;c.save();c.translate(hp*.3+(o.hx||0),yb-th-R*.72+bob*.4);c.rotate(o.tilt||0);if(o.hair=='long'||o.hair=='curl'){}ci(0,0,R,o.skin||'#fff6ea',8);face(o.f||'happy',R,t,o);HAIR[o.hair||'kid'](R,o.hc||'#5a3420');o.hat&&o.hat(R);c.restore();
 if(!o.back){const a=arm(0),d=arm(1);o.hold&&o.hold(a,d)}else o.hold&&o.hold();c.restore()}
const ME=(age,o)=>({hair:'kid',hc:'#6b3b1f',top:'#2f8fe0',pants:'#39406b',shoe:'#ff5a4e',h:[.72,.80,.88,1.0,1.28,1.34][age],R:[80,80,80,80,78,78][age],deco:(tw,th,yb,hp)=>{c.fillStyle='#ffd23e';c.fillRect(-90+hp*.6,yb-th*.56,220,20);c.fillRect(-90+hp*.6,yb-th*.36,220,20)},...o});
const HOOD={deco:(tw,th,yb,hp)=>{c.lineWidth=6;c.strokeStyle=INK;rr(-tw*.40+hp,yb-th*.40,tw*.8,th*.30,14);c.stroke();c.strokeStyle='#fff';c.beginPath();c.moveTo(-12,yb-th);c.lineTo(-14,yb-th*.72);c.moveTo(12,yb-th);c.lineTo(14,yb-th*.70);c.stroke()}};
const party=R=>{poly([[-R*.5,-R*1.02],[R*.5,-R*1.02],[0,-R*2.05]]);fs('#ff5fa2',7);ci(0,-R*2.05,R*.17,'#ffd23e',6);ci(-R*.12,-R*1.3,R*.08,'#fff',0);ci(R*.12,-R*1.55,R*.07,'#fff',0)};
// ---- backgrounds
const cloud=(x,y,s,f='#fff')=>at(x,y,0,s,()=>{c.beginPath();c.moveTo(-110,30);c.bezierCurveTo(-150,-10,-90,-50,-60,-30);c.bezierCurveTo(-40,-80,40,-80,50,-30);c.bezierCurveTo(100,-50,140,0,105,30);c.closePath();fs(f,7)});
const tree=(x,y,s,f='#49b35b')=>at(x,y,0,s,()=>{rr(-14,-70,28,80,6);fs('#8a5633',7);c.beginPath();for(const [a,b,r] of[[0,-150,72],[-50,-105,52],[50,-105,52]]){c.moveTo(a+r,b);c.arc(a,b,r,0,7)}fs(f,14);c.fillStyle=f;c.beginPath();for(const [a,b,r] of[[0,-150,70],[-50,-105,50],[50,-105,50],[0,-110,50]]){c.moveTo(a+r,b);c.arc(a,b,r,0,7)}c.fill();c.fillStyle='rgba(255,255,255,.22)';c.beginPath();c.arc(-22,-172,24,0,7);c.fill()});
const hills=(y,a,f,ph,k=1)=>{c.beginPath();c.moveTo(-40,H+20);for(let x=-40;x<=W+40;x+=20)c.lineTo(x,y+sin((x*k+ph)*.0052)*a+sin((x*k+ph)*.0111+2)*a*.35);c.lineTo(W+40,H+20);fs(f,8)};
const house=(x,y,s,f,ro)=>at(x,y,0,s,()=>{rr(-110,-190,220,200,6);fs(f,8);poly([[-140,-185],[0,-310],[140,-185]]);fs(ro,8);rr(-28,-90,56,100,6);fs('#6b4a36',7);for(const k of[-70,70]){rr(k-24,-150,48,48,6);fs('#bfe6ff',6);c.lineWidth=5;c.beginPath();c.moveTo(k,-150);c.lineTo(k,-102);c.stroke()}});
const wallroom=(w1,w2,fl1,fl2,y=1250)=>{c.fillStyle=gr(0,y,w1,w2);c.fillRect(-60,-60,W+120,y+60);c.fillStyle=gr(y,H,fl1,fl2);c.fillRect(-60,y,W+120,H-y+60);c.lineWidth=8;c.strokeStyle=INK;c.beginPath();c.moveTo(-60,y);c.lineTo(W+60,y);c.stroke();c.lineWidth=4;c.strokeStyle='rgba(27,26,34,.25)';for(let i=1;i<9;i++){const q=y+(H-y)*Math.pow(i/8,1.5);c.beginPath();c.moveTo(-60,q);c.lineTo(W+60,q);c.stroke()}};
const pad_=(s,f)=>{rr(-150*s,-200*s,300*s,400*s,34*s);fs('#2b2c36',9);rr(-126*s,-172*s,252*s,330*s,10*s);fs(f,6);ci(0,180*s,12*s,'#50525f',4)};
const note=(x,y,s,f,r)=>at(x,y,r,s,()=>{c.lineWidth=9;c.strokeStyle=INK;c.beginPath();c.moveTo(20,0);c.lineTo(20,-70);c.quadraticCurveTo(50,-60,48,-34);c.stroke();el(4,4,22,16,f,7,-.3)});
const spinner=(r,a,cs)=>{c.save();c.rotate(a);for(let i=0;i<3;i++){c.rotate(2.094);c.beginPath();c.moveTo(-r*.3,0);c.lineTo(-r*.3,-r*.6);c.lineTo(r*.3,-r*.6);c.lineTo(r*.3,0);c.closePath();fs(cs,6)}for(let i=0;i<3;i++){c.rotate(2.094);ci(0,-r*.78,r*.40,cs,6);ci(0,-r*.78,r*.19,'#fff',5)}ci(0,0,r*.38,cs,0);ci(0,0,r*.22,'#f3f3f3',5);c.restore()};
const wt=(l,i)=>TL.L[l].w[i][1];const conf=(t,n,o=0)=>{for(let i=0;i<n;i++){const x=rnd(i+o)*W+sin(t*2+i)*30,y=((rnd(i+50+o)*H+t*(260+200*rnd(i+9)))%(H+80))-40;at(x,y,t*4+i,[1,cos(t*7+i)],()=>{c.fillStyle=['#ff5a6a','#ffd23e','#3ec1ff','#7be36a','#c37bff'][i%5];c.fillRect(-13,-8,26,16)})}};
// ---- the scenes
const SC=[];
SC.push({a:0,d(t){ // born
 c.fillStyle=gr(0,1200,'#2f7fd0','#bfe7f8');c.fillRect(-60,-60,W+120,H+120);ci(905,250,95,'#ffd23e',8);cloud(170+t*9,430,.9);cloud(760+t*13,560,.75);cloud(420+t*7,700,.6);hills(1120,60,'#9bdc6d',200);tree(120,1120,.75);tree(960,1100,.9);house(310,1190,.95,'#ffd9b0','#e0564b');house(780,1175,.9,'#d8c9ff','#5d6fd0');hills(1240,38,'#6cc557',900);
 c.beginPath();c.moveTo(470,H+30);c.bezierCurveTo(480,1700,760,1520,560,1262);c.lineTo(640,1262);c.bezierCurveTo(900,1520,800,1700,960,H+30);c.closePath();fs('#ecd29a',8);
 const p=wt(0,12),q=wt(1,0);const land=ss(p-.35,p,t);const tn=t>q-.05;man(mix(-160,360,ss(0,.55,t)),1590,1.12,ME(5,{...HOOD,walk:t<.6?t*16:null,f:t<.62?'happy':t<p?'happy':tn?'laugh':'shock',lx:t>p-.2?1:.2,aR:t>p&&!tn?[70,-110]:tn?[120,-20]:t>.7&&t<1.7?[60,-120+sin(t*16)*16]:null,aL:t>p&&!tn?[-70,-110]:null}),t);
 if(t>p-.4){const y=mix(-300,1385,land*land),sq=t>p?1+.22*Math.exp(-(t-p)*9)*cos((t-p)*28):1;const roll=tn?sin(t*2.2)*.05:0;at(760,y+200,roll,[1/sq,sq],()=>{at(0,-200,0,1,()=>{for(const k of[-60,60]){rr(k-20,190,44,26,12);fs('#fff',6)}pad_(1.0,tn?'#ffb25e':'#a9e2ff');
   if(!tn){const g=[['#ff5a6a',-72,-118],['#7be36a',0,-118],['#ffd23e',72,-118],['#c37bff',-72,-40],['#3ec1ff',0,-40],['#ff9d3e',72,-40]];g.forEach(([f,x,y])=>{rr(x-25,y-25,50,50,12);fs(f,5)});face('happy',86,t,{ck:0,ly:.4,lx:-.5})}
   else{c.save();c.translate(0,-16);face('flat',100,t,{ck:0,lx:sin(t*3)>.2?1:-.6,ly:-.7});c.fillStyle='#6b4a36';for(let i=0;i<9;i++)c.fillRect(-32+i*8,24+((i*7)%5),4,11);c.restore();
    c.lineWidth=26;c.strokeStyle=INK;c.beginPath();c.arc(0,-150,168,PI*1.08,PI*1.92);c.stroke();c.lineWidth=13;c.strokeStyle='#ff5fa2';c.stroke();for(const k of[-1,1]){rr(k*160-28,-150,56,110,24);fs('#ff5fa2',8)}}})});
   if(t>p&&t<p+.4)for(let i=0;i<8;i++){const a=i/8*2*PI;c.lineWidth=9;c.strokeStyle='#fff';c.beginPath();c.moveTo(760+cos(a)*(190+260*(t-p)),1590+sin(a)*40);c.lineTo(760+cos(a)*(240+420*(t-p)),1590+sin(a)*70);c.stroke()}
   if(tn){txt('ugh.',930,1130,64,'#fff',{r:.12,s:bk((t-q-.4)/.25)})}else tag('BORN: APRIL 2010',745,1105,36,'#fff',INK,{s:bk((t-p-.1)/.25),r:-.03})}},top(t){txt('BORN IN',W/2,215,96,'#fff',{s:bk((t+.1)/.25)});txt('2010?',W/2,372,214,'#ffd23e',{s:bk((t-.3)/.3)*(1+.02*sin(t*5))})}});
SC.push({a:5.05,age:6,yr:2016,d(t){const sp=t<wt(2,13)-.5?1:0;const wk=Math.min(t,7.3),x0=(wk-5)*430; // walk
 c.fillStyle=gr(0,1200,'#ffb36b','#ffe9b8');c.fillRect(-60,-60,W+120,H+120);ci(200,640,80,'#fff2b0',7);cloud(1000-x0*.08,560,.8,'#fff3e0');cloud(500-x0*.08,470,.6,'#fff3e0');hills(1010,80,'#b9a3e0',x0*.25);hills(1130,60,'#7fcf8a',x0*.55);for(let i=0;i<9;i++){const x=i*330-x0*.8+100;tree(x,1210,.7+.25*rnd(i))}hills(1290,24,'#58b865',x0);c.fillStyle='#ecd29a';c.beginPath();c.moveTo(-40,1560);c.lineTo(W+40,1560);c.lineTo(W+40,1700);c.lineTo(-40,1700);c.closePath();fs('#ecd29a',8);
 for(let i=0;i<14;i++){const x=i*210-x0*1.0;if(x>-80&&x<W+80){c.lineWidth=7;c.strokeStyle='#3b8f4b';for(const k of[-14,0,14]){c.beginPath();c.moveTo(x+k*.4,1760+rnd(i)*110);c.lineTo(x+k,1722+rnd(i)*110);c.stroke()}}}
 const see=wt(2,8),ran=wt(2,11);const km=Math.min(10,Math.floor(ss(6.0,7.3,t)*10+.2));
 if(t<see+.1){tag(km+' km',790,1110,62,'#fff',INK,{s:1+.12*Math.exp(-((t*8)%1)*4)})}
 // our own little creature
 const cx_=t<ran?mix(1280,800,bk((t-see+.25)/.35)):800+Math.pow(t-ran,1.5)*1500;if(t>see-.3)at(cx_,1610,0,[1+(t<ran?.06*sin(t*12):.18),1-(t<ran?.06*sin(t*12):.1)],()=>{const run=t>ran;for(const k of[-34,34]){el(k+(run?sin(t*40+k)*30:0),0,24,14,'#ff9d3e',7)}for(const k of[-1,1]){poly([[k*28,-150],[k*96,-232],[k*84,-120]]);fs('#8e5bd6',8)}el(0,-82,98,88,'#a672ee',8);el(0,-52,58,48,'#e9d7ff',0);c.save();c.translate(run?26:-14,-96);face(run?'laugh':'happy',74,t,{lx:-1});c.restore();c.lineWidth=14;c.strokeStyle=INK;c.beginPath();c.moveTo(88,-60);c.quadraticCurveTo(150,-80,130,-140);c.stroke();c.lineWidth=5;c.strokeStyle='#ffd23e';c.stroke()});
 if(t>ran)for(let i=0;i<6;i++){const k=t-ran-i*.05;if(k>0&&k<.5)ci(840+i*50,1590-k*60,20+k*50,`rgba(255,255,255,${.8-k*1.5})`,0)}
 const th=t>see+.25&&t<ran+.3;if(th){const k=(t-see-.25)/.42;if(k<1.25){const x=mix(430,830,k),y=1400-sin(Math.min(k,1)*PI)*230+k*120;at(x,y,t*16,1,()=>{ci(0,0,34,'#fff',7);c.beginPath();c.arc(0,0,34,PI,0);fs('#35c2a5',7);ci(0,0,10,'#fff',5)})}}
 man(330,1650,1.12,ME(0,{walk:t<see?t*13:null,f:t<see?'happy':t<ran?'wow':'sad',lx:1,ly:t<see?.8:0,aR:t<see?[74,14]:t<see+.5?[110,-70]:t<ran?[70,40]:[24,100],aL:t<see?[-50,60]:t>ran?[-24,100]:null,top:'#ff8a3d',hold:(a,b)=>{if(t<see+.2)at(b[0]+20,b[1]-26,.16,1,()=>{rr(-24,-42,48,84,9);fs('#2b2c36',6);rr(-17,-32,34,60,4);fs('#9ff0c0',0)})}}),t);
 if(t>ran+.25)txt('poof',800,1420,74,'#fff',{a:1-ss(ran+.7,ran+.9,t),r:-.1,s:bk((t-ran-.25)/.2)})}});
SC.push({a:9.55,age:7,yr:2017,d(t){ // class
 wallroom('#f7e3bd','#f2d3a0','#c98d5c','#a96d42',1270);rr(110,620,860,420,14);fs('#2f6b52',14,'#7a4a2b');c.globalAlpha=.85;txt('7 + 4 = ?',480,860,84,'#eafbe9',{lw:0,w:800,r:-.02});c.globalAlpha=1;for(const [x,y,f] of[[60,700,'#ff8fa0'],[1010,760,'#8fd0ff']]){rr(x-46,y-60,92,110,6);fs(f,6)}
 const te=wt(3,6),el_=wt(3,9),dr=wt(3,11);
 // teacher and desk
 man(800,1500,1.22,{hair:'bun',hc:'#8b8f9c',top:'#7c4dbe',pants:'#4a2f6e',h:1.3,f:t<te?'flat':t<el_?'flat':'cool',lx:t<te?-1:0,aL:t<te?[-90,-10]:t<el_?[-70,20]:[-60,-60],aR:t>el_?[80,-70]:[30,100],b:2},t);
 rr(560,1395,480,300,12);fs('#a5683c',9);rr(535,1365,530,44,10);fs('#c5844f',9);const op=ss(te+.1,el_,t);
 for(let i=0;i<11;i++){const x=600+i*40,k=ss(el_-.05+i*.045,el_+.35+i*.045,t);if(op>.1){const y=1500-k*(190+((i*53)%3)*105)-sin(t*3+i)*8*k;at(mix(x,560+((i*7)%11)*46,k),y,0,.45+.42*k,()=>spinner(62,t*(9+i),['#ff5a6a','#3ec1ff','#7be36a','#ffd23e','#c37bff'][i%5]))}}
 at(0,op*18,0,1,()=>{rr(585,1475,430,130,10);fs('#d29a63',9);ci(800,1540,17,'#ffd23e',7)});
 if(t>dr)tag('11',985,1080,80,'#ff5a6a','#fff',{s:bk((t-dr+.1)/.25),r:.1});
 // me, on the chair
 const sp=wt(3,4);rr(120,1520,330,34,8);fs('#e0a15e',8);for(const k of[150,410]){rr(k-10,1554,20,210,4);fs('#7f8aa0',7)}
 man(285,1770,1.12,ME(1,{f:t<te?'happy':t<el_?'happy':'shock',lx:t<te?-.6:1,ly:t<te?-.8:0,aL:[-70,-100],aR:t>te?[50,60]:[40,70],top:'#35b07a',hold:(a)=>at(a[0],a[1]-66,0,1,()=>spinner(70,t*(t<te?26:20),'#3ec1ff'))}),t);if(t>sp&&t<te)for(let i=0;i<3;i++){c.lineWidth=7;c.strokeStyle='#fff';c.beginPath();c.arc(150,1330,110+i*26,t*9+i*2,t*9+i*2+1.1);c.stroke()}
}});
SC.push({a:13.1,age:8,yr:2018,d(t){ // wedding
 c.fillStyle=gr(0,1300,'#2a1551','#8a2f86');c.fillRect(-60,-60,W+120,H+120);for(let i=0;i<5;i++){c.save();c.globalAlpha=.20+.12*sin(t*6+i);c.fillStyle=['#ff5fa2','#3ec1ff','#ffd23e','#7be36a','#c37bff'][i];const a=sin(t*1.7+i*1.3)*.5;c.translate(100+i*220,460);c.rotate(a);poly([[0,0],[-170,1300],[170,1300]]);c.fill();c.restore()}
 ci(540,610,72,'#d7dcf0',8);for(let i=0;i<6;i++)for(let j=0;j<6;j++){if(rnd(i*7+j+Math.floor(t*6))>.72){c.fillStyle='#fff';c.fillRect(490+i*18,562+j*17,13,12)}}
 for(let i=0;i<13;i++){const x=i*92-10,y=700+sin(i/12*PI*3)*26;ci(x,y,17,['#ffe28a','#fff'][i%2],5)}
 c.fillStyle=gr(1230,H,'#4c2a78','#241043');c.fillRect(-60,1230,W+120,H);for(let j=0;j<5;j++)for(let i=0;i<8;i++){const y=1230+j*j*22+j*60,h=60+j*44;c.fillStyle=`rgba(255,255,255,${((i+j+Math.floor(t*5))%3==0)?.22:.05})`;c.fillRect(i*150-60,y,142,h)}
 const G=[[130,'long','#c0452b','#ff9db8'],[330,'curl','#2b1a12','#5bc0a0'],[760,'bald','#cfcfd6','#3a3d52'],[950,'bun','#e6c24a','#8fb7ff']];
 const vid=wt(4,7);G.forEach(([x,h,hc,tp],i)=>man(x,1400,.88,{hair:h,hc,top:tp,h:1.35,f:t>vid-.1?'laugh':'happy',b:i,aL:[-20,-100],aR:[20,-100],eL:[-46,10],eR:[46,10],skin:['#fff6ea','#e9bd94','#fff6ea','#f6dcc0'][i],bob:Math.abs(sin(t*8+i))*-16,hold:(a,b)=>{at((a[0]+b[0])/2,a[1]-26,0,1,()=>{rr(-52,-32,104,62,10);fs('#23242e',7);ci(-30,-10,10,'#6fd6ff',4);if(sin(t*20+i*2)>.86)ci(24,-8,22,'rgba(255,255,255,.95)',0)})}},t));
 const p=t*9.6,k=sin(p),kk=k>0?1:-1,u=Math.sign(k)*Math.pow(Math.abs(k),.45);man(540,1760,1.42,ME(2,{hip:-u*30,back:Math.floor(p/PI)%2==0,f:'cool',aL:[-40+u*78,74],aR:[40+u*78,74],eL:[-10,34],eR:[10,34],tilt:u*.07,top:'#fff',pants:'#23273d',deco:(tw,th,yb,hp)=>{poly([[-tw,yb+20],[-tw,yb-th*1.1],[-18+hp*.4,yb-th],[-tw*.32+hp,yb+20]]);fs('#23273d',6);poly([[tw,yb+20],[tw,yb-th*1.1],[18+hp*.4,yb-th],[tw*.32+hp,yb+20]]);fs('#23273d',6);poly([[-26+hp*.4,yb-th*.98],[26+hp*.4,yb-th*.80],[26+hp*.4,yb-th*.98],[-26+hp*.4,yb-th*.80]]);fs('#ff5a6a',5)}}),t);
 if(t>vid-.15){const a=ss(vid-.15,vid,t);c.lineWidth=12;c.strokeStyle='#fff';for(const [x,y,sx,sy] of[[70,800,1,1],[W-70,800,-1,1],[70,1810,1,-1],[W-70,1810,-1,-1]]){c.beginPath();c.moveTo(x+sx*90*a,y);c.lineTo(x,y);c.lineTo(x,y+sy*90*a);c.stroke()}if(sin(t*9)>-.4)ci(130,870,20,'#ff3b3b',0);txt('REC',215,872,46,'#fff',{lw:8});txt('forever',890,872,46,'#fff',{lw:8,s:bk((t-vid-.25)/.25)})}},zoom:t=>1+.05*ss(14.4,14.7,t)});
SC.push({a:15.68,age:10,yr:2020,d(t){ // party on a laptop
 wallroom('#cfe0f7','#a9c4ea','#b98256','#8e5b39',1330);for(let i=0;i<9;i++)at(i*135,640+sin(i*.9)*22,0,1,()=>{poly([[-46,0],[46,0],[0,74]]);fs(['#ff5a6a','#ffd23e','#3ec1ff','#7be36a'][i%4],6)});
 for(const [x,y,f,i] of[[80,1000,'#ff8a3d',0],[1005,960,'#c37bff',1],[935,1090,'#3ec1ff',2]])at(x+sin(t*1.6+i)*10,y+cos(t*1.3+i)*10,0,1,()=>{c.lineWidth=5;c.strokeStyle=INK;c.beginPath();c.moveTo(0,70);c.quadraticCurveTo(20,150,0,240);c.stroke();el(0,0,58,70,f,8);el(-18,-22,12,18,'rgba(255,255,255,.6)',0)});
 // the laptop
 const sing=wt(5,8),nob=wt(5,10);rr(170,790,740,500,26);fs('#2b2c36',10);const F=[['long','#c0452b','#ff9db8','#fff6ea'],['curl','#23160f','#5bc0a0','#d9a877'],['bun','#cfcfd6','#c9a0ff','#fff6ea'],['bald','#cfcfd6','#8fb7ff','#fff6ea'],['kid','#e6c24a','#ff9d3e','#fff6ea'],['long','#23160f','#ffd23e','#e9bd94']];
 F.forEach(([h,hc,tp,sk],i)=>{const x=196+(i%3)*232,y=816+Math.floor(i/3)*226;c.save();rr(x,y,220,214,14);c.fillStyle=['#ffe6c7','#d6f2ff','#e7ffd9','#ffe0ee','#fff6c4','#e6dcff'][i];c.fill();c.clip();const on=t>sing+(t>nob-.3?i*.13:0);c.save();c.translate(x+110+(on?sin(t*(5+i))*7:0),y+148+(on?Math.abs(sin(t*(6+i*.7)))*-10:0));at(0,96,0,1,()=>{rr(-66,-40,132,120,40);fs(tp,6)});ci(0,0,54,sk,6);c.save();if(i==3){c.translate(0,30)}face(on?'sing':'happy',54,t,{b:i*1.7});HAIR[h](54,hc);party(54*.8);c.restore();c.restore();if(i==4&&t>nob+.2){c.fillStyle='rgba(20,22,34,.72)';c.fillRect(x,y,220,214);c.lineWidth=12;c.strokeStyle='#fff';c.beginPath();c.arc(x+110,y+107,34,t*7,t*7+4.4);c.stroke()}c.restore();rr(x,y,220,214,14);fs(null,6)});
 poly([[110,1290],[970,1290],[1030,1362],[50,1362]]);fs('#8d93a8',9);
 if(t>sing)for(let i=0;i<9;i++){const k=((t-sing)*.75+rnd(i))%1;const off=t>nob;note(150+rnd(i+4)*780+sin(k*9+i)*30,1240-k*560,(.9+.5*rnd(i+2)),['#ff5a6a','#ffd23e','#3ec1ff','#7be36a','#c37bff'][i%5],off?sin(t*7+i*2)*.7:0)}
 c.save();rr(-40,1650,W+80,400,20);fs('#d9925a',9);c.restore();
 man(300,1890,1.3,ME(3,{f:t<sing?'happy':t<nob?'laugh':'flat',lx:1,ly:-.6,hat:party,aR:t>sing&&t<nob?[60,-90+sin(t*14)*20]:[50,40],aL:t>sing&&t<nob?[-60,-90-sin(t*14)*20]:[-50,40],top:'#ff5a4e'}),t);
 rr(560,1540,330,150,20);fs('#fff',9);c.beginPath();c.moveTo(560,1590);for(let i=0;i<6;i++)c.quadraticCurveTo(587+i*55,1650+(i%2)*14,615+i*55,1590);c.lineTo(890,1550);c.lineTo(560,1550);c.closePath();fs('#ff9db8',8);for(let i=0;i<10;i++){const x=583+i*31.5;rr(x-6,1478,12,64,4);fs(['#3ec1ff','#ffd23e'][i%2],5);el(x,1462+sin(t*20+i)*2,8,15,'#ffb52e',4)}}});
SC.push({a:20.5,age:15,yr:2025,d(t){ // six seven
 const s6=wt(6,3),s7=wt(6,4),and=wt(6,5),st=wt(6,9);const hot=t>s6;c.fillStyle=gr(0,1300,hot?'#ff7a3d':'#8fb6d6','#f2e2c0');c.fillRect(-60,-60,W+120,H+120);if(hot)for(let i=0;i<14;i++){c.save();c.translate(W/2,1200);c.rotate(i/14*2*PI+t*.5);c.fillStyle='rgba(255,255,255,.16)';poly([[0,0],[-130,-1700],[130,-1700]]);c.fill();c.restore()}
 for(let i=0;i<7;i++){rr(i*170-60,740,150,540,8);fs(['#4a90c8','#3f82b8'][i%2],8);for(let k=0;k<3;k++){c.lineWidth=6;c.beginPath();c.moveTo(i*170-20,790+k*22);c.lineTo(i*170+50,790+k*22);c.stroke()}ci(i*170+66,1010,9,'#ffd23e',5)}
 c.fillStyle=gr(1280,H,'#d9c9a4','#b89d70');c.fillRect(-60,1280,W+120,H);c.lineWidth=8;c.strokeStyle=INK;c.beginPath();c.moveTo(-60,1280);c.lineTo(W+60,1280);c.stroke();
 const wv=(o)=>hot&&t>s6+o?sin((t-s6-o)*(t>and?17:11)):0,arms=(o)=>{const q=wv(o);return hot&&t>s6+o?{aL:[-96,-6+q*52],aR:[96,-6-q*52],eL:[-20,46],eR:[20,46]}:{}};
 man(930,1470,1.1,{hair:'bald',hc:'#8b8f9c',top:'#7a8a5a',pants:'#5b4a3a',h:1.35,f:t>st?'laugh':t>s7?'flat':'happy',b:3,lx:-1,...(t>st-.1?arms(st-s6-.1):t>and?{aR:[-20,-70],eR:[60,0]}:{})},t);
 man(150,1560,1.12,{hair:'long',hc:'#c0452b',top:'#ff9db8',h:1.2,f:hot?'laugh':'happy',b:1,lx:1,...arms(.55)},t);man(800,1660,1.2,{hair:'curl',hc:'#23160f',top:'#5bc0a0',skin:'#e0ae80',h:1.24,f:hot?'laugh':'happy',b:2,lx:-1,...arms(0)},t);
 man(440,1760,1.42,ME(4,{...HOOD,f:t<s6?'happy':t<s7+.2?'shock':t>and+.3?'laugh':'shock',lx:t<s6?1:.8,...(t>s7+.2?arms(s7-s6+.2):{}),top:'#7c4dbe'}),t);
 if(t>s6)for(let i=0;i<(t>and?14:0);i++){const k=((t-and)*.9+rnd(i))%1;txt(i%2?'7':'6',60+rnd(i+3)*960,1500-k*900,90+60*rnd(i+8),i%2?'#ffd23e':'#fff',{a:1-k,r:sin(t*4+i)*.3})}
 if(t>s6&&t<and+.4){const d=sin((t-s6)*11)*30;txt('6',330,1060+d,250,'#fff',{s:bk((t-s6+.05)/.2),a:1-ss(and,and+.4,t),r:-.08});if(t>s7-.05)txt('7',745,1060-d,250,'#ffd23e',{s:bk((t-s7+.05)/.2),a:1-ss(and,and+.4,t),r:.08})}},shake:t=>t>wt(6,5)?7:0});
SC.push({a:23.8,age:16.9,yr:2027,d(t){ // now
 const ip=wt(7,7),up=wt(7,9),no=wt(7,12),bt=wt(8,0),cn=wt(8,3);c.fillStyle=gr(0,1300,'#3a2a6b','#ff9a6b');c.fillRect(-60,-60,W+120,H+120);ci(540,1080,190,'#ffd98a',0);for(let i=0;i<20;i++){const a=.4+.6*sin(t*3+i*2);c.globalAlpha=Math.max(0,a)*.9;ci(rnd(i)*W,rnd(i+30)*760,4+3*rnd(i+5),'#fff',0);c.globalAlpha=1}
 for(let i=0;i<9;i++){const h=150+220*rnd(i+3);rr(i*130-40,1290-h,118,h+30,4);fs('#4b3b7c',7);for(let j=0;j<5;j++)if(rnd(i*5+j)>.4){c.fillStyle='#ffd98a';c.fillRect(i*130-18+(j%2)*42,1312-h+Math.floor(j/2)*48,24,28)}}
 rr(-40,1560,W+80,420,10);fs('#5e4a94',9);rr(-40,1530,W+80,50,8);fs('#7a64b8',9);
 const dead=t>up-.05,f=t<ip?'happy':t<bt?(dead?'sad':'happy'):t<cn?'happy':'laugh';
 man(390,1730,1.5,ME(5,{...HOOD,f,lx:t>ip-.1&&t<bt?1:0,ly:t>ip-.1&&t<bt?.5:-.1,aR:t<bt?[120,20]:[70,-120],aL:t>cn-.1?[-70,-120]:[-40,90],top:'#ff8a3d'}),t);
 const px=mix(1300,780,bk((t-ip+.9)/.4));at(px,1420+(t>bt?ss(bt,bt+.3,t)*30:0),.10+sin(t*1.5)*.02,1.02,()=>{pad_(1,dead?'#39404f':'#a9e2ff');c.save();c.translate(0,-16);if(!dead){face('happy',84,t,{ck:0});c.fillStyle='#e8e8ee';for(let i=0;i<13;i++){ci(-42+i*7,38+Math.abs(6-i)*-1+10,9,'#f3f3f7',0)}c.strokeStyle='#777';c.lineWidth=5;c.beginPath();c.arc(-30,0,28,0,7);c.moveTo(58,0);c.arc(30,0,28,0,7);c.stroke()}else{c.globalAlpha=.9;txt('UPDATE',0,-104,44,'#fff',{lw:0,w:800});txt("can't",0,-52,42,'#ff8d8d',{lw:0,w:800,s:bk((t-no+.4)/.25)});c.save();c.translate(0,62);ci(0,0,74,'#8fa3bd',0);face(t>bt?'happy':'sad',74,t,{ck:0,lx:-.8,ly:-.2});c.restore();c.globalAlpha=1}c.restore();c.lineWidth=4;c.strokeStyle='rgba(255,255,255,.7)';poly([[-120,-168],[-70,-110],[-88,-60],[-30,-20]],0);c.stroke();poly([[-70,-110],[-20,-128]],0);c.stroke();at(-104,130,.6,1,()=>{rr(-40,-14,80,28,8);fs('#ffe0b0',5)})});
 if(t>bt-.05){const k=ss(bt,cn+.25,t);at(390,880,0,bk((t-bt+.05)/.25),()=>{rr(-300,-74,600,148,30);fs('#fff',9);txt(k>=1?'YOU 17.0 ✓':'YOU: UPDATING...',0,-24,44,INK,{lw:0,w:800});rr(-250,16,500,34,17);fs('#e2e2ea',6);if(k>.02){rr(-250,16,500*k,34,17);fs('#45c86a',6)}});if(t>cn)conf(t,46)}}});
SC.push({a:29.78,d(t){ // question
 c.fillStyle=gr(0,1500,'#241150','#ff5f8a');c.fillRect(-60,-60,W+120,H+120);for(let i=0;i<26;i++){c.globalAlpha=.4+.5*sin(t*3+i);ci(rnd(i+70)*W,rnd(i+90)*700,3+3*rnd(i),'#fff',0);c.globalAlpha=1}ci(540,1330,230,'#ffd98a',0);hills(1400,40,'#6a2f86',100);hills(1530,30,'#40205f',700);
 [[0,'#ff8a3d',.62,130],[1,'#35b07a',.70,300],[2,'#fff',.80,470],[3,'#ff5a4e',.95,650],[5,'#ff8a3d',1.18,880]].forEach(([a,tp,s,x],i)=>{const j=Math.abs(sin(t*5+i*.7))*-22;man(x,1730+j,s*1.05,ME(a,{top:tp,f:i%2?'laugh':'happy',b:i,aR:[56,-104+sin(t*13+i)*18],aL:i==4?[-56,-100]:null}),t)})},top(t){const q=wt(9,0);txt('WHAT YEAR',W/2,300,122,'#fff',{s:bk((t-q+.1)/.25)});txt('WERE YOU',W/2,445,122,'#fff',{s:bk((t-wt(9,2)+.05)/.25)});txt('BORN?',W/2,615,184,'#ffd23e',{s:bk((t-wt(9,4)+.05)/.25)*(1+.02*sin(t*6))});if(t>wt(9,5)-.05)at(W/2,830+sin(t*7)*8,-.02,bk((t-wt(9,5)+.05)/.25),()=>{tag('Comment it 👇',0,0,62,'#fff',INK)})}});
// ---- small grey corners and paper grain, like a printed comic
const vg=c.createRadialGradient(W/2,H*.5,500,W/2,H*.5,1250);vg.addColorStop(0,'rgba(10,8,30,0)');vg.addColorStop(1,'rgba(10,8,30,.55)');
const HOT=/IPAD|TEENAGER|POKEMON|SPINNER|ELEVEN|FLOSS|VIDEO|LAPTOP|NOBODY|SIX|SEVEN|SEVENTEEN|CAN|AWAY/;
function cap(t){for(const l of TL.L){if(l.i==9)continue;l.w.forEach(([w,s],i)=>{const e=i+1<l.w.length?l.w[i+1][1]:Math.min(l.e+.25,(TL.L[l.i+1]||{s:99}).s);if(t<s-.02||t>=e-.02)return;const W_=w.toUpperCase().replace(/[.,]$/,'');const k=(t-s+.02)/.13,y=l.i<2?800:650;txt(W_,W/2,y,118,HOT.test(W_)?'#ffd23e':'#fff',{f:'AN',w:400,s:.72+.28*bk(k),lw:26})})}}
await Promise.all(['100px AN','900 100px MO','800 40px MO'].map(f=>document.fonts.load(f)));
window.INFO={dur:DUR,n:Math.round(DUR*30),shots:[]};
window.frame=(t,q)=>{let i=0;SC.forEach((s,j)=>{if(t>=s.a)i=j});const s=SC[i];c.setTransform(1,0,0,1,0,0);c.globalAlpha=1;
 const draw=(s,t)=>{c.save();const z=(1.03+.02*sin(t*.9))*(s.zoom?s.zoom(t):1)+.05*Math.exp(-(t-s.a)*7),sh=s.shake?s.shake(t):0;c.translate(W/2+sin(t*51)*sh,H/2+cos(t*43)*sh);c.scale(z,z);c.translate(-W/2,-H/2);s.d(t);c.restore();c.fillStyle=vg;c.fillRect(0,0,W,H);
  if(s.top)s.top(t);if(s.age){const k=bk((t-s.a-.05)/.28);txt(s.age==16.9?'17':String(s.age),W/2,s.age==16.9?250:235,235,'#ffd23e',{s:k*(1+.015*sin(t*5))});txt(s.age==16.9?'ALMOST':'YEARS OLD',W/2,s.age==16.9?92:400,62,'#fff',{s:k});tag(String(s.yr),W/2,s.age==16.9?420:492,44,'#ffd23e',INK,{s:bk((t-s.a-.2)/.28),rd:40})}};
 // a round window opens into the next scene
 const dt=t-s.a;if(i>0&&dt<.27){draw(SC[i-1],t);c.save();c.beginPath();c.arc(W/2,H*.62,1420*ss(0,1,dt/.27)+1,0,7);c.clip();draw(s,t);c.restore();c.lineWidth=18;c.strokeStyle=INK;c.beginPath();c.arc(W/2,H*.62,1420*ss(0,1,dt/.27)+1,0,7);c.stroke()}else draw(s,t);
 cap(t);return cv.toDataURL('image/jpeg',q)};
window.ready=1;
