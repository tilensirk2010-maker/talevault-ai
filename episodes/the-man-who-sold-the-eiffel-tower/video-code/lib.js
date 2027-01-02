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
const body=`<g stroke="${INK}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round">
<path d="M-60,2000 L-40,1560 Q-20,1400 150,1350 L330,1275 L560,1275 L735,1350 Q830,1400 850,1560 L880,2000Z" fill="url(#coat)"/>
<path d="M322,1262 L445,1500 L566,1262Z" fill="#f2f0ea"/>
<path d="M330,1120 L330,1290 Q445,1380 560,1290 L560,1120Z" fill="url(#neck)"/>
<path d="M318,1232 L300,1310 L402,1392 L446,1340 L490,1392 L592,1310 L572,1232 Q540,1300 446,1338 Q350,1300 318,1232Z" fill="#fbfaf6"/>
<path d="M418,1345 L474,1345 L492,1392 L462,1420 L430,1420 L400,1392Z" fill="var(--red)"/>
<path d="M432,1420 L460,1420 L500,1720 L446,1800 L392,1720Z" fill="var(--red)"/>
<path d="M300,1290 L150,1352 L212,1500 L168,1530 L446,1960 L446,1800 Q330,1560 300,1290Z" fill="url(#lap)"/>
<path d="M592,1290 L740,1352 L680,1500 L724,1530 L446,1960 L446,1800 Q562,1560 592,1290Z" fill="url(#lap2)"/>
</g>`;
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
