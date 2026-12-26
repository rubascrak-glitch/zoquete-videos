// Pueblo 3D: todo lo fijo se funde en unas pocas mallas por material.
import * as T from 'three';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export {T};
let sd=7;export const rnd=()=>{sd=(sd*16807)%2147483647;return sd/2147483647},semilla=s=>{sd=s},entre=(a,b)=>a+(b-a)*rnd();
const C=c=>new T.Color(c);
function lienzo(w,h,f,rep=1){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.repeat.set(1/rep,1/rep);return t}
const ruido=(g,w,h,n,a,r)=>{for(let i=0;i<n;i++){const v=rnd()<.5?0:255;g.fillStyle=`rgba(${v},${v},${v},${a*rnd()})`;const s=r*rnd()+1;g.fillRect(rnd()*w,rnd()*h,s,s)}};
const TX={
 liso:()=>null,
 muro:()=>lienzo(256,256,(g,w,h)=>{g.fillStyle='#f4f4f4';g.fillRect(0,0,w,h);ruido(g,w,h,2600,.06,9)},4),
 tabla:()=>lienzo(256,256,(g,w,h)=>{for(let i=0;i<8;i++){const v=228+rnd()*27|0;g.fillStyle=`rgb(${v},${v},${v})`;g.fillRect(0,i*32,w,32);g.fillStyle='rgba(30,10,0,.55)';g.fillRect(0,i*32,w,3);g.fillStyle='rgba(255,255,255,.35)';g.fillRect(0,i*32+3,w,3);g.strokeStyle='rgba(60,20,0,.16)';for(let k=0;k<3;k++){g.beginPath();const y=i*32+9+k*8;g.moveTo(0,y);g.bezierCurveTo(80,y+5*rnd(),160,y-5*rnd(),w,y);g.stroke()}}},2.4),
 teja:()=>lienzo(256,256,(g,w,h)=>{for(let r=0;r<8;r++)for(let c=0;c<8;c++){const v=205+rnd()*50|0;g.fillStyle=`rgb(${v},${v},${v})`;const x=c*32+(r%2)*16,y=r*32;for(const X of [x,x-w]){g.fillRect(X,y,32,32);g.fillStyle='rgba(20,0,0,.5)';g.fillRect(X,y+27,32,5);g.fillRect(X,y,3,32);g.fillStyle='rgba(255,255,255,.22)';g.fillRect(X+9,y,8,26);g.fillStyle=`rgb(${v},${v},${v})`}}},3),
 piedra:()=>lienzo(256,256,(g,w,h)=>{g.fillStyle='#8f8a84';g.fillRect(0,0,w,h);for(let r=0;r<6;r++)for(let c=0;c<5;c++){const v=205+rnd()*50|0,x=c*51+(r%2)*25,y=r*42.6;g.fillStyle=`rgb(${v},${v-3},${v-8})`;for(const X of [x,x-w]){g.beginPath();g.roundRect(X+3,y+3,45,37,9);g.fill()}}ruido(g,w,h,900,.08,6)},3.2),
 cesped:()=>lienzo(512,512,(g,w,h)=>{g.fillStyle='#f2f2f2';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=rnd()<.55?0:255;g.strokeStyle=`rgba(${v},${v},${v?120:0},${.05+.11*rnd()})`;g.lineWidth=1+rnd()*2;const x=rnd()*w,y=rnd()*h;g.beginPath();g.moveTo(x,y);g.lineTo(x+4*rnd()-2,y-6-9*rnd());g.stroke()}},9),
 adoquin:()=>lienzo(512,512,(g,w,h)=>{g.fillStyle='#a39c94';g.fillRect(0,0,w,h);for(let r=0;r<12;r++)for(let c=0;c<10;c++){const v=212+rnd()*43|0,x=c*51.2+(r%2)*25.6,y=r*42.66;g.fillStyle=`rgb(${v},${v-2},${v-6})`;for(const X of [x,x-w]){g.beginPath();g.roundRect(X+2.5,y+2.5,46,37.6,10);g.fill()}}ruido(g,w,h,2500,.07,8)},6)};
