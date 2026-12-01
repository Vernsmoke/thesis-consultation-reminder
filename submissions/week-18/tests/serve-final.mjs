// Controlled localhost test gateway. No OS trust changes; no request-body logs.
import http from 'node:http';
import https from 'node:https';
import fs from 'node:fs';
import path from 'node:path';
const root=process.cwd();
const tls=path.join(root,'backend/storage/app/private/tls-week18');
https.createServer({cert:fs.readFileSync(path.join(tls,'localhost.crt')),key:fs.readFileSync(path.join(tls,'localhost.key')),minVersion:'TLSv1.2'},(req,res)=>{
  const upstream=http.request({hostname:'127.0.0.1',port:8000,path:req.url,method:req.method,headers:{...req.headers,host:'127.0.0.1:8000'}},r=>{res.writeHead(r.statusCode,r.headers);r.pipe(res);});
  upstream.setTimeout(15000,()=>upstream.destroy());
  upstream.on('error',()=>{if(!res.headersSent)res.writeHead(502,{'Content-Type':'application/json','Cache-Control':'no-store'});res.end('{"message":"Local gateway could not reach the API."}');});
  req.pipe(upstream);
}).listen(8443,'127.0.0.1',()=>console.log('Controlled HTTPS API listening on 8443'));
http.createServer((req,res)=>{
  const sourceFiles={'/evidence/Automation.php':'backend/app/Services/Automation.php','/evidence/ConsultationController.php':'backend/app/Http/Controllers/ConsultationController.php'};
  if(sourceFiles[req.url]){res.writeHead(200,{'Content-Type':'text/plain; charset=utf-8','Cache-Control':'no-store'});res.end(fs.readFileSync(path.join(root,sourceFiles[req.url])));return;}
  const file=path.resolve(root,'frontend/build/web','.'+decodeURIComponent(req.url.split('?')[0]==='/'?'/index.html':req.url.split('?')[0]));
  const base=path.resolve(root,'frontend/build/web')+path.sep;
  if(!file.startsWith(base)){res.writeHead(403);res.end();return;}
  const types={'.html':'text/html','.js':'application/javascript','.json':'application/json','.wasm':'application/wasm','.png':'image/png','.svg':'image/svg+xml'};
  if(!fs.existsSync(file)||!fs.statSync(file).isFile()){res.writeHead(404);res.end();return;}
  res.writeHead(200,{'Content-Type':types[path.extname(file)]||'application/octet-stream','Cache-Control':'no-store'});
  fs.createReadStream(file).pipe(res);
}).listen(8080,'127.0.0.1',()=>console.log('Controlled Flutter build listening on 8080'));
