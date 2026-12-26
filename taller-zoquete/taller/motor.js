// Motor comun: helpers, primeros planos y subtitulos
const clamp=(x,a=0,b=1)=>Math.max(a,Math.min(b,x)),P=(t,a,d)=>clamp((t-a)/d),mix=(a,b,k)=>a+(b-a)*k;
const eo=x=>1-Math.pow(1-x,3),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2;
const back=x=>{x=clamp(x);return 1+2.7*Math.pow(x-1,3)+1.7*Math.pow(x-1,2)};
const el=x=>x<=0?0:x>=1?1:Math.pow(2,-9*x)*Math.sin((x*8-.75)*2.094)+1;
const L=TL.lines,W=(i,j)=>L[i].words[j].t;
const txt=(s,x,y,z,f='#fff',e='',o=.16)=>`<text x="${x}" y="${y}" font-family="B" font-size="${z}" fill="${f}" stroke="${INK}" stroke-width="${z*o*2}" stroke-linejoin="round" paint-order="stroke" text-anchor="middle" ${e}>${s}</text>`;
const G=(tr,s,e='')=>`<g transform="${tr}" ${e}>${s}</g>`;
const shake=(t,a)=>[Math.sin(t*91)*a,Math.cos(t*77)*a];
function rays(cx,cy,c1,c2,t,n=14){let o=`<rect x="-200" y="-200" width="1480" height="2320" fill="${c1}"/><g transform="translate(${cx} ${cy}) rotate(${t*22})" fill="${c2}">`;for(let i=0;i<n;i++){const a=i/n*6.2832,b=a+3.1416/n;o+=`<path d="M0 0L${2200*Math.cos(a)} ${2200*Math.sin(a)}L${2200*Math.cos(b)} ${2200*Math.sin(b)}Z"/>`}return o+'</g>'}
const GY=1190,TX=560;
function world(o,t){ // fondo + suelo
 const {sky1='#35B6FF',sky2='#B9ECFF',gray=0,right=0,left=0,hole=0}=o;
 const c=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})" fill="${gray?'#e9e9e9':'#fff'}" opacity=".92"><circle r="60"/><circle cx="66" cy="-22" r="74"/><circle cx="140" cy="4" r="54"/><rect x="-10" y="4" width="160" height="56" rx="28"/></g>`;
 const gr=gray?'#8d8d8d':'#5CC83B',e1=gray?'#777':'#B06A32',e2=gray?'#666':'#8E4F22',e3=gray?'#555':'#6E3816';
 return `<defs><linearGradient id="sk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${sky1}"/><stop offset="1" stop-color="${sky2}"/></linearGradient></defs><rect x="-500" y="-500" width="2080" height="${GY+520}" fill="url(#sk)"/>
 ${c((t*22+90)%1500-250,560,1)}${c((t*13+800)%1500-250,760,.8)}
 <path d="M-500 ${GY}V1040Q-200 930 60 1040T560 1030T1100 1010T1600 1060V${GY}Z" fill="${gray?'#a5a5a5':'#8FDC62'}"/>
 <rect x="-500" y="${GY}" width="2080" height="1300" fill="${e1}"/><path d="M-500 1420q130-34 260 0t260 0 260 0 260 0 260 0 260 0 260 0V2500H-500Z" fill="${e2}"/><path d="M-500 1690q160-30 320 0t320 0 320 0 320 0 320 0 320 0V2500H-500Z" fill="${e3}"/>
 ${[[90,1300,20],[250,1380,14],[900,1330,22],[1010,1500,15],[140,1560,24],[760,1600,18],[480,1640,14],[930,1780,26],[300,1800,20]].map(([x,y,r])=>`<ellipse cx="${x}" cy="${y}" rx="${r*1.4}" ry="${r}" fill="#fff" opacity=".18"/>`).join('')}
 <rect x="-500" y="${GY-14}" width="2080" height="42" fill="${gr}"/><path d="M-500 ${GY-14}H1580" stroke="${INK}" stroke-width="10"/>`}
