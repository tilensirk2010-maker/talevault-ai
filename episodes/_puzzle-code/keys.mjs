export const N=4,SP=2.12,START=3.05,CW=1.17,CD=.9;
export const make=(seed=5,k0=6)=>{let a=seed;const R=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
 const cell=c=>[(c%N-1.5)*SP,(Math.floor(c/N)-1.5)*SP];const RING=[0,1,2,3,7,11,15,14,13,12,8,4],INN=[5,6,10,9];
 const pp=(p,w,u)=>{const A=cell(p[w]),B=cell(p[1-w]),mx=(A[0]+B[0])/2,mz=(A[1]+B[1])/2,dx=A[0]-mx,dz=A[1]-mz,th=u*Math.PI*p[2],hz=Math.abs(dx)>.1,k=hz?.54:.64;return[mx+dx*Math.cos(th)-dz*Math.sin(th)*k,mz+dz*Math.cos(th)+dx*Math.sin(th)*k,1]};
 const near=(a,b)=>{let m=9;for(let u=0;u<=1;u+=.05)for(const i of[0,1])for(const j of[0,1]){const x=pp(a,i,u),y=pp(b,j,u);m=Math.min(m,Math.max(Math.abs(x[0]-y[0])/CW,Math.abs(x[1]-y[1])/CD))}return m};
 let P=[...Array(16).keys()];const ev=[];let t=START;const kc=()=>P[k0];// P[chest]=cell
 const nb=c=>{const x=c%4,y=c>>2,o=[];if(x)o.push(c-1);if(x<3)o.push(c+1);if(y)o.push(c-4);if(y<3)o.push(c+4);return o};
 const swap=(n,d,key)=>{const used=new Set(),pr=[];const add=(p,q)=>{const n=[p,q,R()<.5?1:-1];if(pr.some(o=>near(o,n)<1))return;pr.push(n);used.add(p);used.add(q)};if(key){const o=nb(kc());add(kc(),o[Math.floor(R()*o.length)])}else used.add(kc());let g=0;while(pr.length<n&&g++<200){const c=Math.floor(R()*16);if(used.has(c))continue;const o=nb(c).filter(q=>!used.has(q));if(!o.length)continue;add(c,o[Math.floor(R()*o.length)])}
  const Q=P.slice();for(const[p,q]of pr){const i=P.indexOf(p),j=P.indexOf(q);Q[i]=q;Q[j]=p}ev.push({ty:'swap',t,d,from:P,to:Q,pr,key:!!key});P=Q;t+=d+.05};
 const ring=(ko,ki,d)=>{const Q=P.map(c=>{let i=RING.indexOf(c);if(i>=0)return RING[(i+ko+12)%12];i=INN.indexOf(c);return INN[(i+ki+4)%4]});ev.push({ty:'ring',t,d,from:P,to:Q,ko,ki,key:true});P=Q;t+=d+.12};
 swap(1,.85,1);swap(1,.72,1);swap(2,.70,1);swap(2,.66,0);swap(2,.64,1);ring(4,-1,2.5);
 swap(2,.58,1);swap(3,.58,1);swap(3,.56,0);swap(3,.55,1);swap(3,.54,1);ring(-5,1,2.5);
 swap(3,.52,1);swap(4,.52,1);swap(4,.50,1);swap(4,.50,0);swap(4,.48,1);swap(4,.48,1);ring(7,-1,2.9);
 swap(4,.46,1);swap(4,.46,1);swap(5,.46,1);swap(5,.46,0);swap(5,.46,1);swap(5,.46,1);swap(5,.62,1);
 const end=t;const ez=x=>x<0?0:x>1?1:x*x*(3-2*x);
 const pos=(i,T)=>{let c=null;for(const e of ev){if(T<e.t){c=e.from[i];break}if(T<e.t+e.d){const u=ez((T-e.t)/e.d),f=e.from[i],g=e.to[i];const A=cell(f),B=cell(g);if(f==g&&e.ty=='swap')return[...A,0];
   if(e.ty=='swap'){const p=e.pr.find(q=>q[0]==f||q[1]==f);return pp(p,p[0]==f?0:1,u)}
   const oi=RING.indexOf(f),K=oi>=0?RING:INN,n=K.length,i0=oi>=0?oi:INN.indexOf(f),st=oi>=0?e.ko:e.ki,r=oi>=0?3.62:1.62,a0=oi>=0?-3*Math.PI/4:-3*Math.PI/4;const an=j=>a0+j/n*2*Math.PI;const v=(T-e.t)/e.d,w=ez(v/.17)*ez((1-v)/.17),q=an(i0+st*ez((v-.17)/.66));const X=Math.cos(q)*r,Z=Math.sin(q)*r;const L=v<.5?A:B;return[L[0]+(X-L[0])*w,L[1]+(Z-L[1])*w,1]}}
  return[...cell(c??P[i]),0]};
 return{ev,end,pos,ans:P[k0]+1,k0,dur:end+10.2,cell}};
