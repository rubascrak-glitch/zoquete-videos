"""Banda sonora sobria de un corto profesional: golpes graves, aire en las transiciones, tecleo, clics y rodillos de cifras.
python sonido_pro.py S segundos salida.wav ev.json n"""
import sys,os,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../motor'));from efectos import *
S,T,out,ev,N=sys.argv[1:6];N=int(N);T=float(T);ev=json.load(open(ev));z=Banda(S,T);L=z.L
def aire(d=.5):u=U(d);x=fl(z.ru(d)[:len(u)],180,1500)*np.sin(np.pi*np.clip(u/d,0,1))**2.4;y=fl(z.ru(d)[:len(u)],1500,6500)*np.sin(np.pi*np.clip(u/d,0,1))**4*.3;x=x/np.abs(x).max()+y/np.abs(y).max()*.35;return x/np.abs(x).max()
def grave(d=.9):u=U(d);x=np.sin(2*np.pi*(46*u+90*(1-np.exp(-u*14))/14))*np.exp(-u*5)+.22*fl(z.ru(d)[:len(u)],900)*np.exp(-u*30);return x/np.abs(x).max()
def raton():u=U(.09);a=fl(z.ru(.09)[:len(u)],1800,7000);x=a*np.exp(-u*170)+.6*np.roll(a*np.exp(-u*220),int(.055*sr));return x/np.abs(x).max()
def tecla():u=U(.05);x=fl(z.ru(.05)[:len(u)],900,5200)*np.exp(-u*130);return x/np.abs(x).max()
def nota(m,d=1.1):u=U(d);w=2*np.pi*440*2**((m-69)/12)*u;return (np.sin(w)+.3*np.sin(2*w)*np.exp(-u*4)+.12*np.sin(3*w)*np.exp(-u*9))*np.exp(-u*4.2)*np.clip(u/.006,0,1)
ult={};puede=lambda k,q,m:q-ult.get(k,-9)>m and not ult.__setitem__(k,q);j=0
for t,q,x in sorted(ev,key=lambda e:e[1]):
    j+=1;p=.4*(-1)**j
    if t=='corte' and puede('c',q,.3) and q>.2:z.pon(aire(.55),q-.22,.17,p)
    elif t in('entra','texto') and puede('e',q,.22):z.pon(aire(.34),q-.04,.055,p)
    elif t=='fila' and puede('f',q,.08):z.pon(aire(.26),q-.05,.10,p);z.pon(nota(76+2*(j%3),.5),q+.02,.030,p)
    elif t in('golpe','tapa') and puede('g',q,.25):z.pon(grave(),q,.42);z.pon(nota(69,1.4),q,.035)
    elif t=='clic' and puede('k',q,.08):z.pon(raton(),q,.17,.1)
    elif t=='teclea':
        k=0;a=q
        while a<q+x:z.pon(tecla(),a,.055+.035*z.R.random(),.3*z.R.uniform(-1,1));a+=z.R.uniform(.045,.095)
    elif t=='rueda':
        for k in range(26):f=(k/25)**.62;g=q+x*(.12+.80*f);z.tic(g,.030+.02*k/25,1900+500*(k%2),p*.5)
        z.pon(grave(.6),q+x*.94,.22);z.pon(nota(81,1.2),q+x*.94,.035)
    elif t in('traza','sube','baja') and puede('t',q,.3):
        u=U(max(.4,x));f=(260+380*(u/x)**1.5) if t=='sube' else (520-280*np.clip(u/x,0,1));z.pon(np.sin(2*np.pi*np.cumsum(f)/sr)*z.env(max(.4,x),.1,.25)[:len(u)],q,.020)
    elif t=='raya':z.raya(q,.32,.12)
    elif t=='tic':z.tic(q,.20,1300)
if N==3:
    q=L('truco3',1)+z.P['truco3']['lin'][1][1]*.80;[z.pon(z.golpe(.22),q+i*.20,.30) for i in range(3)]
    u=U(8.4);w=fl(z.ru(8.4),300,1100)*(.6+.4*np.sin(2*np.pi*.23*u));z.pon(w/np.abs(w).max()*z.env(8.4,.8,.8),z.I('frio'),.06)
z.subida(z.I('cierre%d'%N),1.1,.10)
Q={1:[('g1','fuga','intriga',108,TEN,1),('fuga','truco1','groove',108,LAm,.95),('truco1','cierre1','crece',112,REm,.9),('cierre1',None,'espacio',104,DOM,1)],
2:[('g2','cama','espacio',100,TEN,1),('cama','clic','intriga',104,TEN,1),('clic','cierre2','groove',108,LAm,.95),('cierre2',None,'espacio',104,DOM,1)],
3:[('g3','ctx3','crece',112,LAm,.95),('ctx3','truco3','espacio',98,REm,1),('truco3','cierre3','groove',108,LAm,.95),('cierre3',None,'espacio',104,DOM,1)],
4:[('g4','deuda','intriga',104,TEN,1),('deuda','truco4','espacio',100,REm,1),('truco4','cierre4','groove',108,LAm,.95),('cierre4',None,'espacio',104,DOM,1)],
5:[('g5','ctx5','intriga',104,TEN,1),('ctx5','truco5','espacio',100,LAm,1),('truco5','cierre5','groove',108,LAm,.95),('cierre5',None,'espacio',104,DOM,1)],
6:[('g6','seis_s','intriga',108,TEN,1),('seis_s','fuentes6','groove',108,LAm,.95),('fuentes6','cierre6','crece',112,DOM,.9),('cierre6',None,'espacio',104,DOM,1)]}[N]
z.mezcla(out,Q,[(L('cama',1,z.P['cama']['lin'][1][1]*.45),.35)] if N==2 else [(L('pago4',1),.3)] if N==4 else [],12.5)