export class Obra{
 constructor(){this.p={}}
 pon(mat,geo,color,x=0,y=0,z=0,ry=0,o={}){ // o: rx,rz,s,g (matriz padre), top (color arriba)
  geo=geo.index?geo.toNonIndexed():geo.clone();const M=new T.Matrix4().compose(new T.Vector3(x,y,z),new T.Quaternion().setFromEuler(new T.Euler(o.rx||0,ry,o.rz||0,'YXZ')),new T.Vector3().setScalar(1).multiply(new T.Vector3(...(o.s||[1,1,1]))));
  geo.computeVertexNormals();if(o.suave){geo.computeBoundingSphere();const c=geo.boundingSphere.center,P=geo.attributes.position,N=geo.attributes.normal;for(let i=0;i<P.count;i++){const v=new T.Vector3().fromBufferAttribute(P,i).sub(c).normalize();N.setXYZ(i,v.x,v.y,v.z)}}
  const n=geo.attributes.position.count,P=geo.attributes.position,N=geo.attributes.normal,uv=new Float32Array(n*2);
  if(!o.uv)for(let i=0;i<n;i++){const ax=Math.abs(N.getX(i))*(1),ay=Math.abs(N.getY(i)),az=Math.abs(N.getZ(i)),sx=o.s?o.s[0]:1,sy=o.s?o.s[1]:1,sz=o.s?o.s[2]:1,X=P.getX(i)*sx+x*.37,Y=P.getY(i)*sy,Z=P.getZ(i)*sz+z*.37;
   if(ay>ax&&ay>az&&mat!=='teja'){uv[2*i]=X;uv[2*i+1]=Z}else if(ax>az){uv[2*i]=Z;uv[2*i+1]=mat==='teja'?Math.hypot(X,Y)*Math.sign(Y||1):Y}else{uv[2*i]=X;uv[2*i+1]=mat==='teja'?Math.hypot(Z,Y)*Math.sign(Y||1):Y}}
  geo.setAttribute('uv',new T.BufferAttribute(uv,2));geo.applyMatrix4(M);if(o.g)geo.applyMatrix4(o.g);
  const c=C(color),t=o.top?C(o.top):null,col=new Float32Array(n*3);geo.computeBoundingBox();const y0=geo.boundingBox.min.y,yh=geo.boundingBox.max.y-y0||1,Q=geo.attributes.position;
  for(let i=0;i<n;i++){const k=t?c.clone().lerp(t,(Q.getY(i)-y0)/yh):c;col.set([k.r,k.g,k.b],i*3)}geo.setAttribute('color',new T.BufferAttribute(col,3));
  for(const k in geo.attributes)if(!['position','normal','uv','color'].includes(k))geo.deleteAttribute(k);
  (this.p[mat]=this.p[mat]||{l:[],b:[]}).l.push(geo);if(!o.sinborde)this.p[mat].b.push(geo);return this}
 caja(mat,w,h,d,color,x,y,z,ry,o){return this.pon(mat,new T.BoxGeometry(w,h,d),color,x,y+h/2,z,ry,o)}
 monta(esc){const bm=new T.MeshBasicMaterial({color:'#2A130C',side:T.BackSide});bm.onBeforeCompile=s=>{s.vertexShader=s.vertexShader.replace('#include <begin_vertex>',`vec3 transformed=vec3(position);float dd=distance((modelMatrix*vec4(position,1.)).xyz,cameraPosition);transformed+=normal*clamp(dd*.0019,.008,.13);`)};
  for(const m in this.p){const {l,b}=this.p[m],tx=TX[m]?TX[m]():null,me=new T.Mesh(mergeGeometries(l),new T.MeshStandardMaterial({vertexColors:true,map:tx,roughness:m==='liso'?.55:.86,metalness:0,side:m==='tela'?T.DoubleSide:T.FrontSide}));me.castShadow=m!=='cesped';me.receiveShadow=true;esc.add(me);
   if(b.length){const e=new T.Mesh(mergeGeometries(b),bm);esc.add(e)}}}
}
export const cil=(a,b,h,n=14)=>new T.CylinderGeometry(a,b,h,n),esf=(r,d=2)=>new T.IcosahedronGeometry(r,d);
function tejado(w,d,h,v=.5){const W=w/2+v,D=d/2+v,g=new T.BufferGeometry(),e=.22; // dos aguas, cumbrera en x
 const q=[],f=(a,b,c,d2)=>q.push(...a,...b,...c,...a,...c,...d2),y0=-v*h/(d/2);
 f([-W,y0,D],[W,y0,D],[W,h,0],[-W,h,0]);f([W,y0,-D],[-W,y0,-D],[-W,h,0],[W,h,0]);f([-W,y0-e,-D],[W,y0-e,-D],[W,h-e*1.4,0],[-W,h-e*1.4,0]);f([W,y0-e,D],[-W,y0-e,D],[-W,h-e*1.4,0],[W,h-e*1.4,0]);
 f([-W,y0-e,D],[W,y0-e,D],[W,y0,D],[-W,y0,D]);f([W,y0-e,-D],[-W,y0-e,-D],[-W,y0,-D],[W,y0,-D]);
 for(const s of[1,-1]){const a=[s*W,y0,D],b=[s*W,h,0],c=[s*W,h-e*1.4,0],d2=[s*W,y0-e,D],a2=[s*W,y0,-D],d3=[s*W,y0-e,-D];if(s>0){f(d2,c,b,a);f(c,d3,a2,b)}else{f(a,b,c,d2);f(b,a2,d3,c)}}
 g.setAttribute('position',new T.Float32BufferAttribute(q,3));return g}
