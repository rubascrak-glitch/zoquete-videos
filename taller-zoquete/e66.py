import sys;sys.path.insert(0,'/home/user/taller-tmp')
from base10 import *
haz('66-piedra',r'''
const ZP=-57.75,HN=[-70,130];
const bichz=(t,o={})=>{const ab=o.ab??1,op=o.op||0,my=o.my||0,mx=o.mx??26*Math.sin(t*2.3);return `<path d="M-330 470V60Q-330-270 0-270 330-270 330 60V470z" fill="#12290D" stroke="#5DBB1E" stroke-width="12"/>${[-270,-150,0,150,270].map((x,i)=>`<path d="M${x-34} ${-250+Math.abs(x)*.42+(Math.abs(x)>200?50:0)}l${x*.12+4*Math.sin(t*5+i)} -86 34 80z" fill="#12290D" stroke="#5DBB1E" stroke-width="9" stroke-linejoin="round"/>`).join('')}<path d="M-330 470V60Q-330-250 0-250 330-250 330 60V470z" fill="#12290D"/>${[-122,122].map((x,i)=>{const a=(i?o.abR:o.abL)??ab;return `<g transform="translate(${x} -60)"><clipPath id="o${i}"><rect x="-130" y="${-110+200*(1-a)}" width="260" height="330"/></clipPath><g clip-path="url(#o${i})"><circle r="98" fill="#D9FF5A" stroke="#2F7A1E" stroke-width="16"/><circle cx="${mx}" cy="${my}" r="44" fill="#0B1A08"/><circle cx="${mx+16}" cy="${my-18}" r="14" fill="#fff"/></g></g>`}).join('')}<g transform="translate(0 150)"><ellipse rx="${170+40*op}" ry="${16+130*op}" cy="${50*op}" fill="#3B0710" stroke="#5DBB1E" stroke-width="10"/>${op>.15?`<ellipse rx="110" ry="${60*op}" cy="${50*op+80*op}" fill="#E2405E"/>`:''}${[-120,-60,0,60,120].map(x=>`<path d="M${x-26} ${-8-Math.sqrt(Math.max(0,1-(x/200)**2))*120*op+50*op}h52l-26 ${26+44*op}z" fill="#fff" stroke="#12290D" stroke-width="7" stroke-linejoin="round"/>`).join('')}</g>${o.llora?`<path d="M-122 60q-34 60 0 74 34-14 0-74" fill="#7BD3FF" stroke="${INK}" stroke-width="7" transform="translate(0 ${60*(t%1)})"/>`:''}`};
const mon=(t,o={},p={})=>({id:'mon',svg:bichz(t,o),x:.0,y:.55,z:ZP,s:1.35,sombra:0,suelo:-9,...p});
const PZ={pozo:{x:0,y:.02,z:-57.4},tapa:{x:0,y:.12,z:-58.6,rx:-1.55}};
const PIED=(o,g=1)=>`<defs><filter id="gr"><feColorMatrix type="matrix" values=".2 .45 .08 0 .16 .2 .45 .08 0 .17 .2 .45 .08 0 .2 0 0 0 1 0"/></filter></defs><g filter="url(#gr)">${zq(o)}</g>${g?`<path d="M-90-40l34 40-20 44 40 38M70-70l-26 46 34 30M10 60l24 30" fill="none" stroke="#4A4F5C" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>`:''}`;
const VIC={piel:'rosa',coco:'lazo',ropa:'falda',ropaC:'#8E3BD0'},VI2={piel:'azul',coco:'gorra'},PNA={piel:'abedul',coco:'pan',cara:'bigote',ropa:'mandil'},ABZ={piel:'cerezo',coco:'mono',cara:'gafas',ropa:'vieja'},LIS={piel:'verde',coco:'birrete',cara:'gafas'};
const BARZ=`<g transform="rotate(-28)"><rect x="-150" y="-34" width="300" height="68" rx="34" fill="#F2A33A" ${st(12)}/><path d="M-88-20l24 40M-24-22l24 42M40-22l24 42" stroke="#C96F16" stroke-width="13" stroke-linecap="round"/></g>`;
const bocz=(i,t)=>habla(i,t);
const ACT=(o,x=-1.25,p={})=>({id:'ac',svg:zq(o),x,z:-54.3,s:1.12,...p});
// comido: vuela a la boca y desaparece
const come=(o,t,a,x=-1.25)=>{const k=P(t,a,.3);return k>=1?[]:[{id:'ac',svg:zq(k>0?{...o,mouth:'o',lid:0,armL:[-150,-80],armR:[150,-80]}:o),x:mix(x,.15,k),y:1.7*Math.sin(k*1.9),z:mix(-54.3,-57.2,k),s:1.12*(1-.62*k),rz:-5*k}]};
const bocaZ=(t,a)=>t<a?eo(P(t,a-.2,.18)):Math.max(0,1-P(t,a+.26,.07))+(t>a+.4?.18*Math.abs(Math.sin((t-a)*15)):0);
const tem=(t,a,f=.04)=>t>a?f*Math.sin((t-a)*56)*Math.exp(-(t-a)*7):0;
const N=(t,u,d,c,v,f,ac,sv='',ex={})=>({hora:'tarde',cam:mx3(c[0],c[1],eo(clamp(u/d))),ve:v,fov:f,cosas:PZ,actores:ac,svg:sv,...ex});
// 0
const PI=w(0,'piedra')-.12,MI=w(0,'mientes')-.42,CO=w(0,'come')-.16;
pl(-.1,(t,u)=>N(t,u,1.6,[[-.5,1.5,-45.4],[-.3,1.7,-47.0]],[-.1,1.9,-56],54,[mon(t,{ab:.95,mx:-46,my:22,op:.12+.1*Math.sin(t*6)}),ACT({...VIC,mouth:'talk',open:.3+.5*Math.abs(Math.sin(t*18)),lid:.05,px:.6,armR:[120,-80],armL:HN})],cart(t,-.4,PI-.02,'NO DIGAS','¡LA VERDAD! 🤫','#FFD21F',330)));
pl(PI,(t,u)=>N(t,u,.7,[[-1.0,1.6,-48.4],[-1.1,1.6,-49.4]],[-1.0,1.55,-55],48,[mon(t,{mx:-46,my:20}),{...ACT(VIC),svg:PIED({...VIC,mouth:'o',lid:0,px:.6,armR:[120,-80],armL:HN}),y:.12*Math.exp(-u*9)}],destello(t,PI)+cart(t,PI,MI,'','¡PIEDRA! 🗿','#D5DCE6',330),{giro:tem(t,PI),humo:humo(t,PI,-1.2,.2,-53.8,18,1.8,.4,.7)}));
pl(MI,(t,u)=>N(t,u,.8,[[.1,1.8,-46.8],[0,1.85,-48.0]],[0,1.9,-56],54,[mon(t,{op:bocaZ(t,CO),mx:-20,my:10}),...come({...VI2,mouth:'smirk',lid:.3,px:.6,armR:[110,-90],armL:HN},t,CO)],cart(t,MI,CO,'Y SI','MIENTES… 😏','#fff',330)+cart(t,CO,L[0].t1+.06,'','¡TE COME! 😱','#FF5A4A',330),{giro:tem(t,CO+.3)}));
// 1
const TO=w(1,'tocado')-.42,FI=[{piel:'verde',coco:'flor'},{piel:'cerezo',coco:'paja'},YO,{piel:'azul',coco:'pelo'},{piel:'rosa',coco:'corona'}];
pl(L[1].t0-.05,(t,u)=>{const f=Math.min(8,Math.floor(u/.15)),i=[0,3,1,4,2,0,3,1,4][f];return N(t,u,1.4,[[0,2.4,-45.4],[0,2.3,-46.4]],[0,1.7,-54],56,[mon(t,{mx:(i-2)*22,my:26}),...FI.map((o,k)=>({id:'f'+k,svg:zq({...o,mouth:k==i?'o':'sad',lid:k==i?0:.15,sweat:(t*1.4+k*.2)%1,armL:HN,armR:[70,130]}),x:(k-2)*.86,z:-53,s:.68,y:k==i?.18:0})),{id:'fl',svg:flecha(0,0,1.6,0),x:(i-2)*.86,y:1.85,z:-52.6,s:.55,sombra:0,suelo:-9}],cart(t,w(1,'elige')-.2,TO,'CADA NOCHE','ELIGE A 1 👉','#FFD21F',330))});
pl(TO,(t,u)=>N(t,u,.9,[[0,1.7,-46.2],[0,1.6,-47.4]],[0,1.5,-53],46,[mon(t,{mx:0,my:36}),{id:'yo',svg:zq({...YO,mouth:'o',lid:0,brow:-24,sweat:(t*1.8)%1,armL:HN,armR:[92,-70]}),x:0,z:-52,s:1.1},{id:'fl',svg:flecha(0,0,2,0),x:0,y:2.75+.12*Math.sin(t*14),z:-52,s:.55,sombra:0,suelo:-9}],cart(t,TO+.1,L[1].t1+.08,'HOY ME TOCA','¡A MÍ! 😨','#FF5A4A',330),{giro:tem(t,TO)}));
// 2 panadero
const ME=w(2,'mentira')-.1;
pl(L[2].t0-.06,(t,u)=>N(t,u,1.8,[[-.5,1.7,-46.4],[-.2,1.8,-47.8]],[-.1,1.9,-56],54,[mon(t,{op:bocaZ(t,ME),mx:-30,my:18}),...come({...PNA,...(bocz(2,t)||{}),mouth:'talk',open:.3+.5*Math.abs(Math.sin(t*18)),lid:.25,px:.6,armL:HN,armR:[104,-70],manoR:BARZ},t,ME)],cart(t,w(2,'mi')-.05,ME,'«MI PAN','ESTÁ RICO» 🥖','#FFD21F',330)+cart(t,ME,L[3].t0-.08,'¡MENTIRA!','¡ÑAM! 👅','#FF5A4A',330),{giro:tem(t,ME+.3,.05)}));
// 3 abuela
const VE=w(3,'verdad')-.1;
pl(L[3].t0-.06,(t,u)=>N(t,u,1.5,[[-.5,1.7,-46.6],[-.3,1.8,-47.6]],[-.1,1.9,-56],54,[mon(t,{ab:t>w(3,'feo')?.62:1,mx:-34,my:24,llora:t>w(3,'feo')+.15}),t<VE?ACT({...ABZ,mouth:'talk',open:.3+.5*Math.abs(Math.sin(t*18)),lid:.15,brow:16,px:.6,armL:HN,armR:[130,-90]}):{...ACT(ABZ),svg:PIED({...ABZ,mouth:'laugh',lid:.15,brow:16,px:.6,armL:HN,armR:[130,-90]}),y:.12*Math.exp(-(t-VE)*9)}],destello(t,VE)+cart(t,w(3,'qué')-.05,VE,'«¡QUÉ FEO','ERES!» 👵','#FF9BD0',330)+cart(t,VE,L[4].t0-.08,'ERA VERDAD…','¡PIEDRA! 🗿','#D5DCE6',330),{giro:tem(t,VE),humo:humo(t,VE,-1.2,.2,-53.8,18,1.8,.4,.7)}));
// 4 listo
const CM=w(4,'comió')-.16;
pl(L[4].t0-.06,(t,u)=>N(t,u,1.4,[[-.7,1.7,-46.2],[-.5,1.75,-47.2]],[-.3,1.8,-56],52,[mon(t,{ab:.8,op:t>CM-.3?bocaZ(t,CM):0,mx:-34,my:20}),...come({...LIS,mouth:'flat',lid:.42,brow:8,px:0,armL:[-70,40],armR:[70,40]},t,CM)],cart(t,w(4,'nada')-.3,CM,'EL MÁS LISTO','CALLADO 🤐','#7CF25A',330)+cart(t,w(4,'maleducado')-.25,L[7].t0-.08,'¡POR','MALEDUCADO! 😂','#FF5A4A',330),{giro:tem(t,CM+.3,.05)}));
// nuevas: alcalde y novio
const ALC={piel:'nogal',coco:'chistera',cara:'bigote',ropa:'cura'},NOV={piel:'miel',coco:'pelo',ropa:'cura'};
const IM=L[5].t0+1.72,D2=w(5,'dos')-.2,SU=w(6,'zapatos')-.35;
const escup=(o,t,a,b)=>{const k=P(t,a,.36);return [{id:'ac',svg:zq({...o,mouth:'o',lid:.6*k,armL:[-150,-80],armR:[150,-80]}),x:mix(.15,-1.25,k),y:1.6*Math.sin(k*3.14)*.7+1.2*(1-k),z:mix(-57.2,-54.3,k),s:mix(.45,1.12,k),rz:6.28*k}]};
const COM5=L[5].t0+(D2-L[5].t0)*.74;
pl(L[5].t0-.06,(t,u)=>N(t,u,1.8,[[-.5,1.7,-46.4],[-.2,1.8,-47.6]],[-.1,1.9,-56],54,[mon(t,{op:t<D2+.1?Math.max(bocaZ(t,COM5),t>D2-.25?1:0):bocaZ(t,D2+.45),mx:-30,my:18}),...(t<COM5+.3?come({...ALC,mouth:'talk',open:.3+.5*Math.abs(Math.sin(t*18)),lid:.3,px:.6,armL:[-80,40],armR:[120,-80]},t,COM5):t<D2-.2?[]:t<D2+.2?escup(ALC,t,D2-.2):come({...ALC,mouth:'o',lid:.3},t,D2+.45))],cart(t,w(5,'voy')-.05,COM5,'«BAJARÉ LOS','IMPUESTOS» 🎩','#FFD21F',330)+cart(t,COM5,D2-.05,'¡MENTIRA!','¡ÑAM! 👅','#FF5A4A',330)+cart(t,D2-.05,L[6].t0-.08,'SE LO COMIÓ','¡2 VECES! 😂','#FF5A4A',330),{giro:tem(t,COM5+.3,.05)+tem(t,D2+.75,.05)}));
const ZAPA=`<g transform="translate(-60 0)"><path d="M-46 40V-40H10V0Q70 0 74 40z" fill="#20202A" ${st(12)}/><path d="M-46 40H74" stroke="#fff" stroke-width="8"/></g><g transform="translate(66 14)"><path d="M-46 40V-40H10V0Q70 0 74 40z" fill="#20202A" ${st(12)}/><path d="M-46 40H74" stroke="#fff" stroke-width="8"/></g>`;
const CN=w(6,'dejó')-.5;
pl(L[6].t0-.06,(t,u)=>N(t,u,1.8,[[-.5,1.7,-46.6],[-.2,1.8,-47.4]],[-.1,1.9,-56],54,[mon(t,{op:bocaZ(t,CN),mx:-26,my:t>CN+.35?40:18,ab:t>CN+.35?.8:1}),...come({...NOV,mouth:'talk',open:.3+.5*Math.abs(Math.sin(t*18)),lid:.2,px:.6,sweat:(t*1.7)%1,armL:HN,armR:[96,-80]},t,CN),...(t>CN+.05&&t<SU+.22?[{id:'zp',svg:ZAPA,x:mix(-1.25,.1,eo(P(t,SU,.2))),y:.12+1.5*Math.sin(3.14*P(t,SU,.22)),z:mix(-54.2,-56.6,P(t,SU,.2)),s:.75}]:[])],cart(t,w(6,'mi')-.05,CN,'«MI SUEGRA ES','UN ENCANTO» 😅','#FF9BD0',330)+cart(t,CN+.1,L[7].t0-.08,'NO DEJÓ NI','¡LOS ZAPATOS! 👞','#FF5A4A',330),{giro:tem(t,CN+.3,.05)}));
// 5 me toco
const AB=w(7,'abrió')-.1;
pl(L[7].t0-.06,(t,u)=>N(t,u,.6,[[0,1.9,-45.4],[0,1.7,-46.8]],[0,1.5,-54],50,[{id:'yo',svg:zq({...YO,mouth:'sad',lid:0,brow:-24,sweat:(t*1.8)%1,armL:HN,armR:[70,130]}),x:0,z:-53,s:1.1,y:.05*Math.abs(Math.sin(t*26))}],cart(t,L[7].t0,AB,'','ME TOCÓ… 😰','#fff',330),{cosas:{pozo:PZ.pozo,tapa:{x:0,y:.12,z:-58.6,rx:-.1-.08*Math.abs(Math.sin(t*24))}}}));
pl(AB,(t,u)=>{const k=eo(P(t,AB+.05,.35));return N(t,u,1.1,[[1.9,1.7,-48.4],[1.5,1.8,-49.4]],[.1,mix(1.0,1.9,k),-57.5],54,[mon(t,{ab:eo(P(t,AB+.3,.3)),mx:-10,my:20},{y:mix(-2.4,.55,eo(P(t,AB+.12,.45)))}),{id:'yo',svg:zq({...YO,espalda:1,armL:HN,armR:[70,130]}),x:-.12,z:-54.4,s:.8,y:.04*Math.abs(Math.sin(t*30))}],'',{cosas:{pozo:PZ.pozo,tapa:{x:0,y:.12,z:-58.6,rx:-1.55*k}},giro:tem(t,AB,.03)})});
// 6 habla
pl(L[8].t0-.08,(t,u)=>N(t,u,.4,[[0,2.1,-50.6],[0,2.1,-52.0]],[0,2.15,ZP],52,[mon(t,{op:.25+.5*Math.abs(Math.sin((t-L[8].t0)*8))*(t<L[8].t1),mx:0,my:16})],cart(t,L[8].t0-.05,L[9].t0-.08,'','HABLA. 👹','#7CF25A',330),{giro:tem(t,L[8].t0,.06)}));
// 7 que digo
const QU=w(9,'qué')-.15;
pl(L[9].t0-.08,(t,u)=>N(t,u,.8,[[0,1.8,-46.2],[0,1.7,-47.2]],[0,1.6,-54],50,[{id:'yo',svg:zq({...YO,mouth:'talk',open:.2+.4*Math.abs(Math.sin(t*17)),lid:0,brow:-20,px:.7*Math.sign(Math.sin(u*7)),sweat:(t*1.8)%1,armL:HN,armR:[70,130]}),x:0,z:-53,s:1.05},{id:'pi',svg:PIED({...VIC,mouth:'o',lid:0}),x:-1.6,y:.5,z:-55.4,s:.95},{id:'ab',svg:PIED({...ABZ,mouth:'laugh',lid:.15,armR:[130,-90]}),x:1.6,y:.5,z:-55.4,s:.95}],cart(t,L[9].t0,QU,'NI VERDAD','NI MENTIRA 🤯','#FFD21F',330)+cart(t,QU,L[9].t1+.08,'¿Y QUÉ','LE DIGO? 😭','#FF5A4A',330)));
// 8 cta
pl(L[10].t0-.06,(t,u)=>N(t,u,1.3,[[.3,1.7,-48.6],[.2,1.6,-49.6]],[.15,1.55,-54],50,[mon(t,{mx:0,my:26,ab:.8}),{id:'yo',svg:zq({...YO,...(habla(10,t)||{}),lid:0,brow:-18,px:0,armL:[-110,-60],armR:[112,-60]}),x:0,z:-53,s:1.05,y:.08*Math.abs(Math.sin(t*12))}],cart(t,L[10].t0,w(10,'suscríbete')-.12,'¿QUÉ LE DIRÍAS','TÚ? 👇','#7CF25A',330)+boton(t,w(10,'suscríbete')-.5)));
// 9 papel
const OJ=w(11,'ojos')-.35,PP=w(11,'queda')-.12;
pl(L[11].t0-.06,(t,u)=>N(t,u,.7,[[0,1.7,-48.8],[0,1.72,-49.7]],[0,1.7,-53],40,[{id:'yo',svg:zq({...YO,mouth:'flat',lid:.42,brow:16,px:0,armL:HN,armR:[70,130]}),x:0,z:-52.6,s:1.15}],'',{}));
pl(OJ,(t,u)=>N(t,u,.7,[[0,2.3,-51.4],[0,2.35,-52.6]],[0,2.4,ZP],44,[mon(t,{mx:0,my:12,ab:.75})],'',{}));
pl(PP,(t,u)=>N(t,u,.9,[[1.4,1.7,-48.8],[1.1,1.75,-49.8]],[-.1,1.8,-56],52,[mon(t,{mx:-44,my:24,ab:.9}),ACT({...YO,...(habla(11,t)||{}),lid:.25,px:.6,brow:-6,armL:HN,armR:[110,-90]},-1.05,{z:-54.6})],cart(t,PP,L[11].t1+.3,'¿QUEDA','PAPEL? 🧻','#FFD21F',330)));
// 10 eh
pl(L[12].t0-.08,(t,u)=>N(t,u,.35,[[0,2.2,-51.6],[0,2.2,-52.4]],[0,2.2,ZP],50,[mon(t,{mx:0,my:4,abL:.55,abR:1,op:.12},{rz:.14*eo(clamp(u/.2))})],cart(t,L[12].t0-.05,L[13].t0-.08,'','¿EH? 🤨','#7CF25A',330)));
// 11 explicacion
pl(L[13].t0-.07,(t,u)=>N(t,u,1.6,[[.2,1.7,-47.8],[0,1.65,-49.0]],[0,1.6,-54],48,[mon(t,{mx:0,my:26,abL:.6,abR:.95}),{id:'yo',svg:zq({...YO,...(habla(13,t)||{}),cara:'sol',lid:.3,armL:HN,armR:[112,-110]}),x:0,z:-53,s:1.05}],cart(t,w(13,'pregunta')-.15,w(13,'tampoco')-.2,'PREGUNTAR','NO ES VERDAD ❌','#FFD21F',330)+cart(t,w(13,'tampoco')-.18,L[13].t1+.08,'…NI TAMPOCO','MENTIRA 🧠','#7CF25A',330)));
// 12 lunes
pl(L[14].t0-.06,(t,u)=>N(t,u,1.1,[[.2,2.1,-46.2],[.1,2.2,-47.8]],[0,2.1,-56.5],54,[mon(t,{mx:50*Math.sin(t*1.2),my:-40,abL:.6,abR:.9},{rz:.1*Math.sin(t*1.6)}),{id:'yo',svg:zq({...YO,cara:'sol',mouth:'feliz',lid:.4,armL:[-110,60],armR:[110,60]}),x:-1.15,z:-53.4,s:.75},{id:'pal',svg:zq({piel:'miel',coco:'nada',mouth:'feliz',lid:.4}),x:1.25,z:-53.4,s:.55}],[0,1,2].map(i=>G(`translate(${430+i*110} ${560+18*Math.sin(t*6-i)}) scale(${back(P(t,L[14].t0+.12*i,.2))})`,`<circle r="34" fill="#fff" ${st(10)}/>`)).join('')+cart(t,w(14,'lunes')-.3,L[14].t1+.08,'LLEVA ASÍ','DESDE EL LUNES 🤔','#FFD21F',330)));
// 13 bucle
pl(L[15].t0-.06,(t,u)=>N(t,u,1.4,[[-.5,1.6,-47.6],[-.45,1.55,-46.4]],[-.1,1.85,-56],54,[mon(t,{ab:.95,mx:-46*clamp(u),my:22,op:.12}),{id:'yo',svg:zq({...YO,...(habla(15,t)||{}),lid:.1,px:0,brow:-14,armL:HN,armR:[70,-150]}),x:-.85,z:-51.4,s:.95}],cart(t,L[15].t0,TL.D+1,'NO DIGAS','¡LA VERDAD! 🤫','#FFD21F',330)));
''')
sfx('66-piedra',[('impact-heavy-hard',0,'piedra',-.1,1),('foley-wood-touch',0,'piedra',.0,.6,6,.04),('swish-hard',0,'come',-.16,.8),('impact-medium-hard',0,'come',.14,1),('bass-sub-drop-short',0,'come',.14,.6),
('pop',1,None,.0,.5,8,.15),('impact-medium-firm',1,'tocado',-.4,.9),('swish-hard',2,'mentira',-.1,.8),('impact-medium-hard',2,'mentira',.2,1),
('impact-heavy-hard',3,'verdad',-.08,1),('notification-failure-deflate',3,'feo',.35,.4),('swish-hard',4,'comió',-.16,.8),('impact-medium-hard',4,'comió',.14,1),('notification-failure-wobble',4,'maleducado',.1,.5),
('swish-hard',5,'voy',1.0,.7),('impact-medium-hard',5,'dos',-.35,.9),('impact-heavy-hard',5,'dos',.75,1),('swish-hard',6,'encanto',.55,.7),('impact-medium-hard',6,'dejó',-.2,1),('pop',6,'zapatos',-.1,.8),('bass-rumble-short',7,'abrió',-.05,1),('impact-heavy-hard',8,None,-.05,1.1),('bass-sub-drop-short',8,None,0,.8),('swish-soft',9,'qué',-.1,.5),
('click-snap-firm',10,'suscríbete',.45,.8),('notification-success-ding-ding',10,'suscríbete',.52,.4),('whoosh-fast-medium',11,'ojos',-.3,.5),('pop',12,None,-.05,.9),('notification-success-ding-ding',13,'tampoco',.0,.4),('swish-soft',14,None,-.05,.5),('bass-rumble-short',15,None,0,.6)])
