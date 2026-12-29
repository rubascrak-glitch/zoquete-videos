# ZOQUETELANDIA, episodio 2: «Prohibido hacer ruido» (continuacion de los dobles) (horizontal, largo). Sigue la serie «Día N».
import json,os
VOZ=.82;VELOZ=1.0;AIRE=1.0;PAUSA=.19;CLARA=1;TOMAS=6
AGUDO={'N':3.5,'P':2.5,'D':1.5,'I':2,'E':3,'A':1.5,'O':.5}
SID={'T':8,'M':8,'P':6,'D':8,'I':9,'E':8,'A':1,'O':9,'C':3,'X':0,'Z':7}
VEL={'M':[.98,.92,1.04,.9],'P':[1.3,1.24,1.36,1.18],'D':[1.12,1.18,1.06,1.22],'I':[1.12,1.06,1.18,1.0],'E':[1.3,1.24,1.36,1.18],'A':[1.2,1.14,1.26,1.1],'O':[1.16,1.1,1.22,1.05],'C':[1.12,1.06,1.18,1.0],'X':[1.16,1.1,1.22,1.05],'Z':[1.24,1.18,1.3,1.12]}
TONO={'M':90}
SID.update({'Q':7,'L':3,'B':1,'F':8,'U':9})
AGUDO.update({'L':3,'B':-1,'F':-1,'U':-1.5})
VEL.update({'Q':[1.14,1.06,1.2,1.0],'L':[1.24,1.18,1.3,1.12],'B':[1.2,1.14,1.26,1.1],'F':[1.16,1.1,1.22,1.05],'U':[1.14,1.08,1.2,1.02]})
DICE={'Aidnaleteuqoz':'Áidna lete úcoz'}
SID.update({'G':0,'C':4,'W':7})
AGUDO.update({'G':4,'C':3})
VEL.update({'G':[1.1,1.04,1.16,1.0],'C':[1.34,1.28,1.4,1.22],'W':[1.14,1.06,1.2,1.0]})
TONO['W']=88
G_=[
# --- gancho
('a1','N','En este pueblo, está prohibido hacer ruido.',.35),
('a2','N','Este vecino se come una patata frita.',.75),
('a3','N','Pues ya no está.',.4),
('a4','N','Si haces ruido, el suelo se abre, y caes debajo del pueblo. Y en tu lugar, sube otro igual que tú. Pero que nunca habla.',.35),
('a5','N','Y cuando hayan caído todos, la tapa se cierra para siempre.',.4),
('a6','N','La norma la ha puesto el alcalde. Pero míralo bien. Porque ese, no es el alcalde.',.6),
('a7','N','Cuenta los vecinos que veas caer. Al final te digo cuántos eran.',.5),
# --- la situacion
('t1','N','Esto es Zoquetelandia. El pueblo donde cada vecino es una persona que se ha suscrito.',.4),
('b1','N','Y este es Zoquete, el alcalde de verdad. Vive debajo del pueblo. Al revés.',.3),
('b2','Z','¿Hola? ¡Que yo soy de arriba!',.35),
('b3','N','Hace tres noches, su doble le quitó el sitio. Y no se ha dado cuenta nadie.',.35),
('b4','N','Bueno. Nadie, menos Leyla.',.35),
('b5','L','Yo me di cuenta el primer día.',.3),
('b6','N','¿Y por qué no dijiste nada?',.3),
('b7','L','Porque está prohibido.',.45),
# --- vivir sin ruido
('c1','N','Así se vive en un pueblo sin ruido. Solo se puede susurrar. Y todos andan con almohadas en los pies.',.35),
('c2','N','Los cumpleaños se cantan por dentro.',.9),
('c3','N','Y el gallo da los buenos días por escrito.',.5),
('c3b','N','Si llegan tarde, llaman a la puerta por carta.',.45),
('c3c','N','Y cuando dos vecinos discuten, se miran. Muy mal. Durante horas.',.6),
('c4','N','Pero estar callado es dificilísimo.',.35),
('c5','N','Darlex, el rey, se agacha a recoger un calcetín.',.35),
('c6','N','Y se le cae la corona.',.55),
('c7','D','Uy.',.6),
('c8','N','Uno que cae. Y otro que sube.',.5),
('c9','N','Mateo lleva toda la vida buscando su linterna. Y hoy, por fin...',.3),
('c10','O','¡La encontré!',.6),
('c11','N','Y la ha vuelto a perder.',.5),
('c12','N','A Nico le pica la nariz. Quiere estornudar.',.3),
('c13','N','Aguanta. Aguanta. Aguanta.',.4),
('c14','N','¡Y lo consigue!',.35),
('c15','A','¡Salud, Nico!',.6),
('c16','N','La abuela siempre ha sido muy educada.',.5),
('c17','N','Y por cada vecino que cae, sube su doble. Que ni saluda, ni canta, ni paga el café.',.5),
# --- el plan
('d1','N','Leyla mira la plaza. Cada día hay menos vecinos de los suyos, y más de los otros.',.35),
('d2','L','Y la culpa es mía.',.3),
('d3','N','Porque fue Leyla la que subió al Zoquete equivocado.',.3),
('d4','L','Eran iguales. Y yo no veo.',.4),
('d4b','N','Es que Leyla lleva gafas, pero sin gafas. Es largo de explicar.',.45),
('d5','N','Hay que bajar a buscar al de verdad. Y tiene que ser esta noche. Porque el alcalde ha puesto otro cartel.',.35),
('d6','N','Mañana, cuando salga el sol, se cierra la puerta de abajo. Para siempre.',.45),
('d7','N','Pero para llegar a la fuente, hay que cruzar la plaza. Y el alcalde la ha llenado de patatas fritas.',.4),
('d8','N','Leyla necesita a alguien que ande sin hacer ruido. Así que busca en los comentarios.',.35),
('d9','N','Y encuentra este. Yo, una chica gata. Y que se llame Misty.',.3),
('d10','N','Concedido.',.4),
('d11','G','Hola.',.4),
('d12','L','¿Alguien ha dicho algo?',.35),
('d13','N','Misty no hace ruido ni cuando habla.',.5),
# --- la chismosa
('e1','N','Y de los comentarios salió otra vecina. La chismosa del pueblo.',.3),
('e2','C','Yo sé una cosa.',.25),
('e3','L','¿Qué cosa?',.25),
('e4','C','No la puedo decir.',.35),
('e5','N','La chismosa lo sabe todo. Y lleva tres días sin contárselo a nadie.',.35),
('e6','N','Acuérdate de ella. Porque va a explotar.',.5),
# --- cruzar la plaza
('f1','N','Es de noche. Leyla y Misty empiezan a cruzar.',.4),
('f2','N','Un paso.',.55),
('f3','N','Otro paso.',.55),
('f4','N','Leyla no ve las patatas. Así que Misty se las va apartando con la cola.',.35),
('f5','N','Y de repente, se enciende una luz.',.35),
('f6','Q','¿Quién anda ahí?',.4),
('f7','N','No respira nadie. Tú tampoco. Aguanta la respiración. Tres. Dos. Uno.',.5),
('f8','G','Miau.',.5),
('f9','Q','Ah. Es un gato. Adiós, gato.',.45),
('f10','N','Ya casi están. Solo falta un paso. Y ese paso, lo da Leyla.',.95),
('f11','L','Uy.',.6),
# --- el monstruo
('g1','N','Las dos caen. Y aterrizan encima del monstruo.',.3),
('g2','M','¡Otra vez! ¡Llevo todo el día igual!',.35),
('g3','L','Perdón. ¿Nos abre la gatera?',.3),
('g4','M','No. La gatera es para gatos. Y aquí nunca ha venido ninguno. En cien años.',.4),
('g5','N','Y entonces, Misty levanta una pata.',.3),
('g6','G','Miau.',.7),
('g7','M','¿Un gato?',.4),
('g8','N','El monstruo lleva cien años guardando una puerta para un gato. Y acaba de llegar.',.4),
('g9','M','Pasa. Pasa. La he limpiado todos los días.',.4),
('g10','L','¿Está usted llorando?',.25),
('g11','M','No. Es que se me ha metido una montaña en el ojo.',.4),
('g12','M','Daos prisa. Al salir el sol se cierra. Y tened cuidado. Porque ahí abajo se oye ruido.',.35),
('g13','L','¿Ruido? ¿En el pueblo del silencio?',.4),
# --- abajo
('h1','N','Caen hacia abajo. Caen hacia arriba. Y esto, es lo que se encuentran.',.35),
('h2','E','¡Fiesta!',.5),
('h3','N','Todos los que han caído están aquí. Y han traído el ruido.',.35),
('h4','A','¡Más fuerte! ¡Que todavía me oigo pensar!',.35),
('h5','D','¡Coronas para todos!',.3),
('h6','O','¿Alguien ha visto mi linterna?',.35),
('h7','N','Y en medio de la fiesta, con una banda de alcalde, está Zoquete.',.3),
('h7b','N','Y ha puesto normas nuevas. Norma uno. Para saludar, se grita.',.25),
('h7c','A','¡Hola!',.25),
('h7d','E','¡Que estoy aquí al lado!',.35),
('h7e','N','Norma dos. Los regalos se quitan. Pero después, se devuelven.',.4),
('h7f','N','Y norma tres. El que no se ría, friega.',.45),
('h8','Z','¡Leyla! ¡Que me han votado!',.3),
('h9','L','¡Venimos a rescatarte!',.3),
('h10','Z','¿A rescatarme de qué?',.45),
('h11','N','Zoquete no quiere volver.',.35),
('h12','Z','Arriba no me votó nadie. Y aquí me ha votado hasta el cubo.',.35),
('h13','L','¡Pero arriba están cayendo todos!',.25),
('h14','Z','¡Pues mejor! ¡Más gente para la fiesta!',.9),
('h15','N','¿Has oído eso?',.4),
('h16','N','Este pueblo cuelga del de arriba, como una lámpara. Y cada vecino que cae, pesa un poco más.',.35),
('h17','N','Lo sujeta una raíz. Una sola. Y se está rompiendo.',.4),
('h18','G','Si cae uno más, se rompe.',.4),
('h18b','Z','¡Que no se mueva nadie!',.4),
('h18c','N','Y mil vecinos se quedan quietos, en mitad del baile. La abuela, con una pierna en el aire.',.35),
('h18d','A','¡Daos prisa! ¡Que me va a dar un tirón!',.4),
('h19','Z','¿Y quién queda arriba?',.35),
('h20','N','Arriba solo quedan dos. Periko, que duerme abrazado a un tambor.',.35),
('h21','N','Y la chismosa.',.7),
('h22','Z','¡Madre mía!',.4),
('h23','N','Hace falta gente arriba que no haga ruido. Así que si todavía no te has suscrito, suscríbete ahora. Muy despacito.',.5),
# --- subir
('i1','N','Zoquete, Leyla y Misty corren a la puerta. Y el monstruo los sube de un tirón.',.3),
('i2','M','El gato puede pasar las veces que quiera.',.4),
('i3','N','Salen a la plaza. Queda un minuto para que salga el sol.',.35),
('i4','N','Y allí está el otro. Esperándolo. Con todos sus vecinos callados.',.4),
('i5','N','Zoquete abre la boca para gritar. Y se la tapa.',.35),
('i6','N','Porque si grita, cae. Y si cae, se rompe todo.',.4),
('i7','Q','Adiós, Zoquete.',.35),
('i8','Z','Devuélveme mi pueblo.',.35),
('i9','Q','Te lo juegas. A un concurso de silencio. El primero que haga ruido, cae.',.4),
('i10','N','Zoquete no ha estado callado en su vida.',.35),
('i11','N','Y tú también juegas. Si haces un solo ruido, has perdido. Empieza ya.',.6),
# --- el concurso
('j1','N','Primera prueba. Comerse una patata frita.',.4),
('j2','N','El doble se la traga entera.',.5),
('j3','N','Y Zoquete la chupa. Hasta que se pone blanda.',.45),
('j4','N','Qué asco. Pero vale. Empate.',.4),
('j5','N','Segunda prueba. Cosquillas, con la cola de Misty.',.35),
('j6','N','El doble no se ríe desde hace cien años.',.35),
('j7','N','Y Zoquete se muerde una hoja. La suya.',.45),
('j8','N','Empate otra vez.',.35),
('j8b','N','¿Tú sigues callado? Porque te he oído respirar.',.5),
('j9','N','Tercera prueba. Un globo.',.35),
('j10','N','Se hincha. Y se hincha. Y se hincha.',.9),
('j11','N','Y en ese momento, se oye un ruido.',1.3),
('j12','N','No ha sido Zoquete. No ha sido el doble. Y no ha sido el globo.',.35),
('j13','N','Es Periko. Está roncando.',1.0),
('j14','N','Y el suelo empieza a abrirse, debajo de Periko.',.35),
('j15','N','Zoquete corre, y le tapa la nariz.',.4),
('j16','N','Y se cierra.',.4),
('j17','N','Pero al doble le tiembla un ojo. Lleva cien años oyendo ese ronquido.',.4),
('j18','N','Y Zoquete lo sabe. Así que lo mira. Sonríe. Y suelta la nariz.',1.5),
('j19','Q','¡Silencio!',.6),
('j20','N','Es el grito más fuerte que se ha oído nunca en este pueblo. Y lo ha dado el que puso la norma.',.35),
('j21','Q','¡Oh, no!',.5),
# --- el rescate
('k1','N','El suelo se abre. Pero si cae uno más, se rompe todo. Así que Zoquete salta, y lo agarra.',.35),
('k2','Q','¿Por qué me salvas?',.3),
('k3','Z','Porque tú eres yo. Y yo me caigo muy bien.',.45),
('k4','N','Pero pesan mucho. Y Zoquete se resbala. Hay que pedir ayuda. Y nadie puede gritar.',.35),
('k5','Q','¡Pues quito la norma! ¡Que alguien haga ruido!',.35),
('k6','N','Y en ese pueblo hay una vecina que lleva tres días esperando este momento.',.6),
('k7','C','¡El alcalde es falso! ¡Que hay dos! ¡Que tiene la hoja al revés! ¡Y la abuela se tiñe!',.4),
('k7b','A','¡Eso no hacía falta decirlo!',.45),
('k8','N','El grito despierta a Periko.',.3),
('k9','P','¡Uy! ¿Se puede tocar?',.4),
('k10','N','Y al ritmo del tambor, los vecinos callados agarran la cuerda. Y tiran.',.3),
('k11','H','hus hus hus hus hus hus hus hus',.3),
('k12','N','Una. Dos. Y tres.',.5),
# --- la paz
('m1','N','Y sale el sol.',.4),
('m2','Z','Oye. ¿Y por qué no dijiste que querías subir?',.3),
('m3','Q','Llevo cien años llamando a la puerta.',.35),
('m4','Z','Ah. Creíamos que eran las tuberías.',.45),
('m5','Q','Yo solo quería dormir. Una noche. Sin tambor.',.45),
('m6','N','Y a Zoquete nunca se le había ocurrido preguntárselo.',.4),
('m7','N','Así que escriben una norma nueva. Entre los dos.',.35),
('m8','N','De día, ruido. De noche, silencio. Y la gatera, siempre abierta.',.35),
('m9','M','Para el gato.',.4),
('m9b','N','El monstruo ha puesto un felpudo.',.5),
('m10','N','Los que cayeron, suben. Y cada vecino conoce a su doble.',.35),
('m10b','N','La abuela, todavía con la pierna en el aire.',.35),
('m11','A','¡Uy! ¡Qué señora más guapa!',.25),
('m12','B','Lo mismo digo.',.45),
('m13','N','Y esa noche, Periko toca el tambor. Con dos almohadas.',.5),
('m14','N','Y por primera vez en cien años, el doble de Zoquete se queda dormido.',.6),
# --- la cuenta
('n1','N','Y ahora, ¿los has contado?',.35),
('n2','N','Ian. Darlex. Mateo. La abuela. Leyla. Y Misty.',.35),
('n2b','N','El resto cayó cuando no mirabas.',.4),
('n3','N','Has visto caer a seis. Si te han salido siete, es por el doble. Y a ese lo agarraron antes de caer.',.4),
('n4','N','Escribe en los comentarios cuántos te han salido a ti. Sin mentir.',.6),
# --- la llamada
('o1','N','Es de noche. El pueblo duerme. Y alguien llama a la tapa.',1.7),
('o2','Z','¿No eres tú el que llama?',.35),
('o3','Q','Yo estoy aquí.',.6),
('o4','W','¡Zoquete! ¡Abre la tapa! ¡Soy Zoquete!',.7),
('o5','N','En el próximo vídeo, sabrás quién llama. Suscríbete, y comenta cómo quieres ser, si te atreves a bajar.',.4),
('o6','N','¡Y busca tu nombre, que ya vienen los vecinos!',12.0),
('o7','M','¿Y mi gato?',2.0),
]
K={k:i for i,(k,*_) in enumerate(G_)}
L=[(w,t,1,g) for _,w,t,g in G_]
json.dump([k for k,*_ in G_],open(os.path.dirname(os.path.abspath(__file__))+'/claves.json','w'))
HUS={K['k11']:3.4}
AVISO=-1
CALLA=[]
SINWH=1
SFX=[]
_=lambda n,k,w=None,o=0,g=.6,*r:SFX.append((n,K[k],w,o,g,*r))
TAM=lambda k,w,o,n,g=.5,p=.2:_('impact-medium-firm',k,w,o,g,n,p)
# noche
def TOC(k,w='fin',o=.2,g=1):
    for i in range(3):_('impact-deep-hard',k,w,o+.42*i,g);_('impact-heavy-hard',k,w,o+.42*i,.7*g)
