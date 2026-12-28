// node shot.cjs <scene...>  renders at 2x and shrinks to 1080x1920 for clean edges
const{chromium}=require('playwright'),http=require('http'),fs=require('fs'),{execSync}=require('child_process');
const s=http.createServer((q,r)=>{const f=__dirname+decodeURI(q.url.split('?')[0]).replace(/\/$/,'/index.html');fs.readFile(f,(e,d)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{js:'text/javascript',html:'text/html',png:'image/png',jpg:'image/jpeg'}[f.split('.').pop()]||'application/octet-stream'});r.end(d)})}).listen(0,async()=>{
fs.mkdirSync(__dirname+'/out',{recursive:true});const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
for(const k of process.argv.slice(2)){const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:2});p.on('console',m=>console.log(k,m.text().slice(0,400)));p.on('pageerror',e=>console.log(k,String(e).slice(0,400)));
const t=Date.now();await p.goto(`http://localhost:${s.address().port}/?s=${k}`);await p.waitForFunction('window.done',null,{timeout:170000}).catch(e=>console.log('timeout'));await p.screenshot({path:`${__dirname}/out/${k}@2x.png`,timeout:120000});await p.close();execSync(`ffmpeg -y -v error -i out/${k}@2x.png -vf scale=1080:1920:flags=lanczos out/${k}.png`,{cwd:__dirname});console.log(k,Date.now()-t,'ms')}
await b.close();s.close()});
