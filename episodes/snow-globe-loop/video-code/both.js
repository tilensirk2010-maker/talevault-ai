// same moment drawn both ways : tiny street and big street
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const sv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURI(q.url.split('?')[0]));if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(0);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>{if(/rror/.test(m.text()))console.log(m.text().slice(0,300))});
await p.goto(`http://localhost:${sv.address().port}/index.html?v=globe`);await p.waitForFunction('window.ready',null,{timeout:60000});
for(const [n,f] of [['a',1],['b',0]]){const u=await p.evaluate(f=>frame(940/30,.93,1,f),f);fs.writeFileSync(`both_${n}.jpg`,Buffer.from(u.split(',')[1],'base64'))}await b.close();sv.close()})()
