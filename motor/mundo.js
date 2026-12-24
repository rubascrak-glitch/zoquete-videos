import * as T from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export {T};
const _add=T.Object3D.prototype.add;T.Object3D.prototype.add=function(...a){a=a.flat(3).filter(Boolean);return a.length?_add.apply(this,a):this};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), mix=(a,b,t)=>a+(b-a)*t, sg=(t,a,b)=>cl((t-a)/(b-a));
export const io=t=>t*t*(3-2*t), eo=t=>1-Math.pow(1-t,3), ei=t=>t*t*t, bk=t=>t<=0?0:t>=1?1:1+2.7*Math.pow(t-1,3)+1.7*Math.pow(t-1,2);
export const S=(t,a,b)=>io(sg(t,a,b)), sin=Math.sin, cos=Math.cos, PI=Math.PI;
export const azar=(s=1)=>()=>{s=(s*16807)%2147483647;return s/2147483647};
const mc={};
export const M=(c,r=.62,m=0,x={})=>{const k=[c,r,m,JSON.stringify(x)].join();return mc[k]??=new T.MeshStandardMaterial({color:c,roughness:r,metalness:m,...x})};
export const cv=(w,h,f,srgb=true)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);if(srgb)t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t};
export const mesh=(g,m,x=0,y=0,z=0,o={})=>{const a=new T.Mesh(g,typeof m=='object'?m:M(m));a.position.set(x,y,z);a.castShadow=o.cs??true;a.receiveShadow=o.rs??true;if(o.r)a.rotation.set(...o.r);if(o.s)Array.isArray(o.s)?a.scale.set(...o.s):a.scale.setScalar(o.s);return a};
const gc={};const G=(k,f)=>gc[k]??=f();
export const caja=(w,h,d,m,x,y,z,o={})=>mesh(G('c'+[w,h,d,o.b],()=>new RoundedBoxGeometry(w,h,d,2,Math.min(o.b??.06,w/2.1,h/2.1,d/2.1))),m,x,y,z,o);
export const bola=(r,m,x,y,z,o={})=>mesh(G('b'+(o.n||24),()=>new T.SphereGeometry(1,o.n||24,(o.n||24)*.7|0)),m,x,y,z,{...o,s:o.s?o.s.map(v=>v*r):r});
export const cil=(a,b,h,m,x,y,z,o={})=>mesh(G('y'+[a,b,h,o.n,o.ab],()=>new T.CylinderGeometry(a,b,h,o.n||24,1,!!o.ab)),m,x,y,z,o);
export const cono=(r,h,m,x,y,z,o={})=>cil(0.001,r,h,m,x,y,z,o);
export const toro=(R,r,m,x,y,z,o={})=>mesh(G('t'+[R,r,o.arc],()=>new T.TorusGeometry(R,r,10,48,o.arc||PI*2)),m,x,y,z,o);
export const gr=(...h)=>{const g=new T.Group();h.flat().forEach(o=>o&&g.add(o));return g};
export const pon=(o,x,y,z,ry=0,s=1)=>{o.position.set(x,y,z);o.rotation.y=ry;o.scale.setScalar(s);return o};

// ---------- luz y cielo ----------
export function mundo(w,{cielo=['#4aa8ee','#cfeeff'],sol=[7,12,9],solI=3,solC=0xfff0d8,amb=.55,hemi=.5,niebla,suelo=0x8cc46a,som=16,pt=[0,0,0]}={}){
  const s=w.s;s.background=cv(8,512,(c,a,h)=>{const g=c.createLinearGradient(0,0,0,h);cielo.forEach((k,i)=>g.addColorStop(i/(cielo.length-1),k));c.fillStyle=g;c.fillRect(0,0,a,h)});
  s.environment=w.env0;s.environmentIntensity=amb;
  const d=new T.DirectionalLight(solC,solI);d.castShadow=true;d.shadow.mapSize.set(2048,2048);d.shadow.radius=4;d.shadow.normalBias=.03;d.shadow.bias=-.0004;
  Object.assign(d.shadow.camera,{left:-som,right:som,top:som,bottom:-som,near:.5,far:90});
  d.desde=v=>{d.position.set(v[0]+sol[0]*2,v[1]+sol[1]*2,v[2]+sol[2]*2);d.target.position.set(...v)};d.desde(pt);s.add(d,d.target);
  const h=new T.HemisphereLight(0xdff2ff,0x9a7f60,hemi);s.add(h);
  if(niebla)s.fog=new T.Fog(niebla[0],niebla[1],niebla[2]);
  if(suelo!==false){const p=mesh(new T.PlaneGeometry(600,600),M(suelo,.95),0,0,0,{cs:false,r:[-PI/2,0,0]});s.add(p);w.suelo=p}
  w.sol=d;w.hemi=h;return s}
