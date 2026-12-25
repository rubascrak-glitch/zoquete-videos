"""Agua de verdad para el barreño: partículas (position based fluids) + superficie. Al pararse el barreño, el agua conserva su velocidad.
python agua_barreno.py S separación fotogramas velocidad -> S/agua/NNN.npz (origen: centro del barreño)"""
import sys,os,time,numpy as np;from numba import njit,prange,set_num_threads;from scipy.ndimage import gaussian_filter;from skimage.measure import marching_cubes
S,DX,NF,V0=sys.argv[1],float(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]);D=S+'/agua';os.makedirs(D,exist_ok=True);set_num_threads(3)
H=DX*2.2;SUB=10;DT=1/24/SUB;LO=np.array([-.6,-1.1,-.02]);N=np.array([int(3.6/H)+3,int(2.2/H)+3,int(1.2/H)+3]);W0=315/(64*np.pi*H**9);G0=-45/(np.pi*H**6)
@njit
def pared(z):return .258+(.334-.258)*(z-.022)/.221
@njit(parallel=True)
def celdas(x,LO,N,H):
    n=len(x);c=np.empty(n,np.int64)
    for i in prange(n):
        a=min(max(int((x[i,0]-LO[0])/H),1),N[0]-2);b=min(max(int((x[i,1]-LO[1])/H),1),N[1]-2);d=min(max(int((x[i,2]-LO[2])/H),1),N[2]-2);c[i]=(a*N[1]+b)*N[2]+d
    return c
@njit(parallel=True)
def choca(x,den,DX):
    for i in prange(len(x)):
        r=np.sqrt(x[i,0]**2+x[i,1]**2)+1e-9;z=x[i,2]
        if z>.243:den[i]=1 if r<.334 else 0
        elif den[i]:
            if z<.024+DX*.5:z=x[i,2]=.024+DX*.5
            m=pared(z)-DX*.5
            if r>m:x[i,0]*=m/r;x[i,1]*=m/r
        else:
            m=pared(max(z,.0))+.012+DX*.5
            if r<m:x[i,0]*=m/r;x[i,1]*=m/r
        if x[i,2]<DX*.4:x[i,2]=DX*.4
@njit(parallel=True)
def vecinos(x,c,ini,N,H,M):
    n=len(x);v=np.empty((n,M),np.int32);k=np.zeros(n,np.int32);H2=H*H*1.1
    for i in prange(n):
        q=0
        for a in(-1,0,1):
            for b in(-1,0,1):
                j0=c[i]+(a*N[1]+b)*N[2]-1
                for j in range(ini[j0],ini[j0+3]):
                    if j!=i and q<M:
                        d=(x[i,0]-x[j,0])**2+(x[i,1]-x[j,1])**2+(x[i,2]-x[j,2])**2
                        if d<H2:v[i,q]=j;q+=1
        k[i]=q
    return v,k
@njit(parallel=True)
def densidad(x,v,k,H,W0):
    r=np.empty(len(x))
    for i in prange(len(x)):
        s=H**6
        for q in range(k[i]):
            j=v[i,q];d=(x[i,0]-x[j,0])**2+(x[i,1]-x[j,1])**2+(x[i,2]-x[j,2])**2
            if d<H*H:s+=(H*H-d)**3
        r[i]=s*W0
    return r
@njit(parallel=True)
def paso(x,v,k,H,W0,G0,r0,eps):
    n=len(x);la=np.empty(n);dx=np.zeros_like(x)
    for i in prange(n):
        s=H**6;g=0.;gx=gy=gz=0.
        for q in range(k[i]):
            j=v[i,q];a=x[i,0]-x[j,0];b=x[i,1]-x[j,1];c=x[i,2]-x[j,2];d=a*a+b*b+c*c
            if d<H*H:
                s+=(H*H-d)**3;d=np.sqrt(d)+1e-9;w=G0*(H-d)**2/d/r0;gx+=w*a;gy+=w*b;gz+=w*c;g+=w*w*d*d
        C=max(s*W0/r0-1,0.);la[i]=-C/(g+gx*gx+gy*gy+gz*gz+eps)
    for i in prange(n):
        sx=sy=sz=0.
        for q in range(k[i]):
            j=v[i,q];a=x[i,0]-x[j,0];b=x[i,1]-x[j,1];c=x[i,2]-x[j,2];d=np.sqrt(a*a+b*b+c*c)+1e-9
            if d<H:w=(la[i]+la[j])*G0*(H-d)**2/d/r0;sx+=w*a;sy+=w*b;sz+=w*c
        dx[i,0]=sx;dx[i,1]=sy;dx[i,2]=sz
    return dx
