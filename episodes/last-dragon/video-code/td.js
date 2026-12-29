import * as K from './kit.js';import {dragon} from './drag.js';const {T,s,look,sh,go,sin}=K;
const A=dragon(),B=dragon({baby:1});const g=new T.Mesh(new T.PlaneGeometry(400,400),K.M('#6a8a5a'));g.rotation.x=-1.5708;g.receiveShadow=true;s.add(g);
const m={top:'#3f8fe8',bot:'#bfe2ff',sun:'#fff2d8',sp:3,hs:'#dfeeff',hg:'#8a7a50',hp:.8,ep:.55,fill:.4,dir:[.6,1,.7],haze:'#cfe6fa',hk:.0011,ex:1,cloud:1,sat:1.2,bl:.18,vig:.25};
sh(0,m,(u,p,t)=>{const i=Math.floor(t);A.g.visible=B.g.visible=false;
if(i==0){A.at(0,0,-.6).pose({t,wing:[1,.35],scarf:'horn'});look([4,8,34],[0,7,0],50)}
if(i==1){A.at(0,0,.0).pose({t,wing:[.0,0],scarf:'horn',H:[0,6,8],jaw:.5});A.eyes('slit',.25,.1,0,0,1);look([5,7,20],[0,5.5,7],34)}
if(i==2){A.at(0,0,.9).pose({t,H:[0,4,8.5],scarf:'horn'});A.eyes('big',.05,.0);look([5,4.5,17],[5,4.5,5],34)}
if(i==3){B.at(0,0,-.5).pose({t,wing:[.2,.2],scarf:'neck'});B.eyes('big',.1,0);look([1,2.6,9],[0,1.8,0],38)}
if(i==4){B.at(0,0,-1.2).pose({t,wing:[1,.4],scarf:'neck',jaw:.4});B.eyes('big',.0,0);look([1,2.6,9],[0,1.8,0],50)}
if(i==5){A.at(0,0,-1.57,6).pose({t,wing:[1,-.3],H:[0,6.5,8.6],tail:[[0,4,-6],[0,4,-10],[0,4.3,-14],[0,4.4,-18]],legs:[[-.9,-.9],[-.9,-.9],[-1.2,-.6],[-1.2,-.6]]});look([0,12,34],[0,10,0],50)}},{ss:26});
go({hide(){}});