export function estrellas(w,n=700,r=90){const q=azar(7),p=[];for(let i=0;i<n;i++){const u=q()*2-1,a=q()*PI*2,k=Math.sqrt(1-u*u);p.push(r*k*cos(a),r*u,r*k*sin(a))}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));const m=new T.Points(g,new T.PointsMaterial({color:0xffffff,size:.42,sizeAttenuation:true,fog:false}));w.s.add(m);return m}
export const espacio=(w,o={})=>{mundo(w,{cielo:['#0b1030','#1a1f4d','#2a2a63'],suelo:false,sol:[8,5,9],solI:3.4,amb:.35,hemi:.25,som:8,...o});return estrellas(w)};

// ---------- madera ----------
const grano=(b,o)=>cv(512,512,(c,w,h)=>{const q=azar(11);c.fillStyle=b;c.fillRect(0,0,w,h);for(let i=0;i<46;i++){const x=q()*w,a=6+q()*16,f=.004+q()*.008;c.strokeStyle=o;c.globalAlpha=.1+q()*.28;c.lineWidth=1.5+q()*5;c.beginPath();for(let y=-10;y<=h+10;y+=12)c.lineTo(x+a*sin(y*f+i),y);c.stroke()}
  for(const[k,l]of[[95,400],[430,120]]){for(let r=30;r>3;r-=6){c.globalAlpha=.4;c.lineWidth=3;c.beginPath();c.ellipse(k,l,r*.7,r,0,0,7);c.stroke()}}});
const anillos=(b,o)=>cv(512,512,(c,w,h)=>{c.fillStyle=b;c.fillRect(0,0,w,h);c.strokeStyle=o;for(let r=14;r<380;r+=21){c.globalAlpha=.55;c.lineWidth=5;c.beginPath();for(let a=0;a<=6.4;a+=.15){const k=r*(1+.05*sin(a*3+r*.03));c.lineTo(256+k*cos(a),250+k*sin(a))}c.stroke()}});
let mad={};
export const madera=(b='#d59a5f',o='#8a5428',t='#efc48d')=>mad[b]??=(()=>{const l=new T.MeshStandardMaterial({map:grano(b,o),roughness:.58}),p=new T.MeshStandardMaterial({map:anillos(t,o),roughness:.6});return[l,l,p,p,l,l]})();

class Miembro{constructor(m,r){this.a=cil(r,r,1,m,0,0,0,{n:12});this.b=cil(r,r*.92,1,m,0,0,0,{n:12});this.c=bola(r*1.02,m,0,0,0,{n:12});this.g=gr(this.a,this.b,this.c)}
  pone(o,p,q){const d=new T.Vector3().subVectors(q,p),l=d.length()||.001;o.position.copy(p).addScaledVector(d,.5);o.scale.set(1,l,1);o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),d.divideScalar(l))}
  set(p,q,cd){const e=new T.Vector3().addVectors(p,q).multiplyScalar(.5).add(cd);this.pone(this.a,p,e);this.pone(this.b,e,q);this.c.position.copy(e)}}
