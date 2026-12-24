const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process'),D=require('path').resolve(process.argv[2]),Z=__dirname;
const TL=JSON.parse(fs.readFileSync(D+'/tiempos.json'));
const ESC=fs.readFileSync(D+'/escena.js','utf8'),MOT=fs.readFileSync(Z+'/motor.js','utf8'),ART=ESC.includes('// ARTE');
const html=`<!doctype html><meta charset=utf-8><style>@font-face{font-family:B;src:url(data:font/ttf;base64,${fs.readFileSync(Z+'/fuentes/Bowlby.ttf').toString('base64')})}body{margin:0;overflow:hidden}svg{display:block}</style><svg id=s width=1080 height=1920 viewBox="0 0 1080 1920"></svg><span style="font-family:B">.</span><script>const TL=${JSON.stringify(TL)};${fs.readFileSync(Z+'/zoquete.js')};${ART?MOT.replace('scale="13"','scale="4"'):MOT};${ART?fs.readFileSync(Z+'/arte.js'):''};${ESC}</script>`;
const FPS=30,N=Math.floor(TL.D*FPS);
async function page(b){const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log('ERR',e.message));await p.setContent(html);await p.evaluate(()=>document.fonts.load('40px B'));return p}
(async()=>{const b=await chromium.launch();const a=process.argv.slice(3);
if(a[0]==='hoja'){const p=await page(b);for(const t of a[2].split(',')){await p.evaluate(t=>draw(t),+t);await p.screenshot({path:`${a[1]}/f_${(+t).toFixed(2).padStart(5,'0')}.png`})}await b.close();return}
const out=a[0];fs.mkdirSync(out,{recursive:true});const K=4,t0=Date.now();
await Promise.all([...Array(K)].map(async(_,k)=>{const p=await page(b);for(let i=k;i<N;i+=K){await p.evaluate(t=>draw(t),i/FPS);await p.screenshot({path:`${out}/${String(i).padStart(5,'0')}.jpg`,type:'jpeg',quality:95})}}));
console.log(N,'fotogramas',((Date.now()-t0)/1000).toFixed(0)+'s');await b.close()})();
