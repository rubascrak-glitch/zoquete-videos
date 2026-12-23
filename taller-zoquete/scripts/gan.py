import subprocess,glob,os,sys
from PIL import Image
from concurrent.futures import ThreadPoolExecutor as T
S='/tmp/claude-0/s/748933060679/scratchpad/';E=sys.argv[1:];K=['0','0.4','0.9','1.5','2.2','2.8']
def f(e):
    o=S+'g_'+e;os.makedirs(o,exist_ok=True);[os.remove(x) for x in glob.glob(o+'/*')]
    r=subprocess.run(['node','/home/user/zoquete/taller/render.js','/home/user/zoquete/shorts/'+e,'hoja',o,','.join(K)],capture_output=True,text=True);print(e,r.stdout[-200:],r.stderr[-200:]);return sorted(glob.glob(o+'/*'))
with T(3) as p:R=list(p.map(f,E))
c=Image.new('RGB',(len(E)*200,6*356))
for i,r in enumerate(R):
    for j,x in enumerate(r):c.paste(Image.open(x).convert('RGB').resize((200,356)),(i*200,j*356))
c.save(S+'GAN2.png')