function hastial(w,d,h){const g=new T.BufferGeometry(),q=[];for(const s of[1,-1]){const a=[s*w/2,0,d/2],b=[s*w/2,0,-d/2],c=[s*w/2,h,0];q.push(...(s>0?[a,b,c]:[b,a,c]).flat())}g.setAttribute('position',new T.Float32BufferAttribute(q,3));return g}
const mat4=(x,y,z,ry)=>new T.Matrix4().makeRotationY(ry).setPosition(x,y,z);
export function casa(O,x,z,ry,o={}){ // fachada hacia +z local
 const {w=7,d=7,h=5.6,muro='#FFF3DC',mat='muro',techo='#D9572E',cont='#2F7FD1',puerta='#8A4A20',th=2.3,pisos=2,chim=1,flores=1,porche=0,toldo=0,zocalo='#B9AB9A',det=1}=o,g=mat4(x,0,z,ry),p={g};
 O.caja(mat,w,h,d,muro,0,0,0,0,p);O.caja('piedra',w+.16,.7,d+.16,zocalo,0,0,0,0,p);O.pon(mat,hastial(w,d,th),muro,0,h,0,0,p);O.pon('teja',tejado(w,d,th),techo,0,h,0,0,p);
 if(chim){O.caja('piedra',.9,2.2,.9,'#C98A62',w*.28,h+th*.45,-d*.12,0,p);O.caja('liso',1.15,.22,1.15,'#6B4636',w*.28,h+th*.45+2.2,-d*.12,0,p)}
 if(!det)return;const z0=d/2;
 const ven=(vx,vy,s=1)=>{O.caja('liso',1.25*s,1.5*s,.14,'#FFFFFF',vx,vy,z0,0,p);O.caja('liso',1.0*s,1.25*s,.18,'#4C86B8',vx,vy+.12*s,z0,0,{g,top:'#A9DBF5'});O.caja('liso',.08,1.25*s,.22,'#FFFFFF',vx,vy+.12*s,z0,0,{g,sinborde:1});O.caja('liso',1*s,.08,.22,'#FFFFFF',vx,vy+.72*s,z0,0,{g,sinborde:1});
  for(const k of[-1,1])O.caja('tabla',.52*s,1.5*s,.12,cont,vx+k*.92*s,vy,z0+.04,0,p);if(flores&&rnd()<.75){O.caja('tabla',1.3*s,.3,.36,'#9A5A2C',vx,vy-.32,z0+.2,0,p);for(let i=0;i<5;i++)O.pon('liso',esf(.17,1),['#FF4F7B','#FFD21F','#FF8A3D','#fff'][rnd()*4|0],vx-.5+i*.25,vy+.08+rnd()*.08,z0+.24,0,{g,suave:1})}};
 const nx=w>8.5?4:w>6?3:2;for(let f=0;f<pisos;f++)for(let i=0;i<nx;i++){const vx=(i-(nx-1)/2)*(w/nx);if(f===0&&Math.abs(vx-(o.px||0))<(o.hueco?2.6:1.3))continue;if(f===0&&toldo)continue;ven(vx,f?h*.56:1.25,f?1:1)}
 const PX=o.px||0;if(!o.sinpuerta){O.caja('liso',1.75,2.75,.16,'#FFFFFF',PX,0,z0,0,p);O.caja('tabla',1.35,2.45,.2,puerta,PX,0,z0,0,p);O.pon('liso',esf(.1,1),'#FFD21F',PX+.45,1.2,z0+.16,0,{g,suave:1});O.caja('piedra',2.2,.22,1.1,'#CFC5B8',PX,0,z0+.5,0,p)}
 if(o.hueco){O.caja('liso',2.9,3.5,.16,'#FFFFFF',PX,0,z0,0,p);O.caja('liso',2.4,3.2,.2,'#2B1510',PX,0,z0,0,{g,sinborde:1})}
 if(toldo){O.caja('liso',w*.78,1.9,.16,'#7FC4EA',PX?-w*.0:0,1,z0,0,{g,top:'#D6F1FF'});for(let i=0;i<8;i++){const W=w*.94/8;O.pon('liso',new T.BoxGeometry(W,.1,1.7),i%2?'#fff':toldo,(-3.5+i)*W,3.35,z0+.8,0,{g,rx:.42})}}
 if(porche){O.caja('tabla',w+1,.45,2.6,'#C99A63',0,0,z0+1.3,0,p);for(const k of[-1,-.36,.36,1])O.caja('liso',.24,3.4,.24,'#fff',k*(w/2+.2),.45,z0+2.35,0,p);O.caja('teja',w+1.5,.22,3,techo,0,3.85,z0+1.35,0,{g,rx:.12});O.caja('piedra',2.6,.24,.8,'#CFC5B8',PX,0,z0+3,0,p)}}
