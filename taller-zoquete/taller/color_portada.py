# Color de portadas: python3 color_portada.py entrada.png salida.png sat contraste luz_x luz_y fuerza sombras(r,g,b) luces(r,g,b)
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G
a,b,sat,con,lx,ly,fz,so,lu=sys.argv[1:10]
sat,con,lx,ly,fz=map(float,(sat,con,lx,ly,fz));so=np.array([float(v) for v in so.split(',')]);lu=np.array([float(v) for v in lu.split(',')])
I=np.asarray(Image.open(a).convert('RGB')).astype(np.float32)/255
W=np.array([.2126,.7152,.0722],np.float32);L=lambda x:(x@W)[...,None]
h,w,_=I.shape;yy,xx=np.mgrid[0:h,0:w]
# los verdes oscuros (el bicho, Paco) suben para que no se queden negros
v=np.clip((I[...,1]-np.maximum(I[...,0],I[...,2]))/.06,0,1)*np.clip((.42-I[...,1])/.3,0,1);I=I*(1+.95*v[...,None])
# contraste en curva S, sobre la luz, para no ensuciar los colores
l=L(I);s=l+con*(l-.5)*4*l*(1-l);I=I*(s/np.maximum(l,1e-3))**.9
# sombras y luces de distinto color
l=np.clip(L(I),0,1);I=I+so*(1-l)**2*np.minimum(1,l*6+.15)+lu*l**2*(1-l)*2.2
# foco de luz en los personajes y bordes mas oscuros
d=((xx-lx*w)/(w*.72))**2+((yy-ly*h)/(h*.42))**2;f=np.exp(-d)[...,None]
I=I*(1-.42*fz+.62*fz*f)
# saturacion: mas a los colores apagados que a los que ya son vivos
l=L(I);c=I.max(-1,keepdims=True)-I.min(-1,keepdims=True);I=l+(I-l)*(1+(sat-1)*np.clip(1.4-1.15*c,.25,1.4))
I=np.clip(I,0,None)
# resplandor suave
br=np.clip(I-.72,0,1);I=I+.55*np.stack([G(br[...,k],26) for k in range(3)],-1)
# los brillos se comprimen sin quemar el color
m=I.max(-1,keepdims=True);I=np.where(m>.9,I*((.9+.1*np.tanh((m-.9)/.25))/np.maximum(m,1e-3)),I)
# nitidez ligera
I=I+.25*(I-np.stack([G(I[...,k],2.2) for k in range(3)],-1))
Image.fromarray((np.clip(I,0,1)*255+.5).astype(np.uint8)).save(b)