const V=(a)=>new T.Vector3(...a);
export class Zoquete{
  constructor({mad:mm=madera(),miem=0xb9793f,chan=0xf2453d,brote=true,gorra=false}={}){
    this.g=new T.Group();const b=this.b=new T.Group();this.g.add(b);
    b.add(mesh(new RoundedBoxGeometry(1.36,1.56,1.04,5,.17),mm));
    this.ojos=[-1,1].map(s=>{const e=gr(bola(.235,M(0xffffff,.22),0,0,0,{s:[1,1.12,.5],cs:false}));const p=gr(bola(.115,M(0x1c1410,.15),0,0,0,{s:[1,1.15,.5],cs:false}),bola(.036,new T.MeshBasicMaterial({color:0xffffff}),.045,.055,.055,{cs:false,rs:false}));p.position.z=.095;e.add(p);e.p=p;e.position.set(s*.285,.27,.52);b.add(e);return e});
    this.cej=[-1,1].map(s=>{const c=caja(.36,.095,.09,0x5e3617,s*.29,.63,.56,{b:.045});b.add(c);return c});
    this.boca=gr(bola(.2,M(0x5b1420,.5),0,0,0,{s:[1,1,.28],cs:false}),bola(.12,M(0xe8606a,.5),0,-.09,.03,{s:[1,.55,.28],cs:false}));this.boca.position.set(0,-.27,.51);b.add(this.boca);
    this.son=mesh(new T.TorusGeometry(.2,.034,8,24,PI),M(0x5e2a17,.5),0,-.2,.53,{cs:false,r:[0,0,PI]});b.add(this.son);
    [-1,1].forEach(s=>b.add(bola(.12,M(0xf08a6c,.8),s*.5,-.08,.505,{s:[1,.7,.12],cs:false,rs:false})));
    if(brote){this.br=gr(cil(.03,.04,.34,0x5c8a35,0,.17,0),bola(.17,M(0x74c043,.5),.15,.36,0,{s:[1,.28,.55],r:[0,0,.5]}),bola(.13,M(0x8ad455,.5),-.12,.31,0,{s:[1,.28,.55],r:[0,0,-.6]}));this.br.position.set(.12,.76,0);b.add(this.br)}
    if(gorra){b.add(cil(.62,.7,.3,0x24427a,0,.9,0),caja(.95,.07,.5,0x18305a,0,.79,.62))}
    const mi=M(miem,.6);this.br_=[new Miembro(mi,.085),new Miembro(mi,.085)];this.pi_=[new Miembro(mi,.1),new Miembro(mi,.1)];
    this.man=[0,1].map(()=>bola(.16,mi));this.pie=[0,1].map(i=>gr(bola(.17,mi,0,.1,.05,{s:[.85,.6,1.3]}),caja(.36,.08,.62,chan,0,0,.06,{b:.04}),toro(.15,.03,chan,0,.1,.13,{arc:PI,r:[.25,0,0]})));
    b.add(...this.br_.map(m=>m.g),...this.pi_.map(m=>m.g),...this.man,...this.pie);this.g.scale.setScalar(1)}
  set(t,p={}){const q={x:0,y:0,z:0,rx:0,ry:0,rz:0,e:1,mi:[-.98,-.42,.12],md:[.98,-.42,.12],pi:[-.34,-1.32,.02],pd:[.34,-1.32,.02],m:[0,0],ce:0,cy:0,b:0,s:.6,sq:0,ab:1,ci:null,cd:null,rp:0};for(const k in p)if(p[k]!==undefined)q[k]=p[k];
    const br=.012*sin(t*2.6)+q.sq;this.g.position.set(q.x,q.y,q.z);this.g.rotation.set(0,q.ry,0);this.g.scale.setScalar(q.e);
    this.b.position.y=1.34;this.b.rotation.set(q.rx,0,q.rz);this.b.scale.set(1-br*.6,1+br,1-br*.6);
    const pa=((t+.7)%3.3)<.13?.08:1;
    this.ojos.forEach((e,i)=>{e.scale.set(q.ab,Math.max(.06,pa*q.ab),1);e.p.position.x=cl(q.m[0],-1,1)*.095;e.p.position.y=cl(q.m[1],-1,1)*.1});
    this.cej.forEach((c,i)=>{const s=i?1:-1;c.rotation.z=s*q.ce;c.position.y=.63+q.cy});
    const o=cl(q.b);this.boca.visible=o>.12;this.son.visible=!this.boca.visible;this.boca.scale.set(1+.15*(1-o),.25+.85*o,1);
    this.son.scale.set(1,q.s,1);this.son.position.y=-.24+(q.s<0?-.06:.06);
    if(this.br)this.br.rotation.z=.09*sin(t*3)+q.rz*-.3;
    [q.mi,q.md].forEach((h,i)=>{const s=i?1:-1,a=V([s*.66,.02,0]),d=V(h);this.man[i].position.copy(d);const k=(i?q.cd:q.ci)||[s*.14,-.1,-.04];this.br_[i].set(a,d,V(k))});
    [q.pi,q.pd].forEach((h,i)=>{const s=i?1:-1,a=V([s*.34,-.74,0]),d=V(h);this.pie[i].position.set(d.x,d.y,d.z);this.pie[i].rotation.x=q.rp;this.pi_[i].set(a,d.clone().add(V([0,.13,0])),V([s*.03,0,.06]))});return this}}
