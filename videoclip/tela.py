"""Lona satinada sobre el coche: simulacion propia (PBD) contra un campo de distancias del coche."""
import sys,time; from lib import *; from scipy.ndimage import distance_transform_edt as edt, map_coordinates as mc, gaussian_filter
t0=time.time(); reset(); car(); bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); h=.03
gx=np.arange(-3.9,3.9,h); gy=np.arange(-4.6,4.6,h); gz=np.arange(-.15,1.8,h); H=np.zeros((len(gx),len(gy)))
for o in bpy.data.objects:
    if o.name.startswith(('Carroceria','Aleron','Deriva')):
        me=o.evaluated_get(dg).to_mesh(); a=np.empty(len(me.vertices)*3); me.vertices.foreach_get('co',a); a=a.reshape(-1,3)@np.array(o.matrix_world)[:3,:3].T+np.array(o.matrix_world)[:3,3]
        np.maximum.at(H,(((a[:,0]-gx[0])/h).round().astype(int),((a[:,1]-gy[0])/h).round().astype(int)),a[:,2])
from scipy.ndimage import grey_closing; H=grey_closing(H,5)
solid=(gz[None,None]<H[...,None]); D=gaussian_filter((edt(~solid)-edt(solid)).astype(np.float32)*h,.8); G=np.gradient(D,h)
s=lambda F,p: mc(F,((p-[gx[0],gy[0],gz[0]])/h).T,order=1,mode='nearest')
nx,ny=170,200; X=np.linspace(-3.0,3.0,nx); Y=np.linspace(-3.5,3.5,ny); rng=np.random.default_rng(3)
p=np.stack(np.meshgrid(X,Y,indexing='ij'),-1).reshape(nx,ny,3-1); p=np.concatenate([p,np.full((nx,ny,1),1.42)],-1); p[...,2]+=gaussian_filter(rng.normal(size=(nx,ny)),5)*.6; p[...,:2]*=1.0
v=np.zeros_like(p); l=X[1]-X[0]; m=Y[1]-Y[0]; dg_=math.hypot(l,m); dt=1/60
def con(a,b,L,k):
    d=b-a; n=np.linalg.norm(d,axis=-1,keepdims=True); c=k*.5*(n-L)/np.maximum(n,1e-6)*d; a+=c; b-=c
for it in range(230):
    v[...,2]-=9.8*dt; v*=.985; q=p+v*dt
    for _ in range(14):
        for o in(0,1):
            con(q[o:nx-1:2],q[o+1:nx:2],l,1) if (nx-o)%2==0 else con(q[o:nx-1:2],q[o+1:nx:2],l,1)
            con(q[:,o:ny-1:2],q[:,o+1:ny:2],m,1)
        for o in(0,1):
            con(q[o:nx-1:2,:-1],q[o+1:nx:2,1:],dg_,.35); con(q[o:nx-1:2,1:],q[o+1:nx:2,:-1],dg_,.35)
        for o in(0,1,2,3):
            A=q[o:nx-2:4]; B=q[o+2:nx:4]; k=min(len(A),len(B)); con(A[:k],B[:k],2*l,.10)
            A=q[:,o:ny-2:4]; B=q[:,o+2:ny:4]; k=min(A.shape[1],B.shape[1]); con(A[:,:k],B[:,:k],2*m,.10)
    f=q.reshape(-1,3); d=s(D,f)-.03; i=np.where(d<0)[0]
    if len(i):
        g=np.stack([s(c,f[i]) for c in G],-1); g/=np.maximum(np.linalg.norm(g,axis=-1,keepdims=True),1e-4); f[i]-=g*d[i,None]; r=p.reshape(-1,3); tv=f[i]-r[i]; f[i]-=tv*.55
        f[i]-=g*np.minimum(s(D,f[i])-.03,0)[:,None]
    z=f[:,2]<.012; f[z,2]=.012+.004*rng.random(z.sum()); f[z,:2]=.3*f[z,:2]+.7*p.reshape(-1,3)[z,:2]
    v=np.clip((q-p)/dt,-6,6); p=q
F=[(i*ny+j,(i+1)*ny+j,(i+1)*ny+j+1,i*ny+j+1) for i in range(nx-1) for j in range(ny-1)]
print('lona',p.reshape(-1,3).min(0),p.reshape(-1,3).max(0),round(time.time()-t0)); np.savez(sys.argv[1],v=p.reshape(-1,3),f=np.array(F))
