// short helpers for films 11 to 20
import * as Z from './goat.js';export * from './goat.js';
const {T,V,W,H,sh,S0,E0,at,cm,set_,show,box,cyl,M,P_,ball,hand,ground,hills,tm,wall,planks,bricks,glow,paint,plane,sign,lite,ez,eo,eb,clamp,lerp,rr,seed,pick,R,block,house,fire,cup,GOLD,over,g,K_}=Z;const pi=Math.PI,sin=Math.sin,cos=Math.cos;
const tw=(i,w)=>{if(w===0)return S0(i)-.12;if(typeof w=='number')return S0(i)+w;const[a,n]=w.split('#');return at(i,a,+(n||0))};
// sc(line, word, mood, sets, f(u,k,t), camera [from,to,lookfrom,lookto,fov], options)
export const sc=(i,w,m,S_,f,c,o={})=>sh(tw(i,w),m,(u,k,t)=>{show(...S_);f(u,k,t);if(c){const e=c[5]?c[5](u,k,t):k;cm(c[0],c[1],c[2],c[3],e,c[4]||44)}},{ss:o.ss||22,...o});
export const W_=(i,w)=>tw(i,w);
export const A=(p,x,z,ry,t,f,o={})=>{p.at(x,z,ry,o.y||0);if(o.w)p.walk(t,o.w);else if(o.s){p.sit();p.g.position.y=(o.y||0)+(o.s===1?0:o.s)}else if(!o.q)p.idle(t);if(o.l)p.arm(-1,...o.l);if(o.r)p.arm(1,...o.r);if(o.ll)p.leg(-1,...o.ll);if(o.rl)p.leg(1,...o.rl);if(o.hx!=null)p.head.rotation.x=o.hx;if(o.hy!=null)p.head.rotation.y=o.hy;if(o.hz!=null)p.head.rotation.z=o.hz;if(o.bx!=null)p.body.rotation.x=o.bx;if(o.bz!=null)p.body.rotation.z=o.bz;if(o.lie){p.g.rotation.set(-pi/2,0,o.lie===1?0:o.lie)}p.face(f,t);return p};
export const talk=(t)=>sin(t*17)>0?'talk':'neutral';
export const room=(w='#c8a878',fl,o={})=>set_(q=>{ground(q,fl||planks());wall(q,w,o.z||-5);if(o.win){const x=o.win[0],y=o.win[1];box(3.4,3.8,.2,'#f4efe4',x,y,(o.z||-5)+.1,q,.05);q.gl=box(2.9,3.3,.1,glow(o.sky||'#8ac8ff',.9),x,y,(o.z||-5)+.2,q,.02);box(.16,3.3,.16,'#f4efe4',x,y,(o.z||-5)+.28,q,.02);box(2.9,.16,.16,'#f4efe4',x,y,(o.z||-5)+.28,q,.02)}o.f?.(q)});
export const table=(q,x,z,w=3.4,d=2,h=2.2,c='#8a5a30')=>{box(w,.24,d,c,x,h,z,q,.05);for(const a of[-1,1])for(const b of[-1,1])box(.24,h,.24,c,x+a*(w/2-.2),h/2,z+b*(d/2-.2),q,.03)};
export const bed=(q,x,z,c='#4a7ac8')=>{box(4,1,6.4,'#8a5a30',x,.6,z,q,.1);box(3.8,.7,6.2,'#f4efe4',x,1.3,z,q,.2);box(3.9,.5,4.2,c,x,1.65,z+1,q,.18);box(2.6,.5,1.4,'#ffffff',x,1.85,z-2.2,q,.2)};
export const desk=(q,x,z)=>{box(4.6,.3,2.2,'#7a4a28',x,2.4,z,q,.05);for(const a of[-2,2])box(.5,2.4,2,'#6a3e20',x+a,1.2,z,q,.04)};
export const arena=(f=Z.court,cols)=>set_(q=>{f(q);Z.crowd(q,10,54,-19,cols);});
export const city=(c=['#3a4666','#4a5676','#34405e'],lit='#ffe08a',z=-26,f=.5)=>set_(q=>{ground(q,'#3a3e4c');for(let i=0;i<9;i++)block(q,-32+i*8,z-(i%2)*6,7,14+(i*7%5)*5,c[i%3],lit,f)});
export const arc=(a,b,h,k)=>[lerp(a[0],b[0],k),lerp(a[1],b[1],k)+4*h*k*(1-k),lerp(a[2],b[2],k)];
export const put=(m,p,s)=>{m.position.set(...p);if(s)m.scale.setScalar(s);m.visible=true;return m};
export const pic=(w,h,f,o)=>{const t=paint(w,h,f);return new T.MeshStandardMaterial({map:t,roughness:.8,side:2,...(o||{})})};
export const note=(tx,y,px=90,c='#fff',a=1)=>over(()=>{if(a<=0)return;g.save();g.globalAlpha=clamp(a);g.translate(W/2,y);Z.outline(tx,0,px*.35,px,c,'Bangers',.18);g.restore()});
export const people=(n,sk,hair,tops,leg,o={})=>[...Array(n)].map((_,i)=>P_({skin:sk[i%sk.length],hair:(o.hair||['short','short','long'])[i%(o.hair||[1,1,1]).length],hairC:hair[i%hair.length],top:tops[i%tops.length],leg,...(o.p||{}),scale:o.s||1}));
export const trophy=(q,x,y,z,k=1)=>{const c=new T.Group();q.add(c);const m=M(GOLD,{metalness:.55,roughness:.28});cyl(.55,.7,.3,'#1a6a3a',0,.15,0,c);const b=new T.Mesh(new T.LatheGeometry([[.5,.3],[.32,.9],[.4,1.5],[.75,2.1]].map(v=>new T.Vector2(...v)),24),m);b.castShadow=true;c.add(b);const s=new T.Mesh(new T.SphereGeometry(.72,22,16),m);s.position.y=2.6;s.castShadow=true;c.add(s);c.position.set(x,y,z);c.scale.setScalar(k);return c};
export const medal=(p,y=1.0,c=GOLD)=>{const q=new T.Group();p.add(q);for(const x of[-1,1]){const r=box(.16,1.3,.05,'#c8242e',x*.3,y+.75,.56,q,.02);r.rotation.z=x*.42}const m=cyl(.4,.4,.12,M(c,{metalness:.5,roughness:.3}),0,y,.62,q,26);m.rotation.x=pi/2;return q};
export const tree=(q,x,z,k=1,c='#4a8a44')=>{const v=new T.Group();q.add(v);cyl(.28,.4,2.6,'#7a5230',0,1.3,0,v);for(const[a,b,r]of[[0,3.6,1.5],[-.8,3,1.1],[.8,3.1,1.1],[0,4.6,1.05]]){const m=new T.Mesh(new T.IcosahedronGeometry(r,1),M(c));m.position.set(a,b,0);m.castShadow=true;v.add(m)}v.position.set(x,0,z);v.scale.setScalar(k);return v};