// poses útiles
export const vuela=(t,k=1)=>({mi:[-.9+.1*sin(t*17),1.0+.1*cos(t*15),.2],md:[.9+.1*sin(t*16),1.0+.12*sin(t*18),.2],pi:[-.36+.1*sin(t*14),-1.4,-.1+.15*sin(t*15)],pd:[.36,-1.4,-.1-.15*sin(t*15)],ab:1.18,cy:.09,ce:-.25,s:-.7,b:.75*k});
export const anda=(t,v=7)=>({pi:[-.34,-1.32+.22*Math.max(0,sin(t*v)),.38*cos(t*v)],pd:[.34,-1.32+.22*Math.max(0,-sin(t*v)),-.38*cos(t*v)],mi:[-.95,-.35,-.4*cos(t*v)],md:[.95,-.35,.4*cos(t*v)]});

// ---------- Tierra con relieve real ----------
export const LA=720,LO=1440;let E,HS,sub;
export function cargaRelieve(b){E=new Int16Array(b);HS=new Float32Array(LA*LO);for(let i=0;i<LA;i++)for(let j=0;j<LO;j++){const a=E[Math.max(0,i-1)*LO+(j+LO-1)%LO],c=E[Math.min(LA-1,i+1)*LO+(j+1)%LO];HS[i*LO+j]=cl(1+(c-a)*-.00022,.62,1.3)}
  sub=[];let vol=0,A=0;for(let i=0;i<LA;i+=4)for(let j=0;j<LO;j+=4){const f=(90-(i+.5)/4)*PI/180,a=cos(f);sub.push([E[i*LO+j],sin(f)**2,a]);A+=a;if(E[i*LO+j]<0)vol-=E[i*LO+j]*a}sub.vol=vol}
