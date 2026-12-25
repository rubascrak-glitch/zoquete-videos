// Montaje: node monta.js S montaje.json trozo/total salida.mp4 [solo plano:seg,...]   (sin audio; se une después)
const {createCanvas,loadImage,GlobalFonts}=require(process.env.MODS+'/@napi-rs/canvas'),fs=require('fs'),{spawn}=require('child_process');
const F=process.env.MODS+'/@fontsource/barlow-condensed/files/barlow-condensed-latin-';GlobalFonts.registerFromPath(F+'700-normal.woff2','B7');GlobalFonts.registerFromPath(F+'600-normal.woff2','B6');
const [S,MO,TR,OUT,SOLO]=process.argv.slice(2),J=JSON.parse(fs.readFileSync(S+'/out/linea.json')).planos,ED=JSON.parse(fs.readFileSync(MO)),W=1920,H=1080,FPS=24;
const s=(t,a,b)=>{let x=Math.max(0,Math.min(1,(t-a)/(b-a)));return x*x*(3-2*x)},ve=(t,a,b,d=.4)=>s(t,a,a+d)*(1-s(t,b-d,b)),es=n=>Math.round(n).toLocaleString('es-ES',{useGrouping:'always'});
const ESP=['velocidades','trampa','planetabus','suave','barras','escape','circulos','pollo','bulto','luna','siglos','final','estacion','sol_grande'],b=createCanvas(480,270),c=createCanvas(W,H),x=c.getContext('2d');
const AM='#ffb02e',AZ='#6cc4ff',RO='#ff5a4a',VE='#7dffa0';
const SUB=process.env.SUBS?JSON.parse(fs.readFileSync(process.env.SUBS)).filter(q=>!/^(Madrid\.|El giro\.|¿Qué pasaría si mañana|desapareciera la Luna\?)/.test(q[2])):null;let EN=0,MV={z:1,ox:0,oy:0,fl:0};
function subtitulo(t){const q=SUB.find(q=>t>=q[0]&&t<q[1]);if(!q)return;const u=Math.min(1,(t-q[0])/.2),k=.78+.22*(1+2.2*(u-1)**3+1.2*(u-1)**2);x.save();x.translate(W/2,1000);x.scale(k,k);x.globalAlpha=Math.min(1,.4+u*3);x.font='84px B7';x.letterSpacing='1px';x.textAlign='center';x.textBaseline='alphabetic';x.lineJoin='round';x.shadowColor='rgba(0,0,0,.55)';x.shadowBlur=16;x.shadowOffsetY=3;x.strokeStyle='rgba(6,9,14,.92)';x.lineWidth=16;x.strokeText(q[2],0,0);x.shadowBlur=0;x.shadowOffsetY=0;
 // cifras en amarillo; peligro en rojo; claves en azul
 const w=x.measureText(q[2]).width;x.textAlign='left';let px=-w/2;for(const z of q[2].split(/((?<![\d.])\d[\d.]*\d(?: km\/h)?|(?<![a-záéíóúñ])(?:trampa|fatal|mal|peor|ahogas|frenazo|volando|tornado|casas enteras|búnker|bache|en seco|nadie|sin aire|un cristo|farola|cero|refugio perfecto|respuesta|único|triple|playa|polos?|ecuador)(?![a-záéíóúñ]))/i)){if(!z)continue;x.fillStyle=/^\d/.test(z)?'#ffd23f':/^(trampa|fatal|mal|peor|ahogas|frenazo|volando|tornado|casas enteras|bache|en seco|nadie|sin aire|un cristo|triple)$/i.test(z)?'#ff6b57':/^(cero|refugio perfecto|respuesta|único|playa|polos?|ecuador|búnker|farola)$/i.test(z)?'#7fd0ff':'#fff';x.fillText(z,px,0);px+=x.measureText(z).width}x.restore()}
