"""Mezcla original: voz tratada + música y efectos sintetizados aquí (sin derechos de terceros).
Uso: python sonido.py S segundos salida.wav"""
import sys,json,numpy as np;from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve;from scipy.io import wavfile
S,T,out=sys.argv[1],float(sys.argv[2]),sys.argv[3];sr=48000;n=int(T*sr);t=np.arange(n)/sr;R=np.random.default_rng(3)
P={p['id']:p for p in json.load(open(S+'/out/linea.json'))['planos']};L=lambda i,k,f=0:P[i]['t0']+P[i]['lin'][k][0]+f
f=lambda x,a,b=None,k=2:sosfilt(butter(k,a if b is None else [a,b],'low' if b is None else 'band',fs=sr,output='sos'),x)
hp=lambda x,a:sosfilt(butter(2,a,'high',fs=sr,output='sos'),x)
a,v=wavfile.read(S+'/out/voz.wav');v=v.astype(np.float32);v=v/np.abs(v).max();v=v[:,0] if v.ndim>1 else v
v=np.interp(np.arange(int(len(v)*sr/a))*a/sr,np.arange(len(v)),v)[:n];v=np.pad(v,(0,n-len(v)));v=hp(v,75);v=v+.35*f(v,110,240)+.3*hp(v,3500)
e=np.sqrt(np.maximum(f(v*v,12),1e-9));g=np.minimum(1,(.12/np.maximum(e,1e-4))**.45);v=np.tanh(v*g*2.1)*.62
M=np.zeros((n,2))
def pon(x,t0,vol,pan=0):
    i=int(t0*sr)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,n-i)];M[i:i+len(x),0]+=x*vol*(1-max(0,pan));M[i:i+len(x),1]+=x*vol*(1+min(0,pan))
env=lambda d,a,r:(lambda u:np.clip(u/a,0,1)*np.clip((d-u)/r,0,1))(np.arange(int(d*sr))/sr)
def golpe(d=2.2):u=np.arange(int(d*sr))/sr;return np.sin(2*np.pi*(34*u+22*(1-np.exp(-u*9))/9*3))*np.exp(-u*2.4)+.35*f(R.normal(size=len(u)),500)*np.exp(-u*16)
def viento(d,a,b,at,re):u=np.arange(int(d*sr))/sr;x=f(R.normal(size=len(u)),a,b);return x/np.abs(x).max()*env(d,at,re)*(1+.35*np.sin(u*2.3)+.25*np.sin(u*5.1+1))
def metal(d=1.1):
    u=np.arange(int(d*sr))/sr;return sum(np.sin(2*np.pi*q*u*(1+.004*np.sin(u*30)))*np.exp(-u*(3+q/500))/(k+1) for k,q in enumerate((182,417,733,1190,1730,2510)))
def choque(d=.9):u=np.arange(int(d*sr))/sr;return f(R.normal(size=len(u)),250,2600)*np.exp(-u*9)+.5*metal(d)*np.exp(-u*3)
def cuerda(q,d,br=6):
    u=np.arange(int(d*sr))/sr;x=np.zeros(len(u))
    for de in(-.12,.07,.0):
        w=2*np.pi*q*2**(de/12)*u+R.uniform(0,6)
        for h in range(1,br+1):x+=np.sin(w*h)/h**1.7
    return x/3
# calle tranquila, frenazo y vuelo
t1=L('freno',0,1.15);fe=P['velocidades']['t0'];pon(viento(t1+.3,180,900,.2,.3),0,.05);pon(golpe(3),t1,.95);u=viento(fe-t1+.5,150,2400,.25,.5);pon(u,t1,.42)
for d_,p in((.35,-.5),(.9,.6),(1.35,-.3),(1.9,.2)):pon(choque(),t1+d_,.16,p)
fa=P['farola']['t0'];t3=L('farola',1,.7);pon(viento(P['farola']['dur']+.3,150,2200,.05,.4),fa,.33);pon(golpe(1.2),fa+1.5,.5);pon(metal(1.6),fa+1.5,.20);pon(metal(2),t3-.35,.13);pon(choque(1.2),t3,.38);pon(golpe(1.8),t3,.6)
# música: acordes graves que cambian con cada plano y pulso creciente
fin=P.get('bus',{'t0':T})['t0'];AC=[(fe,fa,(55,82.4,130.8)),(P['trampa']['t0'],P['cuentas']['t0'],(43.65,87.3,103.8,130.8)),(P['cuentas']['t0'],P['titulo']['t0'],(49,73.4,116.5,146.8)),(P['titulo']['t0'],T,(55,82.4,110,130.8,164.8,220))]
for a_,b_,q in AC:
    d=b_-a_+.8
    for j,w in enumerate(q):x=cuerda(w,d);pon(f(x,900)*env(d,.7,.9),a_,.075,(-1)**j*.35)
u0=P['trampa']['t0'];k=0
while u0+k*.5<P['titulo']['t0']-.3:
    d=.32;u=np.arange(int(d*sr))/sr;pon(np.sin(2*np.pi*(55 if (k//8)%2==0 else 49)*u)*np.exp(-u*13),u0+k*.5,.16+.10*min(1,k/30));k+=1
for i in('velocidades','trampa','cuentas'):pon(golpe(1.8),P[i]['t0'],.28)
sb=P['titulo']['t0'];x=viento(1.6,400,6000,1.5,.08);pon(x*np.linspace(0,1,len(x))**2,sb-1.6,.32);pon(golpe(3.5),sb,.9)
ir=R.normal(size=(int(1.8*sr),2))*np.exp(-np.arange(int(1.8*sr))/sr*3.4)[:,None];ir=np.column_stack([f(ir[:,0],5000),f(ir[:,1],5000)]);W=np.column_stack([fftconvolve(M[:,c],ir[:,c])[:n] for c in(0,1)]);M=M+W/np.abs(W).max()*np.abs(M).max()*.22
du=1-.55*np.clip(sosfiltfilt(butter(1,3,'low',fs=sr,output='sos'),np.abs(v))*7,0,1);X=np.tanh(M*du[:,None]*1.05)*.8+v[:,None];X*=np.clip((T-t)/.35,0,1)[:,None];X=X/np.abs(X).max()*.89
wavfile.write(out,sr,(X*32767).astype(np.int16));print('ok',T,'s voz rms',round(float(np.sqrt((v**2).mean())),3),'fondo rms',round(float(np.sqrt(((M*du[:,None])**2).mean())),3))
