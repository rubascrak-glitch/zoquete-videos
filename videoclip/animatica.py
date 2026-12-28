"""Animatica: la cancion entera con los cortes definitivos, usando imagenes fijas con movimiento de camara."""
import sys,os,glob,subprocess,numpy as np; from PIL import Image; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
S=sys.argv[1]; import plan as pl; from color import grade
g=lambda f: Image.fromarray(grade(np.asarray(Image.open(f).convert('RGB')))).resize((1536,864),Image.LANCZOS); e={k:glob.glob(f'{S}/e/{k}_0*.png') for k in('apertura','cenital','delante','garaje','joyas','lona','parabrisas','pasa','persecucion','pista_canta','rueda')}
e.update(patio2=[f'{S}/f/patio2_{i:04d}.png' for i in(6,24,40,54)],patio=[f'{S}/f/patio_{i:04d}.png' for i in(20,38,50)],conduce=[f'{S}/f/conduce_0002.png'],noche=[f'{S}/f/noche_0005.png']); e['garaje1']=e['garaje']; e['lateral']=e['pasa']
I={k:[g(f) for f in v] for k,v in e.items() if v}; P=pl.plan(); ti=pl.rotulo('DAYTONA','RUBAS EL MEJOR')
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-i',sys.argv[2],'-t',str(pl.FIN),'-c:v','libx264','-crf','21','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',sys.argv[3]],stdin=subprocess.PIPE); n=0
for p in P:
    k=p.get('escena') or p['clip'][2:]; L=p['b']-p['a']; im=I[k][p['i']%len(I[k])]; s=p['i']%4
    for j in range(L):
        u=j/L; z=1.18-.13*u if s%2 else 1.03+.13*u; w,h=1536/z,864/z; x=(1536-w)*(.5+(.35 if s<2 else -.35)*(u-.5)*2); y=(864-h)*.45; f=np.asarray(im.transform((1280,720),Image.AFFINE,(w/1280,0,x,0,h/720,y),Image.BILINEAR)).astype(np.float32); t=n/24
        a=max(0,min(1,(t-1.2)/.5,(4.4-t)/.4)) if t<5 else max(0,min(1,(t-(pl.FIN-3.6))/.6)) if t>pl.FIN-3.6 else 0
        if a: f=f*(1-ti[...,3:]/255*a)+ti[...,:3]*ti[...,3:]/255*a
        f=f*max(0,min(1,t/.8,(pl.FIN-t)/1.2)); ff.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes()); n+=1
ff.stdin.close(); ff.wait(); print(n)
