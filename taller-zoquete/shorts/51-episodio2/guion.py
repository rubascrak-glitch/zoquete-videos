# ZOQUETELANDIA, episodio 2: «El pueblo de abajo» (horizontal, largo). Sigue la serie «Día N».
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
G_=[
# --- gancho
('a1','Q','¡Zoquete! ¡Abre la tapa! ¡Soy Zoquete!',.25),
('a2','Z','¡Pero si Zoquete soy yo!',.2),
('a3','Q','¡Eso digo yo!',.45),
('a4','N','En este pueblo, todos tienen un doble. Vive justo debajo, y es igual que tú.',.25),
('a5','N','Y esta noche, el doble de Zoquete quiere subir. Pero solo cabe uno. El otro, se queda abajo para siempre.',.45),
('a6','N','Y la tapa ya no aguanta más.',.35),
('a7','N','Solo hay una diferencia entre ellos. ¿Cuál es el de verdad?',.7),
('t1','N','Esto es Zoquetelandia. El pueblo donde cada vecino es una persona que se ha suscrito.',.5),
# --- el voluntario
('v1','N','Alguien tiene que bajar a hablar con el doble. Y nadie quiere.',.3),
('v2','N','Así que el primero en dar un paso atrás, es Zoquete. El alcalde.',.4),
('v3','Z','Un alcalde tiene que dar ejemplo.',.4),
('v4','N','Todos dan un paso atrás. Todos, menos Leyla.',.4),
('v5','N','Leyla salió de los comentarios. Pidió unas gafas, pero sin gafas.',.4),
('v6','L','¿Qué ha pasado? Es que no veo nada.',.35),
('v7','O','¡Decidido! ¡Baja Leyla!',.25),
('v8','L','¿Bajar a dónde?',.4),
('v9','A','Y el alcalde también. Que a ese no lo votó nadie.',.25),
('v10','Z','¡Siempre con lo mismo!',.6),
# --- el equipaje
('w1','N','Antes de bajar, cada vecino les da algo para el viaje.',.3),
('w2','A','Una bufanda. Que por ahí abajo siempre refresca.',.35),
('w3','N','Y ahora tampoco ve Zoquete.',.5),
('w4','E','¡Y una hamburguesa, para el camino!',.35),
('w5','N','Que se la come él, antes de dársela.',.45),
('w6','D','Yo os regalo mi corona.',.7),
('w7','D','Es broma.',.45),
('w8','P','¡Y yo mi tambor! ¡Por si os entra el sueño!',.35),
('w9','N','El tambor no lo quiere nadie. Acuérdate del tambor.',.6),
# --- la gatera
('g1','N','Abajo los espera el monstruo, sentado encima de la tapa.',.3),
('g2','M','La tapa no se abre hasta que seamos cincuenta mil. Pero tiene una gatera.',.35),
('g3','Z','¿Una gatera? ¿Para qué gato?',.35),
('g4','M','Eso me pregunto yo. Desde hace cien años.',.5),
('g5','M','Escuchad. La gatera se cierra a las cuatro. El que no haya vuelto, se queda.',.4),
('g6','L','¿Y qué hora es?',.3),
('g7','M','Las cuatro menos cinco.',.6),
('g8','Z','¿Algún consejo?',.3),
('g9','M','Sí. Cuando volváis, miraos bien.',.6),
('g10','N','Zoquete se asoma. Se lo piensa. Y Leyla lo empuja.',.5),
('g11','L','¡Perdón! ¡Creía que era la puerta!',.4),
# --- abajo
('h1','N','Caen hacia abajo. Y después, caen hacia arriba.',.4),
('h2','N','Y salen por una fuente. La misma fuente. En la misma plaza.',.4),
('h3','Z','¿Hemos vuelto a casa?',.35),
('h4','N','No. Mira el cartel.',.4),
('h5','Z','Aidnaleteuqoz.',.3),
('h6','L','¡Salud!',.6),
('h7','N','Es Zoquetelandia, pero al revés. Arriba, cada persona que se suscribe es un vecino nuevo.',.25),
('h8','N','Y cada persona que se borra, cae aquí.',.7),
('h9','N','Así que si todavía no te has suscrito, suscríbete. No queremos verte por aquí.',.7),
# --- los dobles
('i1','N','Y aquí hay uno de cada. Pero al revés.',.35),
('i2','N','Este es el Periko de abajo. No toca el tambor. Da conciertos de silencio.',2.0),
('i3','B','¡Más alto! ¡Que con este silencio no hay quien duerma!',.35),
('i4','N','Y esa es la abuela de abajo.',.4),
('i5','N','El Darlex de arriba es rey, y friega el suelo. El de abajo no es nada, y da órdenes.',.3),
('i6','F','¡Súbditos! ¡Traedme mi trono!',.3),
('i7','Z','Pero si eso es un cubo.',.3),
('i8','F','¡Pues traedme mi cubo!',.5),
('i9','N','El Mateo de arriba nunca encuentra nada. El de abajo lo encuentra todo. Antes de que lo pierdas.',.35),
('i10','U','Qué linterna tan bonita.',.4),
('i11','N','A Zoquete le roba la linterna. Y a Leyla, las gafas.',.35),
('i12','U','Oye. Aquí no hay nada.',.3),
('i13','L','Claro. Es que son sin gafas.',.6),
# --- las normas
('x1','N','Y en este pueblo hay tres normas.',.3),
('x2','N','Norma uno. Para saludar, se dice adiós.',.3),
('x3','B','¡Adiós, guapo!',.3),
('x4','Z','¿Adiós? Si he llegado ahora.',.45),
('x5','N','Norma dos. Aquí los regalos no se dan. Se quitan.',.35),
('x6','U','Feliz cumpleaños.',.7),
('x7','N','Y norma tres. El que se ríe, se queda aquí para siempre.',.4),
('x8','L','¿Y si me río solo un poquito?',.3),
('x9','B','Pues te quedas solo un poquito. Para siempre.',.5),
('x10','N','Así que ahora todos quieren hacerles reír. Y tú tampoco puedes reírte. Empieza ya.',.4),
('x11','B','¿Qué le dice un tronco a otro tronco?',.8),
('x12','B','Nada. Los troncos no hablan.',.7),
('x13','Z','Señora, yo soy un tronco.',.6),
('x14','N','No se ríe nadie. Pero entonces, el rey se cae dentro de su trono.',.3),
('x15','F','¡Súbditos! ¡Se ha hecho de noche!',.6),
('x16','N','Leyla aguanta. Leyla se pone roja. Y a Leyla se le escapa.',.15),
('x16b','L','¡Jajajá! ¡Jajajajá!',.5),
('x17','B','¿Eso ha sido una risa?',.8),
('x18','L','No. Ha sido un estornudo.',.7),
('x19','N','Todo el pueblo la mira. Nadie se mueve.',1.0),
('x20','B','Pues salud.',.6),
('x21','N','Por los pelos.',.4),
('i14','N','Quedan tres minutos. Y entonces, Zoquete se da cuenta de una cosa.',.35),
('i15','Z','Si aquí hay uno de cada, ¿dónde está el mío?',.8),
# --- el doble
('j1','N','Se apagan todas las luces. Y se enciende una.',.6),
('j2','Q','Te estaba esperando, Zoquete.',.6),
('j3','N','Tiene la misma cara. Tiene la misma voz. Todo es igual, menos una cosa. A ver si la ves.',.8),
('j4','Z','¿Eras tú el que llamaba?',.3),
('j5','Q','Cien años llamando. Arriba tenéis fiesta, vecinos y hamburguesas. Aquí tenemos un cubo.',.3),
('j6','F','¡Trono!',.4),
# --- el tronco
('y1','Z','Pero ¿tú de dónde has salido?',.35),
('y2','Q','Del mismo tronco que tú.',.6),
('y3','N','Hace cien años, aquí solo había un árbol muy grande.',.3),
('y4','N','De una mitad salieron los vecinos que hacen ruido. Y de la otra mitad, los que quieren dormir.',.35),
('y5','N','Vivían todos juntos. Hasta que una noche, la fiesta no se acababa nunca.',.35),
('y6','N','Así que los del silencio bajaron a dormir debajo del pueblo. Y alguien puso una tapa. Solo por una noche.',.6),
('y7','Q','Dijisteis que ibais a abrir por la mañana.',.5),
('y8','Z','¿Y qué pasó?',.4),
('y9','Q','Que os quedasteis dormidos.',.8),
('y10','N','Cien años.',.7),
('j7','Q','Te propongo un cambio. Yo subo. Y tú te quedas aquí de alcalde.',.35),
('j8','Z','¿Y qué hace aquí el alcalde?',.3),
('j9','Q','Nada.',.5),
('j10','Z','Uy. Eso se me da muy bien.',.5),
('j11','N','Pero Zoquete piensa en su pueblo. Y dice que no. Y el de abajo sonríe.',.5),
('j12','Q','No era una pregunta.',.6),
('j13','N','Y todos los vecinos de abajo dan un paso. Pero hacia adelante.',.8),
('j14','Z','¡Corre!',.15),
('j15','L','¿Hacia dónde?',.15),
('j16','Z','¡Hacia el otro lado!',.3),
# --- la persecucion
('k1','H','hus hus hus hus hus hus hus hus',.3),
('k2','N','Detrás vienen mil vecinos. Y no hacen ni un solo ruido.',.6),
('k3','N','Por la izquierda sale la abuela. Por la derecha, el rey del cubo.',.25),
('k4','F','¡Esperadme, que pesa mucho!',.4),
# --- la maceta
('u1','N','Doblan una esquina, y se esconden.',.3),
('u2','N','Zoquete se hace pasar por una maceta.',.45),
('u3','N','Y Leyla se esconde detrás de sus gafas.',.5),
('u4','N','Las que no tiene.',.5),
('u5','B','¡Uy! ¡Qué planta más fea!',.4),
('u6','N','Pero Zoquete no se mueve.',.5),
('u7','B','Y está seca, la pobre. Le voy a echar agua.',1.1),
('u8','N','Y Zoquete sigue quieto.',.5),
('u9','B','Y le sobran las hojas. Voy a por las tijeras.',.4),
('u10','Z','¡Las hojas no!',.6),
('u11','N','La maceta ha hablado.',.5),
('u12','B','¡Están aquí!',.35),
('k5','N','Están rodeados. Queda un minuto.',.5),
('k6','L','Zoquete. ¿Qué es lo que más odia un pueblo en silencio?',.7),
('k7','N','Y arriba, justo en ese momento...',.3),
('k8','P','¡Uy! ¡Que me viene la inspiración!',.8),
('k9','N','Por primera vez en la historia, nadie le tira una almohada.',.35),
('k10','A','¡Más fuerte, Periko! ¡Que se entere hasta mi dentista!',.35),
('k11','N','Y toca el pueblo entero.',.2),
('k12','H','hus hus hus hus hus hus',.3),
('k13','N','El ruido baja por la fuente, y los de abajo se tapan los oídos.',.35),
('k14','N','Zoquete corre hacia la gatera. Pero alguien lo agarra del pie.',.5),
('k15','N','Ruedan los dos por el suelo. Y cuando se va el humo, hay dos Zoquetes.',.7),
# --- la eleccion
('l1','Z','¡Leyla, soy yo!',.2),
('l2','Q','¡No! ¡Soy yo!',.3),
('l3','L','A ver. Le estáis preguntando a la única persona que no ve.',.5),
('s1','L','Primera pregunta. ¿Cuánto son dos más dos?',.4),
('s2','Q','Cuatro.',.45),
('s3','Z','¿Dos más dos de qué?',.7),
('s4','L','Uy. Está muy difícil.',.45),
('s5','L','Segunda pregunta. ¿Qué es lo que mejor se te da?',.4),
('s6','Q','Nada.',.4),
('s7','Z','¡Nada!',.5),
('s8','N','Empate. Los dos son igual de inútiles.',.5),
('l4','N','Quedan diez segundos, y solo puede subir uno. Leyla hace la última pregunta.',.3),
('l5','L','¿Quién te votó para alcalde?',.5),
('l6','Q','Nadie. Es que llegué el primero.',.4),
('l7','Z','Bueno, votar, lo que se dice votar...',.4),
('l8','N','Tres. Dos. Uno.',.2),
('l9','N','Y Leyla agarra a uno de los dos, y salta.',1.0),
# --- arriba
('m1','N','Lo han conseguido. El pueblo entero los está esperando.',.35),
('m2','A','¡Ha vuelto nuestro alcalde!',.35),
('m3','Q','Por fin en casa.',.4),
('m4','N','Hay fiesta, hay hamburguesas, y el rey barre la plaza. Todo vuelve a ser como siempre.',.6),
# --- las pistas
('q1','N','Pero hay tres cosas raras. A ver si las pillas.',.35),
('q2','E','¡Alcalde! ¡Tu hamburguesa!',.3),
('q3','Q','No, gracias. No me apetece.',.6),
('q4','N','Una. Zoquete nunca ha dicho que no a una hamburguesa.',.4),
('q5','A','¿Y qué tal por ahí abajo?',.3),
('q6','Q','Adiós.',.9),
('q7','N','Dos. ¿Quién saluda diciendo adiós?',.5),
('q8','L','Pues yo no veo nada raro.',.5),
('q9','N','Y la tercera llega por la noche.',.35),
('m5','N','Son las cuatro de la mañana, y Periko saca su tambor.',.3),
('m6','P','¡Esta va por ti, alcalde!',.5),
('m7','Q','Silencio, por favor.',.9),
('m8','N','Y tres. Zoquete nunca ha pedido silencio.',.5),
('m9','N','Vamos a rebobinar.',.7),
('m10','N','Este es Zoquete antes de bajar. Mira su hoja.',.5),
('m11','N','Y este es el que ha subido.',1.2),
('m12','N','Su hoja mira hacia el otro lado.',1.2),
# --- las normas nuevas
('o1','N','Y a la mañana siguiente, en la plaza hay un cartel nuevo.',.4),
('o2','A','Norma uno. Para saludar, se dice adiós.',.45),
('o3','P','¿Norma dos? ¿Prohibidos los tambores?',.6),
('o4','N','El pueblo entero se da la vuelta. Y ahí está él.',.5),
('o5','Q','Adiós, vecinos.',1.0),
# --- final
('n1','N','Y en ese momento, debajo de la tapa, alguien llama a la puerta.',1.4),
('n2','Z','¡Monstruo! ¡Abre la puerta! ¡Soy yo!',.5),
('n3','M','Ya. Esa me la sé.',.7),
('n4','N','Zoquete está solo, en el pueblo de abajo. Bueno. Solo, no.',.4),
('n5','N','Por primera vez en su vida, alguien ha votado a Zoquete.',.5),
('n6','Z','¿Todos? ¿A mí?',.6),
# --- la primera orden
('r1','N','Y el nuevo alcalde de abajo da su primera orden.',.35),
('r2','Z','¡Que alguien toque un tambor!',.7),
('r3','N','Nadie se mueve. Hasta que el Periko de abajo, muy despacio, levanta una mano.',1.6),
('r4','N','Es el primer ruido en cien años.',.7),
('r5','B','Otra vez.',1.6),
('r6','N','Y arriba, en la fuente, hay alguien que también lo ha oído.',.8),
('n7','N','En el próximo vídeo, hay que bajar a buscarlo. Y nos hace falta otro vecino de los comentarios.',.3),
('n8','N','Suscríbete, y comenta cómo quieres ser. Y dime en qué minuto te diste cuenta de la hoja.',.35),
('n9','N','¡Y busca tu nombre, que ya vienen los vecinos!',11.6),
('n10','Q','Qué pueblo tan bonito.',1.6),
]
K={k:i for i,(k,*_) in enumerate(G_)}
L=[(w,t,1,g) for _,w,t,g in G_]
json.dump([k for k,*_ in G_],open(os.path.dirname(os.path.abspath(__file__))+'/claves.json','w'))
HUS={K['k1']:2.6,K['k12']:1.7}
AVISO=-1
CALLA=[]
SINWH=1
SFX=[]
_=lambda n,k,w=None,o=0,g=.6,*r:SFX.append((n,K[k],w,o,g,*r))
TAM=lambda k,w,o,n,g=.5,p=.2:_('impact-medium-firm',k,w,o,g,n,p)
# noche
def TOC(k,w='fin',o=.2,g=1):
    for i in range(3):_('impact-deep-hard',k,w,o+.42*i,g);_('impact-heavy-hard',k,w,o+.42*i,.7*g)
