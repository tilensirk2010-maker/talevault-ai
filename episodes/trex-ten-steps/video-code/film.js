import {state,E,K,W} from './rex.js';const {T,V,g,clamp,lerp,ez,outline,W:w,H:h}=E;const sin=Math.sin,cos=Math.cos;
const TL=await(await fetch('rex/tl.json')).json(),L=TL.L,N=Math.round(TL.dur*30);window.INFO={dur:TL.dur,shots:[]};
const word=(i,x)=>L[i].w.find(q=>q[0].toLowerCase().startsWith(x))[1];
const NAME=['','SHAPE','SKIN','COLOR','JUNGLE','SHADOWS','NIGHT','WATER','MIST','RAIN','ANGER'];
// when each picture starts
const CH=[[0,10],[L[1].s+.10,0]];for(let i=1;i<=9;i++)CH.push([L[i+2].w[1][1]-.05,i]);const RO=L[12].e+.10;
const WP=.55,A=L[13].s,B=L[14].s;
// walking clock: stands at the start (roar), walks, stops for the roar, walks again
const ramp=[[0,0],[2.3,0],[3.1,1],[RO-1.1,1],[RO-.2,0],[RO+2.5,0],[RO+3.3,1],[TL.dur-1.1,1],[TL.dur-.2,0],[TL.dur+1,0]];const v=t=>{for(let i=1;i<ramp.length;i++)if(t<=ramp[i][0])return lerp(ramp[i-1][1],ramp[i][1],(t-ramp[i-1][0])/(ramp[i][0]-ramp[i-1][0]));return 0};
const cum=[0];for(let i=1;i<=N*2+60;i++)cum.push(cum[i-1]+v((i-.5)/60)/60);const at=t=>{const q=clamp(t*60,0,cum.length-1),i=Math.floor(q);return lerp(cum[i],cum[Math.min(i+1,cum.length-1)],q-i)};
const c1=at(RO),k1=Math.round(c1/K.TC)*K.TC/c1,c2=at(TL.dur)-c1,k2=Math.round(c2/K.TC)*K.TC/c2;const walk=t=>.06*K.TC+(t<RO?at(t)*k1:c1*k1+(at(t)-c1)*k2);
const roarAt=(t,a)=>{const u=t-a;return u<0?0:clamp(u/.28)*(1-ez((u-1.75)/.6))*(1+.05*sin(u*34)*clamp(u*3))};
const txt=(s,x,y,p,c,f='Bangers',lw=.16)=>outline(s,x,y,p,c,f,lw,'#0b0f14');
window.frame=(t,q=.93)=>{const wt=walk(t),u=t;let cur=10,prev=null,k=1;for(let i=0;i<CH.length;i++)if(t>=CH[i][0]){cur=CH[i][1];if(i&&t<CH[i][0]+WP){prev=CH[i-1][1];k=(t-CH[i][0])/WP}else prev=null}if(t>=RO-.05)cur=10;
 const r0=Math.max(roarAt(t+.35,0),roarAt(t,RO)),end=roarAt(t,TL.dur-.55);const ro=Math.max(r0,end);
 const ld=(q)=>[[-.34*ro+.10*sin(q*.5),.02*sin(q*.7)]][0];K.pose(wt,{jaw:clamp(.30+.06*sin(u*1.9)+ro),roar:ro,look:ld(u)});
 // every step shakes the ground a little
 const ph=(wt/K.TC*2)%1,ft=Math.exp(-ph*9)*v(t);const sh=.012*ft+.030*Math.min(1,ro);const sx=sh*sin(u*71),sy=sh*sin(u*83+1)-.02*ft;const z=ez(clamp(ro));
 E.look([-3.6+.10*sin(u*.31)+sx,1.4+.05*sin(u*.43)+sy,11.8-.8*z],[.72-.10*z+sx*2,3.92+.22*z+sy*2,1.2],41-3.2*z,.004*sin(u*.5)+sh*.25*sin(u*57));
 const f1=(t-RO-.10),fl=f1>0?Math.exp(-f1*5):0,off=wt*K.SPD,o={off,flash:fl};
 const cut=(n,x0,x1)=>{g.save();g.beginPath();g.rect(x0,0,x1-x0,h);g.clip();state(n,t,o);g.restore()};let X=null;
 if(t>=A+.15&&t<B+.35){const a=t-A-.15;const kx=a<.5?lerp(-.02,.5,ez(a/.5)):t>B-.1?lerp(.5,-.02,ez((t-B+.1)/.45)):.44+.12*sin((a-.5)*2.4);X=kx*w;if(X>1)cut(0,0,X);if(X<w-1)cut(10,Math.max(0,X),w)}
 else if(prev!=null){X=ez(k)*w;cut(prev,X,w);if(X>1)cut(cur,0,X)}else state(cur,t,o);
 if(X!=null&&X>0&&X<w){g.save();const G=g.createLinearGradient(X-46,0,X+46,0);G.addColorStop(0,'rgba(255,255,255,0)');G.addColorStop(.5,'rgba(255,255,255,.55)');G.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=G;g.fillRect(X-46,0,92,h);g.fillStyle='#fff';g.fillRect(X-3,0,6,h);g.restore()}
 // words
 const G=g.createLinearGradient(0,0,0,520);G.addColorStop(0,'rgba(0,0,0,.42)');G.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=G;g.fillRect(0,0,w,520);
 const i=L.findIndex((l,j)=>t>=l.s-.05&&t<(j+1<L.length?L[j+1].s-.05:99));
 const cap=(ws,y,p,mw=960)=>{g.font=`700 ${p}px Fredoka`;const sp=p*.36;const rows=[[]];let W0=0;for(const q of ws){const m=g.measureText(q[0]).width;if(W0+m>mw){rows.push([]);W0=0}rows.at(-1).push([q[0],m,q[1]]);W0+=m+sp}rows.forEach((r,j)=>{let x=w/2-(r.reduce((a,b)=>a+b[1]+sp,-sp))/2;for(const[s,m,tt]of r){if(t>=tt-.04){const n=t<tt+.28;g.save();const pop=1+.16*Math.max(0,1-(t-tt)/.16);g.translate(x+m/2,y+j*p*1.12);g.scale(pop,pop);txt(s,0,0,p,n?'#ffd84a':'#ffffff','Fredoka',.17);g.restore()}x+=m+sp}})};
 if(i>=3&&i<=12){const n=i-2;const a=clamp((t-L[i].s+.05)/.18),y=lerp(-30,0,1-(1-a)**3);g.save();g.globalAlpha=a;const bw=62,x0=w/2-(10*bw+9*10)/2;for(let j=0;j<10;j++){g.fillStyle=j<n?'#ffd84a':'rgba(255,255,255,.30)';g.beginPath();g.roundRect(x0+j*(bw+10),186+y,bw,12,6);g.fill()}txt(`${n}. ${NAME[n]}`,w/2,325+y,132,n==10?'#ff4a3a':'#ffffff');g.restore();const ws=L[i].w.slice(i==12?2:1);if(!(n==10&&t>RO))cap(ws,405,54)}
 else if(i>=0)cap(L[i].w,i==14?270:300,i==14?74:80);
 return E.jpg(q)};window.ready=1;
