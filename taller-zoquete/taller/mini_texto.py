# Color y texto sobre la imagen 3D. uso: mini_texto.py entrada.png salida.jpg "TEXTO BLANCO" "PALABRA AMARILLA" [tamaño] [y] [giro]
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
e,o,a,b=sys.argv[1:5];z=int(sys.argv[5]) if len(sys.argv)>5 else 158;cy=int(sys.argv[6]) if len(sys.argv)>6 else 118;gi=float(sys.argv[7]) if len(sys.argv)>7 else 0
im=np.asarray(Image.open(e).convert('RGB').resize((1920,1080),Image.LANCZOS)).astype(np.float32)/255
im=im*np.array([1.035,1.0,.955]);g=im.mean(2,keepdims=True);im=g+(im-g)*1.14                       # calido, saturacion justa
im=np.clip(im,0,1);im=im+(im*im*(3-2*im)-im)*.42;im=np.clip(im*1.03,0,1)
Y,X=np.mgrid[0:1080,0:1920];im*=(1-.2*np.clip((np.hypot((X-960)/960,(Y-540)/540)-.8)/.6,0,1)**1.6)[...,None]
im=Image.fromarray((im*255).astype(np.uint8)).convert('RGBA')
f=ImageFont.truetype('/home/user/zoquete/taller/fuentes/Bowlby.ttf',z);T=a+' ';w=f.getlength(T+b);x=960-w/2
L=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(L);s=int(z*.125)
for q,p in((T,x),(b,x+f.getlength(T))):d.text((p,cy),q,font=f,fill=(0,0,0,255),stroke_width=s,stroke_fill=(0,0,0,255),anchor='lm')
bs=L.copy();sh=Image.new('RGBA',im.size,(0,0,0,0));sh.paste((0,0,0,150),(0,int(z*.09)),bs.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(9))
def cara(q,p,c1,c2):
    m=Image.new('L',im.size,0);ImageDraw.Draw(m).text((p,cy),q,font=f,fill=255,anchor='lm');k=np.clip((Y-(cy-z*.36))/(z*.72),0,1)[...,None];G=np.concatenate([np.array(c1)*(1-k)+np.array(c2)*k,np.asarray(m)[...,None]],2);return Image.fromarray(G.astype(np.uint8),'RGBA')
L=Image.alpha_composite(L,cara(T,x,(255,255,255),(232,232,236)));L=Image.alpha_composite(L,cara(b,x+f.getlength(T),(255,226,58),(250,190,22)))
if gi:L=L.rotate(gi,Image.BICUBIC,center=(960,cy));sh=sh.rotate(gi,Image.BICUBIC,center=(960,cy))
im=Image.alpha_composite(Image.alpha_composite(im,sh),L).convert('RGB');im.save(o,quality=94,subsampling=0);print('ok',round(w))
