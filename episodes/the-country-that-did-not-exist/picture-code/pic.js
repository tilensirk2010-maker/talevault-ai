// run in the folder of the Eiffel film (needs film.js.full, head.txt, lib.js, G/tl.json): node pic.js
const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>console.log('ERR',e.message));
const head=fs.readFileSync('head.txt','utf8');const H1=head.slice(0,head.indexOf('</g>')),H3=head.slice(head.lastIndexOf('<g stroke'));
await p.setContent('<!doctype html><body></body>');await p.addScriptTag({content:fs.readFileSync('lib.js','utf8').replace(/^const \{chromium\}.*$/m,'')+`\nconst H1=${JSON.stringify(H1)},H3=${JSON.stringify(H3)},TL=${fs.readFileSync('G/tl.json','utf8')};\n`+fs.readFileSync('film.js.full','utf8')+'\n'+fs.readFileSync('poy.js','utf8')});
await p.waitForTimeout(300);await p.screenshot({path:'P/raw.png'});await b.close()})()