function txt(t,px,py,z,{a=1,col='#fff',f='B7',al='left',ls=0,fijo}={}){if(a<=0)return;if(SUB&&!fijo&&py>=850&&!EN)py-=120;x.save();x.globalAlpha=a;x.font=`${z}px ${f}`;x.textAlign=al;x.textBaseline='alphabetic';x.letterSpacing=ls+'px';x.shadowColor='rgba(0,0,0,.75)';x.shadowBlur=z*.25;x.shadowOffsetY=z*.03;x.fillStyle=col;x.fillText(t,px,py);x.restore()}
function dato(et,val,px,py,a,col=AM,z=150){if(a<=0)return;if(SUB&&py>=850)py-=120;EN=1;const d=(1-a)*-40;x.save();x.font=`${z}px B7`;let w=x.measureText(val).width;x.font=`${z*.36}px B6`;x.letterSpacing='5px';w=Math.max(w,x.measureText(et).width)+150;x.letterSpacing='0px';x.globalAlpha=a;const gr=x.createLinearGradient(px-34+d,0,px-34+d+w,0);gr.addColorStop(0,'rgba(6,10,16,.66)');gr.addColorStop(.72,'rgba(6,10,16,.46)');gr.addColorStop(1,'rgba(6,10,16,0)');x.fillStyle=gr;x.fillRect(px-34+d,py-z*1.25,w,z*1.47);x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=14;x.fillStyle=col;x.fillRect(px-34+d,py-z*1.15,8,z*1.27);x.restore();txt(et,px+d,py-z*.78,z*.36,{a,col,f:'B6',ls:5});txt(val,px+d,py+z*.09,z,{a});EN=0}
const nota=(t,a)=>txt(t,W-80,SUB?84:H-64,32,{a:a*.8,f:'B6',al:'right',ls:3});
const MK={};function mk(cl,n,k){const p=`${S}/full/${cl}/marcas.json`;if(!(cl in MK))MK[cl]=fs.existsSync(p)?JSON.parse(fs.readFileSync(p)):{};const m=MK[cl][n];return m?m[Math.min(m.length-1,Math.max(0,Math.round(k)))]:[0,0,0]}
function pin(cl,n,k,t1,t2,{col='#fff',dx=70,dy=-90,a=1,tope}={}){let [u,v,q]=mk(cl,n,k);u=(u-.5)*MV.z+.5+MV.ox/W;v=(v-.5)*MV.z+.5+MV.oy/H;if(tope)v=Math.min(v,SUB?.80:tope);EN=1;a*=q;if(a<=.01||u<-.02||u>1.02||v<-.02||v>1.02){EN=0;return}const X=u*W,Y=v*H;
 x.save();x.font='56px B7';x.letterSpacing='2px';let w=x.measureText(t1).width;x.font='44px B6';x.letterSpacing='1px';if(t2)w=Math.max(w,x.measureText(t2).width);x.restore();const pw=w+44,ph=t2?128:78;
 if(Y+dy+ph/2>H-(SUB?170:50))dy=-Math.abs(dy);if(Y+dy-ph/2<40)dy=Math.abs(dy);let iz=dx<0;if(iz&&X+dx-pw<30)iz=false;else if(!iz&&X+dx+pw>W-30)iz=true;dx=iz?-Math.abs(dx):Math.abs(dx);
 const x2=X+dx,y2=Y+dy,L0=iz?x2-pw:x2,T0=y2-ph/2;x.save();x.globalAlpha=a;x.strokeStyle=col;x.lineWidth=4;x.shadowColor='rgba(0,0,0,.7)';x.shadowBlur=8;x.beginPath();x.moveTo(X,Y);x.lineTo(x2,y2);x.stroke();x.beginPath();x.arc(X,Y,8,0,7);x.fillStyle=col;x.fill();
 x.fillStyle='rgba(8,12,18,.72)';x.beginPath();x.roundRect(L0,T0,pw,ph,10);x.fill();x.shadowBlur=0;x.fillStyle=col;x.fillRect(iz?L0+pw-6:L0,T0+8,6,ph-16);x.restore();
 txt(t1,L0+22,T0+(t2?58:59),56,{a,ls:2});if(t2)txt(t2,L0+22,T0+107,44,{a,f:'B6',col:col=='#ff5a4a'?'#ff9c8f':col,ls:1});EN=0}