const cc={};export function cte(H){H=Math.round(H);if(H==0)return 0;return cc[H]??=(()=>{let a=-2e4,b=2e4;for(let k=0;k<30;k++){const c=(a+b)/2;let v=0;for(const[e,s,w]of sub){const d=c+H*s-e;if(d>0)v+=d*w}v>sub.vol?b=c:a=c}return a})()}
const desi=(la,lo)=>{const g=(a,b,c,d)=>Math.exp(-(((la-a)/b)**4)-(((lo-c)/d)**4));return cl(g(23,11,10,42)+g(24,9,48,14)+g(-25,8,132,14)+g(42,6,95,18)+g(-24,6,18,6)+g(33,6,-112,8)+g(28,5,72,5)+g(-23,5,-69,3))};
let DES;const HM=11025;export const ESRI=21400;
export class Tierra{
  constructor({R=1,mapa=false,k=.055,seg=mapa?[360,180]:[200,100],W=12}={}){Object.assign(this,{R,mapa,k,W});this.c=document.createElement('canvas');this.c.width=LO;this.c.height=LA;this.x=this.c.getContext('2d');this.im=this.x.createImageData(LO,LA);
    this.tx=new T.CanvasTexture(this.c);this.tx.colorSpace=T.SRGBColorSpace;this.tx.anisotropy=8;this.tx.generateMipmaps=true;
    const[a,b]=seg,p=[],u=[],n=[],ix=[];this.ll=[];for(let i=0;i<=b;i++)for(let j=0;j<=a;j++){const la=90-180*i/b,lo=-180+360*j/a;this.ll.push([la,lo]);p.push(0,0,0);u.push(j/a,1-i/b);const v=this.dir(la,lo);n.push(...v)}
    for(let i=0;i<b;i++)for(let j=0;j<a;j++){const q=i*(a+1)+j;ix.push(q,q+a+1,q+1,q+1,q+a+1,q+a+2)}
    const g=this.geo=new T.BufferGeometry();g.sinN=1;g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setAttribute('uv',new T.Float32BufferAttribute(u,2));g.setAttribute('normal',new T.Float32BufferAttribute(n,3));g.setIndex(ix);
    this.m=new T.Mesh(g,new T.MeshStandardMaterial({map:this.tx,roughness:.52}));this.m.castShadow=!mapa;this.m.receiveShadow=true;this.m.frustumCulled=false;this.g=gr(this.m);
    if(mapa){this.g.add(caja(W+.5,.5,W/2+.5,madera('#9a6a3c','#5a3517','#b98a55')[0],0,-.42,0,{b:.1}))}this.H=null;this.nivel(0)}
  dir(la,lo){if(this.mapa)return[0,1,0];const f=la*PI/180,l=lo*PI/180;return[cos(f)*sin(l),sin(f),cos(f)*cos(l)]}
  alt(la,lo){const i=cl(Math.floor((90-la)*4),0,LA-1),j=((Math.floor((lo+180)*4)%LO)+LO)%LO;return E[i*LO+j]}
  sup(la,lo){return Math.max(this.alt(la,lo),this.C+this.H*sin(la*PI/180)**2)}
  pos(la,lo,h=0){const e=this.sup(la,lo)/8000*this.k;if(this.mapa)return new T.Vector3(lo/360*this.W,e*2.2+h,-la/180*this.W/2);return V(this.dir(la,lo)).multiplyScalar(this.R*(1+e)+h)}
  nivel(H,C){H=Math.round(H);if(H===this.H)return;this.H=H;this.C=C??cte(H);
    if(!DES){DES=new Float32Array(LA*LO);for(let i=0;i<LA;i++)for(let j=0;j<LO;j++)DES[i*LO+j]=desi(90-i/4,-180+j/4)}
    const d=this.im.data,C0=this.C;for(let i=0;i<LA;i++){const la=90-(i+.5)/4,L=C0+H*sin(la*PI/180)**2,al=Math.abs(la);for(let j=0;j<LO;j++){const q=i*LO+j,e=E[q],w=L-e;let r,g,b;
      if(w>0&&!(H==0&&la<-84)){const u=Math.min(1,w/6500),s=w<120?1:0;r=mix(58,8,u)+s*50;g=mix(170,48,u)+s*35;b=mix(226,130,u)+s*10;const h=1+(HS[q]-1)*.45*(1-u*.5);r*=h;g*=h;b*=h}
      else{if(e<0){const u=Math.min(1,-e/6000);r=mix(236,176,u);g=mix(208,134,u);b=mix(150,92,u)}
        else{const D=DES[q],f=al>64||la<-60?1:cl((al-52)/16);r=mix(98,232,D);g=mix(178,196,D);b=mix(74,120,D);const hh=cl((e-900)/2600);r=mix(r,150,hh*.75);g=mix(g,116,hh*.75);b=mix(b,82,hh*.75);const ni=la<-60||e>4700&&al>25||(la>60&&lo_(j)>-56&&lo_(j)<-20&&e>400);if(ni){r=240;g=247;b=252}else{r=mix(r,170,f*.5);g=mix(g,190,f*.35);b=mix(b,150,f*.5)}}
        const h=HS[q];r*=h;g*=h;b*=h}
      const o=q*4;d[o]=r;d[o+1]=g;d[o+2]=b;d[o+3]=255}}
    this.x.putImageData(this.im,0,0);this.tx.needsUpdate=true;const p=this.geo.attributes.position;this.ll.forEach(([la,lo],i)=>{const v=this.pos(la,lo);p.setXYZ(i,v.x,v.y,v.z)});p.needsUpdate=true;this.geo.computeBoundingSphere()}
  mira(la,lo){this.g.rotation.set(la*PI/180,-lo*PI/180,0,'XYZ');return this}}
const lo_=j=>-180+j/4;export{HM};
export const pin=(c=0xf2453d,s=1)=>{const g=gr(bola(.2,M(c,.3),0,.62,0),cono(.13,.45,M(c,.3),0,.27,0,{r:[PI,0,0]}),bola(.08,M(0xffffff,.4),0,.64,.15));g.scale.setScalar(s);return g};
export const clava=(o,tierra,la,lo,s=1)=>{const p=tierra.pos(la,lo);o.position.copy(p);if(!tierra.mapa)o.quaternion.setFromUnitVectors(new T.Vector3(0,1,0),V(tierra.dir(la,lo)));o.scale.setScalar(s);tierra.g.add(o);return o};
export const nube=(s=1,m=M(0xffffff,.9),sem=3)=>{const q=azar(sem*97+5),g=new T.Group();for(let i=0;i<6;i++)g.add(bola(.45+.4*q(),m,(i-2.5)*.55,.15*q()+(i>0&&i<5?.25:0),(q()-.5)*.6,{n:16,rs:false}));g.scale.setScalar(s);return g};

