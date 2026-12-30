import sys;sys.path.insert(0,'/home/user/taller-tmp')
from minigen import mini
mini('65-gato',65,r'''
pl(0,()=>({cam:[.05,1.0,23.2],ve:[.05,1.55,12],fov:58,actores:[{id:'ga',svg:gato(0,{pata:0,lid:.3,mouth:'smirk',brow:24,px:0,py:.05,armL:[-70,130],armR:[70,60],manoR:' '}),x:-.35,y:.75,z:13.4,s:2.1},{id:'v1',svg:zq({piel:'rosa',coco:'lazo',mouth:'o',lid:0,armL:[-150,-60],armR:[150,-60]}),x:-.75,y:.42,z:16.4,s:.8,rz:1.4},{id:'v2',svg:zq({piel:'verde',coco:'gorra',mouth:'o',lid:0,armL:[-150,-60],armR:[150,-60]}),x:.75,y:.42,z:16.5,s:.8,rz:-1.4},{id:'pt',svg:PATA,x:.93,y:-.3,z:17.6,s:3.0,suelo:-9,sombra:0}],gente:[]}));''')
