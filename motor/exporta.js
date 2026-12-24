// node motor/exporta.js videos/XX linea.json salida fps [plano[:t0:t1],...]   (NODE_PATH con three y @fontsource)
const {chromium}=require('playwright'),http=require('http'),fs=require('fs'),path=require('path');
const [vid,lin,out,fps,sel]=process.argv.slice(2),NM=process.env.MODS,raiz=path.resolve(__dirname,'..');
const srv=http.createServer((q,r)=>{const u=decodeURI(q.url.split('?')[0]);const f=u.startsWith('/three/')?NM+u:u.startsWith('/fuente/')?NM+'/@fontsource/baloo-2/files'+u.slice(7):u.startsWith('/video/')?path.join(path.resolve(vid),u.slice(6)):u=='/linea.json'?lin:raiz+u;
  if(!fs.existsSync(f)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':{'.html':'text/html','.js':'text/javascript','.json':'application/json'}[path.extname(f)]||'application/octet-stream'});fs.createReadStream(f).pipe(r)});
srv.listen(0,async()=>{const b=await chromium.launch(),p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&!/404/.test(m.text())&&console.log('C',m.text()));
  await p.goto(`http://localhost:${srv.address().port}/motor/pagina.html`);await p.waitForFunction('window.lista',null,{timeout:30000});
  const L=sel?sel.split(',').map(s=>s.split(':')):(await p.evaluate('planos')).map(s=>[s]);
  for(const[id,a,z]of L){try{const i=await p.evaluate(([i,f,a,z])=>exporta(i,f,a,z),[id,+fps,a?+a:undefined,z?+z:undefined]);const d=path.join(out,id);fs.rmSync(d,{recursive:true,force:true});fs.mkdirSync(d,{recursive:true});
    const R=await p.evaluate('R');R.tex=[];for(let k=0,n=await p.evaluate('X.length');k<n;k++){const v=await p.evaluate(k=>X[k],k);R.tex.push(v.map(([f,u],j)=>{const e=u.startsWith('data:image/png')?'png':'jpg',nm=`t${k}_${j}.${e}`;fs.writeFileSync(path.join(d,nm),Buffer.from(u.split(',')[1],'base64'));return[f,nm]}))}
    const h=fs.openSync(path.join(d,'datos.bin'),'w');for(let o=0;o<R.tam;o+=24e6)fs.writeSync(h,Buffer.from(await p.evaluate(([a,b])=>trozo(a,b),[o,Math.min(R.tam,o+24e6)]),'base64'));fs.closeSync(h);fs.writeFileSync(path.join(d,'plano.json'),JSON.stringify(R));console.log(id,i.join(' '))}catch(e){console.log('FALLO',id,e.message.slice(0,300))}}
  await b.close();process.exit()});
