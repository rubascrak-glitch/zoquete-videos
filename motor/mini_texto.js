// node mini_texto.js fondo.jpg salida.jpg   (1280x720)
const {createCanvas,loadImage,GlobalFonts}=require(process.env.MODS+'/@napi-rs/canvas'),fs=require('fs');GlobalFonts.registerFromPath(process.env.MODS+'/@fontsource/barlow-condensed/files/barlow-condensed-latin-700-normal.woff2','B7');
(async()=>{const c=createCanvas(1280,720),x=c.getContext('2d');x.filter='contrast(108%) saturate(118%)';x.drawImage(await loadImage(process.argv[2]),0,0,1280,720);x.filter='none';
const b=createCanvas(320,180),g=b.getContext('2d');g.filter='brightness(65%) contrast(300%) blur(5px)';g.drawImage(c,0,0,320,180);x.globalCompositeOperation='screen';x.globalAlpha=.28;x.drawImage(b,0,0,1280,720);x.globalAlpha=1;x.globalCompositeOperation='source-over';
const s=x.createLinearGradient(0,430,0,720);s.addColorStop(0,'rgba(0,0,0,0)');s.addColorStop(1,'rgba(0,0,0,.62)');x.fillStyle=s;x.fillRect(0,430,1280,290);
x.save();x.translate(1246,640);x.transform(1,0,-.12,1,0,0);x.textAlign='right';x.lineJoin='round';x.font='225px B7';x.shadowColor='rgba(0,0,0,.8)';x.shadowBlur=26;x.lineWidth=20;x.strokeStyle='#0a0a0a';x.strokeText('1.670 KM/H',0,0);x.shadowBlur=0;x.fillStyle='#ffd21f';x.fillText('1.670 KM/H',0,0);x.restore();
fs.writeFileSync(process.argv[3],c.toBuffer('image/jpeg',93))})()
