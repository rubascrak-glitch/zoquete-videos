"""Banda sonora del vídeo 02. python sonido.py S segundos salida.wav eventos.json subs.json"""
import sys,os,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../motor'));from efectos import *
S,T,out,ev,sub=sys.argv[1:6];ev=json.load(open(ev));sub=json.load(open(sub));z=Banda(S,float(T));L,I=z.L,z.I;z.ritmo(ev,sub)
# pantallas que se encienden y contadores
[z.tic(.35+k*.035,.03*(1-k/70),900+k*22,.6*(-1)**k) for k in range(60)];z.contador(I('gancho',.7),1.2);z.contador(L('gancho',1,1.8),1.1);z.pop(L('promesa',1,1.6),.2,300)
# despertador
t0=I('prisa');[z.tic(t0+k*.5,.09,1900 if k%2 else 2300) for k in range(14)]
for k in range(16):z.moneda(t0+.9+k*.055,.035,.3*(-1)**k)
z.error(L('prisa',2,1.98),.05)
z.contador(I('cuentas',3.5),1.3);z.contador(L('cuentas',1,.2),2.1,.028);z.contador(L('media',1,1.4),1.6);z.contador(L('fila',1),.6)
[z.pop(I('normal',.15+i*.25),.16,320+i*60) for i in range(3)];z.error(I('normal',1.6),.05)
[z.pop(I('tema',2.2+i*.17),.09,350+(i*7%5)*55,.5*(-1)**i) for i in range(16)];[z.pop(I('historia',.35+i*.15),.10,300+i*40) for i in range(5)];z.pop(L('historia',1,.9),.2,260)
# pasitos del muñeco hacia la puerta sin cola
[z.tic(I('raros',5.7+k*.39),.05,700,.3) for k in range(13)];z.campana(I('raros',11.1),.08,84)
z.aspa=lambda t:(z.raya(t,.13,.15),z.raya(t+.16,.13,.15));z.aspa(I('persona',2.5))
for k in range(8):z.moneda(I('dinero',3.4+k*.16),.09,-.4)
for k in range(42):z.moneda(L('dinero',1,.0)+k*.05,.055,.4)
b=L('pata',2);[z.raya(b+q,.3,.13) for q in(1.0,1.7,2.5,3.6,4.6)];z.aspa(I('desmiente',4.5));[z.pon(z.soplo(.35),I('nueva',q-.15),.2,p) for q,p in((1.3,-.5),(3.2,.5))];z.campana(L('nueva',1,.5),.08)
[z.pop(L('clics',1,1+i*.09),.10,330+i*18) for i in range(10)];[z.tic(I('prueba',q),.13,1500) for q in(0,.7,1.2)];z.campana(I('prueba',1.7),.09);z.pon(z.soplo(.25),I('prueba',2.65),.2);z.pop(L('prueba',1,.9),.22,240);z.error(L('prueba',1,2.0),.07)
b=L('frase',2);[z.pop(b+q,.2,m) for q,m in((.4,330),(1.4,370),(2.2,420))];[z.tic(b+3.4+k*.2,.05,800,.3+k*.05) for k in range(12)]
z.papel(L('deber',1,.1),.2);z.papel(L('examen',1),.2);z.papel(L('mito',2),.2);z.raya(I('tachada',2.25),.3,.24);z.aspa(I('examen',2.2))
# la música grave que no sale por el teléfono
u=U(6.6);x=np.sin(2*np.pi*55*u)*z.env(6.6,.3,.4);z.pon(x,L('movil',1,.1),.16)
[z.tic(L('cuanto',1)+k*.06,.06,1200+k*25) for k in range(28)];z.contador(L('semana',1,1.3),.7);z.contador(L('mes',1),1.2);z.contador(L('mes',1,2),1)
z.pop(I('causa',.2),.14);z.pop(I('causa',.5),.14,460);z.pop(I('causa',1.9),.2,250);b=I('noche');[z.tic(b+k*.5,.045,2100 if k%2 else 1700) for k in range(22)];[z.error(L('noche',2,q),.045) for q in(2.3,3.1,3.9,4.6)];[z.pop(b+9.4+q,.2,m) for q,m in((0,300),(.12,420))]
[z.pop(L('mito',1,1.2+i*.55),.14,300+i*25) for i in range(9)];[z.tic(I('reparto',.2+k*.05),.03,1000+k*30) for k in range(24)];z.pon(z.soplo(1.1),L('reparto',1),.14)
z.pon(z.golpe(1.2),I('empate',.7),.5);z.pon(z.golpe(1.2),I('empate',3.7),.5)
# prensa de la fábrica, una vez por vídeo que sale
d=z.P['serie']['dur']+3.6;x=fl(z.ru(d),60,300);z.pon(x/np.abs(x).max()*z.env(d,.3,.4),I('serie'),.12);[z.pon(z.golpe(.6),I('serie',.5+k),.26) for k in range(8)];[z.pon(z.golpe(.6),I('pensar',.4+k),.2) for k in range(3)]
[z.tic(I('pensar',5.2+k*.09),.06,1500-k*40) for k in range(24)]
z.contador(L('ia',1,2.6),1);z.contador(L('ia',1,5.6),.8);z.contador(L('susto',1,1.9),1.1);z.contador(I('setenta',.4),1.8,.03);[z.tic(L('setenta',1)+k*.028,.03,700) for k in range(50)];z.contador(I('record',1.6),2);z.contador(L('record',1,.2),1.2)
for i in(2,5,8):[z.moneda(I('pagar',2.6+i*.16+k*.13),.085,(i-5)*.12) for k in range(7)]
z.contador(L('pregunta',0,.2),2.2);z.subida(L('dos',0,.1),2.2,.30);[z.tic(I('tarde',.2+k*.03),.03,1100+k*12) for k in range(50)];[z.tic(L('rendirse',0,6.7)+k*.045,.04,900+k*25,.5*(-1)**k) for k in range(44)];[z.campana(L('rendirse',1,1.0)+i*.1,.09,76+m) for i,m in enumerate((0,4,7,12))]
# las partes con el vídeo 1
[z.pon(z.soplo(.7),q,.22) for q in(I('persona',3.7),I('mia',.2),I('final',2.3))];z.campana(L('final',1,.2),.08,81)
SEC=[('gancho','cero','crece',116,LAm,1),('cero','prisa','divertido',106,LAm,1),('prisa','media','intriga',112,TEN,1.05),('media','ojo','groove',108,LAm,1),('ojo','tema','espacio',96,LAm,1),('tema','relato','divertido',110,DOM,1),('relato','dinero','groove',106,LAm,1),('dinero','pata','bossa',112,JAZ,1),
('pata','nueva','divertido',108,LAm,1),('nueva','frase','groove',110,DOM,1),('frase','movil','fuerte',114,LAm,.95),('movil','cuanto','espacio',92,REm,1),('cuanto','causa','fuerte',116,LAm,1),('causa','noche','divertido',104,JAZ,1),('noche','mito','bossa',100,JAZ,1),('mito','serie','fuerte',118,LAm,1),
('serie','susto','intriga',108,TEN,1),('susto','pagar','fuerte',118,TEN,1),('pagar','recuerda','groove',106,REm,1),('recuerda','pregunta','divertido',110,LAm,1),('pregunta','tarde','intriga',104,TEN,1),('tarde','final','final_feliz',112,DOM,1.1),('final',None,'crece',116,LAm,1)]
z.mezcla(out,SEC,[(L('gancho',2,.02),.3),(L('prisa',2,1.95),.35),(L('explote',1,1.2),.35),(L('mia',0,1.5),.3),(L('empate',2),.5),(L('susto',1,.75),.3),(L('dos',0,.1),.9),(L('tachada',0,2.3),.25)])
