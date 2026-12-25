// Causa y efecto en diagonal. node mini_texto3.js tierra.jpg calle.jpg recorteX salida.jpg
const {createCanvas,loadImage,GlobalFonts}=require(process.env.MODS+'/@napi-rs/canvas'),fs=require('fs');GlobalFonts.registerFromPath(process.env.MODS+'/@fontsource/barlow-condensed/files/barlow-condensed-latin-700-normal.woff2','B7');
(async()=>{const [,,ti,ca,cx,out]=process.argv,W=1280,H=720,c=createCanvas(W,H),x=c.getContext('2d'),A=625,B=505;
x.filter='contrast(112%) saturate(124%) brightness(108%)';x.drawImage(await loadImage(ca),+cx,0,1280-cx,H,500,0,1280-cx,H);
x.save();x.beginPath();x.moveTo(0,0);x.lineTo(A,0);x.lineTo(B,H);x.lineTo(0,H);x.clip();x.filter='contrast(110%) saturate(125%) brightness(112%)';x.drawImage(await loadImage(ti),0,0,640,H);x.restore();x.filter='none';
const b=createCanvas(320,180),g=b.getContext('2d');g.filter='brightness(60%) contrast(300%) blur(5px)';g.drawImage(c,0,0,320,180);x.globalCompositeOperation='screen';x.globalAlpha=.2;x.drawImage(b,0,0,W,H);x.globalAlpha=1;x.globalCompositeOperation='source-over';
const s=x.createLinearGradient(0,440,0,H);s.addColorStop(0,'rgba(0,0,0,0)');s.addColorStop(1,'rgba(0,0,0,.62)');x.fillStyle=s;x.fillRect(0,440,W,280);
x.strokeStyle='#fff';x.lineWidth=12;x.beginPath();x.moveTo(A,-10);x.lineTo(B,H+10);x.stroke();
function letra(t,cx,y,z,col){x.save();x.translate(cx,y);x.transform(1,0,-.1,1,0,0);x.textAlign='center';x.lineJoin='round';x.font=`${z}px B7`;x.shadowColor='rgba(0,0,0,.85)';x.shadowBlur=26;x.lineWidth=z*.1;x.strokeStyle='#0a0a0a';x.strokeText(t,0,0);x.shadowBlur=0;x.fillStyle=col;x.fillText(t,0,0);x.restore()}
letra('0 KM/H',250,H-44,176,'#ff3b2f');letra('1.670 KM/H',902,H-44,176,'#ffd21f');
fs.writeFileSync(out,c.toBuffer('image/jpeg',93))})()