const cam=(x,y,z,r=0)=>`translate(540 960) rotate(${r}) scale(${z}) translate(${-x} ${-y})`;
const talk=(i,t)=>t>L[i].t1?.02:clamp((TL.boca[Math.round(t*30)]||0)*1.15);
const golpe=(i,t)=>{let k=0;L[i].words.forEach((w,j)=>{if(t>=w.t-.03)k=j});const d=t-L[i].words[k].t+.03;return [Math.exp(-Math.max(0,d)*8)*(d>=0?1:0),k]};
// Zoquete de cuerpo entero, actuando con cada palabra
function actua(i,t,p){const [b,k]=golpe(i,t),h=t>L[i].t1,s=Math.sin(t*5);if(p.arms)return p;
 const up=p.mouth==='laugh',lado=k%2;
 return {...p,arms:1,armL:up?[-120,-60+40*Math.sin(t*26)]:lado?[-110-20*b,60-190*b]:[-90,120+20*s],armR:up?[120,-60-40*Math.sin(t*26)]:!lado?[120+20*b,50-190*b]:[90,120-20*s],brow:(p.brow||0)-8*b}}
let FONDO=0;
function close(i,t,o){const q=L[i],a=t-q.t0,e=P(t,q.t0-.04,.42),[sx,sy]=shake(t,o.sh||0),[b]=golpe(i,t),f=o.f(a),ri=f.mouth==='laugh'?Math.abs(Math.sin(t*15)):0;
 const m=q.words.find(x=>x.t-q.t0>.75&&q.t1-x.t>.25),z=(o.z||1.72)*.86*(1+(o.push||0)*a)*(m?1+.13*el(P(t,m.t-.04,.4)):1),sal=e<1?Math.pow(1-e,2)*1500-120*Math.sin(e*3.14):0,sq=e<1?1+.22*Math.cos(e*9)*(1-e):1+.055*b-.05*ri;
 const ant=FONDO;FONDO=1;const pre=i?sceneAt(q.t0-.09):rays(540,960,o.c1,o.c2,t);FONDO=ant;
 const lineas=[...Array(22)].map((_,j)=>{const g=j/22*6.283+Math.floor(t*12)*.13,r0=760+90*Math.sin(j*7+Math.floor(t*12)),w=.035;return `<path d="M${540+Math.cos(g)*r0} ${1000+Math.sin(g)*r0}L${540+Math.cos(g-w)*1500} ${1000+Math.sin(g-w)*1500}L${540+Math.cos(g+w)*1500} ${1000+Math.sin(g+w)*1500}z"/>`}).join('');
 return `<g filter="url(#desen)">${G(cam(540,960,1.12+.05*a),pre)}</g><rect x="-300" y="-300" width="1700" height="2500" fill="${o.c1}" opacity=".5"/><g fill="#fff" opacity=".5">${lineas}</g>`+(o.under||'')
 +`<ellipse cx="${540+sx}" cy="${960+338*z}" rx="${250*z}" ry="${34*z}" fill="${INK}" opacity="${.4*e}"/>`
 +G(`translate(${540-20*z+sx} ${960+sal+sy-(e>=1?26*b+24*ri:0)*((o.bob??10)>0?1:.3)+((o.bob||0)>30?Math.sin(a*7)*o.bob:0)}) rotate(${(o.rot||0)+Math.sin(a*6)*(o.sway??2.5)*.8}) translate(0 ${336*z*(1-sq)}) scale(${z*(2-sq)} ${z*sq})`,zoquete({leaf:18*Math.sin(a*11)*Math.exp(-a*1.2)+14*b+(1-e)*50,...actua(i,t,f)}),o.filt?`style="filter:${o.filt}"`:'')+(o.over||'')}
