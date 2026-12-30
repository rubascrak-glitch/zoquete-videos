import sys;sys.path.insert(0,'/home/user/taller-tmp')
from minigen import mini,B
mini('62-gigante',62,r'''
pl(0,()=>({cam:[GX+1.5,6.0,2],ve:[GX+.3,8.6,GZ],fov:58,cosas:{},actores:[],gente:giga(0,{sq:.2,aL:.75,aR:.75})}));''')
p=B+'62-mini/escena3d.js';s=open(p).read();a='/*SINP*/q.actores=[];';assert a in s;open(p,'w').write(s.replace(a,a+'q.gente=[];'))
