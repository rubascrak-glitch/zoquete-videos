// Miniatura estilo gurú. node mini_guru.js fondo.jpg "palabra" "rótulo" "cifra" "línea verde" salida.jpg x0 y0 x1 y1 (rectángulo de la pantalla)
const {createCanvas,loadImage,GlobalFonts}=require(process.env.MODS+'/@napi-rs/canvas'),fs=require('fs');for(const w of[600,700,900])GlobalFonts.registerFromPath(`${process.env.FUENTES}/poppins-latin-${w}-normal.woff2`,'P'+w);
(async()=>{const [,,f,pal,rot,cif,ver,out,...q]=process.argv,[X0,Y0,X1,Y1]=q.map(Number),W=1280,H=720,c=createCanvas(W,H),x=c.getContext('2d');x.filter='contrast(112%) saturate(130%) brightness(112%)';x.drawImage(await loadImage(f),0,0,W,H);x.filter='none';
const s=x.createLinearGradient(480,0,1280,0);s.addColorStop(0,'rgba(0,0,0,0)');s.addColorStop(.3,'rgba(0,0,0,.5)');x.fillStyle=s;x.fillRect(480,0,800,Y0-14);
// pantalla
x.save();x.beginPath();x.roundRect(X0,Y0,X1-X0,Y1-Y0,8);x.clip();x.fillStyle='#fff';x.fillRect(X0,Y0,X1-X0,Y1-Y0);const cx=(X0+X1)/2;x.textAlign='center';
x.fillStyle='#4a4a4f';x.font='33px P600';x.fillText(rot,cx,Y0+48);let z=112;x.font=z+'px P900';while(x.measureText(cif).width>X1-X0-170){z-=2;x.font=z+'px P900'}const w=x.measureText(cif).width;x.fillStyle='#0b0b0c';x.fillText(cif,cx-44,Y0+150);
const ax=cx-44+w/2+58,ay=Y0+111;x.fillStyle='#12b929';x.beginPath();x.arc(ax,ay,40,0,7);x.fill();x.strokeStyle='#fff';x.lineWidth=8;x.lineCap=x.lineJoin='round';x.beginPath();x.moveTo(ax,ay+20);x.lineTo(ax,ay-19);x.moveTo(ax-16,ay-3);x.lineTo(ax,ay-20);x.lineTo(ax+16,ay-3);x.stroke();
x.fillStyle='#0fa524';x.font='32px P700';x.fillText(ver,cx,Y0+198);
// dibujo de subida, sin escala: solo se conocen el principio y el final
const gx=X0+34,gw=X1-X0-68,gy=Y1-52,gh=Y1-Y0-275,P=[0,.03,.08,.20,.37,.50,.61,.72,.80,.90,1].map((v,i,a)=>[gx+gw*i/(a.length-1),gy-gh*v]);x.strokeStyle='#e7eaf0';x.lineWidth=2;for(let i=0;i<4;i++){x.beginPath();x.moveTo(gx,gy-gh*i/3);x.lineTo(gx+gw,gy-gh*i/3);x.stroke()}
const g=x.createLinearGradient(0,gy-gh,0,gy);g.addColorStop(0,'rgba(20,120,255,.55)');g.addColorStop(1,'rgba(20,120,255,.08)');x.fillStyle=g;x.beginPath();x.moveTo(gx,gy);P.forEach(p=>x.lineTo(...p));x.lineTo(gx+gw,gy);x.fill();x.strokeStyle='#0f6bff';x.lineWidth=7;x.beginPath();P.forEach((p,i)=>i?x.lineTo(...p):x.moveTo(...p));x.stroke();x.fillStyle='#0f6bff';x.beginPath();x.arc(...P.at(-1),10,0,7);x.fill();
x.fillStyle='#222';x.font='25px P600';x.textAlign='left';x.fillText('día 1',gx,Y1-14);x.textAlign='right';x.fillText('día 20',gx+gw,Y1-14);x.restore();
// NUM y PASOS (variables de entorno): letras planas a la izquierda, centradas en su hueco
if(process.env.NUM){const L=(t,X,Y,z,col)=>{x.save();x.font=z+'px P900';x.textAlign='center';x.lineJoin='round';x.shadowColor='rgba(0,0,0,.75)';x.shadowBlur=30;x.shadowOffsetY=8;x.lineWidth=26;x.strokeStyle='#07090f';x.strokeText(t,X,Y);x.shadowBlur=0;x.shadowOffsetY=0;x.fillStyle=col;x.fillText(t,X,Y);x.restore()};L(process.env.NUM,268,452,570,'#ffd21f');let z=200;x.font=z+'px P900';while(x.measureText(process.env.PASOS).width>470){z--;x.font=z+'px P900'}L(process.env.PASOS,268,640,z,'#fff')}
// palabra
let k=178;x.font=k+'px P900';while(x.measureText(pal).width>712){k-=2;x.font=k+'px P900'}x.textAlign='center';x.shadowColor='rgba(0,0,0,.85)';x.shadowBlur=24;x.shadowOffsetY=6;x.fillStyle='#fff';x.fillText(pal,cx+4,Y0-74);x.shadowBlur=0;
fs.writeFileSync(out,c.toBuffer('image/jpeg',94))})()