export function arbol(O,x,z,s=1,c){const v=c||[['#2F7D26','#7CCB3C'],['#3B8A2A','#96D94A'],['#C9621B','#FFB13C'],['#2A7331','#66B94A'],['#B83A22','#F27B3C']][[0,1,1,3,0,3,2,4][rnd()*8|0]];O.pon('tabla',cil(.16*s,.3*s,2.2*s,8),'#7A4A28',x,1.1*s,z);
 for(const [a,b,e,r] of [[0,3,0,1.45],[.95,2.55,.3,1.05],[-.95,2.6,-.2,1.1],[.1,2.6,.95,1.05],[0,3.95,-.1,1]]){const g=esf(r*s,2),P=g.attributes.position;for(let i=0;i<P.count;i++){const X=P.getX(i),Y=P.getY(i),Z=P.getZ(i),k=1+.1*Math.sin(X*5/s+x)*Math.sin(Y*6/s)*Math.cos(Z*5/s+z);P.setXYZ(i,X*k,Y*k,Z*k)}O.pon('liso',g,v[0],x+a*s,b*s,z+e*s,0,{suave:1,top:v[1]})}}
export const pino=(O,x,z,s=1)=>{O.pon('tabla',cil(.15*s,.24*s,1.2*s,7),'#6B4022',x,.6*s,z);for(let i=0;i<3;i++)O.pon('liso',new T.ConeGeometry((1.5-.38*i)*s,1.9*s,9),'#1F6B3A',x,(1.7+i*1.15)*s,z,i,{top:'#4FB05A'})};
const mata=(O,x,z,c)=>{for(let i=0;i<4;i++)O.pon('liso',esf(.42+.2*rnd(),1),c[0],x+entre(-.5,.5),.35,z+entre(-.35,.35),0,{suave:1,top:c[1]})};
function farola(O,x,z){O.pon('liso',cil(.07,.12,3.6,8),'#23343B',x,1.8,z);O.caja('liso',.42,.55,.42,'#FFE9A0',x,3.6,z);O.pon('liso',new T.ConeGeometry(.42,.35,4),'#23343B',x,4.32,z,Math.PI/4)}
function banderas(O,a,b,n,s=1){const V=(p)=>new T.Vector3(...p),A=V(a),B=V(b);for(let i=0;i<n;i++){const k=(i+.5)/n,p=A.clone().lerp(B,k);p.y-=Math.sin(k*Math.PI)*A.distanceTo(B)*.09;const an=Math.atan2(-(B.z-A.z),B.x-A.x),g=new T.BufferGeometry(),w=.32*s,h=.7*s;g.setAttribute('position',new T.Float32BufferAttribute([-w,0,.012,0,-h,.012,w,0,.012,w,0,-.012,0,-h,-.012,-w,0,-.012],3));O.pon('liso',g,['#FF3B4E','#FFD21F','#22B573','#2E8BFF','#FF7A1F','#A34BE0'][i%6],p.x,p.y,p.z,an,{sinborde:1})}
 for(let i=0;i<14;i++){const f=k=>{const p=A.clone().lerp(B,k);p.y-=Math.sin(k*Math.PI)*A.distanceTo(B)*.09;return p},p=f(i/14),q=f((i+1)/14),m=p.clone().add(q).multiplyScalar(.5),L=p.distanceTo(q),g=new T.CylinderGeometry(.025,.025,L,5);const qn=new T.Quaternion().setFromUnitVectors(new T.Vector3(0,1,0),q.clone().sub(p).normalize());g.applyQuaternion(qn);O.pon('liso',g,'#3A2A22',m.x,m.y,m.z,0,{sinborde:1})}}
