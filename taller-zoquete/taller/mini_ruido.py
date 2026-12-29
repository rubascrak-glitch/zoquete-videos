# Miniatura «prohibido hacer ruido». uso: mini_ruido.py carpeta salida.jpg "SHHH..." tam [cx cy giro]
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D,o,t=sys.argv[1:4];z=int(sys.argv[4]);cx,cy,gi=[float(x) for x in sys.argv[5:8]] if len(sys.argv)>7 else (500,170,5);W,H=1920,1080
ab=lambda n:Image.open(f'{D}/{n}.png').convert('RGBA').resize((W,H),Image.LANCZOS)
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def color(im,sat,con,mul=(1,1,1)):
    im=im*np.array(mul);g=(im*np.array([.3,.55,.15])).sum(2,keepdims=True);s=im.max(2,keepdims=True)-im.min(2,keepdims=True);im=np.clip(g+(im-g)*(1+(sat-1)*(1.7-s)),0,1);return np.clip(im+(im*im*(3-2*im)-im)*con,0,1)
f=np.asarray(ab('Bf').convert('RGB').filter(ImageFilter.GaussianBlur(5))).astype(np.float32)/255;f=color(f,1.45,.45);g=np.clip(((f*np.array([.3,.55,.15])).sum(2,keepdims=True)-.06)*1.5,0,1)
xx=np.clip((X-620)/520,0,1)[...,None];xx=xx*xx*(3-2*xx);f=.25*f+.75*(xx*(np.array([.18,.0,.20])*(1-g)+np.array([.92,.03,.30])*g)+(1-xx)*(np.array([.02,.06,.34])*(1-g)+np.array([.10,.72,1.])*g));mx,my=1330,420
an=np.arctan2(Y-my,X-mx);ray=np.clip(np.sin(an*13)*5+.5,0,1)[...,None];d=np.hypot(X-mx,Y-my)[...,None];lu=np.clip(1-d/1150,0,1)
f=f*(.8+.6*ray);im=1-(1-np.clip(f,0,1))*(1-(lu**1.8*.8+ray*.05)*np.array([1,.16,.10]));hh=np.clip(1-d/620,0,1)**1.3;im=1-(1-np.clip(im,0,1))*(1-hh**1.6*np.array([1,.62,.02]))
d2=np.hypot(X-520,Y-560)[...,None];an2=np.arctan2(Y-560,X-520);r2=np.clip(np.sin(an2*13)*5+.5,0,1)[...,None]*(1-xx);im=1-(1-np.clip(im,0,1))*(1-np.clip(1-d2/800,0,1)**1.4*(.65+.35*r2)*(1-xx)*np.array([.02,.62,1.]))
def capa(n,esc,px,py,c1,sat,som=0,bla=1,mul=(1,1,1)):
    global im
    q=ab(n);w2,h2=int(W*esc),int(H*esc);q=q.resize((w2,h2),Image.LANCZOS);l=Image.new('RGBA',(W,H),(0,0,0,0));l.paste(q,(int(px-w2/2),int(py-h2)));k=np.asarray(l).astype(np.float32)/255;A=k[...,3];M=Image.fromarray((A*255).astype(np.uint8))
    if som:s=np.asarray(M.transform(M.size,Image.AFFINE,(1,0,-som,0,1,-som*.4)).filter(ImageFilter.GaussianBlur(26))).astype(np.float32)[...,None]/255;im=im*(1-.62*s)
    ha=np.asarray(M.filter(ImageFilter.GaussianBlur(50))).astype(np.float32)[...,None]/255;im=1-(1-im)*(1-ha*.6*np.array(c1))
    bo=np.asarray(M.filter(ImageFilter.GaussianBlur(9))).astype(np.float32)/255;bo=np.clip((bo-.06)*9,0,1)[...,None]*bla;im=im*(1-bo)+bo
    v=k[...,:3];m=v.max(2,keepdims=True);sa=(m-v.min(2,keepdims=True))/np.maximum(m,.02);bl=np.clip((m-.55)/.2,0,1)*np.clip((.34-sa)/.14,0,1);c=color(v,sat,.5,mul);c=c+(np.clip(m*1.22,0,1)*np.array([1,.985,1])-c)*bl*.8;im=im*(1-A[...,None])+c*A[...,None]
capa('Bc',1.27,1330,1225,(1,.55,.1),1.95,som=0)
capa('Ac',1.0,505,1118,(.3,.9,1),1.95,som=70)
im=np.clip(im+(im*im*(3-2*im)-im)*.25,0,1);im*=(1-.36*np.clip((np.hypot((X-960)/1050,(Y-540)/640)-.8)/.6,0,1)**1.5)[...,None]
im=Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2,60,2)).convert('RGBA')
def texto(t,cx,cy,z,c1,c2,gi):
    global im
    f=ImageFont.truetype('/home/user/zoquete/taller/fuentes/Bowlby.ttf',z);l=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(l);d.text((cx,cy),t,font=f,fill=(14,4,30,255),stroke_width=int(z*.105),stroke_fill=(14,4,30,255),anchor='mm')
    sh=Image.new('RGBA',im.size,(0,0,0,0));sh.paste((0,0,0,200),(8,20),l.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(14));m=Image.new('L',im.size,0);ImageDraw.Draw(m).text((cx,cy),t,font=f,fill=255,anchor='mm');k=np.clip((Y-(cy-z*.36))/(z*.72),0,1)[...,None]
    l=Image.alpha_composite(l,Image.fromarray(np.concatenate([np.array(c1)*(1-k)+np.array(c2)*k,np.asarray(m)[...,None]],2).astype(np.uint8),'RGBA'))
    for q in(sh,l):im=Image.alpha_composite(im,q.rotate(gi,Image.BICUBIC,center=(cx,cy)))
texto(t,cx,cy,z,(255,246,40),(255,180,0),gi)
im.convert('RGB').save(o,quality=94,subsampling=0);print('ok')
