import os,shutil
B='/home/user/zoquete/shorts/'
M={'35':('35-dia4',r'''
pl(0,(t,u)=>({cam:[80.05,1.9,28.7],ve:[80.05,1.62,17],fov:50,foco:K,actores:[{...monstruo(t,0,1),x:80.42,y:1.0,z:18.4,s:1.34,suelo:-9,sombra:0},{id:'yo',svg:zq({...YO,mouth:'o',lid:0,px:.9,py:-.35,armL:[-120,-150],armR:[120,-150],sweat:.3}),x:78.72,y:.6,suelo:.52,z:20.6,s:1.1,rz:-.12}],cosas:PU(1.3)}));'''),
'36':('36-dia5',r'''
const N5=(k,o)=>zq({...NOM.find(q=>q[0]==k)[1],...o});
pl(0,(t,u)=>({cam:[0,1.6,38.6],ve:[0,1.5,29],fov:52,actores:[{id:'p',svg:paco(t,{px:-.9,mano:[[-90,70],[110,-120]]}),x:.72,z:30,s:1.55},{id:'n',svg:noa(t,{lid:.4,px:.9,mouth:'flat',armR:[60,-20],manoR:'@lupa5;s=.5;rz=.15;mz=.3'}),x:-1.2,z:31.2,s:1.12}],cosas:{tagp:{x:.72,y:.72,z:30.35,s:1.35,rz:-.05}},gente:pub5(t,DE)}));'''),
'37':('37-dia6',r'''
pl(0,(t,u)=>{const c=torre(t);delete c.n26;return {...noche,cam:[.1,6.6,35.6],ve:[.05,7.0,29],fov:54,actores:[{id:'yo',svg:zq({...YO,mouth:'o',lid:0,px:-.8,py:-.8,armL:[-70,-190],armR:[60,-190],sweat:.35}),x:.72,y:6.35,z:ZT+1.0,s:.92,rz:.2,suelo:-9,sombra:0}],gente:calle(t,120,33.5,22,.15,EMP,1).filter(q=>q.z<27.6||Math.abs(q.x)>2.9),cosas:c}});''')}
for k,(src,c) in M.items():
    d=B+k+'-mini/';os.makedirs(d,exist_ok=True)
    for f in('guion.py','tiempos.json'):shutil.copy(B+src+'/'+f,d)
    s=open(B+src+'/escena3d.js').read();i=s.rindex('window.draw=async')
    open(d+'escena3d.js','w').write(s[:i]+'\n// ==== MINIATURA\nA.length=0;'+c+'\n'+s[i:])