const PAL=[['#FFF3DC','#2F7FD1'],['#FFE3B0','#1E8F6A'],['#FFD2C2','#C23B4E'],['#E3F0FF','#E08A1E'],['#FFFFFF','#8E3BD0'],['#FBE7A6','#C5321F'],['#DFF3D8','#8A4A20']],TEJ=['#D9572E','#C74A2B','#E2703A','#B8432B'];
export function pueblo(){semilla(11);const O=new Obra();
 // suelo
 const S=(m,w,d,c,x,y,z,o={})=>O.pon(m,new T.BoxGeometry(w,.1,d),c,x,y-.05,z,0,{sinborde:1,...o});
 S('cesped',900,900,'#74C93F',0,0,0);S('adoquin',9,128,'#C9BBAA',0,.03,-2);S('piedra',2.2,128,'#E5DACB',-5.6,.12,-2);S('piedra',2.2,128,'#E5DACB',5.6,.12,-2);
 O.pon('adoquin',cil(21,21,.1,40),'#DCCDBB',0,.02,-72,0,{sinborde:1});
 S('adoquin',160,8,'#C9BBAA',50,.025,34);S('adoquin',150,7,'#C9BBAA',-60,.024,-34);S('adoquin',7,120,'#C9BBAA',-62,.022,-10);S('adoquin',7,150,'#C9BBAA',44,.022,-30);
 // calle mayor
 let zs=54;for(let i=0;i<13;i++){const w=entre(6.4,8);zs-=w/2+.25;if(Math.abs(zs-34)<8||Math.abs(zs+34)<7){zs-=w/2;continue}for(const s of[-1,1]){const P=PAL[(i*2+(s>0?3:0)+(rnd()*2|0))%7],mad=rnd()<.42;casa(O,s*(10.4),zs,s<0?Math.PI/2:-Math.PI/2,{w,d:7,h:entre(5.4,7.6),muro:mad?['#D99A5B','#C27B45','#E8B679'][i%3]:P[0],mat:mad?'tabla':'muro',cont:P[1],techo:TEJ[i%4],puerta:['#8A4A20','#2F6B8A','#A5322A'][i%3],toldo:i%3===1?['#E23B2E','#1E8F6A','#2F7FD1'][i%2+(s>0?1:0)]:0})}zs-=w/2+.25}
 for(let z=48;z>-46;z-=13)for(const s of[-1,1])if(Math.abs(z-34)>5)farola(O,s*4.8,z);
 for(let z=42;z>-44;z-=11)banderas(O,[-7,6.2,z],[7,6.2,z-3],16);
 // plaza: fuente
 const F=[0,0,-66];O.pon('piedra',cil(5,5.3,1,28),'#E3D8C8',F[0],.5,F[2]);O.pon('liso',cil(4.5,4.5,.1,28),'#4FC3F0',F[0],1.0,F[2],0,{sinborde:1,top:'#9BE7FF'});O.pon('piedra',cil(.5,.8,2.6,12),'#E3D8C8',F[0],1.9,F[2]);O.pon('piedra',cil(2,.7,.6,18),'#E3D8C8',F[0],3.2,F[2]);O.pon('liso',cil(1.75,1.75,.08,18),'#7FDBFA',F[0],3.52,F[2],0,{sinborde:1});O.pon('liso',esf(.55,2),'#C9691C',F[0],4,F[2],0,{suave:1});
 // iglesia
 const ig=mat4(0,0,-100,0);O.caja('muro',13,10,18,'#FFF6E4',0,0,-4,0,{g:ig});O.pon('teja',tejado(18,13,4,.6),'#C74A2B',0,10,-4,Math.PI/2,{g:ig});O.pon('muro',hastial(18,13,4),'#FFF6E4',0,10,-4,Math.PI/2,{g:ig});O.caja('muro',6.2,19,6.2,'#FFFDF4',0,0,6,0,{g:ig});O.caja('piedra',6.6,1.2,6.6,'#C9BBA6',0,0,6,0,{g:ig});for(const y of[12.4,18.4])O.caja('liso',6.8,.5,6.8,'#E0A53A',0,y,6,0,{g:ig});O.pon('teja',new T.ConeGeometry(5.1,6,4),'#1E9A8A',0,21.9,6,Math.PI/4,{g:ig});O.pon('liso',esf(.5,2),'#FFD21F',0,25.2,6,0,{g:ig,suave:1});O.pon('liso',cil(1.9,1.9,.3,26),'#fff',0,10,9.15,0,{g:ig,rx:Math.PI/2});O.caja('liso',.22,1.4,.3,'#25100A',0,10,9.25,0,{g:ig});O.caja('liso',1,.22,.3,'#25100A',.4,9.95,9.25,0,{g:ig});for(const a of[0,Math.PI/2])O.caja('liso',2.2,3.4,6.5,'#5A3A2A',0,14,6,a,{g:ig,sinborde:1});O.caja('tabla',2.6,4,.4,'#7A3E1A',0,0,9.1,0,{g:ig});
 for(const s of[-1,1]){casa(O,s*19,-84,-s*.7,{w:9,h:7,muro:PAL[s>0?5:3][0],cont:PAL[s>0?5:3][1],techo:TEJ[1]});casa(O,s*23,-70,-s*1.4,{w:8,h:6,muro:PAL[s>0?2:6][0],cont:PAL[s>0?2:6][1],techo:TEJ[2]});arbol(O,s*13,-58,1.5);arbol(O,s*15,-78,1.3);farola(O,s*7.6,-62)}
 // casa de la abuela y de papa: fachada a +z, con calle delante
 const K=[80,14];casa(O,K[0],K[1],0,{w:11,d:8,h:6.6,th:3,muro:'#5FB0E6',mat:'tabla',cont:'#FFC02E',techo:'#B8432B',sinpuerta:1,hueco:1});O.caja('tabla',12.4,.5,2.8,'#D9A86C',K[0],0,K[1]+5.2);O.caja('piedra',3.6,.26,1,'#DCD2C4',K[0],0,K[1]+7);
 S('piedra',2.8,10,'#E5DACB',K[0],.06,K[1]+12);for(let i=0;i<13;i++)if(Math.abs(i-6)>1)O.caja('liso',.2,1.1,.12,'#fff',K[0]-9+i*1.5,0,K[1]+14.4);for(const s of[-1,1])O.caja('liso',7.3,.14,.1,'#fff',K[0]+s*5.6,.66,K[1]+14.4,0,{sinborde:1});
 mata(O,K[0]-4,K[1]+7.3,['#C2246B','#FF7FB4']);mata(O,K[0]+4.4,K[1]+7.3,['#C2246B','#FF7FB4']);mata(O,K[0]+6,K[1]+7,['#2F7D26','#8FD94A']);arbol(O,K[0]-10,K[1]+4,1.6,['#C9621B','#FFB13C']);arbol(O,K[0]+11,K[1]+2,1.7);arbol(O,K[0]-13,K[1]-7,1.8);
 casa(O,62,13,0,{w:8,h:5.4,muro:'#FFE3B0',cont:'#1E8F6A',techo:TEJ[2]});casa(O,99,13,0,{w:8,h:5.6,muro:'#DFF3D8',cont:'#C23B4E',techo:TEJ[0]});casa(O,116,14,0,{w:8,h:6,muro:'#FFD2C2',cont:'#2F7FD1',techo:TEJ[3]});for(const x of[54,70,90,108,126])casa(O,x,54,Math.PI,{w:8,h:entre(5,6.4),muro:PAL[x%7][0],cont:PAL[x%7][1],techo:TEJ[x%4]});for(const x of[62,82,100,118])arbol(O,x,46,1.3);
 // pradera de las fiestas
 const E=[-110,-60];O.pon('cesped',cil(30,30,.1,36),'#8FDB5C',E[0],.03,E[1],0,{sinborde:1});O.caja('tabla',18,1.1,7,'#C99A63',E[0],0,E[1]-16);for(const s of[-1,1])O.caja('tabla',.5,7,.5,'#8A4A20',E[0]+s*8.6,1.1,E[1]-18.6);O.caja('liso',18,2.3,.3,'#E23B2E',E[0],6.4,E[1]-18.6);for(const s of[-1,1]){banderas(O,[E[0]+s*8.6,7.6,E[1]-18],[E[0]+s*22,6,E[1]+6],22,1.3);O.pon('liso',cil(.12,.16,6.2,8),'#fff',E[0]+s*22,3,E[1]+6)}
 for(let r=0;r<4;r++)O.caja('tabla',26,.5+.6*r,1.6,r%2?'#D9A86C':'#C27B45',E[0],0,E[1]+14+r*1.6);
 // resto del pueblo
 for(let i=0;i<13;i++)for(let j=0;j<11;j++){const x=-150+i*25+entre(-4,4),z=-165+j*24+entre(-4,4);if(Math.abs(x)<27||Math.abs(x-44)<8||Math.abs(x+62)<8||Math.abs(z-34)<9||Math.abs(z+34)<8||Math.hypot(x-E[0],z-E[1])<44||(x>44&&z>-6&&z<66))continue;if(rnd()<.86)casa(O,x,z,[0,1.57,3.14,-1.57][rnd()*4|0],{w:entre(7,10),h:entre(4.4,6.4),muro:PAL[rnd()*7|0][0],cont:PAL[rnd()*7|0][1],techo:TEJ[rnd()*4|0],flores:0});for(let k=0;k<2;k++)arbol(O,x+entre(7,12),z+entre(-10,10),entre(1,1.7))}
 for(let i=0;i<150;i++){const a=rnd()*6.283,r=entre(175,330),x=Math.cos(a)*r,z=-40+Math.sin(a)*r;if(Math.abs(x)<60&&z<-120)continue;(rnd()<.6?pino:arbol)(O,x,z,entre(1.6,3))}
 // campos y montes
 for(let i=0;i<34;i++){const a=i/34*6.283,r=entre(190,300),w=entre(30,55);S('tabla',w,entre(30,50),['#E9C95A','#B5D44E','#D8B24A','#8CC24A','#C98F4A'][i%5],Math.cos(a)*r,.04+.004*i,-40+Math.sin(a)*r)}
 for(let i=0;i<30;i++){const a=i/30*6.283+.05,r=entre(390,460),R=entre(60,120);O.pon('liso',esf(R,3),['#5BAA5A','#6FBB62','#4C9A5C'][i%3],Math.cos(a)*r,-R*.42,-40+Math.sin(a)*r,0,{suave:1,sinborde:1,s:[1.3,.85,1.3]})}
 for(let i=0;i<16;i++){const a=i/16*6.283,r=640,h=entre(120,210);O.pon('liso',new T.ConeGeometry(entre(120,170),h,7),'#7E9CC4',Math.cos(a)*r,h/2-20,-40+Math.sin(a)*r,i,{sinborde:1,top:'#EAF4FF'})}
 return O}
