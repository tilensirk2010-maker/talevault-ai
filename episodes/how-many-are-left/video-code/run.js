// node run.js sheet out.jpg | node run.js frames dir start end worker
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path');
const sv=http.createServer((q,r)=>{const f=path.join(__dirname,decodeURI(q.url.split('?')[0]));if(!fs.existsSync(f)||fs.statSync(f).isDirectory()){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':f.endsWith('.js')?'text/javascript':f.endsWith('.html')?'text/html':'application/octet-stream'});r.end(fs.readFileSync(f))}).listen(0);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('console',m=>{if(!/ReadPixels/.test(m.text()))console.log(m.text())});p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://localhost:${sv.address().port}/index.html`);await p.waitForFunction('window.ready',null,{timeout:100000});const I=await p.evaluate('INFO');
const save=async(T,f,q)=>{const u=await p.evaluate(([T,q])=>frame(T,q),[T,q]);fs.writeFileSync(f,Buffer.from(u.split(',')[1],'base64'))};
const [,,m,dir,a,z]=process.argv;fs.mkdirSync(dir,{recursive:true});const t0=Date.now();
if(m=='pick'){for(const n of process.env.PICK.split(',')){const x=I.shots[+n];await save(x[2]+(x[3]-x[2])*(+process.env.FR||.55),`${dir}/${n.padStart(3,'0')}.jpg`,.85)}}
else if(m=='stills'){let i=0;for(const x of I.shots.slice(+(a||0),+(z||999))){const n=String(i+++ +(a||0)).padStart(2,'0');await save(x[2]+(x[3]-x[2])*(+process.env.FR||.55),`${dir}/${n}.jpg`,.85)}console.log(JSON.stringify(I.shots));}
else for(let i=+a;i<+z;i++){const f=`${dir}/${String(i).padStart(5,'0')}.jpg`;if(!fs.existsSync(f)){await save(i/24,f+'.tmp',.93);fs.renameSync(f+'.tmp',f)}}
console.log('done',(Date.now()-t0)/1000);await b.close();sv.close()})().catch(e=>{console.log(e);process.exit(1)})