// ---------- decorados ----------
const vt={};const ventanas=(c,f,k)=>vt[c+f+k]??=new T.MeshStandardMaterial({roughness:.7,map:cv(256,512,(x,w,h)=>{const q=azar(f*31+k);x.fillStyle=c;x.fillRect(0,0,w,h);const a=w/k,b=h/f;for(let i=0;i<k;i++)for(let j=0;j<f;j++){x.fillStyle='rgba(255,255,255,.55)';x.fillRect(i*a+a*.2,j*b+b*.18,a*.6,b*.64);x.fillStyle=q()>.72?'#ffe49a':'#4f7fa8';x.fillRect(i*a+a*.26,j*b+b*.24,a*.48,b*.52)}})});
export const edificio=(w,h,d,c='#e98b6d',f=Math.max(2,h/1.1|0),k=Math.max(2,w/.95|0))=>{const m=ventanas(c,f,k),t=M(c,.8);const a=new T.Mesh(G('e'+[w,h,d],()=>new RoundedBoxGeometry(w,h,d,2,.07)),[m,m,t,t,m,m]);a.position.y=h/2;a.castShadow=a.receiveShadow=true;return gr(a,caja(w+.18,.16,d+.18,0xf6efe2,0,h+.05,0),caja(.5,.4,.4,0xb8b8b8,w*.2,h+.3,0))};
export const COL=['#f08a6a','#f3b95f','#7cc3b0','#8fa8e0','#e58fae','#cfd6a0','#d9a07a'];
export const arbol=(s=1,c=0x5fae4a)=>{const g=gr(cil(.13,.18,1,0x8a5a33,0,.5,0),bola(.75,M(c,.85),0,1.55,0),bola(.55,M(c,.85),.45,1.25,.2),bola(.5,M(c,.85),-.42,1.3,-.1));g.scale.setScalar(s);return g};
export const coche=(c=0xef4b4b)=>gr(caja(2.3,.55,1.15,M(c,.3),0,.55,0,{b:.18}),caja(1.25,.5,1.0,M(0xbfe6f7,.15),-.08,1.02,0,{b:.16}),caja(1.0,.08,.95,M(c,.3),-.08,1.29,0),[-.7,.7].flatMap(x=>[-.52,.52].map(z=>cil(.27,.27,.2,0x2a2a30,x,.28,z,{r:[PI/2,0,0]}))),bola(.1,M(0xfff3c0,.2),1.13,.6,.35),bola(.1,M(0xfff3c0,.2),1.13,.6,-.35));
export const farola=()=>{const g=gr(cil(.22,.28,.3,0x2f4a4a,0,.15,0),cil(.08,.1,4.6,M(0x36595a,.4,.4),0,2.4,0),caja(1.1,.1,.12,M(0x36595a,.4,.4),.45,4.65,0),mesh(new T.ConeGeometry(.34,.3,20),0x36595a,.95,4.5,0),bola(.2,new T.MeshStandardMaterial({color:0xfff2b8,emissive:0xffd86a,emissiveIntensity:1.6}),.95,4.34,0,{cs:false}));return g};
export const vaca=()=>{const n=0x33302e;return gr(caja(1.7,.95,.85,0xfbf7f0,0,1.15,0,{b:.25}),bola(.32,M(n,.7),-.3,1.35,.36,{s:[1,.8,.35]}),bola(.25,M(n,.7),.45,1.05,.38,{s:[1,1,.3]}),caja(.6,.6,.6,0xfbf7f0,1.1,1.5,0,{b:.18}),caja(.3,.34,.5,0xf2a7a0,1.42,1.38,0,{b:.12}),bola(.07,M(0x111,.2),1.3,1.62,.29),bola(.07,M(0x111,.2),1.3,1.62,-.29),[-.6,.6].flatMap(x=>[-.28,.28].map(z=>cil(.1,.1,.75,0xfbf7f0,x,.37,z))))};
export const casa=(c=0xf6e3b4)=>gr(caja(2.6,1.9,2.2,c,0,.95,0),mesh(new T.ConeGeometry(2.25,1.3,4),0xd4553f,0,2.5,0,{r:[0,PI/4,0]}),caja(.55,1.05,.08,0x7d4e2c,.55,.53,1.1),caja(.6,.6,.08,0x8fd0ee,-.55,1.1,1.1));
export const taza=()=>gr(cil(.2,.16,.36,M(0xffffff,.25),0,.18,0),cil(.175,.175,.02,M(0x4a2512,.2),0,.355,0),toro(.11,.03,M(0xffffff,.25),.22,.19,0));
export const flecha=(l=1.6,c=0x49d17c)=>gr(cil(.09,.09,l,M(c,.35),l/2,0,0,{r:[0,0,PI/2]}),mesh(new T.ConeGeometry(.24,.5,20),M(c,.35),l+.2,0,0,{r:[0,0,-PI/2]}));
export const pinguino=()=>gr(bola(.4,M(0x22252e,.5),0,.5,0,{s:[.85,1.2,.8]}),bola(.33,M(0xffffff,.6),0,.46,.12,{s:[.8,1.1,.75]}),bola(.05,M(0x111,.2),-.11,.8,.29),bola(.05,M(0x111,.2),.11,.8,.29),mesh(new T.ConeGeometry(.07,.2,10),0xf7a52b,0,.72,.38,{r:[PI/2,0,0]}),caja(.2,.06,.28,0xf7a52b,-.14,.03,.1),caja(.2,.06,.28,0xf7a52b,.14,.03,.1));
export const chancla=()=>gr(caja(.36,.09,.7,0xf2453d,0,.05,0,{b:.045}),toro(.15,.03,0xffd23f,0,.09,.08,{arc:PI,r:[.25,0,0]}));
export const cartel=(tx,w=3,h=1.1,bg='#fff3d6',fg='#5a3215')=>{const t=cv(1024,1024*h/w|0,(c,a,b)=>{c.fillStyle=bg;c.fillRect(0,0,a,b);c.fillStyle=fg;c.textAlign='center';c.textBaseline='middle';const l=tx.split('\n');let z=b/l.length*.72;c.font=`800 ${z}px Baloo`;const mx=Math.max(...l.map(s=>c.measureText(s).width));if(mx>a*.9)z*=a*.9/mx;c.font=`800 ${z}px Baloo`;l.forEach((s,i)=>c.fillText(s,a/2,b*(i+.55)/l.length))});return gr(caja(w+.16,h+.16,.12,0xa06a3a),mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,roughness:.8}),0,0,.075,{cs:false}))};
export const avion=()=>{const b=M(0xfafcff,.3),a=M(0xf2453d,.35),g=gr(mesh(new T.CapsuleGeometry(1.15,5,10,28),b,0,0,0,{r:[0,0,PI/2]}),caja(2.2,.14,8.5,b,-.1,-.45,0,{b:.07}),caja(1.1,2,.16,a,-3.1,1.4,0,{b:.08}),caja(1,.12,3.2,a,-3.1,.4,0),[-2.2,2.2].map(z=>mesh(new T.CapsuleGeometry(.36,.9,6,16),a,.5,-.95,z,{r:[0,0,PI/2]})),[-2,-1.2,-.4].map(x=>bola(.22,M(0x6fbbe6,.15),x,.3,1.06,{s:[1,1.2,.4]})));g.add(caja(5.6,.14,.05,a,-.2,-.12,1.15));return g};
export const agua=(w,d,n=60,c=0x2f9ad6)=>{const g=new T.PlaneGeometry(w,d,n,n);g.rotateX(-PI/2);const m=new T.Mesh(g,new T.MeshStandardMaterial({color:c,roughness:.16,metalness:.05,transparent:true,opacity:.93}));m.receiveShadow=true;m.onda=(t,a=.12,f=1)=>{const p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i);p.setY(i,a*(sin(x*.9*f+t*2)+.7*sin(z*1.1*f+t*1.6)+.5*sin((x+z)*.6*f-t*2.3)))}p.needsUpdate=true;g.computeVertexNormals()};return m};
export const polvo=(n,sem,f)=>{const q=azar(sem),g=new T.Group();for(let i=0;i<n;i++)g.add(f(i,q));return g};
export const muro=(s=1,sem=5,c=[0xb98d5e,0xa87b4e,0xc9a274])=>polvo(70,sem,(i,q)=>{const y=q()*q()*16,o=bola(1.4+q()*2.2,M(c[i%3],1),(q()-.5)*5-y*.15,y,(q()-.5)*34,{n:14});o.f=q()*6;return o});
export const agita=(g,t,a=.35)=>g.children.forEach(o=>{o.position.x+=0;o.scale.setScalar((o.s0??=o.scale.x)*(1+.12*sin(t*5+o.f*3)));o.rotation.z=t*2+o.f});