export function pisa(){semilla(5);const O=new Obra(),X=2000;O.pon('cesped',new T.BoxGeometry(900,.1,900),'#7CC653',X,-.05,0,0,{sinborde:1});O.pon('adoquin',new T.BoxGeometry(16,.1,120),'#E5DACB',X,.0,20,0,{sinborde:1});
 const g=new T.Matrix4().makeRotationZ(-.1).setPosition(X+3,-.4,-16);O.pon('piedra',cil(5.2,5.4,1,30),'#D9CDBA',0,.5,0,0,{g});for(let f=0;f<7;f++){const R=f===6?3.4:4.4,y=1+f*3.1;O.pon('muro',cil(R-.8,R-.8,3.1,26),'#CDBB9C',0,y+1.55,0,0,{g,sinborde:1});O.pon('liso',cil(R+.2,R+.2,.4,30),'#FFF6E2',0,y+3,0,0,{g});for(let i=0;i<18;i++){const a=i/18*6.283;O.pon('liso',cil(.17,.2,2.7,8),'#FFFFFF',Math.cos(a)*(R-.1),y+1.35,Math.sin(a)*(R-.1),0,{g})}}
 O.caja('muro',16,13,30,'#FFF6E4',X-22,0,-40);O.pon('teja',tejado(30,16,5,.6),'#C9623A',X-22,13,-40,Math.PI/2);O.pon('muro',hastial(30,16,5),'#FFF6E4',X-22,13,-40,Math.PI/2);O.pon('liso',new T.SphereGeometry(7,20,12),'#C9623A',X-22,18,-44,0,{suave:1});
 for(let i=0;i<26;i++)pino(O,X+entre(-90,90),entre(-90,-60),entre(2,3.4));for(let i=0;i<14;i++){const a=i/14*6.283;O.pon('liso',esf(90,3),'#6FBB62',X+Math.cos(a)*400,-34,Math.sin(a)*400,0,{suave:1,sinborde:1})}return O}
