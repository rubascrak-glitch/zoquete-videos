# Portada con los personajes recortados: python3 color_portada2.py con.png sin.png salida.png dia|tarde|noche cx cy
# Fondo mas suave y de color intenso con rayos de luz detras; personajes nitidos, muy vivos y con borde claro.
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G,binary_fill_holes,binary_closing,binary_opening,label,distance_transform_edt as D
a,b,out,modo,cx,cy=sys.argv[1:7];cx,cy=float(cx)*1080,float(cy)*1920
R=lambda p:np.asarray(Image.open(p).convert('RGB').resize((1080,1920),3)).astype(np.float32)/255
A,B=R(a),R(b);W=np.array([.2126,.7152,.0722],np.float32);L=lambda x:(x@W)[...,None]
yy,xx=np.mgrid[0:1920,0:1080].astype(np.float32)
# mascara: lo que cambia entre la vista con y sin personajes (las sombras del suelo cambian poco y con el mismo tono)
V=R(a.replace('000.00','002.00'));mg=lambda I:np.minimum(I[...,0],I[...,2])-I[...,1]
m=(mg(V)-mg(B)>.13)&(mg(V)>.13)
ra=(A+.02)/(B+.02);som=(ra.max(-1)<1.02)&(ra.max(-1)-ra.min(-1)<.22)   # sombra del suelo: solo oscurece
ob=binary_opening((np.abs(A-B).max(-1)>.2)&~som,iterations=7);lb,n=label(ob|m);DF=np.abs(A-B).max(-1);m=binary_closing(m|(ob&(np.abs(V-B).max(-1)>.2))|binary_opening((DF>.09)&~som&(A.min(-1)>.55),iterations=5),iterations=3)
import os
if os.environ.get('GENTE'):m=binary_opening(binary_closing((np.abs(A-B).max(-1)>.05)&~(som&(yy>.48*1920)),iterations=3),iterations=4)&(yy<float(os.environ['GENTE']));m=binary_fill_holes(m)   # multitudes: el fondo es identico, vale cualquier cambio
hu,n=label(binary_fill_holes(m)&~m)   # solo se rellenan los huecos que son del personaje, no el fondo que asoma
if n:
    me=np.bincount(hu.ravel(),DF.ravel())/np.maximum(np.bincount(hu.ravel()),1);me[0]=0;m|=np.isin(hu,np.where(me>.06)[0])
m=binary_opening(m,iterations=2)
lb,n=label(m);sz=np.bincount(lb.ravel());sz[0]=0;m=np.isin(lb,np.where(sz>5000)[0]);M=G(m.astype(np.float32),1.1)[...,None]
P=dict(puerta=dict(kr=0,kh=.13,blur=.7,rayo=(.45,1.,.15),sat=1.9,so=(-.02,.03,.12),lu=(.12,.05,-.16),osc=.3,arr=(.02,.22,.95),bor=(1.,.93,.45)),dia=dict(kr=.3,kh=.16,rayo=(1.,.93,.45),sat=2.1,so=(-.02,.0,.12),lu=(.12,.05,-.16),osc=.5,arr=(.02,.22,.95)),
       tarde=dict(kh=.3,rayo=(1.,.72,.25),sat=2.1,so=(.03,-.02,.22),lu=(.10,.0,.06),osc=.5,arr=(.55,.08,.75)),
       noche=dict(kr=.3,kh=.3,crx=(1.12,1.04,.84),hal=(1.,.72,.2),bor=(1.,.8,.3),rayo=(.6,.4,1.),sat=1.8,so=(.05,.0,.2),lu=(.06,.03,.0),osc=.45,arr=(.16,.04,.6)))[modo]
def sat(I,s,vivo=.95):
    l=L(I);c=I.max(-1,keepdims=True)-I.min(-1,keepdims=True);return np.clip(l+(I-l)*(1+(s-1)*np.clip(1.4-vivo*c,.25,1.4)),0,None)
def ton(I):
    l=np.clip(L(I),0,1);return I+np.array(P['so'],np.float32)*(1-l)**2+np.array(P['lu'],np.float32)*l*l*(1-l)*2.2
# --- fondo
F=np.stack([G(B[...,k],P.get('blur',2.6)) for k in range(3)],-1);l=L(F);F=F*((l+.35*(l-.5)*4*l*(1-l))/np.maximum(l,1e-3))**.9
F=sat(ton(F),P['sat'])
r=np.hypot(xx-cx,yy-cy);an=np.arctan2(yy-cy,xx-cx)
ray=(np.clip(np.cos(an*14+.35)*2.2,-1,1)*.5+.5)*np.clip(r/260,0,1)*np.exp(-(r/1050)**2);halo=np.exp(-(r/620)**2)
col=np.array(P['rayo'],np.float32);sup=np.clip(1.15-yy/1500,0,1)
F=F*(1-P['osc']*(1-np.exp(-(r/900)**2)))[...,None]
hal=np.array(P.get('hal',P['rayo']),np.float32);F=1-(1-np.clip(F,0,1))*(1-col*(P.get('kr',.34)*ray*sup)[...,None])*(1-hal*(P.get('kh',.42)*halo)[...,None])
F=sat(F,1.45)
# degradado de color arriba y abajo para enmarcar
ar=np.clip(1-yy/520,0,1)[...,None]**1.5*.5;F=F*(1-ar)+F*np.array(P['arr'],np.float32)*1.25*ar
ab=np.clip((yy-1180)/740,0,1)[...,None]**1.2*.72;F=F*(1-ab)+(F*.25+np.array(P['arr'],np.float32)*.16)*ab
# --- personajes
col=np.array(P.get('bor',P['rayo']),np.float32);C=A*np.array(P.get('crx',(1,1,1)),np.float32);v=np.clip((C[...,1]-np.maximum(C[...,0],C[...,2]))/.06,0,1)*np.clip((.42-C[...,1])/.3,0,1);C=C*(1+1.1*v[...,None])
C=C*1.10;l=L(C);C=C*((l+.3*(l-.5)*4*l*(1-l))/np.maximum(l,1e-3))**.9;C=sat(C,1.8,1.05)
di=D(m);dentro=np.exp(-(di/16)**2)*np.clip((1500-yy)/900,0,1)   # luz de canto por arriba
gy=-np.gradient(G(m.astype(np.float32),9),axis=0);dentro*=np.clip(-gy*60,0,1);C=C+col*(.55*dentro)[...,None]
# sombra proyectada, resplandor y borde claro alrededor
de=D(~m);sh=G(np.roll(np.roll(m,26,0),14,1).astype(np.float32),20)[...,None];F=F*(1-.55*sh)
gl=np.exp(-(de/60)**1.3)[...,None];F=1-(1-np.clip(F,0,1))*(1-col*.55*gl)
bo=np.clip(9.5-de,0,1)[...,None];F=F*(1-bo)+np.array([1,1,1],np.float32)*bo
I=F*(1-M)+C*M
br=np.clip(I-.78,0,1);I=I+.35*np.stack([G(br[...,k],22) for k in range(3)],-1)*(1-.7*M)
x=I.max(-1,keepdims=True);I=np.where(x>.92,I*((.92+.08*np.tanh((x-.92)/.25))/np.maximum(x,1e-3)),I)
I=I+.3*(I-np.stack([G(I[...,k],2) for k in range(3)],-1))
Image.fromarray((np.clip(I,0,1)*255+.5).astype(np.uint8)).save(out)
