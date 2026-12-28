"""Pasa la captura de movimiento al esqueleto de la mascota (retargeting) con suavizado y anticolision."""
import numpy as np,math,glob
from scipy.ndimage import gaussian_filter1d as gf
def carga(S):
    P=sorted(glob.glob(S+'/mc_*.npz'),key=lambda f:np.load(f)['t'][0]); Q=[np.load(f) for f in P]; return {k:np.concatenate([q[k] for q in Q]) for k in('t','w','v','i','h')}
def tramos(M,cortes,minimo=26):
    out=[]; t=M['t']; C=np.r_[0,cortes,t[-1]+1]
    for a,b in zip(C[:-1],C[1:]):
        k=np.where((t>=a+.03)&(t<b-.03))[0]
        if len(k)<minimo: continue
        ok=np.isfinite(M['w'][k,0,0]); 
        if ok.mean()<.95: continue
        br=np.nanmean(M['v'][k][:,[11,12,13,14,15,16]]); e=np.linalg.norm(M['i'][k,11]-M['i'][k,12],axis=1); act=np.nanmean(np.linalg.norm(np.diff(M['w'][k][:,[15,16]],axis=0),axis=2))*24; out.append((round(a,2),len(k),round(float(br),2),round(float(np.nanmean(e)),2),round(float(act),2),round(float(np.isfinite(M['h'][k][:,:,0,0]).mean()),2)))
    return out
nz=lambda v: v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-6)
def entre(a,b):
    a,b=nz(a),nz(b); v=np.cross(a,b); c=float(a@b)
    if c<-.9999: return np.diag([1,-1,-1.])
    K=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]]); return np.eye(3)+K+K@K/(1+c)
def potencia(R,k):
    c=np.clip((np.trace(R)-1)/2,-1,1); a=math.acos(c)
    if a<1e-5: return np.eye(3)
    x=np.array([R[2,1]-R[1,2],R[0,2]-R[2,0],R[1,0]-R[0,1]])/(2*math.sin(a)); x=nz(x); a*=k; K=np.array([[0,-x[2],x[1]],[x[2],0,-x[0]],[-x[1],x[0],0]]); return np.eye(3)+math.sin(a)*K+(1-math.cos(a))*K@K
