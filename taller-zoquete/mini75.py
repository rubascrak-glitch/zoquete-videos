import sys;sys.path.insert(0,'/home/user/taller-tmp')
from mini5 import mini
mini('75-coche',75,r'''
pl(0,()=>rel({t0:0,cam:[0,3.3,7.2],ve:[0,2.5,0],fov:54,actores:[{...A1(0,{mouth:'smirk',lid:.45,px:.7}),x:-.98},{...Z1(0,{mouth:'o',lid:0,brow:-28,px:-.7,lagrima:.4,armL:[-20,-170],armR:[20,-170]}),x:.98}],gas:[...Array(70)].map((_,i)=>[(H(i,1)*2-1)*1.7,2.3+3*H(i,2),-3.6+2.4*H(i,3),.5,i]).concat([...Array(16)].map((_,i)=>[(H(i,4)*2-1)*1.8,5.5+1.6*H(i,5),-1+H(i,6)*2,.5,i]))}));''')
