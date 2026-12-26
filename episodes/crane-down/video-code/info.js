const fs=require('fs');const n=process.argv[2];const J=JSON.parse(fs.readFileSync(n+'/tl.json')),K=Object.fromEntries(J.L.map(l=>[l.k,l]));
const S=[...fs.readFileSync(n+'.js','utf8').matchAll(/^sh\('(\w+)',([\d.]+)/gm)].map(m=>{const l=K[m[1]],f=+m[2];return[m[1],f,(l==J.L[0]&&!f?0:l.s-(f?0:.08))+f*(l.e-l.s)]});
fs.writeFileSync(n+'/shots.json',JSON.stringify(S.map((s,i)=>[...s,S[i+1]?.[2]??J.dur])));console.log(n,S.length)