marco=lambda x,u: (lambda X,Z:np.stack([X,np.cross(Z,X),Z],1))(nz(x),nz(u-(u@nz(x))*nz(x)))
def retarget(M,t0,n,BN,HO,mezcla=1.0):
    """Devuelve por fotograma: hueso -> matriz 3x3 local (ejes del personaje) y angulos de dedos."""
    t=M['t']; T=t0+np.arange(n+1)/24; W=M['w']; ok=np.isfinite(W[:,0,0])&(t>t0-.02)&(t<t0+n/24+.06); sig=1.3
    L=np.stack([[gf(np.interp(T,t[ok],W[ok,j,c]),sig,mode='nearest') for c in range(3)] for j in range(33)]).transpose(2,0,1); L=np.stack([L[...,0],L[...,2],-L[...,1]],-1)
    F={}
    for q,s_ in((1,'L'),(0,'R')):                    # etiqueta de MediaPipe en espejo
        h=M['h'][:,q]; o=np.isfinite(h[:,0,0])&(t>t0-.02)&(t<t0+n/24+.06)
        if o.sum()<6: F[s_]=None; continue
        A=[]
        for f in range(4):
            a,b,c,d=5+4*f,6+4*f,7+4*f,8+4*f; g=lambda u,v: np.degrees(np.arccos(np.clip((nz(u)*nz(v)).sum(-1),-1,1))); A.append((g(h[o,a]-h[o,0],h[o,b]-h[o,a])+g(h[o,b]-h[o,a],h[o,c]-h[o,b]))/1.95)
        pu=g(h[o,2]-h[o,1],h[o,4]-h[o,3]); A+= [np.clip(24-np.mean(A,0)*.3,0,7),pu-10]; F[s_]=np.stack([gf(np.interp(T,t[o],a),1.6,mode='nearest') for a in A],1)
    B={k:(np.array(a),np.array(b)) for k,(a,b,_) in BN.items()}; d=lambda k: nz(B[k][1]-B[k][0]); out=[]
    TR=np.stack([marco(f[11]-f[12],(f[11]+f[12])/2-(f[23]+f[24])/2) for f in L]); my=np.arctan2(np.mean(TR[:,1,0]),np.mean(TR[:,0,0])); cy,sy=math.cos(-my*.65),math.sin(-my*.65); Y0=np.array([[cy,-sy,0],[sy,cy,0],[0,0,1]])
    cab0=np.stack([marco(f[7]-f[8],np.cross(f[7]-f[8],(f[7]+f[8])/2-f[0])*1.0) for f in L])
    m0=cab0.mean(0); U,_,Vt=np.linalg.svd(m0); m0=U@np.diag([1,1,np.linalg.det(U@Vt)])@Vt
    for k,f in enumerate(L):
        Tt=potencia(Y0@TR[k],.85*mezcla); ca=potencia(Tt,.30); co=potencia(Tt,.62); o={'cadera':ca,'columna':ca.T@co,'pecho':co.T@Tt}; Hd=potencia(cab0[k]@m0.T,.9)@potencia(Tt,.35); nk=potencia(Tt.T@Hd,.35); o['cuello']=nk; Dn=Tt@nk; o['cabeza']=Dn.T@Hd
        for s_,(a,b,c,i_,p_) in {'L':(11,13,15,19,17),'R':(12,14,16,20,18)}.items():
            ut=Y0@nz(f[b]-f[a]); ft=Y0@nz(f[c]-f[b]); sh=Tt@(B['brazo'+s_][0]-B['pecho'][0])+B['pecho'][0]; l1=np.linalg.norm(B['brazo'+s_][1]-B['brazo'+s_][0]); l2=np.linalg.norm(B['antebrazo'+s_][1]-B['antebrazo'+s_][0]); s=1 if s_=='L' else -1
            if ut[0]*s<.10: ut[0]=.10*s; ut=nz(ut)
            el=sh+ut*l1; wr=el+ft*l2; ma=wr+ft*.10
            if ma[2]>1.40: ma[2]=1.40+(ma[2]-1.40)*.25; ma[1]=min(ma[1],-.33); ft=nz(ma-el); ma=el+ft*(l2+.10)   # gestos a la altura de la cara: mas bajos y adelantados
            for _ in range(6):                       # la mano no atraviesa ni la cabeza ni el pecho
                q=(ma-HO)/np.array([.285,.265,.260]); r=np.linalg.norm(q)
                if r<1: ma=HO+q/max(r,.05)*np.array([.285,.265,.260])+np.array([0,-.012,0])
                if abs(ma[0])<.20 and .92<ma[2]<1.42 and ma[1]>-.215: ma[1]=-.215
                ft=nz(ma-el); ma=el+ft*(l2+.10)
            Du=entre(Tt@d('brazo'+s_),ut)@Tt; Df=entre(Du@d('antebrazo'+s_),ft)@Du; o['brazo'+s_]=Tt.T@Du; o['antebrazo'+s_]=Du.T@Df
            hd=Y0@nz((f[i_]+f[p_])/2-f[c]); wd=Y0@(f[i_]-f[p_]); r0=marco(B[f'dedo0a{s_}'][0]-B[f'dedo3a{s_}'][0],d('mano'+s_)); r1=marco(wd,.55*hd+.45*ft); Dh=r1@r0.T; loc=Df.T@Dh; an=math.acos(np.clip((np.trace(loc)-1)/2,-1,1)); o['mano'+s_]=potencia(loc,min(1,math.radians(62)/max(an,1e-3)))
        o['pos']=np.array([.10*(f[11]+f[12])[0]/2,0,0]); out.append((o,{s_:(None if F[s_] is None else F[s_][k]) for s_ in 'LR'}))
    return out
if __name__=='__main__':
    import sys; S=sys.argv[1]; M=carga(S)
    for r in tramos(M,np.array(list(map(float,open(S+'/cortes.txt').read().split())))): print(*r)
