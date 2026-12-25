"""Rellena a 24 imágenes/s los clips calculados a saltos. python interpola.py S [clip ...]  -> S/full/clip/NNNNN.jpg"""
import sys,os,glob,subprocess,shutil
S=sys.argv[1];R=S+'/intro';F=S+'/full'
def reales(c):
    # en los movimientos bruscos el relleno deja imágenes dobles: ahí se usan imágenes calculadas de verdad (S/intro_b)
    for p in glob.glob(f'{S}/intro_b/{c}/[0-9]*.jpg'):
        d=f'{F}/{c}/{os.path.basename(p)}'
        if 'tmp' not in p[-14:] and os.path.exists(d) and os.path.getsize(d)!=os.path.getsize(p):shutil.copy(p,d+'.n');os.replace(d+'.n',d)
for c in sys.argv[2:] or sorted(os.listdir(R)):
    ks=sorted(int(os.path.basename(p)[:5]) for p in glob.glob(f'{R}/{c}/[0-9]*.jpg') if 'tmp' not in os.path.basename(p))
    if len(ks)<2:continue
    o=f'{F}/{c}';firma=f'{len(ks)}-{ks[0]}-{ks[-1]}'
    if os.path.exists(o+'/firma') and open(o+'/firma').read()==firma:reales(c);continue
    paso=min(b-a for a,b in zip(ks,ks[1:]));ks=[k for k in range(ks[0],ks[-1]+1,paso) if os.path.exists(f'{R}/{c}/{k:05d}.jpg')] if paso>1 else ks
    assert all(b-a==paso for a,b in zip(ks,ks[1:])),(c,'faltan imágenes');t=o+'.tmp';shutil.rmtree(t,ignore_errors=True);os.makedirs(t)
    if paso==1:[shutil.copy(f'{R}/{c}/{k:05d}.jpg',t) for k in ks]
    else:
        # se añade la última repetida para que no se pierda el final
        os.makedirs(t+'/e');[os.symlink(f'{R}/{c}/{k:05d}.jpg',f'{t}/e/{i:05d}.jpg') for i,k in enumerate(ks+[ks[-1]]*2)]
        subprocess.run(['ffmpeg','-y','-loglevel','error','-threads','1','-framerate',f'24/{paso}','-i',t+'/e/%05d.jpg','-vf','minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none','-q:v','2','-start_number',str(ks[0]),t+'/%05d.jpg'],check=True);shutil.rmtree(t+'/e')
    if os.path.exists(f'{R}/{c}/marcas.json'):shutil.copy(f'{R}/{c}/marcas.json',t)
    open(t+'/firma','w').write(firma);shutil.rmtree(o,ignore_errors=True);os.rename(t,o);print(c,'paso',paso,'->',len(glob.glob(o+'/*.jpg')),flush=True);reales(c)
