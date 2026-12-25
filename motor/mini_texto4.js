// Miniatura del vídeo 02. node mini_texto4.js fondo.jpg "TEXTO GRANDE" "etiqueta" salida.jpg
const {createCanvas,loadImage,GlobalFonts}=require(process.env.MODS+'/@napi-rs/canvas'),fs=require('fs');GlobalFonts.registerFromPath(process.env.MODS+'/@fontsource/barlow-condensed/files/barlow-condensed-latin-700-normal.woff2','B7');
(async()=>{const [,,f,g,e,out]=process.argv,W=1280,H=720,c=createCanvas(W,H),x=c.getContext('2d');x.filter='contrast(114%) saturate(128%) brightness(135%)';x.drawImage(await loadImage(f),0,0,W,H);x.filter='none';
const s=x.createLinearGradient(0,0,0,330);s.addColorStop(0,'rgba(0,0,0,.72)');s.addColorStop(1,'rgba(0,0,0,0)');x.fillStyle=s;x.fillRect(0,0,W,330);
const L=(t,X,y,z,col,al='left')=>{x.save();x.font=`${z}px B7`;x.textAlign=al;x.lineJoin='round';x.shadowColor='rgba(0,0,0,.9)';x.shadowBlur=26;x.lineWidth=z*.09;x.strokeStyle='#0a0a0a';x.strokeText(t,X,y);x.shadowBlur=0;x.fillStyle=col;x.fillText(t,X,y);const w=x.measureText(t).width;x.restore();return w};
const w=L(g,46,214,232,'#ffd21f');if(e){x.save();x.translate(80+w,118);x.rotate(.03);x.font='76px B7';const q=x.measureText(e).width+50;x.fillStyle='#ff2d20';x.shadowColor='rgba(0,0,0,.7)';x.shadowBlur=20;x.beginPath();x.roundRect(0,-58,q,112,14);x.fill();x.shadowBlur=0;x.fillStyle='#fff';x.fillText(e,25,26);x.restore()}
fs.writeFileSync(out,c.toBuffer('image/jpeg',93))})()
