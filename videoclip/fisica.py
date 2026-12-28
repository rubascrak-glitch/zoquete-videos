"""Fisica secundaria: cadenas (cuerda PBD con colision contra el pecho), colgante y pelo (muelles por mechon)."""
from lib import *; from scipy.ndimage import map_coordinates as mc
class Fisica:
    def __init__(s,arm,ruta,n,viento=0):
        s.d=d=dict(np.load(ruta)); sc=bpy.context.scene; s.obj={}; F={}
        nom={o.name.split('.0')[0]:o for o in bpy.data.objects}
        MP=[];MH=[]
        for fr in range(n+1):
            sc.frame_set(fr); W=arm.evaluated_get(bpy.context.evaluated_depsgraph_get())
            for L,b in((MP,'pecho'),(MH,'cabeza')): q=W.pose.bones[b]; L.append(np.array(W.matrix_world@q.matrix@q.bone.matrix_local.inverted()))
        s.esc=np.linalg.norm(MP[0][:3,0]); s.G=np.gradient(d['D'],.008); s.sal={}
        cad=[k[:-2] for k in d if k.endswith('|P')]; col=[str(c) for c in d['colg']]
        for k in cad:
            P0=d[k+'|P']; key=(len(P0),round(float(P0[0,0]),4),round(float(P0[len(P0)//2,2]),4)); p2=len(P0)==len(d['colgP'])
            if key not in F: F[key]=s.cuerda(np.vstack([P0,d['colgL']+[0,-.0,-.030]]) if p2 else P0,MP,p2)
            R=F[key]; T0=np.gradient(P0,axis=0); s.sal[k]=[s.piel(P0,d[k+'|B'],r[:len(P0)]) for r in R]
            if p2: s.cR=R; s.cP=P0
        s.col=col; s.cad=cad; s.pelo(MH,viento)
    def sdf(s,p):
        c=((p-s.d['O'])/.008).T; f=lambda a: mc(a,c,order=1,mode='nearest'); g=np.stack([f(q) for q in s.G],-1); return f(s.d['D']),g/np.maximum(np.linalg.norm(g,axis=1,keepdims=True),1e-5)
    def cuerda(s,P0,MP,colg):
        k=len(P0)-(1 if colg else 0); L=np.linalg.norm(np.diff(P0[:k],axis=0),axis=1)*s.esc; m=k//2; Lc=np.linalg.norm(P0[-1]-P0[m])*s.esc if colg else 0; ap=lambda M,p: p@M[:3,:3].T+M[:3,3]; d0=np.minimum(s.sdf(P0)[0],.012); x=ap(MP[0],P0); v=np.zeros_like(x); out=[]; sub=10; dt=1/24/sub; fin=[0,1,k-2,k-1]
        def paso(M):
            nonlocal x,v
            iM=np.linalg.inv(M); v[:,2]-=9.8*dt; v*=.990; q=x+v*dt; q[fin]=ap(M,P0[fin])
            for _ in range(14):
                for a in(0,1):
                    i=np.arange(a,k-1,2); e=q[i+1]-q[i]; n=np.linalg.norm(e,axis=1); c=((n-L[i])/np.maximum(n,1e-6)*.5)[:,None]*e; q[i]+=c; q[i+1]-=c
                if colg: e=q[-1]-q[m]; n=np.linalg.norm(e); c=(n-Lc)/max(n,1e-6)*e; q[m]+=.35*c; q[-1]-=.65*c
                q[fin]=ap(M,P0[fin])
            r=ap(iM,q); d,g=s.sdf(r); h=d<d0
            if h.any(): r[h]+=(d0[h]-d[h])[:,None]*g[h]; w=ap(M,r); q[h]=w[h]-.12*(w[h]-x[h])*0
            v=(q-x)/dt; v[h]*=.97; sp=np.linalg.norm(v,axis=1,keepdims=True); v*=np.minimum(1,4/np.maximum(sp,1e-6)); x=q
        for _ in range(200): paso(MP[0])
        for fr,M in enumerate(MP):
            A=MP[max(fr-1,0)]
            for u in range(sub): paso(A+(M-A)*(u+1)/sub)
            out.append(ap(np.linalg.inv(M),x))
        return out
    def marcos(s,P):
        t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1,keepdims=True); n=s.sdf(P)[1]; b=np.cross(t,n); b/=np.maximum(np.linalg.norm(b,axis=1,keepdims=True),1e-5); return np.stack([t,b,np.cross(b,t)],1)
    def piel(s,P0,B0,P): return (P,np.einsum('nji,njk->nik',s.marcos(P0),s.marcos(P)))
    def pelo(s,MH,viento):
        p=s.d['pelo'].reshape(-1,14,3); i=s.d['pelo_id']; n=i.max()+1; s.P0=p; s.pi=i; tip=np.stack([p[i==j][:,-1].mean(0) for j in range(n)]); rn=np.random.default_rng(2); w=2*math.pi*rn.uniform(2.6,4.6,n)[:,None]; z=.16; x=np.zeros((n,3)); v=x*0; dr=tip-s.d['HO']; dr/=np.linalg.norm(dr,axis=1,keepdims=True); s.po=[]
        W=np.stack([tip@M[:3,:3].T+M[:3,3] for M in MH]); vel=np.gradient(W,1/24,axis=0) if len(W)>1 else W*0; ac=np.gradient(vel,1/24,axis=0) if len(W)>1 else W*0; ph=rn.uniform(0,6.28,n); sub=8; dt=1/24/sub
        for fr,M in enumerate(MH):
            R=M[:3,:3]/s.esc
            for u in range(sub):
                t=(fr+u/sub)/24; a=-np.clip(ac[fr],-30,30)@R*.85; g=np.array((0,0,-9.8))@R-np.array((0,0,-9.8)); a=a+g
                if viento: a=a+np.stack([viento*.35*np.sin(t*23+ph),viento*(1+.55*np.sin(t*31+ph)+.3*np.sin(t*57+2*ph)),viento*.45*np.sin(t*27+1.7*ph)],1)
                v+=(a-w*w*x-2*z*w*v)*dt; x+=v*dt
            y=x.copy(); q=(y*dr).sum(1,keepdims=True); y-=np.minimum(q,0)*dr*.9; l=np.linalg.norm(y,axis=1,keepdims=True); y*=np.minimum(1,.055/np.maximum(l,1e-6)); s.po.append(y)
        s.w=(np.linspace(0,1,14)**1.8)[None,:,None]
    def aplica(s,fr):
        for k in s.cad:
            o=bpy.data.objects[k]; P,R=s.sal[k][fr]; I=s.d[k+'|I']
            if k not in s.obj: a=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',a); s.obj[k]=a.reshape(-1,3)-s.d[k+'|P'][I]
            o.data.vertices.foreach_set('co',(np.einsum('ni,nij->nj',s.obj[k],R[I])+P[I]).astype(np.float32).ravel()); o.data.update()
        r=s.cR[fr]; m=(len(r)-1)//2; r0=np.vstack([s.cP,s.d['colgL']+[0,0,-.030]]); a=Vector(r0[-1]-r0[m]); b=Vector(r[-1]-r[m]); Q=np.array(a.rotation_difference(b).to_matrix())
        for k in s.col:
            o=bpy.data.objects[k]
            if k not in s.obj: q=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',q); s.obj[k]=q.reshape(-1,3)-r0[m]
            o.data.vertices.foreach_set('co',(s.obj[k]@Q.T+r[m]).astype(np.float32).ravel()); o.data.update()
        h=next(o for o in bpy.data.objects if o.type=='CURVES'); h.data.attributes['position'].data.foreach_set('vector',(s.P0+s.po[fr][s.pi][:,None]*s.w).astype(np.float32).ravel()); h.data.update_tag()
