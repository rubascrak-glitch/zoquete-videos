"""Banda sonora del vertical: los efectos salen solos de lo que aparece en pantalla (vertical.js lista). python sonido.py S segundos salida.wav ev.json subs.json"""
import sys,os,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../motor'));from efectos import *
S,T,out,ev,sub=sys.argv[1:6];ev=json.load(open(ev));sub=json.load(open(sub));z=Banda(S,float(T));L,I=z.L,z.I
z.ritmo(dict(hit=[[q,.8] for q in ev['hit']],cortes=ev['cortes'],pun=[],pasos=ev['pasos']),sub)
for j,q in enumerate(ev['cam']):z.pon(z.soplo(.34),q-.12,.13,(-1)**j*.4)
sel=[q for t,q,x in ev['ev'] if t=='sello'];cu=[q for t,q,x in ev['ev'] if t=='cuenta'];ult=-1;k=0
for t,q,x in ev['ev']:
    if t=='pop' and all(abs(q-s)>.06 for s in sel) and q-ult>.05:z.pop(q,.15,290+(k*53)%210,.35*(-1)**k);ult=q;k+=1
    elif t=='cruz':z.raya(q,.13,.15);z.raya(q+.13,.13,.15);z.error(q+.05,.045)
    elif t=='sello':z.pon(z.golpe(.6),q+.04,.34);z.papel(q+.03,.12)
    elif t=='cuenta':z.contador(q,x);z.campana(q+x,.08)
def mu(d=1.1,f0=118):
    u=U(d);f=f0*(1+.16*np.sin(np.pi*np.minimum(1,u/d*1.15))+.012*np.sin(2*np.pi*5.5*u));ph=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(ph*k)/k**.8 for k in range(1,16));x=fl(x,140,650)+.35*fl(x,900,1500);return x/np.abs(x).max()*z.env(d,.16,.4)
z.pon(mu(.9),L('cama',1,1.5),.20,-.3);z.pon(mu(.7,150),L('vacas',0,.7),.16,.4);z.pon(mu(.8,130),L('vacas',2,1.2),.18)
z.tic(L('clic',1)+z.P['clic']['lin'][1][1]*.86,.3,1500)
b=L('tijera',0,.7);[z.papel(b+i*.28,.12) for i in range(5)];u=U(8.6);v=fl(z.ru(8.6),300,1100)*(.6+.4*np.sin(2*np.pi*.23*u));z.pon(v/np.abs(v).max()*z.env(8.6,.8,.8),I('frio'),.07)
b=L('fabrica');[z.pon(z.golpe(.5),b+.37+i*.75,.2) for i in range(4)];z.subida(L('solo',0,.05),2.0,.28)
SEC=[('gancho','uno','crece',118,LAm,1),('uno','dos','groove',112,LAm,1),('dos','cama','divertido',112,LAm,1),('cama','raro','intriga',108,TEN,1),('raro','tres','fuerte',116,LAm,.95),('tres','frio','divertido',112,DOM,1),('frio','relato','espacio',96,REm,1.05),('relato','cuatro','groove',112,LAm,1),
('cuatro','tijera','intriga',108,TEN,1),('tijera','cinco','fuerte',116,REm,.95),('cinco','abuelos','divertido',112,LAm,1),('abuelos','suerte','bossa',108,JAZ,1),('suerte','seis','fuerte',118,LAm,1),('seis','gurus','groove',112,DOM,1),('gurus','fila','intriga',108,TEN,1),('fila','vacas','final_feliz',112,DOM,1.05),('vacas','final','divertido',114,LAm,1),('final',None,'crece',118,LAm,1)]
z.mezcla(out,SEC,[(L('cama',1,1.15),.4),(L('solo',0,.02),.8),(L('suerte',2),.25)])
