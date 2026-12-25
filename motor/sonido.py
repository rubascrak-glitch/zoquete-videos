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
MUS=len(sys.argv)>5  # con montaje de ritmo, la música va aparte (musica.py) y estos fondos se callan
# música: acordes graves que cambian con cada plano y pulso creciente
fin=P.get('bus',{'t0':T})['t0'];AC=[(fe,fa,(55,82.4,130.8)),(P['trampa']['t0'],P['cuentas']['t0'],(43.65,87.3,103.8,130.8)),(P['cuentas']['t0'],P['titulo']['t0'],(49,73.4,116.5,146.8)),(P['titulo']['t0'],min(T,fin+1.2),(55,82.4,110,130.8,164.8,220))]
for a_,b_,q in AC:
    d=b_-a_+.8
    for j,w in enumerate(() if MUS else q):x=cuerda(w,d);pon(f(x,900)*env(d,.7,.9),a_,.075,(-1)**j*.35)
u0=P['trampa']['t0'];k=0
while not MUS and u0+k*.5<P['titulo']['t0']-.3:
    d=.32;u=np.arange(int(d*sr))/sr;pon(np.sin(2*np.pi*(55 if (k//8)%2==0 else 49)*u)*np.exp(-u*13),u0+k*.5,.16+.10*min(1,k/30));k+=1
for i in('velocidades','trampa','cuentas'):pon(golpe(1.8),P[i]['t0'],.28)
sb=P['titulo']['t0'];x=viento(1.6,400,6000,1.5,.08);pon(x*np.linspace(0,1,len(x))**2,sb-1.6,.32);pon(golpe(3.5),sb,.9)
if T>fin+5:
    nt=lambda m:440*2**((m-69)/12);I=lambda i:P[i]['t0'];FI=lambda i:P[i]['t0']+P[i]['dur']
    def colch(a_,b_,ac,vol=.06,br=5,lp=800,cada=6):
        """acordes largos que se van relevando"""
        k=0;u=a_
        while u<b_-.2:
            d=min(cada,b_-u)+1.4
            for j,m in enumerate(ac[k%len(ac)]):pon(f(cuerda(nt(m),d,br),lp)*env(d,1.1,1.3),u,vol,(-1)**j*.4)
            u+=cada;k+=1
    def pua(m,d=.9,b=.35):u=np.arange(int(d*sr))/sr;w=2*np.pi*nt(m)*u;return (np.sin(w)+.45*np.sin(2*w)*np.exp(-u*7)+b*np.sin(3.98*w)*np.exp(-u*16))*np.exp(-u*5.2)*np.clip(u/.004,0,1)
    def arpegio(a_,b_,ac,vol=.055,paso=.3,cada=6,pat=(0,2,1,3,2,1,3,2),s=5):
        q=np.random.default_rng(s);k=0
        while a_+k*paso<b_-.3:
            c=ac[int(k*paso/cada)%len(ac)];m=c[pat[k%len(pat)]%len(c)]+12*(1+(k%16>11))
            if q.random()>.18:pon(pua(m),a_+k*paso,vol*(1 if k%4==0 else .7),.5*np.sin(k*.9))
            k+=1
    def pulso(a_,b_,m=33,vol=.18,paso=.5,sube=0):
        k=0
        while a_+k*paso<b_-.25:
            u=np.arange(int(.34*sr))/sr;pon(np.sin(2*np.pi*nt(m-(2 if (k//16)%2 else 0))*u)*np.exp(-u*13),a_+k*paso,vol*(1+sube*(a_+k*paso-a_)/(b_-a_)))
            if k%2:pon(hp(R.normal(size=int(.05*sr)),6500)*np.exp(-np.arange(int(.05*sr))/sr*90),a_+k*paso,vol*.16)
            k+=1
    def subida(a_,d=1.6,vol=.26):x=viento(d,400,6000,d*.94,.05);pon(x*np.linspace(0,1,len(x))**2,a_-d,vol)
    def agua(d,at,re,a=120,b=1600):u=np.arange(int(d*sr))/sr;x=f(R.normal(size=len(u)),a,b)+.5*f(R.normal(size=len(u)),1800,5200)*(.5+.5*np.sin(u*3.7)*np.sin(u*1.3+1));return x/np.abs(x).max()*env(d,at,re)
    def tic(b=1):u=np.arange(int(.05*sr))/sr;return (np.sin(2*np.pi*(2600 if b else 2050)*u)+.6*hp(R.normal(size=len(u)),3000))*np.exp(-u*130)
    def motor_(d,q=46):u=np.arange(int(d*sr))/sr;w=2*np.pi*np.cumsum(q*(1+.04*np.sin(u*1.3)))/sr;return f(sum(np.sin(h*w+h)/h for h in range(1,9))*(1+.2*np.sin(u*37)),420)
    def frenada(d=.75):u=np.arange(int(d*sr))/sr;w=2*np.pi*np.cumsum(1500-420*u/d+30*np.sin(u*160))/sr;return (np.sin(w)+.5*np.sin(1.51*w)+.5*f(R.normal(size=len(u)),1200,3200))*env(d,.03,.25)
    if MUS:colch=arpegio=pulso=lambda *a,**k:None
    Am=[(45,57,60,64),(41,53,57,60),(48,55,60,64),(43,55,59,62)];Dm=[(38,53,57,62),(46,53,58,62),(41,53,57,60),(45,52,57,61)];Te=[(33,45,52,57),(33,44,53,56),(29,41,53,56),(32,44,52,59)];Do=[(48,60,64,67),(43,59,62,67),(45,57,60,64),(41,57,60,65)]
    # A: curiosidad y humor
    a_,b_=I('bus'),I('bunker');arpegio(a_+.3,b_,Am,.080);colch(a_,b_,Am,.060);pulso(I('planetabus'),I('ras'),33,.11,.6)
    # B: tensión y viento
    a_,b_=I('bunker'),I('idea');colch(a_,b_,Te,.085,6,600);pulso(I('aire'),b_-3.4,33,.17,.46,.8)
    # C: aire
    a_,b_=I('idea'),I('barreno');colch(a_,b_,Do,.055,4,1100);arpegio(I('avion'),I('pista')+5,Do,.042,.4,s=8);pulso(I('pista')+5.2,I('estacion'),31,.13,.5,.5)
    # D: agua
    a_,b_=I('barreno'),I('circulos');arpegio(a_,I('ola'),Am,.05,.3,s=9);colch(I('ola'),b_,Te,.085,6,700);pulso(I('ola')+3.5,b_-1,33,.17,.44,.6)
    # E: polo, calma
    a_,b_=I('circulos'),I('bulto');colch(a_,b_,Dm,.068,3,1400);arpegio(a_+1,b_-3,[tuple(m+12 for m in c) for c in Dm],.052,.45,s=11)
    # F: la trampa
    a_,b_=I('bulto'),I('peso');colch(a_,b_,Te,.085,6,700);pulso(a_+4,I('hundido'),33,.15,.5,.7);pulso(I('alto'),b_,31,.10,.6)
    # G: rarezas
    a_,b_=I('peso'),I('repaso');arpegio(a_,b_,Dm,.080,.32,s=13);colch(a_,b_,Dm,.062);pulso(I('siglo'),b_-.4,38,.10,.5,.4)
    # H: respuesta
    a_,b_=I('repaso'),I('madrid');colch(a_,b_,Am,.080,6,900,4);pulso(a_+1.8,b_-.6,33,.17,.42,.9);arpegio(I('pasos'),b_-.6,Am,.045,.21,4,s=15)
    a_,b_=I('madrid'),I('final');colch(a_,b_,Do,.085,7,1600,4.4);arpegio(a_+.6,b_,Do,.055,.275,4.4,s=17);pulso(a_+.7,I('camino'),36,.12,.55)
    colch(I('final'),T,[(33,45,52,57),(29,41,53,60)],.095,6,700,5)
    for i in('ras','bunker','aire','tornado','barras','bulto','migra','esri','alto','repaso','franja'):pon(golpe(2),I(i),.34)
    for i in('escape','salto','suave','idea','estacion','circulos','micuenta','sol','luna','siglos','pasos','camino'):pon(golpe(1.4),I(i),.16)
    # efectos por escena
    tb=L('bus',1,.25);d=tb-I('bus')+.5;pon(motor_(d)*env(d,.3,.5),I('bus'),.10);pon(frenada(),tb,.085);pon(golpe(1.2),tb+.55,.4);pon(choque(),tb+.75,.13)
    t0=I('bici');k=0
    while t0+k*.115<L('bici',1,.1):pon(tic(k%2),t0+k*.115,.028);k+=1
    pon(choque(.6),L('bici',1,.12),.34);pon(metal(1.2),L('bici',1,.14),.14);pon(viento(.7,300,3000,.1,.3),L('bici',2,-.15),.24);pon(golpe(1.2),L('bici',2,.55),.75);pon(choque(.8),L('bici',2,.57),.30)
    q=L('bici',3,3.35);pon(golpe(2),q,.7);pon(viento(FI('bici')-q+.3,150,2400,.3,.35),q,.36)
    pon(viento(6.2,150,2200,.6,.15),I('ras'),.30);q=I('ras')+6;pon(viento(3.4,200,3600,2.6,.03),q,.42);pon(golpe(1.6),FI('ras')-.12,.85);pon(choque(1.2),FI('ras')-.12,.4)
    q=L('salto',1,-.35);pon(golpe(2.4),q,.8);pon(viento(FI('salto')-q+.2,150,2400,.25,.5),q,.38);[pon(choque(),q+d_,.13,p) for d_,p in((.4,-.5),(1.1,.5),(1.9,-.2))]
    q=I('suave')+10.6;pon(golpe(2),q,.6);pon(viento(2.8,150,2400,.15,.4),q,.36)
    q=L('bunker',2,.2);x=f(R.normal(size=int(6*sr)),70)*env(6,1.5,.6);pon(x/np.abs(x).max(),q,.42);[pon(metal(1.4)*.6+choque(1.4)*.5,q+d_,.10,.3) for d_ in(.6,1.7,2.5,3.6,4.5)]
    q=L('aire',1,-.35);pon(viento(FI('aire')-q+.4,160,2600,.3,.4),q,.42);x=viento(10.4,90,1300,.5,.6)+.5*viento(10.4,300,3000,1.5,.6);pon(x/np.abs(x).max(),I('tornado'),.40);pon(viento(6.9,300,3000,.3,.5),I('barras'),.17)
    q=L('sonido',1,-1.0);pon(golpe(2.6),q,.95);pon(viento(FI('sonido')-q+.2,140,2800,.02,.2),q,.5);x=viento(7,130,2600,.1,.08);pon(x,I('escombros'),.46);[pon(choque(1.1),I('escombros')+d_,.2,p) for d_,p in((.5,-.4),(1.2,.3),(1.9,-.1),(2.7,.5),(3.5,-.5),(4.4,.2),(5.3,-.3),(6.1,.4))];pon(viento(3.4,200,700,.4,.5),I('escombros')+6.8,.09)
    d=FI('pista')-I('avion');x=f(R.normal(size=int((d+1)*sr)),60,420);pon(x/np.abs(x).max()*env(d+1,.8,.8),I('avion'),.15);pon(pua(84,1.2),I('zumo')+7.0,.10);pon(pua(80,1.4),I('zumo')+7.35,.10)
    tb=L('barreno',1,.1);pon(f(R.normal(size=int(2.9*sr)),300,1400)*env(2.9,.5,.1),tb-2.8,.10);pon(metal(.9),tb,.13);pon(agua(3.6,.06,2.6,300,3000),tb+.1,.42)
    q=I('ola')+3.4;x=agua(FI('ola')-q+.4,2.2,.5,60,1300);pon(x,q,.62);pon(golpe(2.6),q+2.6,.7);[pon(choque(1),q+d_,.12,p) for d_,p in((1.6,-.4),(2.4,.5),(3.4,-.2))]
    q=I('energia');pon(viento(2.0,130,2600,.03,.05),q,.36);pon(agua(2.1,.05,.05,60,1500),q+2,.42);x=f(R.normal(size=int(7*sr)),180);pon(x/np.abs(x).max()*env(7,.4,.5),q+6.45,.36);pon(golpe(3),L('energia',3,-.05),.75);pon(viento(2,150,2400,.1,.3),L('energia',3),.34)
    q=I('lista');pon(agua(1.1,.03,.05,60,1500),q+2.7,.4);pon(viento(1.05,130,2600,.03,.05),q+3.8,.4);pon(golpe(1.2),q+4.85,.5)
    d=FI('maleta')-I('polo');pon(viento(d,250,1100,1.5,1),I('polo'),.075);pon(metal(.5),L('polo',1,.95),.05)
    subida(L('bulto',3,0),1.4,.2);pon(golpe(2.6),L('bulto',3,0),.9)
    x=agua(FI('migra')-I('migra')+3,3,2.5,50,700);pon(x,I('migra')+.6,.42);x=f(R.normal(size=int((FI('hundido')-I('hundido')-1)*sr)),260);pon(x/np.abs(x).max()*env(len(x)/sr,.15,.5),I('hundido')+1.2,.5);pon(golpe(3),I('hundido')+1.2,.8)
    for k in range(26):u=np.arange(int(.12*sr))/sr;q0=R.uniform(260,620);pon(np.sin(2*np.pi*(q0*u+q0*2.2*u*u))*np.exp(-u*26),I('hundido')+1.5+R.uniform(0,7.4),.045,R.uniform(-.7,.7))
    [pon(tic(k%2),L('peso',2,2.0)+k*.108,.05) for k in range(24)];pon(pua(88,.8),L('peso',2,4.7),.08)
    pon(viento(2.1,200,1200,.2,.4),I('meses')+2.67,.22);[pon(tic(k%2),I('siglo')+.2+k*.5,.085) for k in range(int(P['siglo']['dur']/.5)-1)]
    for k,d_ in enumerate((1.83,3.73,5.68,7.63)):pon(golpe(1.3),I('repaso')+d_,.5)
    pon(viento(1.9,150,2200,.03,.05),I('repaso')+1.83,.28);pon(agua(1.95,.03,.05,60,1500),I('repaso')+3.73,.36)
    q=I('madrid');subida(q,2.2,.36);pon(golpe(3.5),q,1.0);[pon(pua(m,2.6),q+.02*j,.11) for j,m in enumerate((60,64,67,72,76))]
    pon(agua(P['playa']['dur']+.6,1.2,.8,150,1100),I('playa'),.20);pon(golpe(1.2),L('camino',1,.2),.2)
    q=L('final',1,2.3);subida(q,1.6,.22);pon(golpe(3.5),q,.8);x=viento(2.2,500,7000,.05,2);pon(x,q,.10)
    if len(sys.argv)>5:
        # ritmo: soplido en los cortes, toque grave en los zooms y campanita en las cifras (eventos de monta.js + subtítulos)
        ev=json.load(open(sys.argv[4]));sub=json.load(open(sys.argv[5]));H_=[h[0] for h in ev['hit']];lej=lambda q,d=.7:all(abs(q-h)>d for h in H_);u=np.arange(int(.42*sr))/sr
        for j,q in enumerate(sorted({round(c,3) for c in ev['cortes']})[1:]):
            if lej(q):x=f(R.normal(size=len(u)),500,5200)*np.sin(np.pi*np.clip(u/.42,0,1))**2*(.4+u/.42);pon(x/np.abs(x).max(),q-.26,.17,(-1)**j*.5)
        for q,a,b in ev['pun']:
            if a!=b:v_=np.arange(int(.16*sr))/sr;pon(np.sin(2*np.pi*(70*v_+55*(1-np.exp(-v_*40))/40))*np.exp(-v_*26),q,.20)
        ult=-9
        for a,b,s_ in sub:
            if any(c.isdigit() for c in s_) and a-ult>1.2:pon(pua(88,.5,.2),a+.05,.075,.25);pon(pua(95,.5,.2),a+.12,.060,-.25);ult=a
        pon(viento(.5,900,7000,.42,.05),P['titulo']['t0']+.6,.10)
ir=R.normal(size=(int(1.8*sr),2))*np.exp(-np.arange(int(1.8*sr))/sr*3.4)[:,None];ir=np.column_stack([f(ir[:,0],5000),f(ir[:,1],5000)]);W=np.column_stack([fftconvolve(M[:,c],ir[:,c])[:n] for c in(0,1)]);M=M+W/np.abs(W).max()*np.abs(M).max()*.22
av=np.abs(v);lo=lambda q:np.clip(sosfiltfilt(butter(1,q,'low',fs=sr,output='sos'),av)*7,0,1);du=1-.55*lo(3);G=0
if MUS:
    from musica import *;I=lambda i:P[i]['t0']
    SEC=[('velocidades','titulo','crece',116,LAm,1),('titulo','bus','fuerte',116,LAm,1.12),('bus','planetabus','divertido',108,LAm,1),('planetabus','ras','groove',106,LAm,1),('ras','suave','fuerte',118,TEN,1),('suave','bunker','divertido',104,DOM,.95),('bunker','aire','intriga',96,TEN,.95),
     ('aire','idea','fuerte',122,LAm,1),('idea','pista','bossa',112,JAZ,1),('pista','estacion','groove',108,REm,1),('estacion','barreno','espacio',92,DOM,1),('barreno','ola','divertido',110,LAm,1),('ola','lista','fuerte',118,LAm,1),('lista','circulos','intriga',100,TEN,.95),('circulos','polo','groove',104,DOM,1),
     ('polo','bulto','bossa',108,JAZ,1),('bulto','migra','intriga',100,TEN,1),('migra','hundido','fuerte',112,LAm,1),('hundido','peso','groove',106,REm,1),('peso','sol','divertido',108,LAm,1),('sol','luna','groove',104,TEN,1),('luna','repaso','espacio',96,LAm,1),('repaso','pasos','fuerte',116,TEN,1),('pasos','madrid','crece',118,LAm,1.03),('madrid','camino','final_feliz',116,DOM,1.15),('camino','final','divertido',108,LAm,1),('final',None,'espacio',90,LAm,1.05)]
    G=compone(T,[(I(a),I(b) if b else T,*q) for a,b,*q in SEC],[(L('salto',1,-.35),.5),(L('sonido',1,-1.0),.6),(L('bulto',3),.55),(I('madrid'),.35),(I('titulo'),.22),(L('bici',1,.12),.4),(I('suave')+10.6,.35)])
    # baja al hablar y sube en los huecos; el volumen final se mide contra la voz en la banda que sí suena en un móvil
    bm=lambda x:np.sqrt((sosfilt(butter(2,[300,6000],'band',fs=sr,output='sos'),x)[av>.02]**2).mean());G*=(1-.42*lo(2.2))[:,None];G*=bm(v)/bm(G.mean(1))*10**(-float(sys.argv[6] if len(sys.argv)>6 else 11)/20)
M*=(.85 if MUS else 1);X=np.tanh((M*du[:,None]+G)*1.05)*.8/(1 if not MUS else .8)+v[:,None];X*=np.clip((T-t)/.35,0,1)[:,None]
if MUS:X=np.where(np.abs(X)>.72,np.sign(X)*(.72+.25*np.tanh((np.abs(X)-.72)/.25)),X)
X=X/np.abs(X).max()*.89
if MUS:np.savez(S+'/pistas.npz',v=v[::3].astype('f4'),g=G.mean(1)[::3].astype('f4'),m=(M*du[:,None]).mean(1)[::3].astype('f4'))
wavfile.write(out,sr,(X*32767).astype(np.int16));print('ok',T,'s voz rms',round(float(np.sqrt((v**2).mean())),3),'fondo rms',round(float(np.sqrt(((M*du[:,None])**2).mean())),3))