RONQ=lambda k,w,o,v:_('ronq',k,w,o,.75*v)
# ---- efectos
CAE=lambda k,w='fin',o=.05:(_('click-latch-firm',k,w,o,.7),_('faller-1s-strong',k,w,o+.3,.6))
CRU=lambda k,o,g=1:(_('impact-light-hard',k,'fin',o,g),_('click-snap-firm',k,'fin',o+.02,g),_('click-snap-firm',k,'fin',o+.09,.8*g),_('mechanical-ratchet-heavy',k,'fin',o+.03,.5*g),_('boom-hit-soft',k,'fin',o,.5))
_('boom-hit-medium','a1',None,.0,.7);_('impact-heavy-firm','a1','prohibido',-.05,.35)
CRU('a2',.12);CAE('a3',None,-.25)
_('click-latch-firm','a4','abre',-.1,.7);_('whoosh-slow-medium','a4','caes',-.1,.6);_('appear-materialise','a4','sube',-.2,.4)
_('cinematic-slam-massive','a5','cierra',.08,1);_('bass-sub-drop-medium','a5','cierra',.1,.7);_('mechanical-lock-heavy','a5','siempre',-.1,.5)
_('whoosh-medium-soft','a6','míralo',-.15,.5);_('sting-bold-short','a6','ese',-.1,.45);_('boom-drop-strong','a6','ese',-.1,.6)
_('pop-large-in','a7',None,-.02,.5);_('celebration-popper','t1','zoquetelandia',-.1,.3);_('pop-large-in','t1','cada',-.1,.4)
_('whoosh-medium-medium','b1','revés',-.5,.6);_('boing','b2',None,-.1,.5);_('appear-materialise','b3',None,.1,.5);_('pop-medium-in','b4','leyla',-.05,.4)
_('foley-fabric-touch','c1',None,.3,.6,6,.5);_('foley-fabric-slide','c1','almohadas',0,.6,4,.4)
_('pop-small-in','c2','dentro',-.25,.5,5,.07);_('crick','c2','fin',.25,.25);_('whoosh-fast-soft','c3','escrito',-.4,.5);_('pop-large-in','c3','fin',.05,.5)
_('foley-paper-slide','c3b','carta',-.3,.8);_('crick','c3c','fin',.1,.25);_('time-clock-fast','c3c','durante',0,.4)
_('mechanical-ratchet-light','c5','agacha',0,.4)
for o,g in((.4,1),(.8,.6),(1.05,.4)):_('cinematic-metal-big','c6','cae',o,.7*g);_('dong','c6','cae',o,.5*g)
CAE('c7');_('appear-materialise','c8','otro',-.2,.5);_('shimmer-short-bright','c9','hoy',0,.4);CAE('c10');_('foley-plastic-touch','c11',None,.1,.7,3,.18);_('tromb','c11','fin',.05,.4)
_('riser-2s-soft','c13',None,.2,.5);_('impact-medium-firm','c13',1,0,.4);_('impact-medium-firm','c13',2,0,.5);_('notification-success-soft','c14',None,.2,.5);CAE('c15');_('tromb','c16','fin',.05,.4)
_('appear-materialise','c17',None,.1,.4,4,.28)
_('zip-out-medium','d3',None,0,.4);_('pop-medium-in','d4b','sin',-.1,.4);_('impact-heavy-hard','d5','otro',-.3,.7);_('mechanical-lock-heavy','d6','siempre',-.1,.5);_('foley-plastic-touch','d7','patatas',-.1,.6,5,.12)
_('digital-scan-subtle','d8','busca',0,.35);_('notification-message-in-clear','d9','yo',-.2,.6);_('appear-poof','d10','fin',-.1,.8);_('magic','d10','fin',.1,.5)
_('crick','d12','fin',.02,.2);_('digital-power-down','d13','fin',0,.35);_('pop-large-in','e1','chismosa',-.15,.5);_('time-timer','e5','tres',0,.35);_('time-clock-fast','e6','explotar',.4,.6)
_('foley-plastic-touch','f2','paso',.25,.5);_('foley-plastic-touch','f3','paso',.25,.5);_('foley-plastic-slide','f4','cola',-.3,.7,3,.45)
_('mechanical-switch-heavy','f5','luz',-.12,1);_('boom-hit-strong','f5','luz',-.08,.6)
for x in('tres','dos','uno'):_('impact-deep-firm','f7',x,-.05,.5)
_('pop-small-in','f8','fin',.05,.4);_('mechanical-switch-light','f9','adiós',0,.6);CRU('f10',.3,1.15);CAE('f11')
_('impact-deep-hard','g1',None,.75,.9);_('boing','g1',None,.78,.6);_('impact-deep-hard','g1',None,.95,.8);_('boing','g1',None,1.0,.5)
_('whoosh-slow-soft','g5','levanta',-.1,.5);_('shimmer-medium-bright','g6','fin',.1,.5);_('sting-warm-long','g8',None,.1,.45);_('mechanical-slider-heavy','g9','pasa',.1,.6);_('props-drip','g11',None,.2,.6,3,.5)
_('whoosh-slow-hard','h1',None,.1,.6);_('whoosh-medium-hard','h1','arriba',-.3,.6);_('celebration-fireworks','h1','esto',-.15,.5);_('celebration-popper','h2',None,0,.6);_('celebration-applause-big','h2','fin',-.1,.3)
_('money-coin-drop','h5','coronas',0,.4,4,.16);_('notification-success-fanfare','h7','zoquete',-.2,.5);_('wood','h7b',None,0,.0) if 0 else None
for k in('h7b','h7e','h7f'):_('impact-heavy-firm',k,None,0,.45)
_('impact-medium-hard','h7c',None,0,.5);_('crack','h14','fin',.25,1);_('mechanical-ratchet-heavy','h14','fin',.28,.8);_('bass-rumble-medium','h14','fin',.3,.8)
_('bass-rumble-long','h16',None,.2,.5);_('crack','h17','rompiendo',-.35,.9,3,.45);_('impact-deep-hard','h17','rompiendo',-.33,.6,3,.45);_('digital-power-down','h18c','quietos',-.1,.5)
_('impact-deep-firm','h20','solo',0,.5);_('time-clock-fast','h21','fin',.02,.6);_('tromb','h22','fin',.02,.35)
_('click-snap-firm','h23','suscríbete',.9,.8);_('notification-success-ding-ding','h23','suscríbete',.95,.35)
_('whoosh-fast-hard','i1','tirón',-.1,.8);_('impact-deep-firm','i3','minuto',-.3,.5);_('boom-drop-medium','i4','esperándolo',-.1,.5);_('foley-fabric-touch','i5','tapa',0,.9)
_('sting-bold-short','i9','concurso',-.1,.4);_('impact-heavy-hard','i11','empieza',-.05,.7)
_('pop-large-in','j2','traga',.8,.6);_('props-drip','j3','chupa',0,.5,3,.4);_('ding','j4','empate',-.05,.4);_('boing','j5','cosquillas',0,.4);_('impact-light-firm','j7','hoja',-.2,.6);_('ding','j8','empate',-.05,.4);_('impact-deep-firm','j8b','oído',-.05,.5)
_('transform-inflate','j10',1,-.1,.6);_('transform-inflate','j10',3,-.1,.7);_('transform-inflate','j10',5,-.1,.8);_('transform-stretch','j10','fin',.1,.6)
RONQ('j11','fin',.25,1);RONQ('j12',None,.4,.35);RONQ('j13','fin',.05,.9);RONQ('j14','fin',-.3,.4);_('click-latch-firm','j14','empieza',-.1,.7);_('whoosh-fast-hard','j15','corre',-.1,.7);_('foley-fabric-touch','j15','tapa',.1,1);_('mechanical-latch-heavy','j16','cierra',0,.7)
_('riser-2s-soft','j17','lleva',.4,.4);RONQ('j18','fin',.05,1.1);_('riser-1s-strong','j18','fin',.45,.6)
_('cinematic-slam-massive','j19',None,-.02,1);_('bass-sub-drop-long','j19',None,.1,.8);_('boom-hit-strong','j19',None,.35,.6);CAE('j21')
_('impact-medium-hard','k1','agarra',-.05,.9);_('riser-4s-soft','k4',None,.5,.4);_('notification-success-chime','k5','quito',0,.35);_('time-clock-fast','k6','tres',0,.7);_('riser-2s-strong','k6','fin',-1.3,.5)
_('cinematic-thunder-big','k7',None,-.05,.6);_('celebration-popper','k7',None,0,.7);_('boing','k8','despierta',-.1,.5)
TAM('k10',None,.0,10,.6,.2)
for i in range(4):TAM('k11',i*2,0,2,.8,.2);_('impact-deep-firm','k11',i*2,0,.6)
_('impact-deep-firm','k12','una',0,.6);_('impact-deep-firm','k12','dos',0,.7);_('whoosh-fast-hard','k12','tres',-.05,.9);_('celebration-confetti','k12','tres',.4,.8);_('celebration-applause-big','k12','tres',.45,.45)
_('sting-warm-long','m1',None,0,.5);TOC('m3',o=-.9,g=.25);_('impact-heavy-hard','m7','norma',.15,.5);_('foley-fabric-slide','m9b','felpudo',-.3,.8);_('celebration-popper','m10',None,.1,.5,3,.22);_('boing','m10b',None,.1,.4)
_('foley-fabric-touch','m13','almohadas',.2,1,3,.35);_('foley-fabric-touch','m13','toca',.3,.6,3,.35);_('shimmer-long-soft','m14','dormido',0,.4)
_('pop-large-in','n1','contado',-.2,.5)
for x in('ian','darlex','mateo','abuela','leyla','misty'):_('pop-large-in','n2',x,-.1,.55)
_('ding','n3','seis',-.1,.5);_('digital-denied','n3','siete',-.1,.4)
TOC('o1',o=.2,g=1.1);_('sting-bold-short','o3','fin',.1,.5)
for i in range(6):_('impact-heavy-hard','o4',None,.33*i,.45)
_('cinematic-drum-big','o4','fin',.05,.7);_('click-snap-firm','o5','suscríbete',.85,.8);_('notification-success-ding-ding','o5','suscríbete',.9,.35)
_('celebration-applause-small','o6','fin',.1,.35);_('whoosh-medium-soft','o6','fin',2.6,.4,3,2.75)
