import sys;sys.path.insert(0,'/home/user/taller-tmp')
from minigen import mini
mini('64-sordos',64,r'''
const OREJA=`<path d="M-90 150Q-170 60-150-70-120-210 20-210 170-200 170-50 170 40 100 90 60 130 60 180 40 260-40 240-90 220-90 150z" fill="#F2A97E" ${st(18)}/><path d="M-70 60Q-110-30-70-100-10-170 60-130 120-80 80-10 40 30 10 40 0 90 20 130" fill="none" stroke="#B8643C" stroke-width="24" stroke-linecap="round"/>`;
pl(0,()=>({cam:[0,1.5,24],ve:[0,1.55,12],fov:56,actores:[{id:'pa',svg:zq({piel:'abedul',coco:'pan',cara:'bigote',ropa:'mandil',mouth:'o',lid:0,brow:-26,px:-.5,armL:[-70,130],armR:[96,-40]}),x:-.55,y:.75,z:14.6,s:2.0},{id:'or',svg:OREJA,x:1.45,y:-.1,z:15.4,s:2.3,sombra:0,suelo:-9}],gente:[]}));''')
