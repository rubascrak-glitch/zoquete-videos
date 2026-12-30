import sys;sys.path.insert(0,'/home/user/taller-tmp')
from base10 import *
haz('62-gigante',r'''
const pal=(a,b,c,s)=>({a,b,c,t:a,t2:b,s,s2:s,m:c,v:c,h:'#fff'});
Object.assign(PIEL,{blanco:pal('#FFFFFF','#F4F7FF','#CBD5EA','#A7B3CC'),negro:pal('#4A4658','#2B2836','#191722','#0E0C14'),rojo:pal('#FF7A66','#E23B2E','#B0241A','#7E140D'),marron:pal('#8A5230','#6B3A1E','#4C2610','#331808')});
const TIP='otbwkrgna',COL={o:'pino',t:'miel',b:'marron',w:'blanco',k:'negro',r:'rojo',g:'verde',n:'cerezo',a:'azul'},G0=5*NV;
await genteTipos([...TIP].flatMap(c=>[0,1].map(j=>zq({piel:COL[c],coco:'nada',cejas:c==='k'?'#8A86A0':'#5A2A12',mouth:j?'flat':'laugh',lid:j?.35:.12,armL:j?[-90,60]:[-60,130],armR:j?[60,130]:[90,60]}))));
const KT=(c,i)=>G0+2*TIP.indexOf(c)+i%2;
const MAPA=['.........g..ggg...','.........gggggg...','.........gggg.....','.........g........','tttttttttttttttttt','tttttttttttttttttt','oooooooooooooooooo','obbbbbboooobbbbbbo','oowwwwoooooowwwwoo','owwwwwwoooowwwwwwo','owwkkwwoooowwkkwwo','owwkkwwoooowwkkwwo','owwwwwwoooowwwwwwo','oowwwwoonnoowwwwoo','oooooooonnoooooooo','ooookkkkkkkkkkoooo','oooookrrrrrrkooooo','ooooookkkkkkoooooo','oooooooooooooooooo','oooooooooooooooooo','....kk......kk....','....kk......kk....','..rrrr......rrrr..'],NF=MAPA.length;
const CEL=[];MAPA.forEach((f,r)=>[...f].forEach((c,x)=>{if(c!=='.')CEL.push({c,x:x-8.5,y:NF-1-r,p:'cuerpo'})}));
const brz=(sx,dir,an,hc=5)=>{const l=[];for(let d=0;d<9;d++)for(const e of[0,1]){const u=[Math.cos(an)*dir,Math.sin(an)],n=[-u[1],u[0]];l.push({c:'k',x:sx+u[0]*(d+.8)+n[0]*(e-.5)*.95,y:9.5+u[1]*(d+.8)+n[1]*(e-.5)*.95,p:'brazo'})}const hx=sx+Math.cos(an)*dir*10.4,hy=9.5+Math.sin(an)*10.4;for(let i=0;i<9;i++)l.push({c:'w',x:hx+(i%3-1)*1.02,y:hy+((i/3|0)-1)*1.02,p:'brazo'});return l};
const GX=-110,GZ=-62,C0=1.42;
// giga: coloca cada vecino en su trozo. o.f(q,i) puede mover o soltar cada uno
const giga=(t,o={})=>{const {x=GX,z=GZ,y=0,c=C0,s=1.22,aL=-1.0,aR=-1.0,sq=0,col,sin,f,doble=0,brL=1,brR=1}=o,L0=[...CEL,...(brL?brz(-9.3,-1,aL):[]),...(brR?brz(9.3,1,aR):[])];let out=[];const mete=(q,i)=>{if(sin&&sin(q))return;const k=col&&col[q.c]||q.c;let a={k:KT(k,H(i,9)<.3?1:0),x:x+q.x*c*(1+.05*sq),y:y+q.y*c*(1-.07*sq)+.05*Math.sin(t*3+i),z:z+.02*q.y+.05*H(i,3),s,sombra:q.y<1?1:0,rz:.05*Math.sin(t*2+i*1.7)};if(f)a=f(a,q,i)||a;out.push(a)};
 if(!doble)L0.forEach(mete);else L0.forEach((q,i)=>{for(let j=0;j<4;j++)mete({...q,x:q.x*2+(j%2)-.5,y:q.y*2+(j>>1)},i*4+j)});return out};
// caida: desde donde estaba hasta el suelo
const cae=(a,i,d,vx=0,yS=.05)=>{if(d<=0)return a;const e=Math.max(0,d-.28*H(i,4)),y=a.y+2*e-15*e*e;const T=Math.min(e,.75);return y>yS?{...a,x:a.x+(H(i,1)-.5)*9*T+vx*T,z:a.z+(1+H(i,2)*6)*T,y,rz:(H(i,5)-.5)*9*e}:{...a,x:a.x+(H(i,1)-.5)*9*T+vx*T,z:a.z+(1+H(i,2)*6)*T,y:yS+.25*Math.abs(Math.sin(e*9+i))*Math.exp(-e*1.2),rz:i%3?0:1.5,sombra:1}};
const VERDE={piel:'verde',coco:'sombrero',cara:'bigote'},GS=15.4;
const vecino=(t,x,o={},y=0,p={})=>({id:'gv',svg:zq({...VERDE,mouth:'smirk',lid:.3,armL:[-70,130],armR:[70,130],...o}),x,y,z:GZ-1.5,s:GS,sombra:0,...p});
const gradas=t=>[...Array(60)].map((_,i)=>({k:ESP(i),x:GX-12+(i%20)*1.26,y:.55+.6*(i/20|0),suelo:.5,z:-46+1.6*(i/20|0)-.4,s:1}));
const PAN2={piel:'abedul',coco:'pan',cara:'bigote'},ABU2={piel:'gris',coco:'mono',cara:''};
const RESTO='GIG';
const gigR=(t,o={},p={})=>({id:'gig',svg:zq({...GIG,inf:1,lid:.2,mouth:'smirk',armL:[-50,170],armR:[50,170],...o}),x:GX,y:-14,z:-190,s:40,sombra:0,...p});
// 0
pl(0,(t,u)=>{const a=w(0,'fingimos')-.15,k=io(P(t,a,1.0));return {cam:mx3(mx3([GX+6,7,2],[GX+4,9,-4],eo(clamp(u/1.4))),[GX+1.2,17,-42],k),ve:mx3([GX,18.5,GZ],[GX,15.5,GZ],k),fov:56,sombra:60,foco:[GX,8,GZ],gente:[...giga(t,{sq:.5+.5*Math.sin(t*5)}),...gradas(t)],svg:cart(t,w(0,'dos')-.05,a+.1,'2.000 VECINOS','','#7CF25A',330)+cart(t,w(0,'gigante')-.1,L[0].t1+.12,'FINGIENDO SER','¡UN GIGANTE!','#FFD21F',330)}});
// 1
const S1=w(1,'gigante')-.35,PI1=w(1,'pisa')-.12;
pl(L[1].t0-.06,(t,u)=>({hora:'tarde',cam:[GX,6,0],ve:mx3([GX,14,-150],[GX+8,14,-150],eo(clamp(u/1.6))),fov:50,actores:[gigR(t,{espalda:1,cara:'',manoR:`<rect x="-70" y="10" width="150" height="110" rx="14" fill="#8A4A20" ${st(12)}/><path d="M-26 10V-14H34V10" fill="none" ${st(12)}/>`,run:t*7},{x:GX+4+16*u,y:-10+1.4*Math.abs(Math.sin(t*7)),s:34-4*u})],svg:cart(t,L[1].t0+.1,S1,'EL DE VERDAD','SE MARCHÓ 🧳','#FFD21F',330)}));
pl(S1,(t,u)=>{const b=t>=PI1,k=P(t,PI1,.14);return {cam:mx3([GX-6,9,14],[GX-3,9.5,8],eo(clamp(u/1.6))),ve:[GX+3,17,GZ],fov:58,giro:b?.05*Math.sin(t*60)*Math.exp(-(t-PI1-.14)*5)*(k>=1):0,sombra:60,foco:[GX,8,GZ],actores:[vecino(t,GX+21,{px:-.9,mouth:'flat',lid:.45,brow:14},0,{z:GZ-16,s:20,rz:.1})],gente:giga(t,{f:(a)=>({...a,x:a.x-7})}),svg:cart(t,w(1,'entera')-.2,PI1,'SI SE ENTERA…','','#7CF25A',330)+(b?G(`translate(540 ${mix(-900,820,k*k)}) scale(5.2)`,`<path d="M-20-230V60" ${st(60)}/><path d="M-20-230V60" stroke="#4C8C25" stroke-width="30"/><path d="M-90 120Q-90 40 10 36H60V120z" fill="#E23B2E" ${st(14)}/>`):'')}});
// 2: cada suscriptor es un trozo
const SO=w(2,'yo,')-.2,cy=r=>(NF-1-r)*C0;
pl(L[2].t0-.06,(t,u)=>({cam:mx3([GX-3,16,-34],[GX,16,-40],eo(clamp(u/1.4))),ve:[GX,15.4,GZ],fov:56,sombra:50,foco:[GX,8,GZ],gente:giga(t),svg:boton(t,L[2].t0+.02)+cart(t,w(2,'trozo')-.1,SO,'1 SUSCRIPTOR','= 1 TROZO','#7CF25A',330)}));
const zoomT=(t,u,x,y,ac,sinf,l1,l2,c,b,a)=>({cam:mx3([x+.8,y+.9,GZ+8.6],[x+.1,y+1.0,GZ+7.6],eo(clamp(u/.9))),ve:[x,y+1.05,GZ],fov:50,sombra:20,foco:[x,y,GZ],gente:giga(t,{sin:sinf}),actores:[{...ac,x,y,z:GZ+.35,sombra:0,suelo:-99}],svg:cart(t,a+.05,b,l1,l2,c,330)});
pl(SO,(t,u)=>{const x=GX+10*C0,y=8.0*C0;return zoomT(t,u,x,y-1.2,{id:'yo',svg:zq({...YO,...habla(2,t),lid:.3,brow:-10,px:.4*Math.sin(t*3),armL:[-90,-150],armR:[90,-150],sweat:(t*1.4)%1}),s:1.75},q=>q.p==='brazo'&&0||(q.p==='cuerpo'&&q.y>=7&&q.y<=8&&q.x>7.6),'Y YO SOY','¡EL SOBACO! 😭','#6FE3FF',L[2].t1+.15,SO)});
// 5: la regla
pl(L[3].t0-.06,(t,u)=>{const x=GX+10*C0,y=8*C0-1.2,b=w(3,'nadie')-.1;return {cam:mx3([x+1.5,y+1.4,GZ+9],[x+.3,y+1.05,GZ+7.8],eo(clamp(u/1.6))),ve:[x+.1,y+1.0,GZ],fov:50,giro:.02*Math.sin(t*4),sombra:20,foco:[x,y,GZ],gente:giga(t),actores:[{id:'yo',svg:zq({...YO,mouth:t>b?'sad':'flat',lid:.05,brow:-18,armL:[-130,-60],armR:[130,-60],sweat:(t*1.8)%1}),x,y,z:GZ+.5,s:1.7,sombra:0,suelo:-99,rz:.05*Math.sin(t*16)}],svg:cart(t,w(3,'regla')-.3,b,'SOLO HAY','1 REGLA','#fff',330)+cart(t,b,L[3].t1+.15,'QUE NADIE','¡SE SUELTE!','#FF5A4A',330)}});
// 6: el gigante de al lado viene
const MA=w(4,'darnos')-.1,HX=GX+18.5,HY=16.4;
const mano=(t,o={})=>({aR:.42,...o});
pl(L[4].t0-.06,(t,u)=>{const k=clamp(u/(MA-L[4].t0)),st0=Math.abs(Math.sin(u*6)),m=t>MA;return {cam:mx3([GX+18,8,14],[GX+20,9,8],eo(clamp(u/2.2))),ve:[GX+20,18,GZ],fov:56,giro:m?0:.012*Math.sin(t*50)*(1-st0),sombra:70,foco:[GX+16,8,GZ],actores:[vecino(t,mix(GX+66,GX+39,eo(k))+4,{mouth:m?'feliz':'smirk',lid:.2,px:-.7,run:m?0:u*6,armL:m?[-170,-190+14*Math.sin(t*10)]:[-70,130]},m?0:1.6*st0)],gente:giga(t,{aR:m?mix(-1,.42,eo(P(t,MA,.4)))+.05*Math.sin(t*10):-1}),svg:cart(t,w(4,'gigante')-.1,MA,'EL GIGANTE DE','¡AL LADO! 😨','#7CF25A',330)+cart(t,w(4,'mano')-.15,L[4].t1+.12,'QUIERE DARNOS','¡LA MANO! 🤝','#FFD21F',330)}});
// 7: la risa del dedo gordo
pl(L[6].t0-.06,(t,u)=>{const x=GX+(9.3+Math.cos(.42)*10.4)*C0,y=(9.5+Math.sin(.42)*10.4)*C0-.9,r=t>w(6,'risa')-.35,j=r?.12*Math.sin(t*44):0;return {cam:mx3([x-1.2,y+1.6,GZ+10],[x-.1,y+1.1,GZ+7.8],eo(clamp(u/1))),ve:[x,y+1.0,GZ],fov:50,giro:j*.12,sombra:20,foco:[x,y,GZ],gente:giga(t,{aR:.42,f:(a,q,i)=>q.p==='brazo'&&q.x>8?{...a,x:a.x+j*.6*H(i,2)}:a}),actores:[{id:'dg',svg:zq({piel:'blanco',coco:'nada',mouth:r?'laugh':'flat',lid:r?.55:.1,lagrima:r?.2+.5*((t*1.5)%1):0,armL:r?[-60,40]:[-90,60],armR:r?[60,40]:[90,60]}),x:x+j,y,z:GZ+.6,s:1.8,sombra:0,suelo:-99}],svg:cart(t,w(6,'dedo')-.05,w(6,'risa')-.3,'EL','DEDO GORDO 👍','#fff',330)+cart(t,w(6,'risa')-.3,L[6].t1+.2,'¡NOOO!','JA JA JA 🤣','#FFD21F',330)}});
// 8: se cae el brazo
pl(L[7].t0-.06,(t,u)=>{const a=w(7,'cayó')-.18,d=t-a;return {cam:mx3([GX+14,11,6],[GX+15,9,0],eo(clamp(u/1.5))),ve:mx3([GX+14,18,GZ],[GX+15,13,GZ],eo(clamp(u/1.5))),fov:58,giro:d>.7?.03*Math.sin(t*55)*Math.exp(-(d-.7)*4):0,sombra:60,foco:[GX+10,8,GZ],gente:giga(t,{aR:.42,f:(p,q,i)=>q.p==='brazo'&&q.x>8?cae(p,i,d-.03*(q.x-9),2):p}),humo:humo(t,a+.7,GX+20,.4,GZ+4,22,6,1.2,1),actores:[vecino(t,GX+43,{mouth:'o',lid:.03,px:-.8,py:.9*clamp(d),armL:[-170,-190+130*clamp(d*2)]})],svg:cart(t,w(7,'brazo')-.1,L[7].t1+.35,'SE CAYÓ','¡EL BRAZO! 💀','#FF5A4A',330)}});
// 9: mira, mira, y se le cae la cabeza
const N9=w(8,'nos')-.1,CA=w(8,'cayó')-.1,GV=GX+30;
const brazoSuelo=t=>giga(t,{aR:.42,sin:q=>!(q.p==='brazo'&&q.x>8),f:(p,q,i)=>cae(p,i,5,2)});
pl(L[8].t0-.06,(t,u)=>{const s=t>=N9;return {cam:s?mx3([GV-2,13,-26],[GV-1,14,-32],eo(clamp((t-N9)/1))):mx3([GV-6,10,-14],[GV-4,11,-20],eo(clamp(u/1))),ve:[GV-1,16.4,GZ],fov:56,sombra:50,foco:[GV,8,GZ],actores:[vecino(t,GV,{mouth:'flat',lid:s?.1:.35,px:s?-.95:-.5,py:s?0:1,brow:s?-14:6,sweat:s?(t*1.4)%1:0})],gente:brazoSuelo(t),svg:cart(t,w(8,'miró')-.05,N9,'MIRÓ','EL BRAZO 👀','#fff',330)+cart(t,N9,CA-.05,'NOS MIRÓ','A NOSOTROS 👀','#fff',330)}});
const V2={o:'g',t:'r',g:'r',n:'n'};
pl(CA,(t,u)=>{const d=t-CA-.12;return {cam:mx3([GV,10,-4],[GV,8.5,-10],eo(clamp(u/1.4))),ve:mx3([GV,17,GZ],[GV,12,GZ],eo(clamp(u/1.6))),fov:58,giro:d>.8?.035*Math.sin(t*55)*Math.exp(-(d-.8)*4):0,sombra:60,foco:[GV,8,GZ],gente:giga(t,{x:GV,col:V2,f:(p,q,i)=>q.p==='cuerpo'&&q.y>8?cae(p,i,d-.012*(NF-q.y),0):p}),humo:humo(t,CA+.95,GV,.4,GZ+5,26,8,1.4,1),svg:cart(t,w(8,'cabeza')-.1,L[8].t1+.4,'SE LE CAYÓ','¡LA CABEZA! 😱','#FF5A4A',330)}});
// 10: eran otros dos mil vecinos
pl(L[9].t0-.06,(t,u)=>{const f=w(9,'fingiendo')-.1,F=t>f;return {cam:mx3([GX+15,2.6,GZ+19],[GX+15,2.2,GZ+15.5],eo(clamp(u/1.8))),ve:[GX+15,2.6,GZ+4],fov:54,sombra:30,foco:[GX+15,2,GZ+4],actores:[{id:'yo',svg:zq({...YO,mouth:F?'flat':'o',lid:F?.5:.03,px:.8,armL:[-70,130],armR:[90,F?120:-100]}),x:GX+13.4,z:GZ+7,s:1.5},{id:'vv',svg:zq({piel:'verde',coco:'sombrero',cara:'bigote',mouth:F?'smirk':'o',lid:F?.5:.03,px:-.8,armL:F?[-90,-120+20*Math.sin(t*12)]:[-110,-80],armR:[70,130],sweat:(t*1.3)%1}),x:GX+16.7,z:GZ+7,s:1.5}],gente:[...Array(90)].map((_,i)=>({k:KT(i%3?'g':'r',i),x:GX+16.5+(i%10)*1.35+H(i,1)*.5,z:GZ+4.5-(i/10|0)*1.3,y:.1*Math.abs(Math.sin(t*6+i)),s:1.2})).concat([...Array(90)].map((_,i)=>({k:KT(i%4?'o':'k',i),x:GX+13.4-(i%10)*1.35-H(i,1)*.5,z:GZ+4.5-(i/10|0)*1.3,y:.1*Math.abs(Math.sin(t*6+i)),s:1.2}))),svg:cart(t,w(9,'otros')-.1,f,'ERAN OTROS','2.000 VECINOS 😂','#7CF25A',330)+cart(t,f,L[9].t1+.15,'','FINGIENDO 😅','#FFD21F',330)}});

// 5: la mano sube y baja, y tiembla todo
pl(L[5].t0-.03,(t,u)=>{const h=hus(5,t),k=h.p,d=h.n%2?1:-1;return {cam:mx3([GX+20,9,6],[GX+21,9.5,1],eo(clamp(u/1.4))),ve:[GX+21,17,GZ],fov:56,giro:.022*k*d,sombra:70,foco:[GX+16,8,GZ],actores:[vecino(t,GX+43,{mouth:'feliz',lid:.15,px:-.7,armL:[-170,-190+46*k]},1.0*Math.sin(3.14*clamp(h.k))*(h.n>0),{rz:.05*k*d})],gente:giga(t,{sq:k,aR:.42-.42*k,f:(a,q,i)=>({...a,x:a.x+d*.6*k*a.y/14,y:a.y+.7*Math.sin(3.14*clamp(h.k))*(h.n>0)})}),svg:''}});
// 10: el doble de grandes, sin un pie, y viene otro
const FA=w(10,'pero')-.08,VO=w(10,'por')-.2,cojo=t=>.9*Math.abs(Math.sin(t*5)),sinPie=q=>q.p==='cuerpo'&&q.y<5&&q.x>0&&'kr'.includes(q.c);
const doble=(t,o={})=>giga(t,{doble:1,sin:sinPie,y:cojo(t),f:(a,q,i)=>({...a,k:q.c==='o'&&q.x>0?KT('g',i):a.k}),...o});
pl(L[10].t0-.06,(t,u)=>({cam:mx3([GX-8,8,30],[GX+3,14,42],eo(clamp(u/1.1))),ve:[GX,mix(16,27,eo(clamp(u/1))),GZ],fov:60,sombra:100,foco:[GX,12,GZ],gente:doble(t),svg:cart(t,w(10,'doble')-.1,FA,'¡EL DOBLE DE','GRANDES! 💪','#7CF25A',330)}));
pl(FA,(t,u)=>({cam:mx3([GX+4,10,14],[GX+3,6,2],eo(clamp(u/.9))),ve:mx3([GX+2,12,GZ],[GX+4,7,GZ],eo(clamp(u/.9))),fov:58,sombra:80,foco:[GX,8,GZ],gente:doble(t),svg:cart(t,w(10,'falta')-.1,VO,'NOS FALTA','¡1 PIE! 🦶','#FF5A4A',330)+G(`translate(860 1090) scale(${back(P(t,FA+.3,.2))}) rotate(${6*Math.sin(t*9)})`,tx('?',0,0,330,'#FFD21F'))}));
const XO=GX+26,viene=(t,e,o={},p={})=>gigR(t,{mouth:'flat',lid:.45,brow:18,py:.8,armL:[-90,60],armR:[90,60],...o},{y:mix(-60,9,e)+1.6*Math.abs(Math.sin(t*5)),z:mix(-230,-172,e),x:XO,...p});
pl(VO,(t,u)=>{const e=eo(clamp(u/1.1))*.62,b=Math.abs(Math.sin(t*5));return {hora:'tarde',cam:[XO,2.6,GZ+24],ve:[XO,16,-150],fov:58,giro:.022*Math.sin(t*50)*(1-b),sombra:40,foco:[XO,2,GZ],actores:[viene(t,e)],gente:[...Array(150)].map((_,i)=>({k:GLO(i),x:XO-13+(i%20)*1.35,z:GZ+6-(i/20|0)*1.4,y:.3*Math.abs(Math.sin(t*13+i)),s:1.2})),svg:cart(t,VO+.05,L[10].t1+.1,'POR AHÍ VIENE','¡OTRO! 😨','#FFD21F',330)}});
// 11: suscríbete con el gigante detrás
pl(L[11].t0-.06,(t,u)=>{const a=w(11,'dime')-.1,b=Math.abs(Math.sin(t*5)),e=mix(.62,1,clamp(u/(TL.lines[11].t1-L[11].t0)));return {hora:'tarde',cam:mx3([XO,2.0,GZ+27],[XO,2.0,GZ+25.6],eo(clamp(u/1.4))),ve:[XO,13,-150],fov:58,giro:.024*Math.sin(t*50)*(1-b),sombra:30,foco:[XO,2,GZ+16],actores:[viene(t,e),{id:'yo',svg:zq({...YO,...habla(11,t),lid:.04,brow:-16,px:.6,armL:[-110,-70],armR:[120,-50+18*Math.sin(t*14)],sweat:(t*1.8)%1}),x:XO-1.5,z:GZ+18,s:1.35,y:.12*Math.abs(Math.sin(t*14))},{id:'inc',svg:incog(t),x:XO+1.6,z:GZ+18,s:1.35+.08*Math.sin(t*9)}],gente:[],svg:boton(t,w(11,'suscríbete')-.5)+cart(t,a,L[11].t1+.12,'¿QUÉ TROZO','ERES TÚ? 👇','#7CF25A',330)}});
// 12: este sí es de verdad
pl(L[12].t0-.06,(t,u)=>{const z=eo(clamp(u/1.8)),l=t>w(12,'dentro')-.2;return {hora:'tarde',cam:[XO,3.4,GZ+22],ve:mx3([XO,30,-150],[XO,37,-150],z),fov:mix(56,40,z),sombra:40,foco:[XO,2,GZ],actores:[viene(t,1,{mouth:l?'laugh':'smirk',lid:l?.4:.25,py:.8})],gente:[...Array(100)].map((_,i)=>({k:GLO(i),x:XO-13+(i%20)*1.35,z:GZ+4-(i/20|0)*1.4,y:.25*Math.abs(Math.sin(t*13+i)),s:1.2})),svg:cart(t,L[12].t0+.05,TL.D+1,'ESTE SÍ ES','¡DE VERDAD! 😱','#FF5A4A',330)+destello(t,TL.D-.1)}});

''')
sfx('62-gigante',[('whoosh-fast-medium',0,None,.02,.6),('foley-wood-touch',0,'dos',0,.5,10,.06),('whoosh-fast-hard',0,'fingimos',-.1,.8),('boom-hit-medium',0,'gigante',0,.9),
('foley-wood-touch',1,None,.1,.5,4,.45),('swish-hard',1,'gigante',-.35,.7),('impact-heavy-hard',1,'pisa',.02,1.1),('bass-sub-drop-short',1,'pisa',.02,.9),
('click-snap-firm',2,None,.95,.8),('swish-hard',2,'yo,',-.2,.7),('notification-failure-deflate',2,'fin',-.1,.7),
('impact-medium-firm',5,None,.05,.7,4,.37),
('bass-rumble-short',3,'nadie',0,.6),('swish-soft',3,None,-.05,.7),('impact-deep-hard',4,None,.05,.9,3,.5),('swish-soft',4,'mano',-.3,.8),
('swish-hard',6,None,-.05,.7),('move-spring',6,'risa',-.2,.8),('faller-1s-soft',7,None,-.05,.7),('impact-heavy-hard',7,'cayó',.5,1.1),('foley-wood-touch',7,'cayó',.45,.8,18,.045),
('swish-soft',8,None,-.05,.6),('swish-soft',8,'nos',-.1,.6),('faller-1s-soft',8,'cayó',-.05,.7),('impact-heavy-hard',8,'cayó',.75,1.2),('bass-sub-drop-short',8,'cayó',.75,.9),('foley-wood-touch',8,'cayó',.7,.8,24,.04),
('notification-failure-wobble',9,'fingiendo',0,.6),
('transform-grow',10,None,.05,.7),('celebration-popper',10,'doble',0,.6),('whoosh-fast-hard',10,'pero',-.08,.8),('notification-failure-deflate',10,'falta',.2,.6),('impact-deep-hard',10,'por',-.1,1,3,.62),('bass-rumble-short',10,'por',0,.9),
('impact-deep-hard',11,None,.2,.8,4,.62),('click-snap-firm',11,'suscríbete',.4,.8),('notification-success-ding-ding',11,'suscríbete',.5,.4),('boom-hit-medium',12,None,0,1),('bass-sub-drop-short',12,'dentro',0,1),('impact-heavy-hard',12,'fin',.05,1)])
