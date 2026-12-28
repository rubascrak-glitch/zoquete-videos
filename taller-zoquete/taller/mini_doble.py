# Une las dos mitades. uso: mini_mitad.py carpeta salida.jpg "IZQ" "DER" [tam]
import sys,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D,o,a,b=sys.argv[1:5];z=int(sys.argv[5]) if len(sys.argv)>5 else 300;W,H=1920,1080
ab=lambda n:Image.open(f'{D}/{n}.png').convert('RGBA').resize((W,H),Image.LANCZOS)
Y,X=np.mgrid[0:H,0:W].astype(np.float32)
def color(im,sat,con,mul=(1,1,1)):
    im=im*np.array(mul);g=(im*np.array([.3,.55,.15])).sum(2,keepdims=True);s=im.max(2,keepdims=True)-im.min(2,keepdims=True);im=np.clip(g+(im-g)*(1+(sat-1)*(1.7-s)),0,1);return np.clip(im+(im*im*(3-2*im)-im)*con,0,1)
def mitad(l,c1,c2,sat,mf):
    f=np.asarray(ab(l+'f').convert('RGB').filter(ImageFilter.GaussianBlur(6))).astype(np.float32)/255;f=color(f,sat,.45,mf)
    g=(f*np.array([.3,.55,.15])).sum(2,keepdims=True)
    if l=='A':f=color(f*.96,1.7,.35);f=f*.86+.14*(np.array([.02,.42,.95])*(1-g)+np.array([.75,.97,1.])*g)
    else:g=np.clip((g-.08)*1.5,0,1);f=.22*f+.78*(np.array([.20,.0,.16])*(1-g)+np.array([1.,.10,.22])*g)
    an=np.arctan2(Y-560,X-960);ray=np.clip(np.sin(an*13)*5+.5,0,1)[...,None];d=np.hypot(X-960,Y-560)[...,None];lu=np.clip(1-d/1050,0,1)
    f=f*(1+(.22 if l=='A' else .45)*ray);f=1-(1-np.clip(f,0,1))*(1-(lu**1.7*(.34 if l=='A' else .75)+ray*(.05 if l=='A' else .12))*np.array(c2))
    k=np.asarray(ab(l+'c')).astype(np.float32)/255;A=k[...,3];M=Image.fromarray((A*255).astype(np.uint8))
    bo=np.asarray(M.filter(ImageFilter.GaussianBlur(9))).astype(np.float32)/255;bo=np.clip((bo-.06)*9,0,1)[...,None];ha=np.asarray(M.filter(ImageFilter.GaussianBlur(55))).astype(np.float32)[...,None]/255
    f=1-(1-f)*(1-ha*(.35 if l=='A' else .75)*np.array(c1));f=f*(1-bo)+bo
    v=k[...,:3];mx=v.max(2,keepdims=True);sa=(mx-v.min(2,keepdims=True))/np.maximum(mx,.02);bl=np.clip((mx-.55)/.2,0,1)*np.clip((.34-sa)/.14,0,1);c=color(v,sat+.25,.5);c=c+(np.clip(mx*1.22,0,1)*np.array([1,.985,1])-c)*bl*.8;return f*(1-A[...,None])+c*A[...,None]
L=mitad('A',(1,1,.7),(.7,1,1),1.5,(.9,1,1.12));R=mitad('B',(1,.35,.2),(1,.30,.12),1.45,(1,1,1))
pts=[(985,-20),(925,150),(1000,300),(930,470),(990,640),(925,800),(985,960),(935,1100)]
m=Image.new('L',(W*2,H*2),0);ImageDraw.Draw(m).polygon([(x*2,y*2) for x,y in pts]+[(W*2+9,2210),(W*2+9,-40)],fill=255);m=np.asarray(m.resize((W,H),Image.LANCZOS)).astype(np.float32)[...,None]/255
im=L*(1-m)+R*m
def raya(w,bl=0):
    q=Image.new('L',(W*2,H*2),0);ImageDraw.Draw(q).line([(x*2,y*2) for x,y in pts],fill=255,width=w*2,joint='curve');q=q.resize((W,H),Image.LANCZOS);return np.asarray(q.filter(ImageFilter.GaussianBlur(bl)) if bl else q).astype(np.float32)[...,None]/255
def tri(bl=0,gr=0):
    import random;R_=random.Random(8);q=Image.new('L',(W*2,H*2),0);d=ImageDraw.Draw(q)
    for x,y,t in((905,60,20),(1062,95,24),(880,205,15),(1075,235,17),(858,330,13),(1050,420,12),(868,690,15),(1060,735,18),(880,1010,20),(1050,1035,16)):
        a=R_.uniform(0,6.28);d.polygon([((x+(t+gr)*k*np.cos(a+b))*2,(y+(t+gr)*k*np.sin(a+b))*2) for b,k in((0,1.35),(2.3,.9),(4.1,.8))],fill=255)
    q=q.resize((W,H),Image.LANCZOS);return np.asarray(q.filter(ImageFilter.GaussianBlur(bl)) if bl else q).astype(np.float32)[...,None]/255
im=1-(1-im)*(1-np.clip(raya(60,38)*1.5,0,1)*np.array([1,.85,.25]));q=raya(34);im=im*(1-q)+q*np.array([1,.80,.05]);q=raya(17);im=im*(1-q)+q

im*=(1-.30*np.clip((np.hypot((X-960)/1050,(Y-540)/640)-.8)/.6,0,1)**1.5)[...,None]
im=Image.fromarray((np.clip(im,0,1)*255).astype(np.uint8)).filter(ImageFilter.UnsharpMask(2,60,2)).convert('RGBA')
def texto(t,cx,cy,z,c1,c2,gi):
    global im
    f=ImageFont.truetype('/home/user/zoquete/taller/fuentes/Bowlby.ttf',z);l=Image.new('RGBA',im.size,(0,0,0,0));d=ImageDraw.Draw(l);d.text((cx,cy),t,font=f,fill=(14,4,30,255),stroke_width=int(z*.105),stroke_fill=(14,4,30,255),anchor='mm')
    sh=Image.new('RGBA',im.size,(0,0,0,0));sh.paste((0,0,0,200),(8,20),l.split()[3]);sh=sh.filter(ImageFilter.GaussianBlur(14));m=Image.new('L',im.size,0);ImageDraw.Draw(m).text((cx,cy),t,font=f,fill=255,anchor='mm');k=np.clip((Y-(cy-z*.36))/(z*.72),0,1)[...,None]
    l=Image.alpha_composite(l,Image.fromarray(np.concatenate([np.array(c1)*(1-k)+np.array(c2)*k,np.asarray(m)[...,None]],2).astype(np.uint8),'RGBA'))
    for q in(sh,l):im=Image.alpha_composite(im,q.rotate(gi,Image.BICUBIC,center=(cx,cy)))
texto(a,285,215,z,(255,255,255),(225,240,255),5);texto(b,1652,190,int(z*.60),(255,246,40),(255,190,0),-5)
im.convert('RGB').save(o,quality=94,subsampling=0);print('ok')
