"""Banda sonora del vídeo 02. python sonido.py S segundos salida.wav eventos.json subs.json"""
import sys,os,json;sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../motor'));from efectos import *
S,T,out,ev,sub=sys.argv[1:6];ev=json.load(open(ev));sub=json.load(open(sub));z=Banda(S,float(T));L,I=z.L,z.I;z.ritmo(ev,sub)
z.aspa=lambda t:(z.raya(t,.13,.15),z.raya(t+.16,.13,.15));z.visto=lambda t:z.pop(t,.16,520)
# pantallas que se encienden y contadores
[z.tic(.2+k*.035,.03*(1-k/70),900+k*22,.6*(-1)**k) for k in range(60)];z.contador(L('gancho',1,1.4),1.5)
[z.aspa(L('promesa',1,q)) for q in(1.9,2.8)];[z.pop(L('promesa',1,.2+i*.25),.16,300+i*60) for i in range(3)]
[z.aspa(L('quien',1,q)) for q in(.2,1.0,1.7)]
[z.pop(I('horas',q),.2,280) for q in(1.6,2.9)];z.contador(L('horas',1,.3),1.1);z.campana(L('horas',1,1.4),.08);z.contador(L('horas',2,2.6),1.7,.03)
[z.raya(L('falla',1,q),.3,.13) for q in(1.5,2.9)];t0=L('falla',1);[z.tic(t0+k*.5,.07,1900 if k%2 else 2300) for k in range(11)]
[z.pop(I('studio',q),.16,m) for q,m in((1.2,300),(2.0,380))];z.contador(L('studio',2,.5),1.9,.025)
z.pop(L('comparo',1,.4),.18,240);z.pop(L('comparo',1,3.4),.22,320)
# el título se escribe a máquina y se subraya
b=L('titulo',1);[z.tic(b+k*.0593,.06,1500+(k*37%5)*90,.2*(-1)**k) for k in range(54)];z.papel(b+3.3,.12)
[z.raya(q,.4,.11) for q in(I('partes',1.2),L('partes',1,1.0),L('partes',2,.4))]
[z.aspa(q) for q in(L('navidad',1,.2),L('navidad',1,1.1))];z.contador(L('navidad',2),1);z.pon(z.golpe(.8),I('giro',.05),.4);z.error(L('giro',1,.02),.09)
[z.visto(L('bano',1,q)) for q in(.2,.5,.8)];z.error(L('bano',2,.6),.05);[z.pop(I('justo',q),.16,m) for q,m in((1.2,300),(3.0,360))]
# sirena de juguete
b=L('miniatura',1,2.9);u=U(2.4);f=np.where((u*2.1).astype(int)%2==0,660,495);x=np.sin(2*np.pi*np.cumsum(f)/sr)*z.env(2.4,.4,.7);z.pon(x,b,.05,.3)
z.papel(I('barreno',.15),.2);z.pop(I('barreno',2.7),.18,260);z.pon(z.golpe(.6),L('barreno',1,1.4),.3)
[z.pop(I('porque',.2+i*.18),.14,300+i*45,.5*(-1)**i) for i in range(7)];z.tic(L('porque',1,1.4),.25,1500);z.campana(L('porque',1,1.42),.1)
# un mugido corto, sintético
def mu(d=1.1,f0=118):
    u=U(d);f=f0*(1+.16*np.sin(np.pi*np.minimum(1,u/d*1.15))+.012*np.sin(2*np.pi*5.5*u));ph=2*np.pi*np.cumsum(f)/sr;x=sum(np.sin(ph*k)/k**.8 for k in range(1,16));x=fl(x,140,650)+.35*fl(x,900,1500);return x/np.abs(x).max()*z.env(d,.16,.4)
