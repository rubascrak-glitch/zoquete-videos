import json,sys,subprocess,glob,os,shutil
from PIL import Image
S='/home/user/taller-tmp/';e=sys.argv[1];sel=[int(x) for x in sys.argv[2].split(',')] if len(sys.argv)>2 else None;n=int(sys.argv[3]) if len(sys.argv)>3 else 3
L=json.load(open(f'shorts/{e}/tiempos.json'))['lines'];T=[]
for i,l in enumerate(L):
    if sel is None or i in sel:
        d=l['t1']-l['t0'];T+=[round(l['t0']+d*(k+.5)/n,2) for k in range(n)]
P=[]
for k in range(4):
    d=f'{S}hj{k}';shutil.rmtree(d,ignore_errors=True);os.makedirs(d)
    if T[k::4]:P.append(subprocess.Popen(['timeout','55','node','taller/render.js','shorts/'+e,'hoja',d,','.join(map(str,T[k::4]))]))
for p in P:p.wait()
f=sorted((x for k in range(4) for x in glob.glob(f'{S}hj{k}/*.png')),key=lambda x:float(os.path.basename(x)[2:-4]))
c=9;W=220;H=391;o=Image.new('RGB',(c*W,H*((len(f)+c-1)//c)))
for i,x in enumerate(f):o.paste(Image.open(x).convert('RGB').resize((W,H)),(i%c*W,i//c*H))
o.save(S+'HJ.png');print(len(f),'de',len(T))
