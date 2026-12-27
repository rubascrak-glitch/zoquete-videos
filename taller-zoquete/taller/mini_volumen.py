# Une las capas de una miniatura dando volumen suave de muñeco. uso: mini_volumen.py carpeta_capas n_capas salida.jpg
import sys,numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as G,binary_dilation,distance_transform_edt as D,shift
d,n,out=sys.argv[1],int(sys.argv[2]),sys.argv[3]
L=lambda t:np.asarray(Image.open(f'{d}/f_{t}.png').convert('RGB')).astype(np.float32)/255
def capa(i):
    k,w=L(2*i+2),L(2*i+3);a=np.clip(1-(w-k).mean(2),0,1);a[:26,:26]=0;return np.where(a[...,None]>.004,k/np.maximum(a,.004)[...,None],0).clip(0,1),a
H,W=1080,1920;Y,X=np.mgrid[0:H,0:W].astype(np.float32);rng=np.random.default_rng(4)
veta=G(rng.standard_normal((H,W)).astype(np.float32),(26,1.5));veta/=veta.std();poro=G(rng.standard_normal((H,W)).astype(np.float32),.8);poro/=poro.std()
def luz(c,a,foco=1.0):
    linea=np.clip((c.sum(2)-.42)/.35,0,1)*a                     # 0 en el trazo negro
    sil=(a>.5);dist=D(sil)
    hs=np.sqrt(np.clip(1-(1-np.clip(dist/85,0,1))**2,0,1))*60       # canto redondo de la silueta
    hs=G(hs,7);hd=G(linea,13)*20+G(linea,5)*4                       # cada pieza, un poco hinchada
    gy,gx=np.gradient(hs*.85+hd*.55);nz=1/np.sqrt(gx**2+gy**2+1);nx,ny=-gx*nz,-gy*nz
    l=np.array([-.46,-.62,.64]);l/=np.linalg.norm(l);dif=nx*l[0]+ny*l[1]+nz*l[2]-l[2]
    f=np.clip(dif,-.6,.6);ylo=((Y-Y[sil].min())/max(1,np.ptp(Y[sil])))
    k=1.06+np.where(f>0,f*.42,f*.62)-.16*np.clip(ylo-.45,0,1)
    s=c**(1+np.clip(1-k,0,1)[...,None]*np.array([.35,.75,.9]))*k[...,None]        # sombras calidas, no grises
    sat=c.max(2)-c.min(2);madera=np.clip(sat*3,0,1)*linea;s*=1+(veta*.022+poro*.012)[...,None]*madera[...,None]
    h=np.array([-.36,-.5,1.]);h/=np.linalg.norm(h);sp=np.clip(nx*h[0]+ny*h[1]+nz*h[2],0,1)**26*np.clip(np.hypot(gx,gy)*2.2,0,1)
    s+=(G(sp,2.5)*.32*linea)[...,None]*np.array([1,.97,.88])
    r=np.clip(nx*.75-ny*.25,0,1)**2*np.clip(1-dist/40,0,1);s+=(G(r,3)*.55*linea)[...,None]*np.array([1,.82,.5])  # contraluz del sol
    return s
im=L(1);gris=im.mean(2,keepdims=True);im=(gris+(im-gris)*1.75)*np.array([.86,.95,1.02]);im=np.stack([G(im[...,i],7) for i in range(3)],2)*1.1
r=np.hypot(X-960,(Y-560)*1.2);im+=(np.exp(-(r/620)**2)*.2)[...,None]*np.array([1,.97,.8])
rs=np.hypot(X-60,Y-70);im+=(np.exp(-(rs/60)**2)+.42*np.exp(-(rs/210)**2))[...,None]*np.array([1,.86,.5])
for i in range(n):
    c,a=capa(i);b=np.clip(G(D(a<=.5)*-1.,0)+9,0,1)                    # borde negro por fuera
    so=np.clip(shift(G(np.maximum(b,a),20),(16,12),order=1),0,1)*.6;im=im*(1-so[...,None]*np.array([.9,.95,.8]))
    im=im*(1-b[...,None])+np.array([.05,.02,.02])*b[...,None];s=luz(c,a)
    if i<4:s=s*(.93 if i>1 else .87)
    im=im*(1-a[...,None])+s*a[...,None]
    if i==n-2:                                                                   # resplandor detras del protagonista
        im=im+(np.exp(-(np.hypot(X-955,(Y-560)*.95)/560)**2)*.16)[...,None]*np.array([1,.95,.7])
v=1-.2*np.clip((np.hypot((X-960)/960,(Y-540)/540)-.75)/.7,0,1)**1.5
im=np.clip(im*v[...,None],0,1);g=im.mean(2,keepdims=True);im=np.clip(g+(im-g)*1.12,0,1);im=np.clip((im-.5)*1.05+.51,0,1)
c,a=capa(n);im=im*(1-a[...,None])+c*a[...,None]
Image.fromarray((im*255+.5).astype(np.uint8)).save(out,quality=93,subsampling=0);print('ok')
