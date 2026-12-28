// Portadas de Instagram: node portada.js <salida.png> <episodio|imagen> <t> <y_texto> <color> <LINEA 1> [LINEA 2] [zoom] [cx] [cy]
const [,,OUT,SRC,T,YT,COL,L1,L2='',Z='1',CX='540',CY='1000']=process.argv,fs=require('fs');
const txtc=(w,y)=>{const W=w.length,s=Math.min(210,960/(W*.80));return [y,s,w]};
let src=fs.readFileSync(__dirname+'/render.js','utf8').split('(async()=>')[0];
if(/\.(png|jpg)$/.test(SRC)){src=`const {chromium}=require('playwright');const html='<!doctype html><meta charset=utf-8><style>@font-face{font-family:B;src:url(data:font/ttf;base64,'+require('fs').readFileSync('${__dirname}/fuentes/Bowlby.ttf').toString('base64')+')}body{margin:0}svg{display:block}</style><svg id=s width=1080 height=1920 viewBox="0 0 1080 1920"></svg>';async function page(b){const p=await b.newPage({viewport:{width:1080,height:1920}});await p.setContent(html);await p.evaluate(()=>document.fonts.load('40px B'));return p}`}
else process.argv[2]=SRC;
src=src.replace(/__dirname/g,JSON.stringify(__dirname));
const run=new Function('require','process','console',src+`;return {page,chromium}`)(require,process,console);
(async()=>{const b=await run.chromium.launch(),p=await run.page(b);
const img=/\.(png|jpg)$/.test(SRC)?'data:image/png;base64,'+fs.readFileSync(SRC).toString('base64'):'';
await p.evaluate(([t,img,ls,col,z,cx,cy])=>{const S=document.getElementById('s'),bg=img?`<image href="${img}" width="1080" height="1920" preserveAspectRatio="xMidYMid slice"/>`:`<defs>${DEFS}</defs>`+sceneAt(t);
S.innerHTML=`<g transform="translate(540 960) scale(${z}) translate(${-cx} ${-cy})">${bg}</g><defs><linearGradient id="pg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient></defs><rect y="1050" width="1080" height="870" fill="url(#pg)"/>`+ls.map(([y,s,w],i)=>`<text x="540" y="${y}" font-family="B" font-size="${s}" text-anchor="middle" fill="${i==ls.length-1?col:'#fff'}" stroke="#25100A" stroke-width="${s*.2}" stroke-linejoin="round" paint-order="stroke">${w}</text>`).join('')},[+T,img,L2?[txtc(L1,+YT-(txtc(L2,0)[1]*1.02)),txtc(L2,+YT)]:[txtc(L1,+YT)],COL,+Z,+CX,+CY]);
if(process.env.DIA)await p.evaluate(d=>{const S=document.getElementById('s');S.insertAdjacentHTML('beforeend',`<g transform="translate(182 330) rotate(-5) scale(.9)"><rect x="-165" y="-68" width="330" height="136" rx="30" fill="#F03A2E" stroke="#25100A" stroke-width="14"/><text y="30" font-family="B" font-size="84" text-anchor="middle" fill="#fff" stroke="#25100A" stroke-width="14" stroke-linejoin="round" paint-order="stroke">${d}</text></g>`)},process.env.DIA);
await p.waitForTimeout(150);await p.screenshot({path:OUT});await b.close()})();
