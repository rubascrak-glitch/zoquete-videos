import sys;sys.path.insert(0,'/home/user/taller-tmp')
from base10 import *
haz('64-sordos',r'''
cosa('mostrador',()=>{const g=new T.Group();g.add(mesh(new T.BoxGeometry(5.4,1.25,1.1),'#B5652B',0,.62,0));g.add(mesh(new T.BoxGeometry(5.7,.16,1.35),'#FFE2A8',0,1.32,0));for(let i=-2;i<=2;i++)g.add(mesh(new T.BoxGeometry(.8,.8,.06),i%2?'#FFC21A':'#E8862D',i*1.02,.62,.57));return g});
cosa('estante',()=>{const g=new T.Group();g.add(mesh(new T.BoxGeometry(6.6,5.4,.3),'#8A4A20',0,2.7,0));for(let r=0;r<3;r++){g.add(mesh(new T.BoxGeometry(6.2,.14,.8),'#D9924F',0,1.75+r*1.05,.45));for(let i=0;i<9;i++){const x=-2.7+i*.68,b=(i+r)%3;const m=b?mesh(new T.SphereGeometry(.3,14,10),b==1?'#F2A33A':'#E07F22',x,2.04+r*1.05,.5):mesh(new T.CapsuleGeometry(.13,.62,6,12),'#F7B95A',x,2.2+r*1.05,.5);if(!b)m.rotation.z=.18;else m.scale.set(1.1,.75,.9);g.add(m)}}g.add(mesh(new T.BoxGeometry(6.9,.9,.4),'#E2142D',0,5.6,.1));const a=letrero('PANADERÍA',5.6,.8,'','#fff');a.position.set(0,5.6,.34);g.add(a);return g});
const QZ=24,SH={mostrador:{x:.6,z:QZ-1.35},estante:{x:0,y:.95,z:QZ-4.4}};
const VI={piel:'gris',coco:'mono',cara:'gafas',ropa:'vieja'},PA={piel:'abedul',coco:'pan',cara:'bigote',ropa:'mandil'};
const BARRA=`<g transform="rotate(-28)"><rect x="-150" y="-34" width="300" height="68" rx="34" fill="#F2A33A" ${st(12)}/><path d="M-88-20l24 40M-24-22l24 42M40-22l24 42" stroke="#C96F16" stroke-width="13" stroke-linecap="round"/></g>`;
const OREJ=`<g><path d="M-10-150Q-100-150-96-50-92 0-60 40-40 80 10 60 40 40 30 0 70-20 70-80 66-150-10-150z" fill="#F2B27A" ${st(13)}/><path d="M-10-110Q-56-108-52-50-30-60-10-40" fill="none" stroke="#B5652B" stroke-width="12" stroke-linecap="round"/></g>`;
const GLOB=(t,a,b,x,y,ch,s=1,dir=1)=>{if(t<a||t>b)return'';const k=back(P(t,a,.2))*(1-P(t,b-.1,.1));return G(`translate(${x} ${y}) scale(${k*s})`,`<path d="M${dir*-70} 130L${dir*-150} 250L${dir*20} 150z" fill="#fff" ${st(15)}/><ellipse rx="235" ry="170" fill="#fff" ${st(15)}/><path d="M${dir*-66} 128L${dir*-120} 205L${dir*10} 148z" fill="#fff"/>`+ch)};
const bocz=(i,t)=>{const h=habla(i,t);return h&&h.mouth?h:{mouth:'talk',open:.35+.5*Math.abs(Math.sin(t*19))}};
const yo=(t,o={},p={})=>({id:'yo',svg:zq({...YO,...o}),x:-1.05,z:QZ+.6,s:1.12,...p});
const pan=(t,o={},p={})=>({id:'pa',svg:zq({...PA,...o}),x:1.05,y:.98,z:QZ-2.5,s:1.2,...p});
const vie=(t,o={},p={})=>({id:'vi',svg:zq({...VI,...o}),x:-3.0,z:QZ-.4,s:1.0,...p});
const HO=[-70,130];
const T0=(t,u,d,c,v,f,ac,sv='',ex={})=>({cam:mx3(c[0],c[1],eo(clamp(u/d))),ve:v,fov:f,cosas:SH,actores:ac,svg:sv,...ex});
const tem=(t,a,f=.03)=>t>a?f*Math.sin((t-a)*52)*Math.exp(-(t-a)*8):0;
// 0 gancho
pl(-.1,(t,u)=>T0(t,u,1.2,[[-.3,2.1,34.2],[-.15,2.0,32.2]],[-.1,1.85,QZ-1],52,[yo(t,{...bocz(0,t),armL:[-90,-40],armR:[110,-90]},{y:.1*Math.abs(Math.sin(t*10))}),pan(t,{mouth:'smirk',lid:.4,px:-.4,armR:[80,-150],manoR:OREJ})],cart(t,-.4,1.3,'AQUÍ NADIE','¡OYE NADA! 👂','#FFD21F',330)));
pl(L[1].t0-.05,(t,u)=>T0(t,u,.4,[[1.25,2.2,28.6],[1.25,2.2,27.6]],[1.25,2.25,QZ-2.5],40,[pan(t,{mouth:'o',lid:0,px:-.3,brow:-20,armR:[92,-140],manoR:OREJ})],cart(t,L[1].t0-.05,L[1].t1+.1,'','¿QUÉ? 👂','#FF5A4A',330),{giro:tem(t,L[1].t0)}));
// 2 pide
pl(L[2].t0-.06,(t,u)=>T0(t,u,1.2,[[-1.2,2.0,32.4],[-.7,1.95,31.4]],[-.3,1.8,QZ],48,[yo(t,{...bocz(2,t),px:.6,armR:[120,-60],armL:HO}),pan(t,{mouth:'smirk',lid:.35,px:-.7})],GLOB(t,w(2,'una')-.1,L[2].t1+.1,690,330,BARRA)));
// 3 llama a Juan
const JU=w(3,'¡juan')-.08;
pl(L[3].t0-.05,(t,u)=>T0(t,u,.9,[[1.6,2.2,29.2],[1.35,2.25,28.2]],[1.2,2.2,QZ-2.5],42,[pan(t,{...bocz(3,t),px:-.5,brow:-10,armR:[90,-130],manoR:OREJ})],cart(t,L[3].t0,JU,'¿QUE LLAME','A JUAN? 📞','#fff',330)));
pl(JU,(t,u)=>T0(t,u,.6,[[0,2.6,33.8],[0,2.9,35.2]],[0,2.3,QZ-1.5],54,[yo(t,{mouth:'flat',lid:.1,brow:-14,sweat:(t*1.5)%1}),pan(t,{mouth:'laugh',lid:0,armL:[-120,-120],armR:[120,-120]},{y:.8+.2*Math.abs(Math.sin(t*14))}),{id:'ju',svg:zq({piel:'miel',coco:'gorra',mouth:'feliz',lid:.1,armL:[-140,-150],armR:HO.map(x=>-x).reverse()}),x:mix(5.5,3.1,back(P(t,JU+.18,.3))),z:QZ+1,s:1.15,rz:-.12}],cart(t,JU,L[3].t1+.12,'','¡JUAAAN! 📢','#FF5A4A',330),{giro:tem(t,JU,.05)}));
// 4 la vieja
pl(L[4].t0-.05,(t,u)=>T0(t,u,.8,[[-2.4,1.9,30.8],[-2.35,1.9,29.8]],[-2.3,1.8,QZ-.4],42,[vie(t,{...bocz(4,t),lid:.1,px:.5,brow:-14,armL:[-110,-70],armR:[96,-120]}),yo(t,{mouth:'o',lid:0,px:-.9,brow:-20,sweat:(t*1.8)%1},{x:-1.0,z:QZ-.9})],cart(t,w(4,'pis')-.2,L[4].t1+.12,'¿QUIÉN SE HA','HECHO PIS? 💦','#FFD21F',330)));
// 5 grita
const BR=w(5,'barra')-.12,DP=w(5,'pan')-.2;
const grito=(t,u,z,l1,l2,a,b,i=5)=>T0(t,u,.4,[[-1.05,1.7,QZ+z],[-1.05,1.7,QZ+z-.5]],[-1.05,1.72,QZ+.6],44,[yo(t,{mouth:'laugh',lid:0,brow:22,px:0,armL:[-120,-100],armR:[120,-100]},{y:.12*Math.abs(Math.sin(t*22))})],cart(t,a,b,l1,l2,'#FF5A4A',330),{giro:tem(t,a,.05)});
pl(L[5].t0-.05,(t,u)=>grito(t,u,5.6,'','¡NO! 😤',L[5].t0-.05,BR));
pl(BR,(t,u)=>grito(t,u,4.5,'¡UNA','BARRA!',BR,DP));
pl(DP,(t,u)=>grito(t,u,3.5,'¡DE','PAN! 🥖',DP,L[5].t1+.08));
// 6 Milan
pl(L[6].t0-.05,(t,u)=>T0(t,u,.9,[[1.8,2.1,29.6],[1.5,2.2,28.4]],[1.2,2.2,QZ-2.5],42,[pan(t,{...bocz(6,t),px:-.5,armL:[-110,-90],armR:[110,-90]})],cart(t,w(6,'milán')-.22,L[6].t1+.1,'¿VIENES DE','MILÁN? 🇮🇹🍕','#7CF25A',330)));
// 7 pan!
pl(L[7].t0-.06,(t,u)=>T0(t,u,.3,[[-1.05,1.8,QZ+3.6],[-1.05,1.75,QZ+2.7]],[-1.05,1.72,QZ+.6],54,[yo(t,{mouth:'laugh',lid:0,brow:26,armL:[-130,-130],armR:[130,-130]},{y:.1*Math.abs(Math.sin(t*30))})],cart(t,L[7].t0-.06,L[8].t0-.04,'','¡PAAAN! 🥖','#FF2A2A',330),{giro:tem(t,L[7].t0,.09)}));
// 8 al suelo
const DI=w(8,'disparan')-.35;
pl(L[8].t0-.05,(t,u)=>{const k=eo(P(t,L[8].t0+.05,.35));return T0(t,u,1.1,[[-.4,2.6,33.8],[-.3,2.2,32.8]],[-.3,1.6,QZ-.5],54,[vie(t,{...bocz(8,t),lid:0,armL:[-150,-60],armR:[150,-60]},{x:-1.9+1.0*k,z:QZ+2.0,rz:1.5*k,y:.65*k+.9*Math.sin(k*3.14)}),yo(t,{mouth:'flat',lid:.25,px:-.7,py:.6},{x:-.35}),pan(t,{mouth:'o',lid:0,armL:[-150,-60],armR:[150,-60]},{y:mix(.98,-1.7,eo(P(t,L[8].t0+.3,.25)))})],cart(t,L[8].t0,DI,'','¡AL SUELO! 🙈','#FFD21F',330)+cart(t,DI,L[8].t1+.1,'¡QUE','DISPARAN! 💥','#FF5A4A',330),{giro:tem(t,L[8].t0+.35,.06),humo:humo(t,L[8].t0+.38,-2.8,.2,QZ+1.9,18,2.2,.4,.7)})});
// 9 papel
const PAPEL=(s=1)=>`<g transform="scale(${s})"><path d="M-240-170L230-190 246 176-226 190z" fill="#fff" ${st(14)}/><path d="M-190-110H-60M-190-70H-90" stroke="#9FB6D8" stroke-width="10" stroke-linecap="round"/><g transform="translate(0 40) scale(1.15)">${BARRA}</g></g>`;
pl(L[9].t0-.05,(t,u)=>T0(t,u,.9,[[-.2,2.0,33.0],[-.1,2.0,32.0]],[-.05,1.9,QZ],46,[yo(t,{mouth:'smirk',lid:.3,px:.6,armR:[110,-90],armL:HO}),pan(t,{mouth:'flat',lid:.2,px:-.6}),{id:'pp',svg:PAPEL(),x:.62,y:mix(.1,1.1,back(P(t,L[9].t0+.3,.3))),z:QZ+1.0,s:.72,rz:.06*Math.sin(t*5),sombra:0,suelo:-9}],cart(t,w(9,'papel')-.25,L[9].t1+.08,'','¡POR ESCRITO! ✍️','#6FE3FF',330)));
pl(L[10].t0-.05,(t,u)=>T0(t,u,.7,[[1.3,2.3,28.4],[1.2,2.3,27.5]],[1.2,2.3,QZ-2.5],42,[pan(t,{...bocz(10,t),lid:.45,py:.7}),{id:'pp',svg:PAPEL(),x:1.75,y:1.35,z:QZ-1.6,s:.5,rz:-.1,sombra:0,suelo:-9}],cart(t,w(10,'dibujo')-.25,L[10].t1+.1,'BONITO','DIBUJO 🖼️','#FF9BD0',330)));
// 11 gestos
pl(L[11].t0-.05,(t,u)=>{const f=Math.floor(u/.2)%4,A=[[[-150,-60],[150,-60]],[[-60,-150],[60,-150]],[[-120,40],[120,-140]],[[-30,-30],[30,-30]]][f];return T0(t,u,.8,[[-1.1,1.9,31.6],[-1.1,1.85,30.4]],[-1.05,1.75,QZ+.6],46,[yo(t,{mouth:['laugh','o','smirk','feliz'][f],lid:.05,brow:-10,armL:A[0],armR:A[1],run:f%2?1.4:3},{y:.3*(f%2),rz:[.12,-.12,.2,0][f]}),vie(t,{mouth:'flat',lid:.4,px:.6},{x:-3.3})],cart(t,w(11,'gestos')-.25,L[11].t1+.08,'','¡CON GESTOS! 🕺','#7CF25A',330))});
// 12 boda
const CA=w(12,'casarte')-.18;
pl(L[12].t0-.05,(t,u)=>T0(t,u,.7,[[1.3,2.2,29.4],[1.25,2.25,28.2]],[1.2,2.25,QZ-2.5],42,[pan(t,{...bocz(12,t),lid:.02,px:-.4,armL:[-100,-100],armR:[104,-130]})],cart(t,L[12].t0,CA-.3,'','¡YA LO TENGO! 💡','#FFD21F',330)));
const VELO=`<path d="M-120-150Q0-225 120-150L165 90Q126 30 106-70H-106Q-126 30-165 90z" fill="#fff" opacity=".72" ${st(6)}/>`;
pl(CA,(t,u)=>T0(t,u,1,[[0,2.3,34.0],[0,2.1,32.8]],[0,1.95,QZ],48,[yo(t,{mouth:'o',lid:0,brow:-24,px:.7,sweat:(t*1.7)%1},{x:-1.05}),{id:'pa',svg:zq({...PA,mouth:'feliz',lid:.35,px:-.8,armL:[-100,-60],armR:[90,-110]})+VELO,x:1.05,z:QZ+.4,s:1.2,rz:.08*Math.sin(t*5)}],cart(t,CA,L[12].t1+.14,'¿QUIERES','CASARTE? 💍','#FF9BD0',330)+[0,1,2,3,4,5].map(i=>{const q=((t*.7+i*.17)%1);return G(`translate(${180+i*145} ${900-q*620}) scale(${.6+.3*(i%3)})`,`<path d="M0 40C-70-10-50-60-20-60-6-60 0-46 0-40 0-46 6-60 20-60 50-60 70-10 0 40z" fill="#FF4D7D" stroke="#fff" stroke-width="9"/>`,1-q)}).join(''),{hora:'tarde'}));
// nuevas: el cura y Nadia
const CUR={piel:'nogal',coco:'cura',ropa:'cura'};
const PALA=`<path d="M0-170V170" ${st(34)}/><path d="M0-170V170" stroke="#B9763E" stroke-width="16"/><path d="M-58 150H58V230Q50 300 0 320-50 300-58 230z" fill="#A9B4CC" ${st(13)}/>`;
const cur=(t,o={},p={})=>({id:'cur',svg:zq({...CUR,armL:HO,armR:[104,-20],manoR:PALA,...o}),x:1.6,z:QZ+.9,s:1.15,...p});
pl(L[13].t0-.05,(t,u)=>T0(t,u,.8,[[.4,2.2,34],[.6,2.1,32.8]],[.4,1.85,QZ],48,[yo(t,{mouth:'o',lid:0,px:.8,brow:-20,sweat:(t*1.7)%1}),pan(t,{mouth:'laugh',lid:.1,armL:[-120,-120],armR:[120,-120]},{x:.5}),cur(t,{mouth:'flat',lid:.3,px:-.6},{x:mix(5.5,1.9,back(P(t,L[13].t0+.25,.35))),rz:-.06*Math.sin(t*12)})],cart(t,w(13,'cura')-.25,L[13].t1+.1,'Y VINO','EL CURA ⛪','#FFD21F',330)));
pl(L[14].t0-.05,(t,u)=>T0(t,u,.7,[[1.7,2.0,30.4],[1.65,2.0,29.4]],[1.6,1.8,QZ+.9],42,[cur(t,{...bocz(14,t),lid:.15,px:-.6})],cart(t,w(14,'entierro')-.3,L[14].t1+.08,'¿A QUIÉN','ENTIERRO? ⚰️','#7CF25A',330)));
pl(L[15].t0-.05,(t,u)=>T0(t,u,.4,[[-1.05,1.7,QZ+4.6],[-1.05,1.7,QZ+3.8]],[-1.05,1.72,QZ+.6],44,[yo(t,{mouth:'laugh',lid:0,brow:22,armL:[-120,-100],armR:[120,-100]},{y:.12*Math.abs(Math.sin(t*22))})],cart(t,L[15].t0-.05,L[15].t1+.08,'¡NO!','¡A NADIE! 😡','#FF5A4A',330),{giro:tem(t,L[15].t0,.05)}));
const PB=w(16,'¡ay')-.1;
pl(L[16].t0-.05,(t,u)=>T0(t,u,1,[[1.7,2.0,30.2],[1.65,2.0,28.8]],[1.6,1.85,QZ+.9],42,[cur(t,t>PB?{mouth:'sad',lid:.8,brow:-22,lagrima:(t*1.6)%1,armL:[-60,-130]}:{...bocz(16,t),lid:0,px:-.5,brow:-20})],cart(t,L[16].t0,PB,'¿A NADIA?','😨','#fff',330)+cart(t,PB,L[16].t1+.1,'¡AY, POBRE','NADIA! 😭','#6FE3FF',330)));
cosa('tumba',()=>{const g=new T.Group(),m=(w,h,y)=>g.add(mesh(new T.BoxGeometry(w,h,.5),'#F4F7FF',0,y,0));m(2.3,2.0,1.0);const c=mesh(new T.CylinderGeometry(1.15,1.15,.5,28,1,false,0,Math.PI*2),'#F4F7FF',0,2.0,0);c.rotation.x=Math.PI/2;g.add(c);const a=letrero('NADIA',1.9,.62,'','#20202A');a.position.set(0,2.05,.27);g.add(a);const b=letrero('NO EXISTÍA',1.8,.34,'','#C2283A');b.position.set(0,1.4,.27);g.add(b);for(let i=0;i<7;i++){g.add(mesh(new T.SphereGeometry(.17,10,8),['#FF4D6D','#FFD21F','#FF8AD0'][i%3],-1.05+i*.35,.22,.62))}return g});
const NA=w(17,'nadia')-.25;
pl(L[17].t0-.06,(t,u)=>({cam:mx3([-1.6,2.5,25.4],[-.6,2.3,24.0],eo(clamp(u/1.5))),ve:[0,1.6,14],fov:54,sombra:30,foco:[0,0,15],cosas:{tumba:{x:0,z:13.4,s:1.1}},actores:[...[0,1,2,3,4,5].map(i=>({id:'ll'+i,svg:zq({piel:['azul','rosa','miel','verde','cerezo','abedul'][i],coco:['gorra','lazo','paja','flor','boina','pan'][i],mouth:'sad',lid:.8,brow:-22,lagrima:(t*1.6+i*.2)%1,armL:i%2?[-60,-130]:HO,armR:i%2?[70,130]:[60,-130]}),x:(i<3?-1:1)*(1.75+(i%3)*1.05),z:14.6+(i%3)*1.2,s:1.0,y:.06*Math.abs(Math.sin(t*9+i))}))],gente:calle(t,60,11.5,-2,0,ESP),svg:cart(t,w(17,'lloró')-.4,NA,'TODO EL PUEBLO','LLORANDO 😭','#6FE3FF',330)}));
pl(NA,(t,u)=>({cam:mx3([-.2,1.9,22.0],[-.1,1.9,21.0],eo(clamp(u/.8))),ve:[0,1.8,13.4],fov:50,sombra:30,foco:[0,0,15],cosas:{tumba:{x:.95,z:12.8,s:1}},actores:[{id:'yo',svg:zq({...YO,mouth:'flat',lid:.45,brow:0,px:0,armL:HO,armR:[70,130]}),x:-1.0,z:14.6,s:1.1}],gente:calle(t,60,11.5,-2,0,ESP),svg:cart(t,NA,L[17].t1+.16,'PERO NADIA','¡NO EXISTE! 🤦','#FFD21F',330)}));
cosa('placa',()=>{const g=new T.Group();g.add(mesh(new T.CylinderGeometry(.09,.09,3.6,12),'#3A3F52',0,1.8,-.2));g.add(mesh(new T.BoxGeometry(3.5,1.15,.16),'#1E57C8',0,3.5,0));g.add(mesh(new T.BoxGeometry(3.7,1.35,.1),'#fff',0,3.5,-.04));const a=letrero('CALLE NADIA',3.3,.8,'','#fff');a.position.set(0,3.5,.12);g.add(a);return g});
const SP=w(18,'yo')-.12;
pl(L[18].t0-.06,(t,u)=>({cam:mx3([-.8,1.6,23.4],[-.3,2.0,21.6],eo(clamp(u/1.5))),ve:[.1,2.5,14],fov:54,sombra:30,foco:[0,0,14],cosas:{placa:{x:0,z:14}},actores:[0,1,2,3].map(i=>({id:'ap'+i,svg:zq({piel:['azul','rosa','miel','verde'][i],coco:['gorra','lazo','paja','flor'][i],mouth:'laugh',lid:.1,py:-.5,lagrima:(t*1.6+i*.2)%1,armL:[-60+20*Math.sin(t*18),-60],armR:[60-20*Math.sin(t*18),-60]}),x:[-2.5,-1.5,1.5,2.5][i],z:14.6+(i%2),s:.95,y:.1*Math.abs(Math.sin(t*10+i))})),gente:calle(t,60,11,-2,0,CON),svg:cart(t,w(18,'calle')-.45,SP,'¡LE HAN PUESTO','UNA CALLE! 😂','#FFD21F',330)}));
pl(SP,(t,u)=>T0(t,u,.7,[[-1.05,1.8,QZ+5.2],[-1.05,1.75,QZ+4.2]],[-1.05,1.72,QZ+.6],46,[yo(t,{mouth:'sad',lid:.25,brow:-20,px:0,armL:[-40,60],armR:[40,60]})],cart(t,SP,L[18].t1+.12,'Y YO,','¡SIN PAN! 🥖❌','#FF5A4A',330)));
// 13 bajito
const BB=w(19,'una')-.12;
pl(L[19].t0-.05,(t,u)=>T0(t,u,1.7,[[-.4,2.0,33.6],[.1,2.0,31.0]],[.1,2.0,QZ-1],46,[yo(t,{mouth:'smirk',lid:.35,px:.8},{x:mix(-1.8,-.35,eo(clamp(u/1.3))),y:.1*Math.abs(Math.sin(u*9))*(u<1.3)+.35*clamp(u-.6),z:QZ-.3}),pan(t,{mouth:'flat',lid:.2,px:-.5,armL:[-86,-130],manoL:OREJ})],cart(t,w(19,'bajito')-.35,BB,'MUY','BAJITO… 🤫','#fff',330)));
pl(BB,(t,u)=>T0(t,u,1.1,[[.4,2.35,30.2],[.4,2.4,29.4]],[.4,2.2,QZ-1.5],42,[yo(t,{mouth:'talk',open:.12+.12*Math.abs(Math.sin(t*16)),lid:.45,px:.9,armR:[60,-150]},{x:-.42,y:.55,z:QZ-1.6,s:1.0}),pan(t,{mouth:'flat',lid:.1,px:-.8,armL:[-70,-140],manoL:''},{x:1.45})],G('translate(540 470)',tx('una barra de pan…',0,0,62,'#fff')),{giro:.0}));
// 14 lo oye
pl(L[20].t0-.06,(t,u)=>T0(t,u,.9,[[1.3,2.1,28.8],[1.25,2.2,27.4]],[1.2,2.2,QZ-2.5],42,[pan(t,{...bocz(20,t),lid:.3,px:-.4,armL:[-110,-80],armR:[110,-80]})],cart(t,L[20].t0,w(20,'haberlo')-.1,'¡AH!','PAN 🥖','#7CF25A',330)+cart(t,w(20,'haberlo')-.05,L[20].t1+.08,'','HABERLO DICHO 🤷','#FFD21F',330),{giro:tem(t,L[20].t0)}));
// 15 suscribete
pl(L[21].t0-.06,(t,u)=>T0(t,u,1,[[-.1,2.0,33.6],[-.05,2.0,32.4]],[-.05,1.7,QZ],48,[yo(t,{mouth:'laugh',lid:.02,brow:-8,armL:[-130,-130],armR:[96,-80]},{y:.25*Math.abs(Math.sin(t*11))}),pan(t,{espalda:1,armL:HO,armR:[60,-120]}),{id:'br',svg:BARRA,x:1.9,y:2.55+.05*Math.sin(t*8),z:QZ-2.7,s:.55,sombra:0,suelo:-9}],boton(t,L[21].t0-.35)));
// 16 acabado
const AC=w(22,'acabado')-.12;
pl(L[22].t0-.05,(t,u)=>T0(t,u,.8,[[1.3,2.2,29],[1.25,2.25,27.8]],[1.2,2.25,QZ-2.5],42,[pan(t,{...bocz(22,t),mouth:t>L[22].t1-.12?'feliz':bocz(22,t).mouth,lid:.4,px:-.3,armL:[-120,-80],armR:[120,-80]}),{id:'mg',svg:`<path d="M-40 0q20-24 44-6M30 24q22-14 40 6M-70 40q14-18 34-4" stroke="#C96F16" stroke-width="20" stroke-linecap="round"/>`,x:2.0,y:.7,z:QZ-1.0,s:.6,sombra:0,suelo:-9}],cart(t,AC,L[22].t1+.12,'SE HA','ACABADO 🤷','#FF5A4A',330)));
// 17 que?
pl(L[23].t0-.08,(t,u)=>T0(t,u,.4,[[-1.05,1.8,QZ+4.4],[-1.05,1.75,QZ+3.2]],[-1.05,1.72,QZ+.6],48,[yo(t,{mouth:'o',lid:0,brow:-26,px:.2,armR:[92,-130],manoR:OREJ,armL:HO})],cart(t,L[23].t0-.05,TL.D+1,'','¿QUÉ? 👂','#FF5A4A',330),{giro:tem(t,L[23].t0,.07)}));
''')
sfx('64-sordos',[('pop',1,None,0,.7),('whoosh-fast-medium',2,None,-.05,.5),('impact-medium-firm',3,'¡juan',0,.9),('whoosh-fast-hard',3,'¡juan',.12,.7),('notification-failure-wobble',4,'pis',.1,.5),
('swish-hard',5,None,-.05,.7),('impact-medium-firm',5,'barra',-.12,.8),('impact-medium-hard',5,'pan',-.2,.9),('notification-success-ding-ding',6,'milán',.1,.35),('impact-heavy-hard',7,None,-.02,1.1),('bass-sub-drop-short',7,None,0,.7),
('faller-1s-soft',8,None,-.05,.7),('impact-heavy-hard',8,None,.38,1),('swish-soft',9,None,.25,.6),('notification-failure-deflate',10,'dibujo',.15,.6),('whoosh-fast-medium',11,None,0,.6),('whoosh-fast-medium',11,None,.4,.6),
('pop',12,None,0,.7),('notification-success-ding-ding',12,'casarte',.05,.45),('whoosh-fast-medium',13,'cura',-.2,.7),('bass-rumble-short',14,None,0,.7),('impact-medium-hard',15,None,-.02,.9),('notification-failure-deflate',16,'¡ay',.1,.6),('swish-soft',17,None,0,.5),('notification-failure-wobble',17,'nadia',0,.6),('celebration-popper',18,'calle',-.2,.7),('notification-failure-deflate',18,'yo',0,.6),('swish-soft',19,None,0,.4),('impact-medium-firm',20,None,-.04,.8),('click-snap-firm',21,None,.6,.8),('notification-success-ding-ding',21,None,.68,.4),('notification-failure-deflate',22,'acabado',.1,.9),('pop',23,None,-.05,.9)])
