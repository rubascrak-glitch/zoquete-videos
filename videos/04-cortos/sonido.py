"""Banda sonora de un corto: los efectos salen de lo que aparece en pantalla y la música cambia en cada parte.
python sonido.py S segundos salida.wav ev.json subs.json n"""
import sys,os,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../motor'));from efectos import *
S,T,out,ev,sub,N=sys.argv[1:7];N=int(N);ev=json.load(open(ev));sub=json.load(open(sub));z=Banda(S,float(T));L=z.L
z.ritmo(dict(hit=[[q,.8] for q in ev['hit']],cortes=ev['cortes'],pun=[],pasos=ev['pasos']),sub)
for j,q in enumerate(ev['cam']):z.pon(z.soplo(.34),q-.12,.13,(-1)**j*.4)
sel=[q for t,q,x in ev['ev'] if t=='sello'];ult=-1;k=0
for t,q,x in ev['ev']:
    if t=='pop' and all(abs(q-s)>.06 for s in sel) and q-ult>.05:z.pop(q,.15,290+(k*53)%210,.35*(-1)**k);ult=q;k+=1
    elif t=='cruz':z.raya(q,.13,.15);z.raya(q+.13,.13,.15);z.error(q+.05,.045)
    elif t=='sello':z.pon(z.golpe(.6),q+.04,.34);z.papel(q+.03,.12)
    elif t=='cuenta':z.contador(q,x);z.campana(q+x,.08)
def mu(d=1.1,f0=118):
    u=U(d);f=f0*(1+.16*np.sin(np.pi*np.minimum(1,u/d*1.15))+.012*np.sin(2*np.pi*5.5*u));ph=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(ph*k)/k**.8 for k in range(1,16));x=fl(x,140,650)+.35*fl(x,900,1500);return x/np.abs(x).max()*z.env(d,.16,.4)
D=lambda p,i:z.P[p]['lin'][i][1]
if N==2:z.pon(mu(.9),L('cama',1,1.4),.20,-.3);z.pon(mu(.8,130),L('truco2',2,D('truco2',2)*.9),.17,.3);z.tic(L('clic',1)+D('clic',1)*.86,.3,1500)
if N==3:
    [z.tic(L('g3',1,.15)+i*D('g3',1)*.13,.22,1100) for i in range(7)]
    q=L('truco3',1)+D('truco3',1)*.72;[z.pon(z.golpe(.22),q+i*.21,.34) for i in range(3)]
if N==6:[z.pon(z.golpe(.5),L('fabrica')+.37+i*.75,.2) for i in range(4)]
Q={1:[('g1','fuga','crece',118,LAm,1),('fuga','truco1','groove',112,LAm,1),('truco1','cierre1','fuerte',116,REm,.95),('cierre1',None,'final_feliz',112,DOM,1)],
2:[('g2','cama','intriga',108,TEN,1),('cama','truco2','divertido',112,LAm,1),('truco2','cierre2','groove',112,DOM,1),('cierre2',None,'final_feliz',112,DOM,1)],
3:[('g3','ctx3','crece',118,LAm,1),('ctx3','truco3','intriga',108,TEN,1),('truco3','cierre3','fuerte',116,LAm,.95),('cierre3',None,'final_feliz',112,DOM,1)],
4:[('g4','deuda','intriga',108,TEN,1),('deuda','truco4','divertido',112,LAm,1),('truco4','cierre4','fuerte',116,REm,.95),('cierre4',None,'final_feliz',112,DOM,1)],
5:[('g5','ctx5','divertido',112,LAm,1),('ctx5','truco5','bossa',108,JAZ,1),('truco5','cierre5','fuerte',116,LAm,.95),('cierre5',None,'final_feliz',112,DOM,1)],
6:[('g6','truco6','fuerte',118,LAm,1),('truco6','fuentes6','divertido',112,LAm,1),('fuentes6','cierre6','groove',112,DOM,1),('cierre6',None,'final_feliz',112,DOM,1)]}[N]
z.mezcla(out,Q,[(L('cama',1,1.05),.35)] if N==2 else [(L('pago4',1),.3)] if N==4 else [])