z.pon(mu(),L('vacas',1,1.35),.22,-.4);z.pon(mu(.8,140),I('verdad',5.6),.12,.5);z.pop(L('verdad',1,2.2),.18,420)
z.papel(I('regla',.15),.22);z.tic(L('regla',1),.2,1300);z.tic(L('regla',1,1.4),.2,900);z.raya(I('letras',.7),.4,.13);[z.pop(L('letras',1,q),.16,m) for q,m in((.2,300),(1.4,380))];z.pop(I('sello',1.2),.14,520)
b=L('frase',1);[z.pop(b+q,.2,m) for q,m in((.4,330),(1.1,370),(1.8,420))];[z.tic(b+3.2+k*.2,.05,800,.3+k*.05) for k in range(12)]
[z.tic(I('frio',k*6.6/7),.12,1700) for k in range(1,8)];u=U(9.6);v=fl(z.ru(9.6),300,1100)*(.6+.4*np.sin(2*np.pi*.23*u));z.pon(v/np.abs(v).max()*z.env(9.6,1.2,1),I('frio'),.075)
[z.pop(I('voz',q),.15,m) for q,m in((.1,300),(.8,380))];z.raya(I('casa',2.3),.35,.13);[z.pop(I('casa',5+i*.12),.11,300+i*40) for i in range(7)];z.contador(I('relato',.8),1.2);z.contador(L('relato',2,3.0),.9)
z.papel(L('medio',1,2.7),.18);z.pop(I('deuda',1.7),.18,420);[z.pop(L('deuda',1,q),.15,m) for q,m in((.2,300),(1.6,340),(3.5,380))];z.contador(I('cuando',.15),.9);z.pon(z.golpe(.6),I('luego',1.5),.3);z.tic(I('luego',1.52),.25,2600);z.campana(L('luego',1,.05),.08)
[z.pop(I('capitulos',q),.17,300+i*35) for i,q in enumerate((.65,1.75,3.05,4.35,5.55))];z.campana(I('capitulos',6.95),.07);[z.pop(L('capitulos',1,q),.17,m) for q,m in((.4,300),(2.7,340),(4.7,380))]
[z.papel(L('tijera',1,.25+i*.12),.12) for i in range(4)];z.error(L('tijera',1,.95),.06);z.pon(z.soplo(.7),L('tijera',1,1.8),.24)
z.pop(L('final5',1,.3),.18);[z.pop(I('abuelos',q),.18,m) for q,m in((3.1,300),(3.9,360))];z.aspa(L('abuelos',1,.6));z.visto(L('abuelos',1,2.1));z.contador(I('comentarios',.2),1.2);[z.pop(L('comentarios',1,q),.18,300+i*35) for i,q in enumerate((.5,2.2,4.0,5.8,7.0))]
[z.pop(L('suerte',2,q),.2,m) for q,m in((2.0,300),(5.0,340),(8.2,380))]
z.pop(I('clonar',2.6),.18);z.visto(L('clonar',1,1.4));z.aspa(L('clonar',1,2.7))
# la prensa de la fábrica
d=I('serie',4.2)-L('clonar',1);x=fl(z.ru(d),60,300);z.pon(x/np.abs(x).max()*z.env(d,.3,.4),L('clonar',1),.11);[z.pon(z.golpe(.6),L('clonar',1,.5+k),.22) for k in range(int(d))];z.error(I('serie',5.3),.08)
[z.visto(q) for q in(I('honesto',1.4),I('honesto',2.7),L('honesto',1,1.6))];z.campana(L('honesto',2,1.6),.07)
z.contador(L('pregunta',0,.2),2.2);z.subida(L('dos',0,.1),2.2,.30);[z.tic(I('tarde',.2+k*.03),.03,1100+k*12) for k in range(50)]
z.contador(I('normal',4.1),.8);z.campana(L('normal',2,2.6),.07,72);[z.pop(L('normal',2,3.6+i*.07),.1,300+i*30) for i in range(9)];[z.tic(L('rendirse',0,2.2)+k*.045,.04,900+k*25,.5*(-1)**k) for k in range(28)];[z.campana(L('rendirse',1,1.0)+i*.1,.09,76+m) for i,m in enumerate((0,4,7,12))]
# fuego de paja bajo el suelo
def fuego(d):
    x=fl(z.ru(d),200,1800)*.25;r=np.random.default_rng(4);
    for q in r.uniform(0,d-.05,int(d*16)):
        i=int(q*sr);n=int(.012*sr);x[i:i+n]+=r.normal(0,1,n)*np.exp(-np.arange(n)/n*5)*r.uniform(.6,2)
    return x/np.abs(x).max()*z.env(d,.6,.8)
z.pon(fuego(11.5),L('gloria',1,1.5),.16);z.pon(fuego(8.4),I('barreno'),.10);z.pon(fuego(9.2),I('bano'),.10)
for k in range(24):z.moneda(L('final',1,.4+k*.13),.075,.4*(-1)**k)
SEC=[('gancho','quien','crece',116,LAm,1),('quien','falla','groove',108,LAm,1),('falla','comparo','fuerte',114,LAm,.95),('comparo','navidad','intriga',106,TEN,1.05),('navidad','bano','bossa',108,JAZ,1),('bano','miniatura','intriga',108,TEN,1),
('miniatura','vacas','groove',112,LAm,1),('vacas','regla','divertido',108,LAm,1),('regla','frase','groove',110,DOM,1),('frase','frio','divertido',110,LAm,1),('frio','casa','espacio',92,REm,1.05),('casa','medio','groove',108,LAm,1),('medio','deuda','intriga',104,TEN,1),
('deuda','capitulos','fuerte',114,REm,.95),('capitulos','final5','divertido',112,LAm,1),('final5','suerte','bossa',104,JAZ,1),('suerte','nadie','fuerte',116,LAm,1),('nadie','honesto','intriga',110,TEN,1.05),('honesto','prueba','groove',104,DOM,1),
('prueba','gurus','divertido',112,LAm,1),('gurus','normal','intriga',104,TEN,1),('normal','gloria','espacio',96,DOM,1.05),('gloria','final','final_feliz',112,DOM,1.1),('final',None,'crece',116,LAm,1)]
z.mezcla(out,SEC,[(L('gancho',1,1.35),.3),(L('vacas',1,.55),.45),(L('giro',1,-.2),.35),(L('clonar',1,-.15),.3),(L('dos',0,.1),.9),(L('suerte',3),.3),(L('cuando',1,-.1),.25)])
