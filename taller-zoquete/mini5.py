import os,shutil
B='/home/user/zoquete/shorts/'
def mini(ep,num,js):
    d=f'{B}{num}-mini';os.makedirs(d,exist_ok=True)
    s=open(B+ep+'/escena3d.js').read();i=s.index('A.sort((a,b)=>a[0]-b[0])');blq=s[:i].endswith('\n}\n');j=i-2 if blq else i
    m=open(B+'39-mini/escena3d.js').read();k=m.index('window.draw=async t=>',m.index('==== MINIATURA'))
    f=m[k:].replace('if(q.cosas)delete q.cosas.tagp','').replace('await pinta(','await pinta5(')
    open(d+'/escena3d.js','w').write(s[:j]+'\nA.length=0;\n'+js+('\n}' if blq else '')+'\n// ==== MINIATURA\n'+f)
    shutil.copy(B+ep+'/tiempos.json',d+'/tiempos.json')
