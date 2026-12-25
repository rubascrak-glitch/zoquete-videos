// node monta.js S carpetaFrames planos audio.wav salida.mp4  -> compone rótulos a 1080p y codifica
const {createCanvas,loadImage,GlobalFonts}=require(process.env.MODS+'/@napi-rs/canvas'),fs=require('fs'),{spawn}=require('child_process');
const F=process.env.MODS+'/@fontsource/barlow-condensed/files/barlow-condensed-latin-';GlobalFonts.registerFromPath(F+'700-normal.woff2','B7');GlobalFonts.registerFromPath(F+'600-normal.woff2','B6');
const [S,FR,PL,AU,OUT,SOLO]=process.argv.slice(2),J=JSON.parse(fs.readFileSync(S+'/out/linea.json')).planos,ids=PL.split(','),W=1920,H=1080;
const s=(t,a,b)=>{let x=Math.max(0,Math.min(1,(t-a)/(b-a)));return x*x*(3-2*x)};
const ESP=['velocidades','trampa'],b=createCanvas(480,270),c=createCanvas(W,H),x=c.getContext('2d');
function txt(t,px,py,z,{a=1,col='#fff',f='B7',al='left',ls=0}={}){if(a<=0)return;x.save();x.globalAlpha=a;x.font=`${z}px ${f}`;x.textAlign=al;x.textBaseline='alphabetic';x.letterSpacing=ls+'px';x.shadowColor='rgba(0,0,0,.65)';x.shadowBlur=z*.22;x.shadowOffsetY=z*.03;x.fillStyle=col;x.fillText(t,px,py);x.restore()}
function dato(et,val,px,py,a,col){if(a<=0)return;const d=(1-a)*-40;x.save();x.globalAlpha=a;x.fillStyle=col;x.fillRect(px-34+d,py-172,8,190);x.restore();txt(et,px+d,py-116,54,{a,col,f:'B6',ls:6});txt(val,px+d,py+14,150,{a})}
const R={
 velocidades:(t,p)=>{const t2=p.lin[1][0],n=Math.round(1670*s(t,.5,1.8));dato('ECUADOR',n.toLocaleString('es-ES',{useGrouping:'always'})+' km/h',110,600,s(t,.3,.8)*(1-s(t,t2-.7,t2-.3)),'#ffb02e');dato('MADRID','1.270 km/h',110,960,s(t,t2+.3,t2+.8),'#6cc4ff')},
 trampa:(t,p)=>{const u=p.lin[1][0];dato('EN LOS POLOS','CASI 0 km/h',110,600,s(t,1.6,2.2)*(1-s(t,u+1.3,u+1.7)),'#ff5a4a')},
 cuentas:(t,p)=>{txt('RELIEVE REAL DE LA TIERRA',W-90,H-80,40,{a:s(t,2.4,3)*.9,f:'B6',al:'right',ls:4})},
 titulo:(t,p)=>{const a=s(t,.35,1.0),k=1+.03*t/p.dur;x.save();x.translate(W/2,H*.31);x.scale(k,k);txt('¿QUÉ PASARÍA SI LA TIERRA',0,-60,88,{a,f:'B6',al:'center',ls:8});txt('FRENARA DE GOLPE?',0,110,190,{a:s(t,.7,1.4),al:'center',ls:2});x.restore()}};
(async()=>{let k0=0;const ff=SOLO?null:spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-i',AU,'-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',OUT],{stdio:['pipe','inherit','inherit']});
 const ini=J.find(p=>p.id==ids[0]).t0;let g=0;for(const id of ids){const p=J.find(q=>q.id==id),fin=Math.round((p.t0+p.dur-ini)*24);let k=0;for(;g<fin;g++,k++){if(SOLO&&!SOLO.split(',').includes(id+':'+k))continue;let q=k;while(q>0&&!fs.existsSync(`${FR}/${id}/${String(q).padStart(5,'0')}.jpg`))q--;
   x.imageSmoothingQuality='high';x.drawImage(await loadImage(`${FR}/${id}/${String(q).padStart(5,'0')}.jpg`),0,0,W,H);{const g=b.getContext('2d');g.globalCompositeOperation='copy';g.filter='brightness(62%) contrast(330%) blur(5px)';g.drawImage(c,0,0,480,270);g.filter='none';x.save();x.globalCompositeOperation='screen';x.globalAlpha=ESP.includes(id)?.42:.12;x.drawImage(b,0,0,W,H);x.restore()}const v=x.createRadialGradient(W/2,H/2,H*.5,W/2,H/2,H*1.12);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.42)');x.fillStyle=v;x.fillRect(0,0,W,H);
   if(R[id])R[id](k/24,p);const buf=c.toBuffer('image/jpeg',95);if(SOLO)fs.writeFileSync(`${OUT}_${id}_${k}.jpg`,buf);else if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}}
 if(ff){ff.stdin.end();ff.on('close',c=>console.log('mp4',c,g,'fotogramas'))}})();