function barra(et,val,n,py,a,col,t0){if(a<=0)return;EN=1;if(SUB)py-=70;x.save();x.globalAlpha=a;x.shadowColor='rgba(0,0,0,.6)';x.shadowBlur=12;x.fillStyle=col;x.fillRect(100,py,n,64);x.restore();txt(et,100,py-18,42,{a,col,f:'B6',ls:4});txt(val,124+n,py+52,64,{a});EN=0}
// rótulos por plano: (t del plano, plano, clip actual, fotograma del clip)
const R={
 velocidades:(t,p)=>{const u=p.lin[1][0];dato('ECUADOR',es(1670*s(t,.5,1.8))+' km/h',110,600,ve(t,.3,u-.3,.45));dato('MADRID','1.270 km/h',110,960,s(t,u+.3,u+.8),AZ)},
 trampa:(t,p)=>{const u=p.lin[1][0];dato('EN LOS POLOS','CASI 0 km/h',110,600,ve(t,1.6,u+1.7,.5),RO)},
 cuentas:t=>nota('RELIEVE REAL DE LA TIERRA · ALTURA EXAGERADA',s(t,2.4,3)),
 titulo:(t,p)=>{const a=s(t,.35,1.0),k=1+.03*t/p.dur;x.save();x.translate(W/2,H*.31);x.scale(k,k);txt('¿QUÉ PASARÍA SI LA TIERRA',0,-60,88,{a,f:'B6',al:'center',ls:8});txt('FRENARA DE GOLPE?',0,110,190,{a:s(t,.7,1.4),al:'center',ls:2});x.restore()},
 bici:(t,p)=>{const u=p.lin[3][0]+3.0;dato('AHORA PONLE',es(1270*s(t,u,u+1.1))+' km/h',110,930,s(t,u-.1,u+.3))},
 planetabus:(t,p,cl,k)=>pin(cl,'MADRID',k,'TÚ, AQUÍ','sin cinturón',{col:AM,a:s(t,.5,1),dx:80,dy:-70}),
 escape:(t,p,cl,k)=>{pin(cl,'TÚ',k,'TÚ','1.670 km/h',{col:RO,dx:-90,dy:120});pin(cl,'ESPACIO',k,'PARA ESCAPAR','40.000 km/h',{col:AZ,dx:-60,dy:-130})},
 suave:(t,p,cl)=>{if(cl!='suave')return;const u=(t-3.2)/6.6,q=Math.max(0,Math.min(1,u)),g=Math.round(465*q);dato('VELOCIDAD DEL ECUADOR',es(1670*(1-q))+' km/h',110,560,s(t,3.3,3.8));dato('TIEMPO FRENANDO',Math.floor(g/60)+':'+String(g%60).padStart(2,'0')+' min',110,900,s(t,3.6,4.1),AZ)},
 tornado:(t,p)=>{const u=p.lin[1][0];dato('EL TORNADO MÁS FUERTE MEDIDO','≈ 500 km/h',110,930,s(t,1.6,2.1));txt('OKLAHOMA, 1999',110,1010,44,{a:s(t,u+.2,u+.7),f:'B6',ls:4,col:'#ddd'})},
 barras:t=>{barra('TORNADO','500 km/h',250*s(t,.1,.6),640,s(t,.05,.4),'#cfd6dc');barra('ESTE VIENTO','1.670 km/h',835*s(t,.7,1.9),850,s(t,.6,1),RO)},
 sonido:(t,p)=>{dato('VELOCIDAD DEL SONIDO','1.235 km/h',110,930,ve(t,.4,p.lin[1][0]-.1),AZ)},
 pista:t=>dato('SOBRE LA PISTA','+1.270 km/h',110,930,ve(t,1.6,6.5),RO),
 estacion:t=>dato('ESTACIÓN ESPACIAL','400 km de altura',110,960,ve(t,1.0,6),AZ,110),
 energia:(t,p,cl,k)=>{if(cl!='sol_grande')return;pin(cl,'TIERRA',k,'LA TIERRA','',{col:AZ,dx:60,dy:-90,a:1-s(t,10.2,10.6)});dato('ENERGÍA DEL GIRO','39.000 años de Sol',110,960,s(t,10.2,10.8),AM,130)},
 lista:t=>{const L=[['LA COSTA',2.72],['LA CIUDAD',3.85],['EL ECUADOR',4.95]];const f=1-s(t,6.1,6.5);L.forEach(([n,q],i)=>{const a=s(t,q,q+.2)*f;txt(n,170,720+i*110,92,{a});if(a>0){x.save();x.globalAlpha=a;x.strokeStyle=RO;x.lineWidth=13;x.lineCap='round';const y=690+i*110;x.beginPath();x.moveTo(92,y-24);x.lineTo(140,y+24);x.moveTo(140,y-24);x.lineTo(92,y+24);x.stroke();x.restore()}})},
 circulos:(t,p,cl,k)=>{const u=p.lin[1][0],v=p.lin[3][0];dato('ECUADOR','1.670 km/h',110,480,ve(t,u,v-.1),AM,120);dato('MADRID','1.270 km/h',110,720,ve(t,u+2.2,v-.1),AZ,120);pin(cl,'POLO',k,'POLO',t>v-.05?'0 km/h':'¿?',{col:VE,dx:90,dy:-60})},
 pollo:t=>dato('EN EL POLO','1 vuelta al día',110,930,s(t,2.6,3.1),AM,120),
 bulto:(t,p,cl,k)=>{pin(cl,'ECUADOR',k,'MAR DEL ECUADOR','21 km más lejos del centro',{col:AZ,dx:-130,dy:170,a:1-s(t,10.2,10.6)});nota('FORMA EXAGERADA PARA QUE SE VEA',s(t,2.5,3));const u=p.lin[3][0];txt('EL GIRO',W/2-430,H-130,170,{a:s(t,u,u+.15),al:'center',col:RO})},
 migra:t=>nota('SIMULACIÓN CON RELIEVE REAL · ALTURA EXAGERADA',s(t,1,1.5)),
 esri:(t,p,cl,k)=>{pin(cl,'NORTE',k,'OCÉANO NORTE','',{col:AZ,dx:60,dy:-40});pin(cl,'SUR',k,'OCÉANO SUR','',{tope:.92,col:AZ,dx:60,dy:-40});pin(cl,'CENTRO',k,'UN SOLO CONTINENTE','',{col:AM,dx:70,dy:-80})},
 micuenta:(t,p)=>nota('CÁLCULO PROPIO CON EL MISMO MAPA',s(t,.6,1.1)),
 hundido:(t,p)=>{const u=p.lin[1][0];dato('SOBRE TU CAFÉ','+4 km de agua',110,960,ve(t,u+.4,p.lin[2][0]+.6),AZ,130)},
 alto:(t,p,cl,k)=>pin(cl,'BOGOTÁ',k,'BOGOTÁ','casi 7 km de altura',{col:RO,dx:90,dy:-60}),
 sol:(t,p)=>{const q=Math.min(1,t/p.lin[1][0]);dato('UN SOLO DÍA DURA','día '+(1+Math.round(181*q)),110,960,s(t,.6,1.1),AM,130)},
 meses:t=>{txt('MEDIO AÑO DE DÍA',110,960,110,{a:1-s(t,2.6,2.68)});txt('MEDIO AÑO DE NOCHE',110,960,110,{a:s(t,2.68,2.75),col:AZ})},
 siglo:(t,p)=>dato('CADA SIGLO, EL DÍA CRECE','≈ 2 milésimas de segundo',110,960,ve(t,.5,p.dur+1),AM,96),
 siglos:(t,p)=>{dato('HACE 620 MILLONES DE AÑOS','día de 22 horas',110,960,ve(t,.6,9.2),AM,120);nota('CONTINENTES ACTUALES, PARA ORIENTARSE',ve(t,1.2,9.2))},
 repaso:t=>{[['EN EL ECUADOR: TE LANZA',1.9,3.7],['EN LA COSTA: TE BARRE',3.8,5.65],['EN EL POLO: TE AHOGAS',5.75,7.6],['EN LO MÁS ALTO: SIN AIRE',7.7,9.9]].forEach(([n,a,b])=>txt(n,110,960,96,{a:ve(t,a,b,.15)}));},
 pasos:(t,p,cl,k)=>{const a=p.lin[1][0],b=p.lin[2][0];const f=(n,v,q,r)=>dato(n,v,110,960,ve(t,q,r),AM,110);f('PASO 1','Empieza en un polo',.4,a-.1);f('PASO 2','Huye del mar',a,b-.1);f('PASO 3','Busca la franja de los 40°',b,p.dur+1)},
 franja:(t,p,cl,k)=>{pin(cl,'PARÍS',k,'PARÍS','bajo 2 km de agua',{col:AZ,dx:80,dy:-50,a:1-s(t,p.lin[2][0]-.6,p.lin[2][0])});pin(cl,'BOGOTÁ',k,'BOGOTÁ','casi sin aire',{col:RO,dx:80,dy:-50,a:1-s(t,p.lin[2][0]-.6,p.lin[2][0])});pin(cl,'MADRID',k,'¿?','',{col:VE,dx:70,dy:-50})},
 madrid:(t,p)=>{const k=1+.05*t/p.dur;x.save();x.translate(W/2,H*.40);x.scale(k,k);txt('MADRID',0,60,300,{a:s(t,.05,.2)*(1-s(t,3.3,3.8)),al:'center',ls:14});x.restore()},
 playa:t=>dato('MADRID','ahora con playa',110,960,s(t,3.6,4.1),AZ,130),
 camino:(t,p,cl,k)=>{if(cl=='camino')pin(cl,'5.500 km',k,'5.500 km','con el mar detrás',{col:AM,dx:-80,dy:-60})},
 final:(t,p)=>{const u=p.lin[1][0]+.1;txt('¿Y SI MAÑANA DESAPARECIERA',W/2+260,H*.80,64,{a:s(t,u,u+.5),f:'B6',al:'center',ls:5});txt('LA LUNA?',W/2+260,H*.80+130,140,{a:s(t,u+.8,u+1.3),al:'center',ls:4})}};
