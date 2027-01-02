const {chromium}=require('playwright'),fs=require('fs');
let sd=7;const R=()=>(sd=(sd*16807)%2147483647)/2147483647;
// ---------- tower: metres -> px, origin at base centre
function tower(S){const H=300,o=[];const hw=y=>y<57?62-(62-35)*Math.pow(y/57,.85):y<115?34-(34-19)*Math.pow((y-57)/58,.85):3.2+15*Math.exp(-(y-115)/48);
 const inn=y=>y<57?37-(37-19)*Math.pow(y/57,.9):y<115?17-(17-8.5)*Math.pow((y-57)/58,.9):Math.max(0,7.5*(1-(y-115)/75));
 const P=(x,y)=>`${(x*S).toFixed(1)},${(-y*S).toFixed(1)}`;const ln=(a,b,w,c)=>o.push(`<path d="M${a}L${b}" stroke="${c}" stroke-width="${w}" fill="none"/>`);
 const seg=[[0,57],[57,115],[115,276]];
 for(const sg of[-1,1])for(const[a,b]of seg){const L=[],I=[];for(let i=0;i<=24;i++){const y=a+(b-a)*i/24;L.push(P(sg*hw(y),y));I.unshift(P(sg*inn(y),y))}
  o.push(`<polygon points="${L.concat(I).join(' ')}" fill="${sg<0?'#8d8d8d':'#5d5d5d'}" stroke="#161616" stroke-width="5" stroke-linejoin="round"/>`);
  let y=a;while(y<b-1){const d=Math.max(5,(hw(y)-inn(y))*.62),z=Math.min(b,y+d);const A=P(sg*hw(y),y),B=P(sg*inn(y),y),C=P(sg*hw(z),z),D=P(sg*inn(z),z);ln(A,D,3.4,'#141414');ln(B,C,3.4,'#141414');ln(C,D,3.4,'#141414');ln(P(sg*(hw(y)+inn(y))/2,y),P(sg*(hw(z)+inn(z))/2,z),2,'#e9e9e9');y=z}}
 // arch
 o.push(`<path d="M${P(-37,2)} Q${P(-31,42)} ${P(0,43)} Q${P(31,42)} ${P(37,2)}" fill="none" stroke="#161616" stroke-width="15"/><path d="M${P(-37,2)} Q${P(-31,42)} ${P(0,43)} Q${P(31,42)} ${P(37,2)}" fill="none" stroke="#bdbdbd" stroke-width="5" stroke-dasharray="5 6"/>`);
 const pl=(y,w,h)=>{o.push(`<rect x="${-w*S}" y="${-(y+h)*S}" width="${2*w*S}" height="${h*S}" fill="#c9c9c9" stroke="#141414" stroke-width="5"/>`);for(let x=-w+2;x<w-1;x+=3.2)ln(P(x,y+1),P(x,y+h-1),2.2,'#333')};
 pl(54,39,7);pl(113,22,6);pl(274,5.5,5);
 o.push(`<path d="M${P(-3.5,279)}L${P(-2.5,288)}Q${P(0,293)} ${P(2.5,288)}L${P(3.5,279)}Z" fill="#777" stroke="#141414" stroke-width="4"/>`);ln(P(0,290),P(0,312),6,'#141414');
 for(const x of[-50,50])o.push(`<rect x="${(x-15)*S}" y="${-4*S}" width="${30*S}" height="${6*S}" fill="#cfcfcf" stroke="#141414" stroke-width="5"/>`);
 return o.join('')}
