"""Banda sonora original con batería, bajo, acordes y una melodía propia del canal. Todo sintetizado aquí, sin derechos de terceros.
Cada sección cambia de ánimo y encaja un número entero de compases en su trozo, así los cambios caen justo en los cortes."""
import numpy as np
from functools import lru_cache
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;R=np.random.default_rng(7)
fl=lambda x,a,b=None,t='low',k=2:sosfilt(butter(k,a if b is None else [a,b],t if b is None else 'band',fs=sr,output='sos'),x)
nt=lambda m:440*2**((m-69)/12);U=lambda d:np.arange(int(d*sr))/sr
nor=lambda x:x/(np.abs(x).max()+1e-9)
@lru_cache(None)
def bombo():u=U(.38);return nor(np.sin(2*np.pi*(48*u+(170/38)*(1-np.exp(-u*38))))*np.exp(-u*8.5)+.25*fl(R.normal(size=len(u)),3500)*np.exp(-u*160))
@lru_cache(None)
def caja():u=U(.28);return nor(.55*np.sin(2*np.pi*(185*u+1.2*(1-np.exp(-u*40))))*np.exp(-u*24)+.55*fl(R.normal(size=len(u)),900,8500)*np.exp(-u*17))
@lru_cache(None)
def palma():
    u=U(.24);x=fl(R.normal(size=len(u)),900,5200);e=sum(np.where(u>=d,np.exp(-(u-d)*q),0) for d,q in((0,190),(.011,190),(.023,20)));return nor(x*e)
@lru_cache(None)
def plato(ab=0):u=U(.30 if ab else .07);return nor(fl(R.normal(size=len(u)),7200,t='high')*np.exp(-u*(13 if ab else 75)))
@lru_cache(None)
def chasquido():u=U(.12);return nor(fl(R.normal(size=len(u)),1700,3600)*np.exp(-u*55))
@lru_cache(None)
def platillo():u=U(2.4);return nor(fl(R.normal(size=len(u)),3800,t='high')*np.exp(-u*2.1))
@lru_cache(None)
def shaker():u=U(.09);return nor(fl(R.normal(size=len(u)),5200,11000)*np.sin(np.pi*np.clip(u/.09,0,1)))
@lru_cache(None)
def tom(m):u=U(.4);return nor(np.sin(2*np.pi*(nt(m)*u+1.6*(1-np.exp(-u*25))))*np.exp(-u*9)+.1*R.normal(size=len(u))*np.exp(-u*60))
@lru_cache(None)
def bajo(m,d,suc=0):
    u=U(d);w=2*np.pi*nt(m)*u;x=sum(np.sin(h*w)/h*np.exp(-u*(1.2+h*(1.1 if suc else 2.2))) for h in range(1,13));return nor(np.tanh(x*(2.2 if suc else 1.5)))*np.clip(u/.004,0,1)*np.clip((d-u)/.03,0,1)
@lru_cache(None)
def pluck(m,d=.8,br=1.):
    u=U(d);x=0
    for de in(-.07,.07):
        w=2*np.pi*nt(m+de)*u;x=x+sum(np.sin(h*w+h*de*9)/h*np.exp(-u*(3.2+h*2.4/br)) for h in range(1,11))
    return nor(x)*np.clip(u/.003,0,1)*np.clip((d-u)/.05,0,1)
@lru_cache(None)
def pizz(m):u=U(.5);w=2*np.pi*nt(m)*u;return nor(sum(np.sin(h*w)/h**1.2*np.exp(-u*(9+h*5)) for h in range(1,8)))*np.clip(u/.002,0,1)
@lru_cache(None)
def marimba(m):u=U(.8);w=2*np.pi*nt(m)*u;return nor(np.sin(w)*np.exp(-u*7)+.35*np.sin(3.93*w)*np.exp(-u*22)+.1*np.sin(9.2*w)*np.exp(-u*50))*np.clip(u/.002,0,1)
@lru_cache(None)
def lead(m,d):
    u=U(d);w=2*np.pi*nt(m)*u+.05*np.sin(2*np.pi*5.4*u)*np.clip(u/.25,0,1)*6*.6;x=sum(np.sin(h*w*(1+de)+h)/h**1.15 for h in range(1,9) for de in(-.0022,.0026));return nor(fl(x,3800))*np.clip(u/.012,0,1)*np.clip((d-u)/.07,0,1)