const LUZ={bus:128};
// lista de cortes
const C=[];for(const p of J){const e=ED[p.id]||[[p.id,0,0]];let q=0;for(const [cl,d0,du,v=1,tono] of e){const d=du||p.dur-q;C.push({p,cl,d0,v,tono,a:p.t0+q,b:p.t0+q+d,q});q+=d}}
const lt=(i,k,f=0)=>{const p=J.find(p=>p.id==i);return p.t0+p.lin[k][0]+f},t0=(i,f=0)=>J.find(p=>p.id==i).t0+f,fi=(i,f=0)=>{const p=J.find(p=>p.id==i);return p.t0+p.dur+f};
const HIT=[[lt('freno',0,1.15),1],[lt('farola',1,.7),1],[t0('titulo'),.7],[lt('bus',1,.8),.8],[lt('bici',1,.12),.9],[lt('bici',2,.55),1],[lt('bici',3,3.35),.8],[fi('ras',-.12),1],[lt('salto',1,-.35),.8],[t0('suave',10.6),.7],[lt('aire',1,-.35),.6],[t0('barras'),.5],[lt('sonido',1,-1),1],[lt('barreno',1,.1),.5],[t0('ola',7.9),.8],[lt('energia',3,-.05),.8],[t0('lista',4.85),.5],[lt('bulto',3),1],[t0('hundido',1.2),.7],[t0('repaso',1.83),.5],[t0('repaso',3.73),.5],[t0('repaso',5.68),.5],[t0('repaso',7.63),.5],[t0('madrid'),1],[lt('final',1,2.3),.5]];
// zoom seco al cambiar de frase (alterna cerca/lejos) y empujón en cada corte
const PUN=[];for(const p of J){let n=0,u=p.t0;PUN.push([p.t0,0,0]);for(const [a] of p.lin.slice(1)){const q=p.t0+a;if(q-u<2.2||p.t0+p.dur-q<1.2||HIT.some(h=>Math.abs(h[0]-q)<.5))continue;PUN.push([q,1-n,n]);n=1-n;u=q}}
function mueve(t,k){let z=1,ox=0,oy=0,fl=0;const q=PUN.findLast(q=>q[0]<=t+1e-4);if(q){const e=1-(1-Math.min(1,(t-q[0])/.13))**3;z+=.085*(q[2]+(q[1]-q[2])*e)}
 if(k.p.id!='freno')z+=.06*Math.exp(-(t-k.a)*10);
 for(const [h,f] of HIT){const d=t-h;if(d<0||d>.8)continue;const m=f*Math.exp(-d*6);z+=.035*m;ox+=17*m*Math.sin(d*71);oy+=13*m*Math.sin(d*93+1);fl=Math.max(fl,.34*f*Math.exp(-d*15))}
 return {z,ox,oy,fl}}
