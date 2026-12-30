# minigen.py: mini(ep,num,js) -> shorts/<num>-mini con la escena de portada
import shutil,os
B='/home/user/zoquete/shorts/'
def mini(ep,num,js):
    d=f'{B}{num}-mini';os.makedirs(d,exist_ok=True)
    s=open(B+ep+'/escena3d.js').read();i=s.index('A.sort((a,b)=>a[0]-b[0])')
    m=open(B+'39-mini/escena3d.js').read();k=m.index('window.draw=async t=>',m.index('==== MINIATURA'))
    open(d+'/escena3d.js','w').write(s[:i]+'// ==== MINIATURA\nA.length=0;\n'+js+'\n'+m[k:].replace('if(q.cosas)delete q.cosas.tagp','q.cosas=q.fondo||{}'))
    shutil.copy(B+ep+'/tiempos.json',d+'/tiempos.json')
