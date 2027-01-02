// node run.js A out start step end
const {chromium}=require('playwright'),fs=require('fs');const[,,n,o,a,st,z]=process.argv;
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));
const head=fs.readFileSync('head.txt','utf8');const H1=head.slice(0,head.indexOf('</g>')),H3=head.slice(head.lastIndexOf('<g stroke'));
await p.setContent('<!doctype html><body></body>');await p.addScriptTag({content:fs.readFileSync('lib.js','utf8').replace(/^const \{chromium\}.*$/m,'')+`\nconst H1=${JSON.stringify(H1)},H3=${JSON.stringify(H3)},TL=${fs.readFileSync(n+'/tl.json','utf8')};\n`+fs.readFileSync('film.js','utf8')});
if(!await p.evaluate('window.ready'))process.exit(1);const N=Math.round(await p.evaluate('END')*12);fs.mkdirSync(o,{recursive:true});
for(let i=+a;i<(z?Math.min(+z,N):N);i+=+st){await p.evaluate(t=>frame(t),i/12);await p.screenshot({path:`${o}/${String(i).padStart(4,'0')}.png`})}console.log('frames',N);await b.close()})()