// Zoquete pequeno dentro de la escena: pies en (x,y)
const mini=(x,y,s,t,o={})=>{const j=o.salta?Math.abs(Math.sin(t*o.salta)):0,sq=1-.12*(o.salta?1-j:0)+.02*Math.sin(t*6);return G(`translate(${x} ${y-j*(o.alto||60)}) rotate(${o.rot||0}) scale(${s*(2-sq)*(o.dir||1)} ${s*sq}) translate(0 -336)`,zoquete({mouth:'flat',lid:.4,arms:1,armL:[-70,130+12*Math.sin(t*5)],armR:[70,130-12*Math.sin(t*5)],leaf:8*Math.sin(t*4),...o.p}))};
const arrow=(x,y,s,c,r=0)=>G(`translate(${x} ${y}) rotate(${r}) scale(${s})`,`<path d="M-34-110H34V10H78L0 96-78 10H-34Z" fill="${c}" stroke="${INK}" stroke-width="16" stroke-linejoin="round"/>`);
let OV='',HIT=0;
const big=(...a)=>{if(!FONDO)OV+=big0(...a);return ''},CONF=['#FFD21F','#FF3B30','#3FE06B','#1D9BFF','#FF6FB4','#fff'],estallido=(x,y,z,t,a)=>{const p=P(t,a,.75);if(p<=0||p>=1)return'';const e=eo(p);return `<ellipse cx="${x}" cy="${y-z*.35}" rx="${120+620*e}" ry="${50+260*e}" fill="none" stroke="#fff" stroke-width="${26*(1-p)}"/>`+[...Array(22)].map((_,j)=>{const g=j*2.399,d=(330+(j*97)%330)*e;return `<rect x="-14" y="-9" width="28" height="18" rx="4" fill="${CONF[j%6]}" stroke="${INK}" stroke-width="5" transform="translate(${x+Math.cos(g)*d} ${y-z*.35+Math.sin(g)*d*.75+520*p*p}) rotate(${j*40+t*500}) scale(${1.5*(1-p*.7)})"/>`}).join('')},big0=(s,x,y,z,f,t,a,r=-5)=>t<a?'':(HIT=Math.max(HIT,t-a<.35?1-(t-a)/.35:0),estallido(x,y,z,t,a))+G(`translate(${x} ${y}) rotate(${r}) scale(${el(P(t,a,.45))*(1+.03*Math.sin((t-a)*14))})`,txt(s,0,0,Math.min(z,1240/s.length),f));
const flash=(...a)=>{if(!FONDO)OV+=flash0(...a);return ''},flash0=(t,a,c='#fff')=>a>.05&&t>=a&&t<a+.13?`<rect width="1080" height="1920" fill="${c}" opacity="${.8*(1-(t-a)/.13)}"/>`:'';
const Q=(i,w)=>w===undefined?L[i].t0:w==='fin'?L[i].t1:(L[i].words.find(x=>x.w.toLowerCase().includes(w))||(()=>{throw Error('palabra '+i+' '+w)})()).t;
const idx=t=>{let i=L.length-1;while(i>0&&t<L[i].t0-.04)i--;return i};
const hex=c=>[1,3,5].map(k=>parseInt(c.slice(k,k+2),16)),col=(a,b,k)=>{k=clamp(k);const A=hex(a),B=hex(b);return `rgb(${A.map((x,i)=>Math.round(mix(x,B[i],k))).join(',')})`};
const SK=(w=10)=>`stroke="${INK}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;
const bg=(a,b,id='bg')=>`<defs><linearGradient id="${id}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="${a}"/><stop offset="1" stop-color="${b}"/></linearGradient></defs><rect x="-600" y="-600" width="2280" height="3120" fill="url(#${id})"/>`;
const eyes=(x,y,s,m,t)=>{const b=t>1&&(t%2.4)<.1?.12:1,p=m==='eek'?11:17;return G(`translate(${x} ${y}) scale(${s})`,[-42,42].map(k=>`<ellipse cx="${k}" rx="35" ry="${40*b}" fill="#fff" ${SK(10)}/><circle cx="${k+7*Math.sin(t*(m==='eek'?9:2))}" cy="4" r="${p*b}" fill="${INK}"/>`).join('')+(m==='ok'?`<path d="M-38 58q38 42 76 0z" fill="#6B1020" ${SK(9)}/>`:m==='meh'?`<path d="M-30 70h60" fill="none" ${SK(11)}/>`:`<ellipse cy="78" rx="21" ry="${23+6*Math.sin(t*20)}" fill="#6B1020" ${SK(9)}/>`))};
function man(x,y,s,o={}){const {c='#FF4FA0',hat='#FFD21F',a=[-50,60],b=[50,60],run=0,m='meh',beard=0,prop=''}=o,L1=run?Math.sin(run)*46:-26,L2=run?-Math.sin(run)*46:26;const e=m==='eek'?9:6;
 return G(`translate(${x} ${y-(run?Math.abs(Math.sin(run))*18:0)}) scale(${s})`,`<g fill="none" ${SK(17)}><path d="M0-92L${L1} 0M0-92L${L2} 0"/></g><path d="M-36-196h72l10 110h-92z" fill="${c}" ${SK(10)}/><path d="M-32-176l${a[0]} ${a[1]}M32-176l${b[0]} ${b[1]}" fill="none" ${SK(17)}/><circle cy="-246" r="54" fill="#FFD9A8" ${SK(10)}/>${beard?`<path d="M-34-222q34 86 68 0q-34 18-68 0z" fill="#fff" ${SK(8)}/>`:''}<path d="M-60-266q60-76 120 0z" fill="${hat}" ${SK(10)}/><circle cx="-16" cy="-246" r="${e}" fill="${INK}"/><circle cx="18" cy="-246" r="${e}" fill="${INK}"/>${beard?'':m==='eek'?`<ellipse cy="-216" rx="11" ry="13" fill="#6B1020"/>`:m==='ok'?`<path d="M-16-222q16 20 34 0" fill="none" ${SK(8)}/>`:`<path d="M-12-218h26" ${SK(8)}/>`}${prop}`)}
const stamp=(...a)=>{if(!FONDO)OV+=stamp0(...a);return ''},stamp0=(s,x,y,z,c,t,a,r=-6)=>t<a?'':G(`translate(${x} ${y}) rotate(${r}) scale(${mix(3,1,eo(P(t,a,.14)))})`,`<rect x="${-s.length*z*.45-34}" y="${-z*.86}" width="${s.length*z*.9+68}" height="${z*1.36}" rx="24" fill="${c}" ${SK(15)}/>${txt(s,0,z*.17,z,'#fff')}`);
function caps(t){let i=L.length-1;while(i>0&&t<L[i].t0-.04)i--;const q=L[i],w=q.words;let c=0;while(c<w.length-1&&t>=w[c+1].t)c++;
 const gs=[];let g=[];w.forEach((x,j)=>{const n=g.reduce((s,y)=>s+w[y].w.length+1,0)+x.w.length;if(g.length&&(g.length>=3||n>15)){gs.push(g);g=[]}g.push(j);if(/[.,:!?]$/.test(x.w)){gs.push(g);g=[]}});if(g.length)gs.push(g);
 const u=gs.find(x=>x.includes(c));if(t>q.t1+.25)return'';const s=u.map(j=>w[j].w.replace(/\.+$|,$|:$/,'').toUpperCase()),len=s.join(' ').length,z=Math.min(104,1270/len),k=back(P(t,w[u[0]].t-.03,.16));
 return G(`translate(540 372) scale(${.6+.4*k}) rotate(${q.who==='Z'?-3:0})`,txt(s.map((x,j)=>`<tspan fill="${u[j]===c?(q.who==='Z'?'#B6F03C':'#FFD21F'):'#fff'}">${x}</tspan>`).join(' '),0,0,z,'#fff','xml:space="preserve"',.15))}

// Planos: corte de camara en cada pausa del narrador
const PL=[];L.forEach((q,i)=>{let u=q.t0;PL.push({i,t:q.t0,k:0,z:1.04,x:0});if(q.who==='N')q.words.forEach((w,j)=>{const f=j&&/[.,:!?]$/.test(q.words[j-1].w);if((f&&w.t-u>.5||w.t-u>1.05)&&q.t1-w.t>.35){u=w.t;const k=PL[PL.length-1].k+1;PL.push({i,t:w.t,k,z:[1.04,1.19,1.08,1.24][k%4],x:[0,-30,32,0][k%4]})}})});
const DEFS=[0,1,2,3].map(k=>`<filter id="boil${k}" x="0" y="0" width="1080" height="1920" filterUnits="userSpaceOnUse"><feTurbulence type="fractalNoise" baseFrequency=".011" numOctaves="1" seed="${k+3}"/><feDisplacementMap in="SourceGraphic" scale="13" xChannelSelector="R" yChannelSelector="G"/></filter>`).join('')+`<filter id="desen" x="0" y="0" width="1080" height="1920" filterUnits="userSpaceOnUse"><feGaussianBlur stdDeviation="9"/></filter>`;
// version de Instagram: el cierre dice «sígueme»
const IG=/sígueme/i.test(TL.lines[TL.lines.length-1].words.map(w=>w.w).join(' '));
// Botones de like y suscripcion: a, b = instante en que se pulsan
const PULG='M-58-8H-24V70H-58zM-12 62V-6L16-66Q42-66 34-34L28-12H58Q76-10 72 10L58 58Q54 70 40 70H4z';
function botones(x,y,s,t,a,b,rot=0){const la=t>=a,sb=t>=b,ka=1-.2*Math.sin(P(t,a-.06,.2)*3.14)+.25*Math.sin(P(t,a+.14,.3)*3.14),kb=1-.14*Math.sin(P(t,b-.06,.2)*3.14)+.12*Math.sin(P(t,b+.14,.3)*3.14);
 const ray=(X,T,c,R)=>t>T&&t<T+.5?[...Array(10)].map((_,j)=>{const g=j*.628,p=eo(P(t,T,.5));return `<path d="M${X+Math.cos(g)*R*(.8+p*.6)} ${Math.sin(g)*R*.7*(.8+p*.6)}l${Math.cos(g)*34*(1-p)} ${Math.sin(g)*34*(1-p)}" stroke="${c}" stroke-width="13" stroke-linecap="round"/>`}).join(''):'';
 return G(`translate(${x} ${y}) rotate(${rot}) scale(${s})`,ray(-300,a+.05,'#3FE06B',130)+ray(110,b+.05,'#FFD21F',330)+G(`translate(-300 0) scale(${ka})`,`<circle r="92" fill="${la?'#3FE06B':'#fff'}" ${SK(15)}/><path d="${PULG}" transform="translate(-4 -2) scale(.82) rotate(${la?-10:0})" fill="${la?'#fff':'#C5D0E2'}" ${SK(12)}/>`)
 +G(`translate(110 0) scale(${kb})`,`<rect x="-290" y="-84" width="580" height="168" rx="84" fill="${sb?'#5B6B86':'#FF2A2A'}" ${SK(15)}/>`+txt(IG?(sb?'¡SIGUIENDO!':'SEGUIR'):(sb?'¡SUSCRITO!':'SUSCRÍBETE'),0,25,70,'#fff')))}
const mano=(x,y,s)=>G(`translate(${x} ${y}) rotate(-18) scale(${s})`,`<path d="M-14-80Q0-100 14-80V-10L50-2Q70 6 66 34L56 84H-22L-56 30Q-60 8-40 10L-14 30z" fill="#fff" ${SK(12)}/>`);
// Cierre: Zoquete lo pide y se pulsan los botones
function cierre(i,t){const o=typeof FIN==='undefined'?{}:FIN,A=Q(i,'like'),B=Q(i,IG?'sígueme':'suscr')+.05,e=back(P(t,L[i].t0-.02,.3));
 const m=t<A+.15?[mix(500,262,eo(P(t,A-.35,.33))),mix(1900,1560,eo(P(t,A-.35,.33)))]:[mix(262,690,io(P(t,A+.15,B-A-.18))),1570+60*eo(P(t,B+.35,.4))*3];
 return close(i,t,{c1:'#FF3B30',z:1.22,bob:8,rot:-2,...o,f:a=>({mouth:t>L[i].t1?'laugh':'talk',open:talk(i,t),lid:.25,browL:-8,browR:-8,py:t>L[i].t1?0:.5,arms:1,armL:[-105,95+22*Math.sin(t*12)],armR:[105,95-22*Math.sin(t*12)],...(o.pose?o.pose(t):{})}),over:(o.over?o.over(t):'')})+(FONDO?'':botones(540,1500,1.02*e,t,A,B,-2)+mano(m[0],m[1],1))}
// Aviso corto a mitad de video, encima de los subtitulos
const aviso=t=>{const u=TL.aviso;if(!(u>0)||t<u||t>u+2.3)return'';const k=back(P(t,u,.3))-eo(P(t,u+2.05,.25));return botones(560,mix(-120,186,k),.54,t,u+.75,u+1.3)};
// Gancho: texto grande desde el primer fotograma. GANCHO=[texto,tamano,color,hasta()]
const gancho=t=>{if(typeof GANCHO==='undefined')return'';const [x,z,c,h]=GANCHO,f=h();if(t>=f)return'';return G(`translate(540 1690) rotate(${-5+1.2*Math.sin(t*22)}) scale(${(1.16-.16*eo(P(t,0,.3)))*(1+.045*Math.sin(t*13))*(1-P(t,f-.08,.08)*.9)})`,txt(x,0,0,Math.min(z,1280/x.length),c))};
const escena=t=>L[idx(t)].cta?cierre(idx(t),t):sceneAt(t);
window.draw=t=>{OV='';const p=PL.filter(x=>t>=x.t-.04).pop()||PL[0],Z=L[p.i].who==='Z',a=t-p.t,e=p.k===0&&p.i?eo(P(t,p.t-.04,.17)):1,d=p.i%2?1:-1;
 const z0=1+.42*(1-eo(P(t,0,.38))),z=z0*(Z?1.02:(p.z+.045*Math.min(a,2.5)+.05*(1-eo(P(a,0,.16)))*(p.k?1:0))*(1+.1*(1-e))),x=(Z?0:p.x)+7*Math.sin(t*1.7)+(1-e)*230*d,y=6*Math.sin(t*2.3+1);
 HIT=0;const sc0=escena(t);const [hx,hy]=shake(t,26*HIT*HIT+(t<.4?30*(1-t/.4):0));const barrido=!Z&&p.k===0&&p.i&&e<1||Z&&e<1?[...Array(9)].map((_,j)=>`<rect x="${mix(-1300,1300,P(t,p.t-.04,.17))*d-(j*131)%500}" y="${60+j*215}" width="${700+(j*173)%500}" height="${16+(j*7)%26}" rx="12" fill="#fff" opacity="${.85*(1-e)}"/>`).join(''):'';const sc=sc0+(typeof extra==='function'&&!Z?extra(p.i,t):'');
 document.getElementById('s').innerHTML=`<defs>${DEFS}</defs><g filter="url(#boil${Math.floor(t*8)%4})">${G(`translate(${540+hx} ${1000+hy}) rotate(${.5*Math.sin(t*1.3)}) scale(${z*(1+.12*(1-e))} ${z}) translate(${-540+x} ${-1000+y})`,sc)}</g>`+barrido+OV+gancho(t)+caps(t)+aviso(t)};
