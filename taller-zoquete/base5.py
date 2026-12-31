# base de los 5 Shorts «copiados» de reels: cabecera comun + particulas de color + interfaz
import re
B='/home/user/zoquete/shorts/'
_s=open(B+'40-dia9/escena3d.js').read()
CAB="import {cosas,esc,cam} from '/teatro.js';\n"+_s[:_s.index('const RAF=')]
COLA=_s[_s.index('A.sort((a,b)=>a[0]-b[0])'):].replace('await pinta(','await pinta5(')
LIB=r'''
const A=[];const pl=(a,f)=>A.push([a,f]);
/*FALTAN*/
const lz=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=4;return t};
const Cy=(a,b,h,n=20)=>new T.CylinderGeometry(a,b,h,n),Bx=(a,b,c)=>new T.BoxGeometry(a,b,c),Sf=(r,n=24)=>new T.SphereGeometry(r,n,Math.round(n*.7));
const plano=(t,w,h,x=0,y=0,z=0,o={})=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,toneMapped:false,transparent:true,fog:false,...o}));m.position.set(x,y,z);return m};
// particulas de color: gas verde, fuego, hollin, espuma
const PT={};{const O=new T.Object3D(),mk=(n,a,b,N=320,op=.92)=>{const t=lz(128,128,g=>{for(const [x,y,r] of[[64,70,44],[40,58,30],[86,54,32],[62,40,30]]){g.fillStyle=b;g.beginPath();g.arc(x,y+6,r,0,7);g.fill()}for(const [x,y,r] of[[60,62,40],[40,52,25],[82,48,27],[58,36,24]]){g.fillStyle=a;g.beginPath();g.arc(x,y,r,0,7);g.fill()}});const m=new T.InstancedMesh(new T.PlaneGeometry(2.3,2.3),new T.MeshBasicMaterial({map:t,transparent:true,opacity:op,depthWrite:false,toneMapped:false,fog:false}),N);m.frustumCulled=false;m.renderOrder=6;m.count=0;esc.add(m);PT[n]=l=>{l=l.filter(p=>p[3]>.01).slice(0,N).sort((p,q)=>cam.position.distanceToSquared(new T.Vector3(q[0],q[1],q[2]))-cam.position.distanceToSquared(new T.Vector3(p[0],p[1],p[2])));m.count=l.length;m.visible=l.length>0;l.forEach((p,i)=>{O.position.set(p[0],p[1],p[2]);O.quaternion.copy(cam.quaternion);O.rotateZ(p[4]||0);O.scale.setScalar(p[3]);O.updateMatrix();m.setMatrixAt(i,O.matrix)});m.instanceMatrix.needsUpdate=true}};
 mk('gas','#B4EE55','#6CB82A',320,.66);mk('fuego','#FFD34A','#FF6A1F');mk('hollin','#6A6478','#35303F');mk('espuma','#FFFFFF','#A9DCFF');mk('hojas','#6CCB46','#2F7D26')}
const pinta5=async(q,s)=>{cam.position.set(...q.cam);cam.up.set(Math.sin(q.giro||0),Math.cos(q.giro||0),0);cam.lookAt(...q.ve);for(const k in PT)PT[k](q[k]||[]);if(q.antes)q.antes();await pinta(q,s)};
const estalla=(t,a,c,n,r,s,d)=>{const p=(t-a)/d;return p<0||p>1?[]:[...Array(n)].map((_,i)=>{const g=H(i,3)*6.283,f=H(i,5)*2-1,e=eo(p)*(.45+.55*H(i,6)),q=Math.sqrt(1-f*f);return [c[0]+Math.cos(g)*q*r*e,c[1]+f*r*e*.8+.6*r*p*.3,c[2]+Math.sin(g)*q*r*e,s*(.6+.7*H(i,7))*Math.sin(Math.PI*clamp(p*.86+.14)),g]})};
const golpe=(t,a,k=.05)=>t>a?k*Math.sin((t-a)*64)*Math.exp(-(t-a)*7):0;
const etq=(t,a,b,s,x,y,c='#25100A',f='#FFFDF4',r=-4,z=62)=>{if(t<a||t>b)return'';const k=back(P(t,a,.22))*(1-P(t,b-.1,.1)),W=s.length*z*.66+70;return G(`translate(${x} ${y}) rotate(${r}) scale(${k})`,`<rect x="${-W/2}" y="${-z*.86}" width="${W}" height="${z*1.72}" rx="26" fill="${f}" stroke="${INK}" stroke-width="12"/><text y="${z*.36}" font-family="B" font-size="${z}" text-anchor="middle" fill="${c}">${s}</text>`)};
const corazon=(x,y,s,c='#FF2E4D')=>`<path transform="translate(${x} ${y}) scale(${s})" d="M0 34C-60-6-44-46-18-42-6-40 0-28 0-24 0-28 6-40 18-42 44-46 60-6 0 34z" fill="${c}" stroke="${INK}" stroke-width="7"/>`;

// salon con cocina, muy por debajo del pueblo
const RY=-400;
const salon=()=>{cosa('salon',()=>{const g=new T.Group(),q=(...a)=>g.add(mesh(...a)),W='#8A5A30';
 const par=lz(1024,512,(c,w,h)=>{c.fillStyle='#F7B27A';c.fillRect(0,0,w,h);for(let i=0;i<16;i++){c.fillStyle=i%2?'#F29F62':'#F9BE8B';c.fillRect(i*64,0,64,h)}for(let i=0;i<16;i++)for(let j=0;j<7;j++){c.fillStyle='#E9864A';c.beginPath();c.arc(i*64+32,j*76+(i%2)*38,9,0,7);c.fill()}c.fillStyle='#7A3E22';c.fillRect(0,h-120,w,120);for(let i=0;i<22;i++){c.fillStyle=i%2?'#8F4C2B':'#9A5532';c.fillRect(i*47,h-108,44,108)}c.fillStyle='#FFE3B8';c.fillRect(0,h-126,w,12)});
 const sue=lz(1024,1024,(c,w,h)=>{for(let j=0;j<14;j++){for(let i=-1;i<4;i++){const v=H(i*7+j,3);c.fillStyle=['#B9713A','#C67C42','#AD6732','#BF753C'][v*4|0];c.fillRect(i*300+(j%3)*110,j*74,298,72)}}});
 const mw=(t,w,h,x,y,z,ry,rx=0)=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,roughness:.85}));m.position.set(x,y,z);m.rotation.set(rx,ry,0);m.receiveShadow=true;g.add(m)};
 mw(par,18,9,0,4.5,-5,0);mw(par,16,9,-9,4.5,3,Math.PI/2);mw(par,16,9,9,4.5,3,-Math.PI/2);mw(sue,18,16,0,0,3,0,-Math.PI/2);
 for(const [r,c] of[[3.1,'#E2142D'],[2.65,'#FFD21F'],[2.2,'#2E8BFF'],[1.5,'#FFF3DC']])g.add(mesh(Cy(r,r,.05,48),c,-3.2,.03+.012*(3.1-r),1.2,{borde:0}));
 const S='#2F6FD6',S2='#4B8CF0';q(Bx(5,.9,1.9),S,-4.2,.55,-3.3);q(Bx(5,2,.6),S,-4.2,1.5,-4.4);for(const k of[-1,1]){q(Bx(.7,1.6,2.1),S,-4.2+k*2.7,.85,-3.25);q(Bx(2.35,.42,1.6),S2,-4.2+k*1.22,1.15,-3.1);q(Bx(1.1,1,.4),k>0?'#FFD21F':'#FF5AA5',-4.2+k*1.9,1.9,-3.8,{r:[-.25,0,k*.25]})}
 q(Cy(.5,.6,.16),'#23343B',-8,.08,-3.6);q(Cy(.07,.07,4),'#23343B',-8,2,-3.6);g.add(mesh(Cy(.55,.95,1.1),'#FFE9A0',-8,4.3,-3.6,{mat:{emissive:'#FFC94A',emissiveIntensity:.9}}));
 q(Bx(3.1,2.7,.16),'#fff',-4.2,5.6,-4.92);g.add(plano(lz(256,220,(c,w,h)=>{const r=c.createLinearGradient(0,0,0,h);r.addColorStop(0,'#3E9BF0');r.addColorStop(1,'#CDEBFF');c.fillStyle=r;c.fillRect(0,0,w,h);c.fillStyle='#fff';c.beginPath();c.arc(70,70,24,0,7);c.arc(100,62,30,0,7);c.arc(130,72,22,0,7);c.fill();c.fillStyle='#5BB848';c.beginPath();c.arc(60,h+30,90,0,7);c.arc(200,h+50,110,0,7);c.fill();c.fillStyle='#fff';c.fillRect(w/2-5,0,10,h);c.fillRect(0,h/2-5,w,10)}),2.7,2.3,-4.2,5.6,-4.82));for(const k of[-1,1])q(Bx(.75,3.2,.2),'#FF5A4A',-4.2+k*1.8,5.5,-4.75);
 for(let i=0;i<4;i++){q(Bx(1.55,1.9,1.6),'#fff',1.6+i*1.6,.98,-4.1);q(Bx(1.3,1.5,.1),i%2?'#8FD3F5':'#A9E0F9',1.6+i*1.6,.98,-3.28);q(Bx(.4,.09,.12),'#59626F',1.6+i*1.6,1.6,-3.2)}q(Bx(6.7,.2,1.85),'#E9D3B0',4,2.03,-4.05);
 q(Bx(1.5,.12,1.1),'#A9B4C4',3.2,2.12,-4);q(new T.TorusGeometry(.32,.07,8,18,3.2),'#A9B4C4',3.2,2.75,-4.5);q(Cy(.07,.07,.6),'#A9B4C4',2.88,2.45,-4.5);
 for(const y of[4.6,6]){q(Bx(5,.16,.8),W,3.6,y,-4.6);for(let i=0;i<6;i++)q(i%2?Cy(.24,.2,.5,16):Bx(.42,.6,.42),['#E2142D','#FFD21F','#2E8BFF','#22B573','#FF8A1F','#fff'][(i+(y>5?2:0))%6],1.6+i*.8,y+.36,-4.55)}
 q(Bx(1.9,5.4,1.9),'#FF6F61',8,2.7,-3.95);q(Bx(1.94,.08,1.94),'#C5453A',8,3.6,-3.95);for(const y of[4.4,2.6])q(Bx(.12,1,.16),'#fff',7.3,y,-2.92);for(let i=0;i<4;i++)q(Bx(.26,.26,.08),['#FFD21F','#2E8BFF','#22B573','#fff'][i],7.9+(i%2)*.45,4.4+(i>1?.5:0),-2.96);
 g.add(mesh(Cy(.62,.62,.12,28),'#fff',6.75,6.6,-4.9,{r:[Math.PI/2,0,0]}));q(Bx(.06,.42,.05),'#25100A',6.75,6.75,-4.8,{r:[0,0,0]});q(Bx(.3,.06,.05),'#25100A',6.88,6.6,-4.8);
 return g})};
const SAL=(o={})=>({salon:{x:0,y:RY,z:0},...o}),int=(q)=>({hora:'sala',sombra:12,suelo:RY,...q,cam:[q.cam[0],q.cam[1]+RY,q.cam[2]],ve:[q.ve[0],q.ve[1]+RY,q.ve[2]],actores:(q.actores||[]).map(a=>({...a,y:(a.y||0)+RY,suelo:RY})),gente:(q.gente||[]).map(a=>({...a,y:(a.y||0)+RY,suelo:RY})),humo:(q.humo||[]).map(p=>[p[0],p[1]+RY,...p.slice(2)]),espuma:(q.espuma||[]).map(p=>[p[0],p[1]+RY,...p.slice(2)]),cosas:SAL(Object.fromEntries(Object.entries(q.cosas||{}).map(([k,v])=>[k,{...v,y:(v.y||0)+RY}])))});
const HOJA5=(x,y,s,r)=>`<g transform="translate(${x} ${y}) rotate(${r}) scale(${s})"><path d="M0 0Q-34-40 0-92 34-40 0 0z" fill="#5DBB3A" stroke="${INK}" stroke-width="9"/><path d="M0-6V-70" stroke="#2F7D26" stroke-width="6"/></g>`;
'''
_d=''
for n,v in (('ABU',"{piel:'gris',coco:'mono',cara:'gafas',ropa:'falda'}"),('ABUELO',"{piel:'gris',coco:'boina',cara:'barba'}"),('ALC',"{piel:'nogal',coco:'chistera',cara:'bigote',ropa:'cura'}")):
    if not re.search(r'[ ,]'+n+'=',CAB):_d+='const %s=%s;'%(n,v)
LIB=LIB.replace('/*FALTAN*/',_d)
def haz(ep,js):
    open(B+ep+'/escena3d.js','w').write(CAB+LIB+'{'+js+'}\n'+COLA)
def sfx(ep,l):
    p=B+ep+'/guion.py';s=open(p).read();i=s.index('\nSFX=')
    open(p,'w').write(s[:i]+'\nSFX='+repr(l).replace('), (','),\n(')+'\n')