const PS=["The Eiffel Tower was built for a great fair. It was never meant to stay for ever. But it is still here, and it is not getting any younger.","The iron is tired. The paint is old. Every few years a small army of men must climb up and paint all of it again, by hand.","Who pays for all of this? The city does. The city looks at the bill, looks at the tower, and sits down for a moment.","Some people love the tower. Some people say it is a very tall lamp that somebody forgot to take home.","A man in a good suit read this page twice yesterday. Then he smiled and ordered another coffee.","What should happen now? Nobody knows. Seven thousand tons of iron do not simply walk away. Or do they?","The weather: rain in the morning, more rain after lunch. Take a hat.","Lost: one grey glove, left hand, near the river. The right glove is very sad."];
let pi=0;const para=()=>PS[pi++%PS.length];
const torn=(x0,x1,y,a,st=9)=>{let s='';for(let x=x0;x<=x1;x+=st)s+=`L${x},${(y+Math.sin(x/90)*a*.8+(R()-.5)*a).toFixed(1)} `;return s};
const INK='#161514';
// ---------- man
const man=`<g stroke="${INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">
<path d="M-60,2000 L-40,1560 Q-20,1400 150,1350 L330,1275 L560,1275 L735,1350 Q830,1400 850,1560 L880,2000Z" fill="url(#coat)"/>
<path d="M322,1262 L445,1500 L566,1262Z" fill="#f2f0ea"/>
<path d="M330,1120 L330,1290 Q445,1380 560,1290 L560,1120Z" fill="url(#neck)"/>
<path d="M318,1232 L300,1310 L402,1392 L446,1340 L490,1392 L592,1310 L572,1232 Q540,1300 446,1338 Q350,1300 318,1232Z" fill="#fbfaf6"/>
<path d="M418,1345 L474,1345 L492,1392 L462,1420 L430,1420 L400,1392Z" fill="var(--red)"/>
<path d="M432,1420 L460,1420 L500,1720 L446,1800 L392,1720Z" fill="var(--red)"/>
<path d="M300,1290 L150,1352 L212,1500 L168,1530 L446,1960 L446,1800 Q330,1560 300,1290Z" fill="url(#lap)"/>
<path d="M592,1290 L740,1352 L680,1500 L724,1530 L446,1960 L446,1800 Q562,1560 592,1290Z" fill="url(#lap2)"/>
<path d="M232,905 Q176,880 178,960 Q182,1040 246,1040Z" fill="url(#skin)"/><path d="M658,905 Q714,880 712,960 Q708,1040 644,1040Z" fill="url(#skin2)"/>
<path d="M236,800 L236,985 Q244,1120 330,1190 Q400,1240 446,1240 Q492,1240 562,1190 Q648,1120 656,985 L656,800Z" fill="url(#skin)"/>
<path d="M236,790 L236,965 Q262,930 262,800Z M656,790 L656,965 Q630,930 630,800Z" fill="#2a2827"/>
</g>
<g fill="none" stroke="${INK}" stroke-linecap="round" stroke-linejoin="round">
<path d="M262,1060 Q300,1160 372,1198" stroke="#8b8883" stroke-width="5"/><path d="M630,1000 Q640,1120 540,1186 Q600,1110 606,1010Z" fill="#8f8c87" stroke="none" opacity=".75"/>
<ellipse cx="350" cy="935" rx="50" ry="30" fill="#fff" stroke-width="7"/><ellipse cx="542" cy="935" rx="50" ry="30" fill="#fff" stroke-width="7"/>
<circle cx="370" cy="932" r="23" fill="${INK}" stroke="none"/><circle cx="562" cy="932" r="23" fill="${INK}" stroke="none"/><circle cx="378" cy="922" r="7" fill="#fff" stroke="none"/><circle cx="570" cy="922" r="7" fill="#fff" stroke="none"/>
<path d="M296,926 Q350,884 404,926 L404,908 Q350,868 292,912Z" fill="#bcb8b1" stroke-width="7"/><path d="M488,926 Q542,884 596,926 L600,912 Q542,868 488,908Z" fill="#a9a59e" stroke-width="7"/>
<path d="M286,896 Q350,868 414,900" stroke-width="20"/><path d="M482,874 Q548,836 616,868" stroke-width="20"/>
<path d="M452,930 Q470,990 486,1014 Q488,1046 446,1046 Q416,1046 410,1030" stroke-width="8"/>
<path d="M352,1108 Q440,1138 560,1076" stroke-width="11"/><path d="M548,1060 Q574,1066 574,1092" stroke-width="7"/><path d="M412,1152 Q450,1162 490,1146" stroke="#77736d" stroke-width="6"/>

</g>
<g stroke="${INK}" stroke-width="8" stroke-linejoin="round"><path d="M248,800 L262,560 Q270,500 350,520 Q446,560 542,520 Q622,500 630,560 L644,800Z" fill="url(#hat)"/>
<path d="M250,772 L256,690 Q446,742 636,690 L642,772Z" fill="#0f0e0e"/>
<path d="M130,790 Q118,742 200,752 Q446,812 692,752 Q774,742 762,790 Q740,846 446,852 Q152,846 130,790Z" fill="url(#hat)"/></g>`;
const X=822,Y=1440; // where the tower stands
const arm=`<g stroke="${INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">
<path d="M640,2000 L716,1700 L950,1700 L1030,2000Z" fill="url(#coat)"/><path d="M712,1642 L954,1642 L960,1712 L706,1712Z" fill="#fbfaf6"/>
<path d="M722,1540 L734,1655 L934,1655 L962,1530Z" fill="url(#skin)"/><path d="M718,1462 Q718,1428 749,1428 Q780,1428 780,1462 L778,1570 Q776,1600 749,1600 Q722,1600 720,1570Z" fill="url(#skin)"/><path d="M732,1524 Q749,1534 766,1524" fill="none" stroke="#6d6963" stroke-width="5"/><path d="M780,1462 Q780,1428 811,1428 Q842,1428 842,1462 L840,1570 Q838,1600 811,1600 Q784,1600 782,1570Z" fill="url(#skin)"/><path d="M794,1524 Q811,1534 828,1524" fill="none" stroke="#6d6963" stroke-width="5"/><path d="M842,1462 Q842,1428 873,1428 Q904,1428 904,1462 L902,1570 Q900,1600 873,1600 Q846,1600 844,1570Z" fill="url(#skin)"/><path d="M856,1524 Q873,1534 890,1524" fill="none" stroke="#6d6963" stroke-width="5"/><path d="M904,1462 Q904,1428 935,1428 Q966,1428 966,1462 L964,1570 Q962,1600 935,1600 Q908,1600 906,1570Z" fill="url(#skin)"/><path d="M918,1524 Q935,1534 952,1524" fill="none" stroke="#6d6963" stroke-width="5"/><path d="M728,1600 Q668,1560 640,1500 Q626,1452 664,1444 Q694,1442 708,1484 Q722,1530 760,1560" fill="url(#skin)"/></g>`;
const defs=`<defs>
<linearGradient id="coat" x1="0" x2="1"><stop offset="0" stop-color="#5a5856"/><stop offset=".45" stop-color="#343231"/><stop offset="1" stop-color="#1f1e1d"/></linearGradient>
<linearGradient id="lap" x1="0" x2="1" y2="1"><stop offset="0" stop-color="#6a6765"/><stop offset="1" stop-color="#3a3836"/></linearGradient><linearGradient id="lap2" x1="0" x2="1"><stop offset="0" stop-color="#4a4846"/><stop offset="1" stop-color="#2b2a28"/></linearGradient>
<linearGradient id="skin" x1="0" x2="1"><stop offset="0" stop-color="#f6f3ec"/><stop offset=".55" stop-color="#d9d5cd"/><stop offset="1" stop-color="#a19d96"/></linearGradient><linearGradient id="skin2"><stop offset="0" stop-color="#a5a19a"/><stop offset="1" stop-color="#8f8b85"/></linearGradient>
<linearGradient id="neck" y2="1" x2="0"><stop offset="0" stop-color="#75726c"/><stop offset="1" stop-color="#c9c5bd"/></linearGradient>
<linearGradient id="hat" x1="0" x2="1"><stop offset="0" stop-color="#8d8a86"/><stop offset=".4" stop-color="#5b5956"/><stop offset="1" stop-color="#2b2a29"/></linearGradient>
<filter id="cut" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="11" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".03" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="d" in2="n" scale="9" result="e"/><feFlood flood-color="#fffdf6"/><feComposite in2="e" operator="in" result="w"/><feGaussianBlur in="e" stdDeviation="9" result="b"/><feOffset in="b" dx="14" dy="18" result="s"/><feFlood flood-color="#1a120a" flood-opacity=".5"/><feComposite in2="s" operator="in" result="sh"/><feMerge><feMergeNode in="sh"/><feMergeNode in="w"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="ps" x="-10%" y="-20%" width="120%" height="150%"><feDropShadow dx="6" dy="12" stdDeviation="8" flood-color="#1a120a" flood-opacity=".5"/></filter></defs>`;
const roofs=()=>{let s='';for(let x=-20;x<1100;){const w=70+R()*90,h=120+R()*170,g=90+R()*80|0,y=1560-h;s+=`<path d="M${x},2000 V${y+50} L${x+12},${y} H${x+w-12} L${x+w},${y+50} V2000Z" fill="rgb(${g},${g},${g})" stroke="#222" stroke-width="5"/>`;for(let yy=y+75;yy<1560;yy+=52)for(let xx=x+16;xx<x+w-22;xx+=32)s+=`<rect x="${xx}" y="${yy}" width="15" height="28" fill="#2c2c2c"/>`;s+=`<rect x="${x+w*.3}" y="${y-34}" width="16" height="36" fill="#333"/>`;x+=w}return s};
const sc=1010/312;
const html=`<style>*{margin:0;box-sizing:border-box}body{width:1080px;height:1920px;overflow:hidden;--red:#e0261c;background:#d9cba9;position:relative;font-family:'Liberation Serif'}
.np{position:absolute;left:-60px;top:-30px;width:1200px;height:2000px;background:linear-gradient(95deg,#efe5cb,#e6d9b8 48%,#d4c59f 50%,#eadfc2 53%,#e5d8b7);transform:rotate(-2deg);padding:56px 100px 56px 112px;color:#2a2620}
h1{font-size:84px;letter-spacing:2px;text-align:center;font-weight:700;border-bottom:6px double #2a2620;padding-bottom:8px}h3{display:flex;justify-content:space-between;font-size:25px;font-weight:400;border-bottom:3px solid #2a2620;padding:8px 4px}
h2{font-size:100px;line-height:.95;margin:20px 0 14px;font-weight:700;letter-spacing:-2px}.c{column-count:4;column-gap:22px;font-size:20px;line-height:1.2;text-align:justify;height:1500px;opacity:.82;overflow:hidden}
svg{position:absolute;left:0;top:0}.st{position:absolute;background:#fffdf5;color:#15120f;box-shadow:5px 10px 14px rgba(20,12,5,.5)}</style>
<div class=np><h1>The Morning Paper</h1><h3><span>PARIS</span><span>Price: 2 coins</span><span>1925</span></h3><h2>EIFFEL TOWER:<br>TOO EXPENSIVE?</h2><div class=c>${Array.from({length:60},()=>'<p>'+para(44)+'</p>').join('')}</div></div>
<svg id=A width=1080 height=1920>${defs}
<g filter="url(#ps)"><path d="M-20,2000 V1330 ${torn(-20,1100,1300,34)} V2000Z" fill="#fffdf6"/></g><clipPath id=k><path d="M-20,2000 V1350 ${torn(-20,1100,1322,30)} V2000Z"/></clipPath><g clip-path="url(#k)"><rect y=1200 width=1080 height=800 fill="#c9c9c9"/>${roofs()}</g></svg>
<svg id=B width=1080 height=1920>${defs}<g filter="url(#cut)">${man}</g></svg>
<svg id=C width=1080 height=1920>${defs}<g filter="url(#cut)"><g transform="translate(${X},${Y}) rotate(3)">${tower(sc)}<rect x=-222 y=6 width=444 height=52 rx=8 fill='#4a4846' stroke='#161514' stroke-width=8 /><rect x=-206 y=16 width=412 height=9 fill='#8d8a86'/></g></g><g filter="url(#cut)">${arm}</g></svg>
<svg id=D width=1080 height=1920>${defs}<path d="M866,800 Q800,840 764,944" fill="none" stroke="#f4efe0" stroke-width="9"/><path d="M866,800 Q800,840 764,944" fill="none" stroke="#2a2018" stroke-width="4"/><path d="M846,806 Q868,822 890,806" fill="none" stroke="#2a2018" stroke-width="6"/><g transform="translate(880,925) rotate(-9) scale(.9)" filter="url(#ps)"><path d="M-178,0 L-120,-74 H178 V74 H-120Z" fill="#e0261c" stroke="#fffdf6" stroke-width="10" stroke-linejoin="round"/><circle cx="-128" r="14" fill="#2a1a12"/><text x="28" y="33" text-anchor="middle" font-family="Liberation Serif" font-weight="700" font-size="94" fill="#fffdf6" letter-spacing="2">SOLD</text></g></svg>
<div class=st style="left:36px;top:1562px;padding:10px 26px;font-size:68px;font-weight:700;letter-spacing:3px;transform:rotate(-4deg)">PARIS, FRANCE</div>
<div class=st style="left:120px;top:1662px;padding:8px 22px;font:700 48px 'Courier 10 Pitch','Liberation Mono';background:#1b1917;color:#f6f0e0;letter-spacing:6px;transform:rotate(2deg)">1925</div>`;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.waitForTimeout(300);await p.screenshot({path:'raw.png'});await b.close()})()
