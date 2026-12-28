// 60 windows, 30 steps of half a second, the end fits the start again (a loop)
export const C=6,Ro=10,ST=30,DT=.5,DUR=15;
export const make=(seed,ans)=>{let a=seed;const R=()=>{a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};const S=[];const run=s=>{let b=0,c=0;for(let i=0;i<ST*2;i++){c=s[i%ST]?c+1:0;b=Math.max(b,c)}return b};
 for(let w=0;w<C*Ro;w++){if(w==ans){S.push(Array(ST).fill(1));continue}let s,g=0;do{s=[];let on=R()<.7;while(s.length<ST){const n=on?2+Math.floor(R()*6):1+Math.floor(R()*2.6);for(let i=0;i<n&&s.length<ST;i++)s.push(on?1:0);on=!on}g++}while((run(s)>10||s.filter(x=>!x).length<6||(s[0]!=s[ST-1]&&R()<.0))&&g<5000);S.push(s)}
 const ph=S.map(()=>R()*.36);return{S,ph,ans,name:'ABCDEF'[ans%C]+(Math.floor(ans/C)+1)}};
export const lit=(G,w,t)=>{const x=((t-G.ph[w])%DUR+DUR)%DUR,i=Math.floor(x/DT),k=Math.min(1,(x-i*DT)/.07),p=G.S[w][(i+ST-1)%ST],n=G.S[w][i%ST];return p+(n-p)*k};