export function cielo(esc){const geo=new T.SphereGeometry(1500,32,20),m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,fog:false,uniforms:{a:{value:C('#2E86E8')},b:{value:C('#BFE6FF')}},vertexShader:'varying vec3 p;void main(){p=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec3 p;uniform vec3 a,b;void main(){gl_FragColor=vec4(mix(b,a,smoothstep(-.02,.62,p.y)),1.);\n#include <colorspace_fragment>\n}'});const s=new T.Mesh(geo,m);s.renderOrder=-10;esc.add(s);
 semilla(21);const tx=[0,1,2].map(()=>lienzo(512,256,(g,w,h)=>{for(let k=0;k<3;k++)for(let i=0;i<46;i++){const x=w*(.5+.36*(rnd()+rnd()-1)),y=h*(.66-.38*rnd()*(1-Math.abs(x/w-.5)*2.1)),r=18+rnd()*34,G=g.createRadialGradient(x,y-k*4,2,x,y-k*4,r);const c=['190,208,232','236,243,252','255,255,255'][k];G.addColorStop(0,`rgba(${c},.55)`);G.addColorStop(1,`rgba(${c},0)`);g.fillStyle=G;g.beginPath();g.arc(x,y-k*4,r,0,7);g.fill()}},1));
 const N=[];for(let i=0;i<34;i++){const a=i/34*6.283+entre(-.05,.05),r=1100,y=entre(120,720),w=entre(240,460),q=new T.Mesh(new T.PlaneGeometry(w,w*.5),new T.MeshBasicMaterial({map:tx[i%3],transparent:true,depthWrite:false,fog:false,opacity:.95,toneMapped:false}));q.position.set(Math.cos(a)*r,y,Math.sin(a)*r);q.lookAt(0,y*.6,0);q.renderOrder=-9;esc.add(q);N.push(q)}return {mat:m,nubes:N,cupula:s}}