# gancho
for q in(0,.22,.44):_('impact-deep-hard','a1',None,q,1);_('impact-heavy-hard','a1',None,q,.8)
_('bass-rumble-medium','a1',None,0,.6);_('impact-deep-hard','a1','abre',-.03,.7);_('impact-deep-hard','a1','soy',-.03,.7);_('cinematic-slam-big','a2','soy',-.05,.55);_('bass-sub-drop-short','a3',None,-.05,.7);_('boom-hit-medium','a4',None,0,.7);_('impact-deep-hard','a4','doble',-.1,.9);_('impact-heavy-firm','a4','debajo',-.1,.7);_('impact-heavy-firm','a4','igual',-.1,.7)
_('boom-hit-medium','a5','quiere',-.05,.6);_('time-clock-fast','a5','uno',-.1,.6);_('cinematic-slam-big','a5','siempre',-.18,1);_('cinematic-metal-big','a6',None,0,1);_('mechanical-ratchet-heavy','a6',None,.1,.7)
for q in range(6):_('pop-medium-bubble','a7',None,.42*q,.35)
_('boom-hit-medium','a7','cuál',-.1,.9);_('reverse-whoosh-short-soft','a7','fin',-.1,.6)
_('impact-deep-hard','a6',None,.62,.8);_('impact-deep-hard','a6',None,1.0,.8);_('impact-deep-hard','t1',None,0,1);_('pop-large-in','t1','cada',-.05,.8)
# voluntario
_('crick','v1','fin',-.1,.5);_('whoosh-fast-medium','v2','paso',-.1,.7);_('boing','v2','fin',.02,.6);_('ding','v3','ejemplo',.2,.5);_('whoosh-fast-hard','v4','paso',-.1,.8);_('pop-large-in','v4','leyla',-.1,.7);_('impact-heavy-firm','v5',None,0,.6);_('pop-medium-bubble','v5','sin',-.05,.6);_('crick','v6','fin',.1,.4);_('notification-success-fanfare','v7',None,-.05,.45);_('impact-deep-firm','v9','votó',0,.5);_('tromb','v10','fin',.05,.7)
# gatera
_('mechanical-ratchet-heavy','g1','tapa',0,.6);_('impact-deep-firm','g2',None,0,.4);_('pop-large-in','g2','gatera',-.05,.7);_('crick','g4','fin',.1,.45,2,.4);_('time-clock','g5','cuatro',0,.6);_('impact-deep-hard','g5','fin',0,.7);_('time-clock-fast','g7',None,0,.6);_('impact-deep-firm','g7','cinco',0,.8);_('sting-minimal-short','g9','bien',0,.6);_('swish-hard','g10','empuja',0,.9);_('faller-1s-strong','g10','fin',.05,.6);_('boing','g11',None,-.1,.6)
# abajo
_('wind','h1',None,0,.7,3,1.0);_('reverse-whoosh-medium-strong','h1','después',0,.8);_('appear-burst','h2',None,0,.7);_('props-splash','h2','fuente',0,.7);_('bass-sub-drop-short','h4',None,0,.6);_('sting-playful-short','h5','fin',0,.4);_('pop-medium-bubble','h6','fin',.03,.6);_('impact-deep-hard','h7','revés',-.1,.7);_('pop','h7','vecino',-.4,.4,8,.09);_('faller-1s-strong','h8','borra',0,.7);_('impact-heavy-hard','h8','fin',0,.9);_('thud','h8','fin',.3,.8,2,.25);_('click-snap-firm','h9','suscríbete',.85,.9);_('notification-success-ding-ding','h9','suscríbete',.95,.5);_('whoosh-slow-medium','h9','queremos',0,.7)
# dobles
for k in('i2','i5','i9'):_('impact-heavy-firm',k,None,0,.55);_('foley-card-slide',k,None,.1,.6)
_('crick','i2','fin',.5,.5,3,.5);_('impact-heavy-firm','i3',None,-.05,.8);_('writing-eraser','i5','friega',-.1,.7);_('whoosh-fast-hard','i5','abajo',-.3,.7);_('notification-success-fanfare','i6',None,-.1,.4);_('bonk','i7','cubo',0,.7);_('boing','i8','fin',0,.6);_('swish-hard','i9','antes',-.05,.7);_('swish-hard','i10',None,-.2,.8);_('swish-medium','i11','roba',0,.8);_('swish-medium','i11','gafas',0,.8);_('foley-wood-touch','i12',None,0,.5,3,.2);_('tromb','i13','fin',.05,.6);_('time-clock-fast','i14',None,0,.6);_('bass-sub-drop-short','i14','cosa',0,.6);_('digital-power-down','i15','fin',.2,.8)
# el doble
_('digital-power-down','j1',None,0,.7);_('mechanical-switch-heavy','j1','enciende',0,1);_('cinematic-slam-big','j1','una',0,.8);_('boom-hit-medium','j2','fin',0,.6);_('impact-deep-firm','j3','cara',0,.6);_('impact-deep-firm','j3','voz',0,.6);_('sting-minimal-short','j3','menos',0,.6);_('pop-medium-in','j5','fiesta',0,.5);_('pop-medium-in','j5','vecinos',0,.5);_('pop-medium-in','j5','hamburguesas',0,.5);_('bonk','j5','cubo',0,.7);_('pop-large-in','j6',None,-.05,.8);_('boing','j10','bien',0,.6);_('scratch','j11','no',0,.7);_('bass-sub-drop-short','j11','sonríe',0,.7);_('boom-hit-strong','j12','fin',0,.9);_('impact-heavy-hard','j13','paso',0,1);_('cinematic-drum-big','j13','adelante',0,.9);_('impact-heavy-firm','j14',None,-.05,.7);_('whoosh-fast-hard','j16',None,0,.8)
# persecucion
_('foley-wood-touch','k1',None,.1,.4,12,.2);_('bass-rumble-short','k2',None,0,.5);_('whoosh-fast-hard','k3','izquierda',0,.7);_('whoosh-fast-hard','k3','derecha',0,.7);_('bonk','k4',None,.2,.5,4,.35);_('impact-deep-hard','k5','rodeados',0,.8);_('time-clock-fast','k5','queda',0,.7);_('ding','k6','silencio',.2,.6);_('whoosh-slow-hard','k7',None,0,.7);TAM('k8','inspiración',.3,6,.8,.16);TAM('k9',None,0,10,.45);_('foley-fabric-touch','k9','almohada',.1,.8);TAM('k10',None,0,8,.4);TAM('k11',None,0,8,.9,.15);_('cinematic-drum-big','k11',None,0,.8);TAM('k12',None,0,11,.8,.15);TAM('k13',None,0,14,.4);_('cinematic-thunder-big','k13','ruido',0,.6);_('whoosh-fast-hard','k14',None,0,.6);_('impact-heavy-hard','k14','agarra',0,.8);_('scratch','k14','pie',0,.7);_('foley-wood-touch','k15',None,0,.8,7,.18);_('appear-poof','k15','humo',0,.8);_('cinematic-slam-big','k15','hay',.1,.9)
# eleccion
_('crick','l3','fin',.1,.5);_('time-clock-fast','l4',None,0,.7);_('impact-deep-firm','l4','diez',0,.7);_('sting-minimal-short','l5','fin',0,.5);_('ding','l6','fin',.05,.5);_('writing-scribble','l7','lo',0,.4)
for w in('tres','dos','uno'):_('impact-deep-hard','l8',w,0,1);_('time-clock','l8',w,0,.6)
_('swish-hard','l9','agarra',0,.9);_('whoosh-fast-hard','l9','salta',0,1);_('mechanical-latch-heavy','l9','fin',.4,1);_('cinematic-metal-big','l9','fin',.42,.9)
# arriba
_('celebration-popper','m1',None,0,.7);_('celebration-applause-big','m1','pueblo',0,.45);_('celebration-popper','m2',None,-.05,.6);_('sting-minimal-short','m3','casa',.1,.4);_('writing-eraser','m4','barre',0,.6);_('crick','m5',None,0,.35,3,.7);TAM('m5','saca',0,3,.4,.3);TAM('m6',None,.1,8,.6,.18);_('mechanical-latch-heavy','m7',None,-.25,.7);_('bass-sub-drop-short','m7','fin',.05,.7);_('crick','m7','fin',.4,.4);_('digital-corrupt','m9',None,0,.6);_('reverse-whoosh-long-strong','m9','rebobinar',-.2,.8);_('writing-marker-draw','m10','mira',0,.7);_('writing-marker-draw','m11','este',.1,.7);_('impact-deep-hard','m11','fin',.1,.7);_('cinematic-slam-massive','m12','otro',0,1);_('boom-hit-strong','m12','otro',.05,.8)
# final
TOC('n1');_('impact-heavy-firm','n2',None,-.05,.6,3,.18);_('tromb','n3','fin',.1,.7);_('wind','n4',None,0,.5);_('sting-warm-short','n5','votado',-.1,.6);_('pop','n5','votado',0,.4,10,.08);_('shimmer-medium-sparkle','n6',None,.6,.5);_('impact-deep-firm','n7','vídeo',0,.8);_('pop-large-in','n7','vecino',0,.6);_('click-snap-firm','n8','suscríbete',.85,.9);_('notification-success-ding-ding','n8','suscríbete',.95,.5);_('notification-success-sparkle','n9',None,0,.5);_('reverse-whoosh-long-soft','n9','fin',10.3,.6);_('crick','n10',None,-.3,.35,3,.8);_('bass-sub-drop-long','n10','fin',.2,.8)
TAM('n10','fin',.9,1,.7)

