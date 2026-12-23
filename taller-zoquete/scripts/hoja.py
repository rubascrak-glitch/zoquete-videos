import json,subprocess,glob,os,sys
from PIL import Image
S='/tmp/claude-0/s/748933060679/scratchpad/';e=sys.argv[1];L=json.load(open(f'/home/user/zoquete/shorts/{e}/tiempos.json'))['lines']
T=[]
for x in L:
    d=x['t1']-x['t0'];T+=[x['t0']+.35*d,x['t0']+.92*d]
T.append(L[-1]['end']-.05);o=S+'h_'+e;os.makedirs(o,exist_ok=True);[os.remove(f) for f in glob.glob(o+'/*')]
r=(subprocess.run(['node','/home/user/zoquete/taller/render.js','/home/user/zoquete/shorts/'+e,'hoja',o,','.join(f'{t:.2f}' for t in T)],capture_output=True,text=True));print(r.stdout[-300:],r.stderr[-300:])
f=sorted(glob.glob(o+'/f_*.png'));c=Image.new('RGB',(9*210,4*373))
for i,x in enumerate(f):c.paste(Image.open(x).convert('RGB').resize((210,373)),(i%9*210,i//9*373))
c.save(S+f'H_{e}.png')