@lru_cache(None)
def colchon(ac,d,lp):
    u=U(d);x=np.zeros((len(u),2))
    for j,m in enumerate(ac):
        for c in(0,1):
            for de in(-.09,.06):w=2*np.pi*nt(m+de*(1 if c else -1))*u+j*1.7+c;x[:,c]+=sum(np.sin(h*w)/h**1.25 for h in range(1,8))
    x=np.column_stack([fl(x[:,c],lp) for c in(0,1)]);return x/np.abs(x).max()*(np.clip(u/.25,0,1)*np.clip((d-u)/.35,0,1))[:,None]
@lru_cache(None)
def stab(ac,d=.34):
    u=U(d);x=0
    for m in ac:
        for de in(-.08,.08):w=2*np.pi*nt(m+de)*u;x=x+sum(np.sin(h*w)/h*np.exp(-u*(5+h*1.6)) for h in range(1,12))
    return nor(x)*np.clip(u/.003,0,1)*np.clip((d-u)/.04,0,1)
# acordes (tónica del bajo, notas) ; una vuelta de cuatro compases
LAm=((45,(57,60,64)),(41,(57,60,65)),(48,(55,60,64)),(43,(55,59,62)))
TEN=((45,(57,60,64)),(45,(57,60,65)),(41,(56,60,65)),(40,(56,59,64)))
REm=((38,(57,62,65)),(46,(58,62,65)),(41,(57,60,65)),(45,(57,61,64)))
DOM=((48,(60,64,67)),(43,(59,62,67)),(45,(60,64,69)),(41,(60,65,69)))
JAZ=((48,(59,64,67)),(45,(60,64,67)),(38,(60,65,69)),(43,(59,65,69)))
# la melodía del canal: (semicorchea, nota, duración en semicorcheas) en cuatro compases
MOT=((0,69,3),(3,72,3),(6,76,4),(12,74,2),(14,72,2),(16,72,3),(19,69,3),(22,65,4),(28,67,2),(30,69,2),(32,67,3),(35,72,3),(38,76,4),(44,79,2),(46,76,2),(48,74,6),(54,71,4),(60,72,2),(62,71,2))
MOTM=((0,72,3),(3,76,3),(6,79,4),(12,77,2),(14,76,2),(16,74,3),(19,71,3),(22,67,4),(28,69,2),(30,71,2),(32,72,3),(35,76,3),(38,81,4),(44,79,2),(46,76,2),(48,77,6),(54,76,4),(60,74,2),(62,76,2))
def compone(T,SEC,paradas):
    """SEC: (inicio, fin, estilo, bpm, acordes, fuerza) ; devuelve estéreo con cada sección al mismo volumen útil"""
    n=int(T*sr);G=np.zeros((n,2))
    for s,(a,b,est,bpm,AC,fz) in enumerate(SEC):
        nb=max(1,round((b-a)*bpm/240));q=(b-a)/nb/16;L=int((b-a+2.6)*sr);D=np.zeros((L,2));B=np.zeros((L,2));C=np.zeros((L,2));golpes=[]
        def pon(Z,x,t0,v,p=0.):
            i=int(t0*sr)
            if i<0 or i>=L:return
            x=x[:L-i]
            if x.ndim==1:x=np.column_stack([x*(1-max(0,p)),x*(1+min(0,p))])
            Z[i:i+len(x)]+=x*v
        sw=lambda k:(.28*q if k%2 and est in('divertido','bossa','groove') else 0)
        for c in range(nb):
            r,ac=AC[c%4];t0=c*16*q;ult=c==nb-1;x=c/max(1,nb-1)
            t=lambda k:t0+k*q+sw(k)
            cre=est=='crece'
            # batería
            if est in('fuerte','crece','final_feliz'):
                K=(0,4,8,12) if est!='fuerte' or c%2 else (0,3,6,8,11,14)
                if cre and x<.25:K=(0,8)
                for k in K:pon(D,bombo(),t(k),.95);golpes.append(t(k))
                if not cre or x>=.25:
                    for k in(4,12):pon(D,caja(),t(k),.62);pon(D,palma(),t(k),.42,.15)
                for k in range(0,16,2 if est!='crece' or x<.5 else 1):pon(D,plato(k%8==6),t(k),.20 if k%4==2 else .11,.3)
                if ult or c%8==7:
                    for j,k in enumerate((10,11,12,13,14,15)):pon(D,tom(52-2*j),t(k),.42,(j-2.5)/5)
                    if cre and ult:
                        for k in range(16):pon(D,caja(),t(k),.12+.03*k)
            elif est in('groove','divertido'):
                for k in((0,7,10) if c%2 else (0,6,10)):pon(D,bombo(),t(k),.75);golpes.append(t(k))
                for k in(4,12):pon(D,chasquido() if est=='divertido' else palma(),t(k),.55,.1)
                for k in range(16):pon(D,shaker(),t(k),.13 if k%4==2 else .07,-.35)
                for k in(2,6,10,14):pon(D,plato(),t(k),.13,.35)
                if ult:
                    for k in(13,14,15):pon(D,caja(),t(k),.22+.08*(k-13))
            elif est=='bossa':
                for k in(0,6,8,14):pon(D,bombo(),t(k),.40)
                for k in((0,3,6,10,13) if c%2==0 else (2,5,8,12,14)):pon(D,chasquido(),t(k),.30,.2)
                for k in range(0,16,1):pon(D,shaker(),t(k),.10 if k%2==0 else .05,-.3)
            elif est=='intriga':
                for k in(0,10):pon(D,bombo(),t(k),.55);golpes.append(t(k))
                pon(D,chasquido(),t(8),.42,.2)
                for k in range(0,16,2):pon(D,plato(),t(k),.09,.4*(-1)**(k//2))
            elif est=='espacio':
                pon(D,bombo(),t(0),.38)
                for k in(4,12):pon(D,chasquido(),t(k),.16,.4)
            if c==0 and est in('fuerte','final_feliz','crece'):pon(D,platillo(),t0,.38)
            # bajo
            if est in('fuerte','final_feliz','crece'):
                for k in range(0,16,2):
                    if not(cre and x<.25 and k%4):pon(B,bajo(r-12+(12 if k in(6,14) else 0),1.9*q,1),t(k),.55)
            elif est=='groove':
                for k,o,d in((0,0,3),(3,0,2),(6,12,2),(8,0,3),(11,7,2),(14,12,2)):pon(B,bajo(r-12+o,d*q),t(k),.62)
            elif est in('divertido','bossa'):
                for k,o in((0,0),(6,7),(8,0),(14,7)):pon(B,bajo(r-12+o,2.2*q),t(k),.60)
            elif est=='intriga':
                for k in(0,3,6,10):pon(B,bajo(r-12,2*q),t(k),.55)
            else:pon(B,bajo(r-12,15*q),t(0),.42)
            # acordes y arpegios
            pon(C,colchon(ac,16*q+.35,2600 if est in('final_feliz','espacio') else 1700),t0,.34 if est in('espacio','intriga','final_feliz') else .22)
            if est in('fuerte','crece'):
                for k in(0,3,6,10,13):pon(C,stab(ac),t(k),.34 if not cre else .14+.22*x,(-1)**k*.2)
                for k in range(16):pon(C,pluck(ac[(0,1,2,1)[k%4]]+12,.4,1+x if cre else 1.2),t(k),.13,.5*np.sin(k))
            elif est=='final_feliz':
                for k in(0,3,6,8,11,14):pon(C,stab(ac),t(k),.30)
            elif est=='groove':
                for k in(2,5,10,13):pon(C,stab(ac,.22),t(k),.28,.2)
                for k in range(0,16,2):pon(C,pluck(ac[(0,2,1,2,0,1,2,1)[k//2]]+12,.6),t(k),.20,.45*np.sin(k))
            elif est=='divertido':
                for k,j in((0,0),(2,1),(4,2),(6,1),(8,0),(10,2),(11,1),(14,2)):pon(C,pizz(ac[j]+12),t(k),.42,.3*(-1)**j)
                for k in(4,12):pon(C,stab(ac,.14),t(k),.20)
            elif est=='bossa':
                for k in(0,3,6,10,12):pon(C,pluck(ac[0],.5,.8),t(k),.18);pon(C,pluck(ac[1],.5,.8),t(k)+.006,.18);pon(C,pluck(ac[2],.5,.8),t(k)+.012,.18)
            elif est in('espacio','intriga'):
                P=(0,1,2,1,0,2,1,2) if est=='espacio' else (0,2,1,2)
                for k in range(0,16,2 if est=='espacio' else 3):pon(C,(marimba if est=='intriga' else pluck)(ac[P[(k//(2 if est=='espacio' else 3))%len(P)]]+12),t(k),.32,.5*np.sin(k*1.3+c))
        # melodía propia, desde el tercer compás para que cada sección respire (o desde el principio en las grandes)
        M=MOTM if AC is DOM else MOT;ini=0 if est=='final_feliz' or nb<6 else 2
        if AC in(LAm,DOM) and est!='espacio':
            for c in range(ini,nb,4):
                for k,m,d in M:
                    if c+k/16<nb:
                        z=c*16*q+k*q+sw(k)
                        if est in('fuerte','final_feliz','crece'):pon(C,lead(m,d*q*1.05),z,.21);pon(C,pluck(m+12,.5),z,.10,.4)
                        elif est=='divertido':pon(C,marimba(m),z,.42,.15)
                        else:pon(C,pluck(m,.8),z,.32,.15)
        elif est=='bossa':
            for c in range(0,nb,2):
                for k,m in((0,76),(3,79),(6,83),(10,81),(12,79),(16,76),(19,72),(22,74),(28,71)):
                    if c+k/16<nb:pon(C,marimba(m),c*16*q+k*q+sw(k),.34,.2)
        # el bombo hace respirar al resto
        u=np.arange(L)/sr;du=np.ones(L)
        for g in golpes:
            i=int(g*sr);w=np.arange(min(L-i,int(.24*sr)))/sr;du[i:i+len(w)]=np.minimum(du[i:i+len(w)],1-.5*np.exp(-w*13))
        # eco y sala para acordes y melodía
        e=int(3*q*sr);E_=np.zeros_like(C);E_[e:]=C[:-e][:,::-1]*.26;E_[2*e:]+=C[:-2*e]*.12;C=(C+E_)*du[:,None];B*=du[:,None]
        # hueco en la zona de la voz
        C=np.column_stack([C[:,k]-.38*fl(C[:,k],1100,3200,k=1) for k in(0,1)])
        X=D*.9+B*.62+C
        z=X[:int((b-a)*sr)];X*=.11*fz/np.sqrt((fl(z.mean(1),250,6000)**2).mean())
        X*=np.clip((b-a+.9-u)/.9,0,1)[:,None]
        i=int(a*sr);m=min(n-i,L);G[i:i+m]+=X[:m]
    ir=R.normal(size=(int(1.3*sr),2))*np.exp(-U(1.3)*5)[:,None];W=np.column_stack([fftconvolve(fl(G[:,c],350,t='high'),ir[:,c])[:n] for c in(0,1)]);G=G+W/np.sqrt((W**2).mean())*np.sqrt((G**2).mean())*.16
    G=np.column_stack([G[:,c]-.5*fl(G[:,c],150,k=1) for c in(0,1)])  # menos graves: en un móvil no suenan y aprietan la mezcla
    # frenazos: la música se corta un instante antes del golpe
    g=np.ones(n)
    for q0,d in paradas:
        i,j=int((q0-d)*sr),int(q0*sr);k=int(.03*sr);g[max(0,i):j]=.0;g[max(0,i-k):i]=np.minimum(g[max(0,i-k):i],np.linspace(1,0,k)[-(i-max(0,i-k)):])
    return np.tanh(G*g[:,None]*1.6)/1.6
