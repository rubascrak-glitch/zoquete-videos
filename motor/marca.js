// Logo y cabecera del canal. node marca.js logo.jpg banner.jpg "LÍNEA 1" "LÍNEA 2" "lema" carpeta
const {createCanvas,loadImage,GlobalFonts}=require(process.env.MODS+'/@napi-rs/canvas'),fs=require('fs');for(const w of[700,900])GlobalFonts.registerFromPath(`${process.env.FUENTES}/poppins-latin-${w}-normal.woff2`,'P'+w);
(async()=>{const [,,lo,ba,a,b,lema,out]=process.argv;
{const c=createCanvas(800,800),x=c.getContext('2d');x.filter='contrast(112%) saturate(135%) brightness(108%)';x.drawImage(await loadImage(lo),0,0,800,800);fs.writeFileSync(out+'/logo.png',c.toBuffer('image/png'))}
{const W=2560,H=1440,c=createCanvas(W,H),x=c.getContext('2d');x.filter='contrast(112%) saturate(130%) brightness(108%)';x.drawImage(await loadImage(ba),0,0,W,H);x.filter='none';
const X=1120,an=850,L=(t,y,max,col,w='P900',lw=.13)=>{let z=max;x.font=z+'px '+w;while(x.measureText(t).width>an){z--;x.font=z+'px '+w}x.lineJoin='round';x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=30;x.shadowOffsetY=8;if(lw){x.lineWidth=z*lw;x.strokeStyle='#07090f';x.strokeText(t,X,y)}x.shadowBlur=lw?0:18;x.shadowOffsetY=0;x.fillStyle=col;x.fillText(t,X,y);x.shadowBlur=0};
L(a,672,190,'#fff');L(b,838,190,'#ffd21f');L(lema,908,50,'#fff','P700',.12);
fs.writeFileSync(out+'/banner.jpg',c.toBuffer('image/jpeg',93));
// así se ve en cada sitio
const v=createCanvas(1500,1130),y=v.getContext('2d');y.fillStyle='#fff';y.fillRect(0,0,1500,1130);y.fillStyle='#333';y.font='28px P700';const im=await loadImage(out+'/banner.jpg'),lg=await loadImage(out+'/logo.png');
y.fillText('Ordenador',20,40);y.drawImage(im,0,508,2560,423,20,55,1460,241);y.fillText('Móvil',20,350);y.drawImage(im,507,508,1546,423,20,365,700,191);y.fillText('Televisión',760,350);y.drawImage(im,760,365,700,394);
const cir=(X,Y,d)=>{y.save();y.beginPath();y.arc(X+d/2,Y+d/2,d/2,0,7);y.clip();y.drawImage(lg,X,Y,d,d);y.restore()};y.fillText('Logo',20,620);cir(20,640,440);cir(490,740,176);cir(490,960,88);cir(610,980,48);fs.writeFileSync(out+'/vista.png',v.toBuffer('image/png'))}})()
