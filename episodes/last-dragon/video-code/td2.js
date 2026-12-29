import * as K from './kit.js';import {dragon} from './drag.js';import * as Q from './ppl.js';const {T,s,look,sh,go,sin}=K;
const B=dragon({baby:1,k:.5});const g=new T.Mesh(new T.PlaneGeometry(400,400),K.M('#6a8a5a'));g.rotation.x=-1.5708;g.receiveShadow=true;s.add(g);
const m={top:'#3f8fe8',bot:'#bfe2ff',sun:'#fff2d8',sp:3,hs:'#dfeeff',hg:'#8a7a50',hp:.8,ep:.55,fill:.4,dir:[.6,1,.7],haze:'#cfe6fa',hk:.0011,ex:1,cloud:1,sat:1.2,bl:.18,vig:.25};
const c=[Q.kid(),Q.LEO(),Q.KING(),Q.CAPT(),Q.SOL(),Q.MOM(),Q.OLDW(),Q.GIRL(),Q.folk(0),Q.folk(2),Q.folk(3)];c[1].w=Q.sword(Q.hold(c[1]));Q.bowW(Q.hold(c[4],1));
const F=['happy','determined','smirk','angry','neutral','soft','cry','worried'];
sh(0,m,(u,p,t)=>{const i=Math.floor(t);B.g.visible=false;c.forEach(q=>q.g.visible=false);
if(i==0){B.at(1.2,0,-.35).pose({t,wing:[.3,.2],scarf:'neck'});B.eyes('big',.08,0);c[0].at(-1.2,0,.3).idle(t).face('happy',t);look([.4,2.6,9],[0,1.8,0],36)}
const two=(a,b,f,h,y=5.2)=>{c[a].at(-1.7,0,.25).idle(t).face(f,t);c[b].at(1.7,0,-.25).idle(t).face(h,t);[a,b].forEach(q=>c[q].cl?.wave(t));look([0,y,12],[0,3.6,0],42)};
if(i==1)two(1,2,'determined','smirk');if(i==2)two(3,4,'angry','neutral');if(i==3)two(5,6,'talks','cry');if(i==4)two(7,8,'worried','shock');
if(i==5){c[1].at(0,0,.4).idle(t).face('talkc',1);look([0,5.3,6],[0,4.6,0],36)}},{ss:20});
go({hide(){}});
