# Color y texto sobre la imagen 3D. uso: mini_texto.py entrada.png salida.jpg "TEXTO BLANCO" "PALABRA AMARILLA" [tamaño] [y] [giro]
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
e,o,a,b=sys.argv[1:5];z=int(sys.argv[5]) if len(sys.argv)>5 else 158;cy=int(sys.argv[6]) if len(sys.argv)>6 else 118;gi=float(sys.argv[7]) if len(sys.argv)>7 else 0
im=np.asarray(Image.open(e).convert('RGB').resize((1920,1080),Image.LANCZOS)).astype(np.float32)/255
# color vivo por zonas: el cielo y el fondo suben mas; blancos limpios; los verdes y rojos fuertes no se queman
SAT=float(__import__('os').environ.get('SAT','1.6'));im=im*np.array([1.0,1.0,1.0]);mx,mn=im.max(2),im.min(2);q=(mx-mn)/np.maximum(mx,.02)
azul=np.clip((im[...,2]-im[...,0])/.10,0,1);k=1+(SAT-1)*(.55+1.5*q*(1-q)*2)*np.clip((q-.05)/.14,0,1)+azul*np.clip((q-.08)/.1,0,1)*1.25*(SAT-1)/.6
g=(im*np.array([.3,.55,.15])).sum(2,keepdims=True);im=np.clip(g+(im-g)*k[...,None],0,1.12);im=im/np.maximum(1,im.max(2,keepdims=True));im*=(1-.10*azul)[...,None]
im=im+(im*im*(3-2*im)-im)*.45;im=np.clip(im*1.04,0,1)
Y,X=np.mgrid[0:1080,0:1920];im*=(1-.2*np.clip((np.hypot((X-960)/960,(Y-540)/540)-.8)/.6,0,1)**1.6)[...,None]
im=Image.fromarray((im*255).astype(np.uint8)).convert('RGBA')
import os
f=ImageFont.truetype('/home/user/zoquete/taller/fuentes/Bowlby.ttf',z);s=int(z*.125);bl,am=((255,255,255),(236,236,240)),((255,228,40),(255,184,12))
if os.environ.get('DOS'):x0=int(os.environ['DOS']);I=[(a,x0,cy,bl),(b,x0,cy+int(z*1.02),am)]
else:w=f.getlength(a+' '+b);x=960-w/2;I=[(a+' ',x,cy,bl),(b,x+f.getlength(a+' '),cy,am)]
L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L)
for q,x,y,_ in I:d.text((x,y),q,font=f,fill=(0,0,0,255),stroke_width=s,stroke_fill=(0,0,0,255),anchor='lm')
sh=Image.new('RGBA',im.size,(0,0,0,0));sh.paste((0,0,0,160),(int(z*.03),int(z*.09)),L.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(9))
for q,x,y,(c1,c2) in I:
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).text((x,y),q,font=f,fill=255,anchor='lm');k=np.clip((Y-(y-z*.36))/(z*.72),0,1)[...,None];L=Image.alpha_composite(L,Image.fromarray(np.concatenate([np.array(c1)*(1-k)+np.array(c2)*k,np.asarray(m)[...,None]],2).astype(np.uint8),'RGBA'))
if gi:L=L.rotate(gi,Image.BICUBIC,center=(500,cy));sh=sh.rotate(gi,Image.BICUBIC,center=(500,cy))
im=Image.alpha_composite(Image.alpha_composite(im,sh),L).convert('RGB');im.save(o,quality=94,subsampling=0);print('ok')