@njit(parallel=True)
def visco(x,u,v,k,H,c):
    o=u.copy()
    for i in prange(len(x)):
        a0=a1=a2=s=0.
        for q in range(k[i]):
            j=v[i,q];d=(x[i,0]-x[j,0])**2+(x[i,1]-x[j,1])**2+(x[i,2]-x[j,2])**2
            if d<H*H:w=(1-d/H/H)**3;s+=w;a0+=w*(u[j,0]-u[i,0]);a1+=w*(u[j,1]-u[i,1]);a2+=w*(u[j,2]-u[i,2])
        if s>0:o[i,0]+=c*a0/s;o[i,1]+=c*a1/s;o[i,2]+=c*a2/s
    return o
g=np.arange(-.33,.33,DX);X,Y,Z=np.meshgrid(g,g,np.arange(.03+DX*.5,.185,DX),indexing='ij');x=np.column_stack([X.ravel(),Y.ravel(),Z.ravel()]);x=x[np.hypot(x[:,0],x[:,1])<pared(x[:,2])-DX*.6];x+=np.random.default_rng(1).normal(0,DX*.03,x.shape);u=np.zeros_like(x);den=np.ones(len(x),np.int64)
e=np.arange(-3,4)*DX;a,b,c=np.meshgrid(e,e,e);d=a*a+b*b+c*c;r0=W0*((H*H-d[d<H*H])**3).sum()
def orden():
    global x,u,den
    c=celdas(x,LO,N,H);o=np.argsort(c,kind='stable');x,u,den=x[o],u[o],den[o];c=c[o];ini=np.searchsorted(c,np.arange(N.prod()+4));return c,ini
def sub():
    global x,u
    x0=x.copy();u[:,2]-=9.81*DT;x=x+u*DT;choca(x,den,DX)
    # se reordena junto con la posición previa
    c=celdas(x,LO,N,H);o=np.argsort(c,kind='stable');globals().update(den=den[o]);x,x0=x[o],x0[o];c=c[o];ini=np.searchsorted(c,np.arange(N.prod()+4));v,k=vecinos(x,c,ini,N,H,64)
    for _ in range(4):
        m=paso(x,v,k,H,W0,G0,r0,30/(H*H)*.02);np.clip(m,-DX*.25,DX*.25,out=m);x+=m;choca(x,den,DX)
    u=(x-x0)/DT;u=visco(x,u,v,k,H,.03);s=x[:,2]<DX*.9;u[s,:2]*=.955
t=time.time()
for _ in range(80):sub();u*=.97
print('partículas',len(x),'nivel',round(float(np.percentile(x[:,2],99)),3),round(time.time()-t,1),'s',flush=True)
u[:]=0;u+=np.array([V0,.04,.0])
CE=DX*.62;L=np.array([-.45,-1.0,-.02]);M=(np.array([3.2,2.0,.95])/CE).astype(int)
def malla():
    q=(x-L)/CE;ok=((q>2)&(q<M-3)).all(1);q=q[ok];i=np.floor(q).astype(int);f=q-i;V=np.zeros(M.prod(),np.float32)
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):V+=np.bincount(((i[:,0]+a)*M[1]+i[:,1]+b)*M[2]+i[:,2]+c,np.abs(1-a-f[:,0])*np.abs(1-b-f[:,1])*np.abs(1-c-f[:,2]),M.prod()).astype(np.float32)
    V=gaussian_filter(V.reshape(M),1.45)
    # película de agua en el suelo: une las gotas caídas en charcos
    s=(q[:,2]*CE+L[2]<DX*1.3)&(den[ok]==0);P2=np.zeros(M[0]*M[1],np.float32)
    if s.any():P2=np.bincount(i[s,0]*M[1]+i[s,1],minlength=M[0]*M[1]).astype(np.float32)
    P2=gaussian_filter(P2.reshape(M[0],M[1]),4.2)*1.9;kf=int(-L[2]/CE)
    for kk in(kf-1,kf,kf+1):V[:,:,kk]=np.maximum(V[:,:,kk],np.minimum(P2,.16))
    v,f,_,_=marching_cubes(V,.075);v=v*CE+L
    # alisado de la malla
    E=np.concatenate([f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]]);n=np.bincount(E.ravel(),minlength=len(v))
    for _ in range(4):
        w=np.column_stack([np.bincount(E[:,0],v[E[:,1],k],len(v))+np.bincount(E[:,1],v[E[:,0],k],len(v)) for k in range(3)])/np.maximum(n,1)[:,None];v=v*.45+w*.55
    v[:,2]=np.maximum(v[:,2],.0012);return v,f
for k in range(NF):
    v,f=malla();np.savez_compressed(f'{D}/{k:03d}.npz',v=v.astype(np.float32),f=f.astype(np.int32))
    if k%10==0:print(k,len(v),'fuera',int((den==0).sum()),'xmax',round(float(x[:,0].max()),2),'zmax',round(float(x[:,2].max()),2),round(time.time()-t),'s',flush=True)
    for _ in range(SUB):sub()
