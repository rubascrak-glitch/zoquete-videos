"""Voz tratada, efectos sintetizados y mezcla final, reutilizable por cualquier vídeo."""
import sys,json,numpy as np;from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve;from scipy.io import wavfile
from musica import *
class Banda:
    def __init__(z,S,T):
        z.S=S;z.T=T;z.n=int(T*sr);z.M=np.zeros((z.n,2));z.P={p['id']:p for p in json.load(open(S+'/out/linea.json'))['planos']};z.R=np.random.default_rng(5)
        a,v=wavfile.read(S+'/out/voz.wav');v=v.astype(np.float32);v/=np.abs(v).max();v=v[:,0] if v.ndim>1 else v;n=z.n
        v=np.interp(np.arange(int(len(v)*sr/a))*a/sr,np.arange(len(v)),v)[:n];v=np.pad(v,(0,n-len(v)));f=fl;v=f(v,75,t='high');v=v+.35*f(v,110,240)+.3*f(v,3500,t='high');e=np.sqrt(np.maximum(f(v*v,12),1e-9));g=np.minimum(1,(.12/np.maximum(e,1e-4))**.45);z.v=np.tanh(v*g*2.1)*.62
    def L(z,i,k=0,f=0):p=z.P[i];return p['t0']+p['lin'][k][0]+f
    def I(z,i,f=0):return z.P[i]['t0']+f
    def pon(z,x,t0,vol,pan=0):
        i=int(t0*sr)
        if i<0:x=x[-i:];i=0
        x=x[:max(0,z.n-i)];z.M[i:i+len(x),0]+=x*vol*(1-max(0,pan));z.M[i:i+len(x),1]+=x*vol*(1+min(0,pan))
    def ru(z,d):return z.R.normal(size=int(d*sr))
    def env(z,d,a,r):u=U(d);return np.clip(u/a,0,1)*np.clip((d-u)/r,0,1)
    def golpe(z,d=2.):u=U(d);return np.sin(2*np.pi*(34*u+66*(1-np.exp(-u*9))/9))*np.exp(-u*2.4)+.35*fl(z.ru(d)[:len(u)],500)*np.exp(-u*16)+.25*fl(z.ru(d)[:len(u)],700,3000)*np.exp(-u*30)
    def soplo(z,d=.42):u=U(d);x=fl(z.ru(d)[:len(u)],500,5200)*np.sin(np.pi*np.clip(u/d,0,1))**2*(.4+u/d);return x/np.abs(x).max()
    def subida(z,t0,d=1.4,vol=.24):u=U(d);x=fl(z.ru(d)[:len(u)],400,6000)*(u/d)**2*np.clip((d-u)/.04,0,1);z.pon(x/np.abs(x).max(),t0-d,vol)
    def pop(z,t0,vol=.16,q=420,pan=0):u=U(.11);z.pon(np.sin(2*np.pi*(q*u+q*3*u*u))*np.exp(-u*32)*np.clip(u/.002,0,1),t0,vol,pan)
    def tic(z,t0,vol=.06,q=2400,pan=0):u=U(.05);z.pon((np.sin(2*np.pi*q*u)+.6*fl(z.ru(.05)[:len(u)],3000,t='high'))*np.exp(-u*130),t0,vol,pan)
    def campana(z,t0,vol=.075,m=88):
        for k,(q,p) in enumerate(((m,.25),(m+7,-.25))):u=U(.5);w=2*np.pi*nt(q)*u;z.pon((np.sin(w)+.45*np.sin(2*w)*np.exp(-u*7)+.2*np.sin(3.98*w)*np.exp(-u*16))*np.exp(-u*5.2)*np.clip(u/.004,0,1),t0+k*.07,vol*(1-.2*k),p)
    def moneda(z,t0,vol=.08,pan=0):u=U(.35);q=z.R.uniform(.96,1.05);z.pon(sum(np.sin(2*np.pi*f*q*u)*np.exp(-u*(9+k*5)) for k,f in enumerate((2350,3720,5230,7100)))/3*np.clip(u/.001,0,1),t0,vol,pan)
    def papel(z,t0,vol=.14):u=U(.22);x=fl(z.ru(.22)[:len(u)],1500,7500)*np.exp(-u*16)*(1+.8*np.sin(u*190));z.pon(x/np.abs(x).max(),t0,vol)
    def raya(z,t0,d=.25,vol=.16):u=U(d);x=fl(z.ru(d)[:len(u)],1800,6500)*np.sin(np.pi*u/d)**.6*(1+.5*np.sin(u*420));z.pon(x/np.abs(x).max(),t0,vol)
    def error(z,t0,vol=.10):
        for k,m in enumerate((52,46)):u=U(.22);z.pon(sum(np.sin(2*np.pi*nt(m)*h*u)/h for h in(1,3,5,7))*np.clip(u/.004,0,1)*np.clip((.22-u)/.05,0,1),t0+k*.17,vol)
    def contador(z,t0,d,vol=.035):
        k=0
        while k*.05<d:z.tic(t0+k*.05,vol*(.6+.4*k*.05/d),1500+900*k*.05/d,.2*(-1)**k);k+=1
    def ritmo(z,ev,sub):
        lej=lambda q,d=.6:all(abs(q-h[0])>d for h in ev['hit']);pa=ev.get('pasos',[])
        for j,q in enumerate(sorted({round(c,3) for c in ev['cortes']})[1:]):
            if lej(q):z.pon(z.soplo(),q-.24,.15,(-1)**j*.5)
        for q,a,b in ev['pun']:
            if a!=b:u=U(.16);z.pon(np.sin(2*np.pi*(70*u+55*(1-np.exp(-u*40))/40))*np.exp(-u*26),q,.18)
        for q,f in ev['hit']:z.subida(q,.9,.16*f);z.pon(z.golpe(1.8),q,.72*f)
        for q in pa:z.subida(q,.7,.24);z.pon(z.golpe(1.5),q+.18,.62);z.pon(z.soplo(.5),q+1.7,.24);[z.campana(q+.2+i*.09,.05,76+m) for i,m in enumerate((0,4,7))]
        ult=-9
        for a,b,s in sub:
            if any(c.isdigit() for c in s) and a-ult>1.2 and all(abs(a-q)>1 for q in pa):z.campana(a+.05);ult=a
    def mezcla(z,out,SEC,paradas,nivel=11.5):
        n=z.n;M=z.M;v=z.v;q=int(1.6*sr);ir=np.column_stack([fl(z.R.normal(size=q)*np.exp(-np.arange(q)/sr*3.6),5000) for _ in(0,1)]);W=np.column_stack([fftconvolve(M[:,c],ir[:,c])[:n] for c in(0,1)]);M=M+W/np.abs(W).max()*np.abs(M).max()*.18
        av=np.abs(v);lo=lambda q:np.clip(sosfiltfilt(butter(1,q,'low',fs=sr,output='sos'),av)*7,0,1);du=1-.5*lo(3);I=z.I
        G=compone(z.T,[(I(a),I(b) if b else z.T,*q) for a,b,*q in SEC],paradas);bm=lambda x:np.sqrt((sosfilt(butter(2,[300,6000],'band',fs=sr,output='sos'),x)[av>.02]**2).mean());G*=(1-.42*lo(2.2))[:,None];G*=bm(v)/bm(G.mean(1))*10**(-nivel/20)
        t=np.arange(n)/sr;X=np.tanh((M*.85*du[:,None]+G)*1.05)+v[:,None];X*=np.clip((z.T-t)/.35,0,1)[:,None];X=np.where(np.abs(X)>.72,np.sign(X)*(.72+.25*np.tanh((np.abs(X)-.72)/.25)),X);X=X/np.abs(X).max()*.89
        np.savez(z.S+'/pistas.npz',v=v[::3].astype('f4'),g=G.mean(1)[::3].astype('f4'),m=(M*.85*du[:,None]).mean(1)[::3].astype('f4'));wavfile.write(out,sr,(X*32767).astype(np.int16));print('ok',round(z.T,2),'s')