const TOT=Math.round((J.at(-1).t0+J.at(-1).dur)*FPS),[tr,nt]=(TR||'0/1').split('/').map(Number),[G0,G1]=/^[a-z]/.test(TR||'')?(([a,z])=>[Math.round(J.find(p=>p.id==a).t0*FPS),z?Math.round(J.find(p=>p.id==z).t0*FPS):TOT])(TR.split('/')):[Math.round(TOT*tr/nt),Math.round(TOT*(tr+1)/nt)]; // trozo: 0/3 o plano/planoSiguiente
(async()=>{const DIR={};const lista=cl=>DIR[cl]??=(fs.existsSync(`${S}/full/${cl}`)?fs.readdirSync(`${S}/full/${cl}`).filter(f=>/^\d+\.jpg$/.test(f)).map(f=>+f.slice(0,5)).sort((a,b)=>a-b):[]);
 const falta={};for(const k of C){const l=lista(k.cl),f0=Math.round(k.d0*FPS),f1=Math.round((k.d0+(k.b-k.a)*k.v)*FPS)-1;if(!l.length)falta[k.cl]='sin imágenes';else if(l[0]>f0||l.at(-1)<f1-3)falta[k.cl]=`tiene ${l[0]}-${l.at(-1)}, hace falta ${f0}-${f1} (${k.p.id})`}
 if(Object.keys(falta).length)console.log('FALTA',JSON.stringify(falta));if(process.env.REVISA)return;if(process.env.LISTA){console.log(JSON.stringify({hit:HIT,pun:PUN,cortes:C.map(k=>k.a)}));return}
 const ff=SOLO?null:spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate','24','-i','-','-c:v','libx264','-preset','medium','-crf',process.env.CRF||'20','-maxrate','16M','-bufsize','32M','-pix_fmt','yuv420p','-bf','2','-g','48','-an',OUT],{stdio:['pipe','inherit','inherit']});
 const G=SOLO?SOLO.split(',').map(z=>{const [i,t]=z.split(':');return Math.round((J.find(p=>p.id==i).t0+ +t)*FPS)}):Array.from({length:G1-G0},(_,i)=>G0+i);
 for(const g of G){const t=g/FPS,k=C.find(k=>t>=k.a-1e-4&&t<k.b-1e-4)||C.at(-1),l=lista(k.cl);if(!l.length){if(SOLO)console.log('sin',k.cl);x.fillStyle='#000';x.fillRect(0,0,W,H)}else{if(SUB)MV=mueve(t,k);
   let fr=Math.max(l[0],Math.min(l.at(-1),Math.round((k.d0+(t-k.a)*k.v)*FPS)));x.imageSmoothingQuality='high';x.filter=LUZ[k.cl]?`brightness(${LUZ[k.cl]}%)`:'none';x.drawImage(await loadImage(`${S}/full/${k.cl}/${String(fr).padStart(5,'0')}.jpg`),W/2+MV.ox-W*MV.z/2,H/2+MV.oy-H*MV.z/2,W*MV.z,H*MV.z);x.filter='none';k.fr=fr}
   if(k.tono=='calor'){x.save();x.globalCompositeOperation='soft-light';x.fillStyle='rgba(255,120,20,.75)';x.fillRect(0,0,W,H);x.restore()}
   {const g2=b.getContext('2d');g2.globalCompositeOperation='copy';g2.filter='brightness(62%) contrast(330%) blur(5px)';g2.drawImage(c,0,0,480,270);g2.filter='none';x.save();x.globalCompositeOperation='screen';x.globalAlpha=ESP.includes(k.cl)?.42:.10;x.drawImage(b,0,0,W,H);x.restore()}
   const v=x.createRadialGradient(W/2,H/2,H*.5,W/2,H/2,H*1.12);v.addColorStop(0,'rgba(0,0,0,0)');v.addColorStop(1,'rgba(0,0,0,.42)');x.fillStyle=v;x.fillRect(0,0,W,H);
   if(MV.fl>.01){x.fillStyle=`rgba(255,250,240,${MV.fl})`;x.fillRect(0,0,W,H)}
   if(R[k.p.id])R[k.p.id](t-k.p.t0,k.p,k.cl,k.fr||0);
   if(SUB)subtitulo(t);
   const dt=J.at(-1).t0+J.at(-1).dur-t;if(dt<.8){x.fillStyle=`rgba(0,0,0,${1-dt/.8})`;x.fillRect(0,0,W,H)}
   const buf=c.toBuffer('image/jpeg',SOLO?88:95);if(SOLO)fs.writeFileSync(`${OUT}_${String(g).padStart(5,'0')}.jpg`,buf);else if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
 if(ff){ff.stdin.end();ff.on('close',z=>console.log('trozo',TR,z,G.length))}})();
