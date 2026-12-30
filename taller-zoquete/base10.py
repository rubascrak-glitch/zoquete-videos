B='/home/user/zoquete/shorts/'
_s=open(B+'40-dia9/escena3d.js').read()
CAB=_s[:_s.index('const RAF=')]
COLA=_s[_s.index('A.sort((a,b)=>a[0]-b[0])'):]
def haz(ep,js):
    open(B+ep+'/escena3d.js','w').write(CAB+'const A=[];const pl=(a,f)=>A.push([a,f]);\n'+js+'\n'+COLA)
def sfx(ep,l):
    p=B+ep+'/guion.py';s=open(p).read();i=s.index('\nSFX=')
    open(p,'w').write(s[:i]+'\nSFX='+repr(l).replace('), (','),\n(')+'\n')
