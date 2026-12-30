import sys;sys.path.insert(0,'/home/user/taller-tmp')
from minigen import mini
mini('69-baile',69,r'''
const MA2=`<g transform="translate(0 -40)"><rect x="-92" y="-420" width="184" height="380" fill="${OLI}" ${st(18)}/>${[-118,-42,40,116].map(a=>`<path d="M${a} 0Q${a*1.25} 110 ${a*.72} 205" fill="none" ${st(98)}/>`).join('')}<ellipse cx="0" cy="-40" rx="182" ry="128" fill="${OLI}" ${st(18)}/>${[-118,-42,40,116].map(a=>`<path d="M${a} 0Q${a*1.25} 110 ${a*.72} 205" fill="none" stroke="${OLI}" stroke-width="62" stroke-linecap="round"/>`).join('')}</g>`;
pl(0,()=>({cam:[0,1.5,24],ve:[0,1.9,12],fov:56,actores:[{id:'yo',svg:zq({...YO,mouth:'o',lid:0,brow:-28,py:-.8,armL:[-140,-80],armR:[140,-80],run:2}),x:0,y:.75,z:14.6,s:1.75,rz:.12},{id:'ma',svg:MA2,x:0,y:2.2,z:15.2,s:1.7,sombra:0,suelo:-9}],gente:[]}));''')
