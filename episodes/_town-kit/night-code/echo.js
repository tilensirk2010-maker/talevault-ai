import * as K from './nt.js';const {T,V,s,P,seed,rr,clamp,lerp,ez,eo,eb,box,cyl,M,paint,g,pi,sin,cos,wd,S0,E0,plane,glow,big,big0,over,obj,who,kid,on,put,lite,fl,wood,tile,paper,room,win,house,tree,lamp,street,board,bub,chip,puff,flash,tx,DAY,EVE,NIG,DIM,INS,LAMP,RAIN,GOLDH,PINK,COOL,S,at,aft,A,cu,md,two,vw,mk,hnd,inn,ball,cone,table,door,frame,sofa,rug,clock,fridge,umb,letter,boat,beast,ANI,goose,frog,bird,pos,rain,conf,hearts,notes,shake,dark,wl,KIT,BEDR,LIV,HAL,GRS,SQ,ROAD,SEA,CLS,SHOP,SHIN,fence,cookie,bill,snow,dog,plate,cake,bed,chair,desk,sign,person,school,eyes}=K;
K.words({font:'Titan',on:'#7affc8',px:80,dark:'#102a40',max:15,y:1550});
const MIST={...DAY,top:'#4a90d8',bot:'#dff0f8',haze:'#d0e6f4',hk:.004},G=obj(),VIL=SQ({s:2,n:7}),VB=obj(),TOP=obj(),LV=LIV(1,{c:'#4a8a7a'}),YD=ROAD({s:1});
// mountain
const mt=(P,x,y,z,r,h,c,sn='#fff')=>{const m=new T.Mesh(new T.ConeGeometry(r,h,7,1),M(c,{flatShading:true}));m.position.set(x,y+h/2,z);m.castShadow=m.receiveShadow=true;P.add(m);const n=new T.Mesh(new T.ConeGeometry(r*.34,h*.34,7,1),M(sn,{flatShading:true}));n.position.set(x,y+h*.835,z);P.add(n);return m};
fl(G,500,500,M('#7ac86a'),0,-.04,-60);mt(G,0,0,-60,34,54,'#7a8a9a');mt(G,-34,0,-74,26,36,'#8a9aa8');mt(G,36,0,-78,28,40,'#8494a4');for(let i=0;i<12;i++)tree(G,-16+((i*7.3)%32),-14-((i*5)%14),1.1,'#3a8a5a');
// town from above, used for both sides
const town=(P)=>{fl(P,300,300,M('#7ac86a'),0,0,0);const HC=['#fff0d8','#ffe0c8','#f8e8c8'];for(let i=0;i<18;i++)house(P,-30+((i*11.7)%60),-6-((i*13.1)%52),HC[i%3],'#d84a3a',.9,(i%3-1)*.4);box(7,18,7,'#fff4e0',0,9,-22,P,.1);cone(5.6,12,'#d84a3a',0,24,-22,P,4).rotation.y=pi/4;box(.4,3,.4,'#ffd24a',0,31,-22,P);box(1.6,.4,.4,'#ffd24a',0,31,-22,P);for(let i=0;i<14;i++)tree(P,-28+((i*9.1)%56),-2-((i*17)%56),1)};town(VB);
const rockM=M('#8a96a4',{flatShading:true,roughness:.95});seed(9);for(let i=0;i<26;i++){const m=new T.Mesh(new T.DodecahedronGeometry(rr(2,4.5),0),rockM);m.position.set(rr(-16,16),-3.4,rr(-5,5));m.castShadow=m.receiveShadow=true;TOP.add(m)}box(40,1.4,11,rockM,0,-.7,0,TOP,.5);fl(TOP,1,1,rockM,0,-9,0);
const WALLM=obj();{const g=new T.PlaneGeometry(40,60,20,30),p=g.attributes.position;seed(3);for(let i=0;i<p.count;i++)p.setZ(i,rr(-.9,.9));const m=new T.Mesh(g,rockM);m.position.set(0,20,-4);m.rotation.x=-.35;m.receiveShadow=true;WALLM.add(m);for(let i=0;i<9;i++)box(rr(2,4),.7,2.4,rockM,rr(-4,4),1+i*3.4,-1.6-i*1.15,WALLM,.15)}
const LE=kid({top:'#ffca3a',leg:'#3a6a8a',hair:'braids',hairC:'#7a3a1a',bow:'#ff5a7a'}),EC=kid({top:'#3a8aff',leg:'#8a5a3a',hair:'braids',hairC:'#7a3a1a',bow:'#ff5a7a'}),DA=who({top:'#4ab08a',leg:'#3a3a4a',hairC:'#7a3a1a',beard:'#7a3a1a'});
const sand=(p,sd)=>hnd(p,sd,q=>{box(1.1,.25,.8,'#f0d090',0,.3,.1,q,.1);box(1.15,.12,.85,'#6ac84a',0,.48,.1,q,.04);box(1.1,.25,.8,'#f0d090',0,.65,.1,q,.1)}),s1=sand(LE,1),s2=sand(EC,-1);
// echo word, big rings
const ring=(u,c='255,255,255')=>over(g=>{for(let i=0;i<4;i++){const v=u*.9-i*.25;if(v<=0||v>1.3)continue;g.strokeStyle=`rgba(${c},${.55*(1-v/1.3)})`;g.lineWidth=14;g.beginPath();g.arc(540,800,120+v*620,0,7);g.stroke()}});
const front=(t,k,f=46)=>{on(G);vw([0,6,15],[0,6.4,13],[0,15,-30],[0,16,-30],k,f)};
S(0,0,MIST,(u,k,t)=>{on(G);A(LE,0,0,pi,t,'happy',{l:[1.9,-.35],r:[1.9,-.35]});vw([.6,4.4,13],[.5,4.4,11.5],[0,9,-20],0,k,50);big0('HELLO!',300,230,'#fff');ring(u,'122,255,200')});
S(1,0,MIST,(u,k,t)=>{on(G);A(LE,0,0,pi,t,'happy',{l:[1.9,-.35],r:[1.9,-.35]});vw([.5,4.4,11.5],[.3,5,10],[0,9,-20],[0,13,-30],k,50);big('HELLO!',300,220,'#fff',t-wd(1,'hello')+.05);ring(t-wd(1,'hello'))});
S(2,0,MIST,(u,k,t)=>{on(G);if(u<.1);A(LE,.0,0,.1,t,'shock');cu(LE,k,{d:11,a:0,h:-.6,dn:-.4});big('YOU ARE LATE.',330,170,'#7affc8',u);ring(u,'122,255,200')});
const da=wd(3,'dad')-.15;
S(3,0,MIST,(u,k,t)=>{on(G);if(t<da){front(t,k);big('HELLO...',300,200,'#fff',t-.3);big('hello...',480,130,'#dff0f8',u-.6)}else{A(DA,0,0,.25,t,'grin',{k:3,l:[2.5,.4],r:[2.5,.4]});md(DA,k,{d:13,a:-.1,h:-.4});big("I'M THE BEST!",300,160,'#fff',t-wd(3,"i'm")+.05)}});
S(4,0,MIST,(u,k,t)=>{on(G);A(DA,0,0,.1,t,'sad',{hx:.3});md(DA,k,{d:12.5,a:0});big('NO.',300,300,'#7affc8',u+.04);ring(u,'122,255,200')});
const TW=mk(q=>{const c=clock(q,0,9,-5.7,2.2);c(5,0)});
S(5,0,EVE,(u,k,t)=>{on(LV,TW);A(LE,0,2,.1,t,'think');vw([0,6.4,16],[0,6.2,14],[0,5.6,0],0,k,42);big('5:00',300,230,'#fff',t-wd(5,'five')+.05)});
S(6,0,EVE,(u,k,t)=>{on(G);A(LE,0,0,pi,t,'shock');vw([.5,4.4,12],[.3,5,10],[0,9,-20],[0,13,-30],k,50);big('LENA!',300,240,'#7affc8',u);big('WHERE ARE YOU?',490,130,'#fff',t-wd(6,'where')+.05);ring(u,'122,255,200')});
S(7,0,EVE,(u,k,t)=>{on(G);A(LE,0,0,.2,t,'talk',{l:[1.9,-.35],r:[1.9,-.35]});cu(LE,k,{d:11.5,a:-.1,dn:.2});big('WHO ARE YOU?',300,160,'#fff',t-wd(7,'who')+.05)});
S(8,0,EVE,(u,k,t)=>{front(t,k);big('WHO ARE YOU?',340,160,'#7affc8',u);ring(u,'122,255,200')});
S(9,0,EVE,(u,k,t)=>{on(G);A(LE,0,0,.1,t,t>wd(9,'or')?'scared':'think');cu(LE,k,{d:lerp(11,8.5,k),a:.1});big('REPEAT?',300,200,'#fff',t-wd(9,'repeat')+.05,{e:wd(9,'or')-wd(9,'repeat')-.1});big('OR ASK?',300,210,'#7affc8',t-wd(9,'ask')+.05)});
const cl=wd(10,'climb')-.4;
S(10,0,DAY,(u,k,t)=>{if(t<cl){on(G,s1);A(LE,-2+u*1.5,0,pi/2+.3,t,'determined',{w:.9});LE.arm(1,1.5,.1);md(LE,k,{d:12.5,a:-.9});big('SANDWICH',300,200,'#ffca3a',t-wd(10,'sandwich')+.05)}else{on(WALLM,s1);const y=(t-cl)*2.4+3;A(LE,.3,-4-.365*(y-17)+1.9,pi+.2,t,'determined',{y:y,l:[2.4+.5*sin(t*8),.1],r:[2.4-.5*sin(t*8),.1]});s1.visible=false;vw([3.5,y+4,-4-.365*(y-17)+14],0,[0,y+3,-4-.365*(y-17)],0,0,46);big('2 HOURS',300,210,'#fff',t-wd(10,'two')+.05)}});
S(11,0,GOLDH,(u,k,t)=>{on(VB);VB.position.set(0,-26,-34);A(LE,0,3,pi,t,'shock',{y:-.4});on(TOP);vw([1,7,17],[.5,7,13],[0,-3,-26],[0,-6,-26],k,52);big('A TOWN?!',300,210,'#7affc8',t-wd(11,'town')+.05)});
S(11,'church',GOLDH,(u,k,t)=>{on(VB);VB.position.set(0,0,0);vw([8,26,22],[5,22,14],[0,10,-22],0,k,48);big('THE SAME!',300,210,'#fff',u-.1)});
const sw=wd(12,'sandwich')-.3;
S(12,0,GOLDH,(u,k,t)=>{on(TOP);const r=ez(u/1.6);if(t>sw-.4)on(s2);A(EC,0,-3.6,0,t,'determined',{y:lerp(-5,-.4,r),l:t>sw-.4?[1.5,.1]:[2.5,.2],r:[2.5-1.5*r,.2]});vw([.6,4.6,9],[.4,4.3,8],[0,2.6,-4],0,k,46);big('A SANDWICH',300,180,'#ffca3a',t-sw)});
S(13,0,GOLDH,(u,k,t)=>{on(TOP,s1,s2);A(LE,-1.5,0,1.1,t,'shock',{r:[1.3,.1],y:-.4});A(EC,1.5,0,-1.1,t,'grin',{k:13,l:[1.3,.1],y:-.4});two(LE,EC,k,{d:12,a:0});big('MY ECHO!',300,200,'#3a8aff',t-wd(13,'echo')+.05)});
S(14,0,GOLDH,(u,k,t)=>{on(TOP,s1,s2);A(LE,-1.5,0,1.1,t,'annoyed',{k:14,r:[1.3,.1],y:-.4});A(EC,1.5,0,-1.1,t,'annoyed',{l:[1.3,.1],y:-.4});two(LE,EC,k,{d:11,a:0});big('NO. MINE!',300,200,'#ffca3a',t-wd(14,'mine')+.05)});
S(15,0,GOLDH,(u,k,t)=>{on(TOP,s1,s2);A(LE,-1.3,0,.1,t,'determined',{r:[1.3,.1],y:-.4});A(EC,1.3,0,-.1,t,'determined',{l:[1.3,.1],y:-.4});two(LE,EC,k,{d:12,a:0});big('WHO IS REAL?',290,160,'#fff',u);big('LEFT',450,130,'#ffca3a',t-wd(15,'left')+.05,{x:290});big('RIGHT',450,130,'#5aa8ff',t-wd(15,'right')+.05,{x:790})});
K.go();