# añadidas
_('whoosh-fast-medium','w1',None,0,.5);_('pop-medium-bubble','w2','bufanda',-.1,.6);_('swish-hard','w3',None,-.05,.6);_('bonk','w3','fin',.12,.6);_('ding','w4','hamburguesa',0,.45);_('foley-wood-touch','w5','come',0,.6,6,.16);_('shimmer-medium-sparkle','w6','corona',0,.5);_('tromb','w7','fin',.05,.55);_('impact-heavy-firm','w8',None,-.05,.5);TAM('w8','fin',.0,3,.4,.16);_('mechanical-switch-heavy','w9','acuérdate',-.15,.9);_('impact-deep-firm','w9','tambor',0,.6)
_('impact-deep-firm','x1','normas',0,.6);_('pop-large-in','x2','adiós',-.1,.7);_('ding','x3','fin',0,.4);_('pop-large-in','x5','quitan',-.1,.7);_('swish-hard','x6','feliz',-.1,.8);_('boing','x6','fin',.1,.5);_('impact-deep-hard','x7','ríe',-.05,.9);_('time-clock','x7','siempre',.1,.5);_('impact-heavy-firm','x9','siempre',0,.6);_('pop-large-in','x10','empieza',0,.8);_('pop-medium-bubble','x11',None,.1,.5)
_('crick','x12','fin',.1,.6);_('crick','x13','fin',.05,.5);_('whoosh-fast-hard','x14','cae',-.1,.7);_('bonk','x14','cae',.35,1);_('impact-deep-hard','x14','cae',.35,.7);_('bonk','x15','fin',.15,.6);_('bass-rumble-short','x16','aguanta',0,.6);_('mechanical-ratchet-light','x16','roja',-.2,.5);_('appear-burst','x16b',None,-.05,.7);_('impact-deep-hard','x17',None,-.12,.9);_('time-clock','x18','fin',.1,.5);_('bass-rumble-medium','x19',None,0,.6);_('celebration-popper','x20',None,-.05,.6);_('ding','x20','fin',.05,.5)
_('impact-deep-firm','y2','fin',.05,.6);_('shimmer-medium-sparkle','y3',None,0,.5);_('pop','y4','ruido',-.3,.4,8,.07);_('pop-medium-bubble','y4','dormir',-.2,.5);TAM('y5','una',.2,12,.35,.18);_('mechanical-latch-heavy','y6','tapa',0,1);_('impact-deep-hard','y6','tapa',0,1);_('bass-sub-drop-short','y9','fin',.1,.7);_('time-clock-fast','y10',None,0,.6);_('impact-deep-hard','y10','fin',.1,.8)
_('whoosh-fast-hard','u1',None,.1,.6);_('appear-burst','u2',None,-.05,.6);_('ding','u2','maceta',0,.5);_('crick','u4','fin',.05,.45);_('foley-wood-touch','u5',None,-.1,.4,3,.2);_('sting-minimal-short','u6','mueve',0,.4);_('props-splash','u7','echar',0,.6);_('props-drip','u8',None,.1,.7,4,.45);_('props-scissors','u9','tijeras',-.35,.9,4,.35);_('impact-heavy-firm','u10',None,-.08,.8);_('crick','u11','fin',.05,.5);_('impact-deep-hard','u12',None,-.08,.9)
_('pop-large-in','q1','tres',0,.7);_('ding','q2','fin',0,.4);_('impact-deep-firm','q3',None,-.05,.5);_('pop-large-in','q4',None,-.05,.9);_('digital-power-down','q6','fin',.1,.5);_('pop-large-in','q7',None,-.05,.9);_('boing','q8','fin',.05,.5);_('bass-sub-drop-short','q9','noche',-.2,.7);_('pop-large-in','m8',None,0,.9)
_('impact-deep-firm','r1','primera',0,.6);_('impact-heavy-firm','r2',None,-.05,.5);_('wind','r3',None,0,.4);TAM('r3','fin',.55,1,1);_('impact-deep-firm','r3','fin',.55,.9);_('shimmer-medium-sparkle','r4','primer',0,.4);TAM('r5','fin',.3,4,.8,.3);_('celebration-popper','r5','fin',.3,.5);_('bass-rumble-medium','r6',None,0,.6);_('boom-hit-medium','r6','alguien',-.1,.6)
_('pop-large-in','s1',None,.05,.7);_('ding','s2','fin',.08,.6);_('crick','s3','fin',.1,.5);_('pop-large-in','s5',None,.05,.7);_('boing','s7','fin',.03,.5);_('impact-deep-firm','s8',None,0,.7)
_('sting-playful-short','o1','cartel',0,.45);_('ding','o2','fin',0,.35);_('tromb','o3','fin',.1,.5);_('swish-hard','o4','vuelta',-.2,.7);_('boom-hit-medium','o4','ahí',-.05,.8);_('bass-sub-drop-short','o5','fin',.1,.7)
