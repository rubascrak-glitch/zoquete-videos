# entrega.py NN ep pos nombre  (lee D/textos.json): copia video y portada, calendario y repo
import json,shutil,sys,os
n,ep,pos,nom=sys.argv[1:5];pos=int(pos)
D='/home/user/taller-tmp/';R='/home/user/zoquete-videos/';Z='/home/user/zoquete/';S='/tmp/claude-0/s/748933060679/scratchpad/'
x=json.load(open(D+'textos.json'))[n]
shutil.copy(D+ep+'.mp4',R+f'{pos}-{nom}.mp4');shutil.copy(D+ep+'.mp4',Z+f'para-subir/VIRAL-{pos-39}-{nom}.mp4')
for d in(R+f'miniaturas/viral-{pos-39}.jpg',Z+f'para-subir/portada-viral-{pos-39}.jpg'):shutil.copy(S+f'n/p{n}.jpg',d)
p=R+'calendario.json';C=json.load(open(p));e={'e':ep,'n':pos,**x,'cat':'23','at':'','archivo':f'{pos}-{nom}.mp4','mini':f'miniaturas/viral-{pos-39}.jpg'}
if len(C)>=pos:C[pos-1]=e
else:
    assert len(C)==pos-1,(len(C),pos);C.append(e)
json.dump(C,open(p,'w'),ensure_ascii=False,indent=1)
t=R+'taller-zoquete/shorts/'+ep;os.makedirs(t,exist_ok=True)
for f in('guion.py','escena3d.js','tiempos.json'):shutil.copy(Z+f'shorts/{ep}/{f}',t)
for f in(f'n{n}.py' if int(n)>70 else f'e{n}.py','base5.py','mini5.py',f'mini{n}.py','entrega.py','textos.json','portada.sh','minigen.py'):shutil.copy(D+f,R+'taller-zoquete/')
shutil.copy(Z+'taller/color_portada2.py',R+'taller-zoquete/')
print('OK',x['titulo'],len(x['titulo']))
