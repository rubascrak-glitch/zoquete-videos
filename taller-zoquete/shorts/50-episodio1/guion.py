# ZOQUETELANDIA, episodio 1: «¿Quién se ha llevado a Periko?» (horizontal, largo). Sigue la serie «Día N».
import json,os
VOZ=.82;VELOZ=1.0;AIRE=1.0;PAUSA=.19;CLARA=1;TOMAS=6
AGUDO={'N':3.5,'P':2.5,'D':1.5,'I':2,'E':3,'A':1.5,'O':.5}
SID={'T':8,'M':8,'P':6,'D':8,'I':9,'E':8,'A':1,'O':9,'C':3,'X':0,'Z':7}
VEL={'M':[.98,.92,1.04,.9],'P':[1.3,1.24,1.36,1.18],'D':[1.12,1.18,1.06,1.22],'I':[1.12,1.06,1.18,1.0],'E':[1.3,1.24,1.36,1.18],'A':[1.2,1.14,1.26,1.1],'O':[1.16,1.1,1.22,1.05],'C':[1.12,1.06,1.18,1.0],'X':[1.16,1.1,1.22,1.05],'Z':[1.24,1.18,1.3,1.12]}
TONO={'M':90}
G_=[
# --- la noche
('n1','N','Son las cuatro de la mañana en Zoquetelandia.',.35),
('n2','N','Y como todas las noches, Periko toca el tambor.',.5),
('n3','A','¡Periko! ¡Que mañana tengo dentista!',.25),
('n4','P','¡Es que me viene la inspiración!',.3),
('n5','N','Vuela una almohada. Vuela una zapatilla. Vuela un vecino entero.',.5),
('n5b','P','¡Una a una, que me emociono!',.4),
('n6','N','Pero esta noche pasa algo distinto.',.7),
('n7','N','El tambor se para.',1.5),
('n8','A','Uy. Qué gusto.',.4),
('n9','N','Y todo el pueblo se vuelve a dormir. Nadie pregunta nada.',.35),
('n10','N','Ese fue el primer error.',.6),
('t1','N','Zoquetelandia. Episodio uno. ¿Quién se ha llevado a Periko?',1.6),
# --- el pueblo
('p1','N','Para entender esto, tienes que conocer el pueblo.',.25),
('p2','N','Hace unos días, aquí vivían doscientos vecinos. Hoy somos más de mil.',.3),
('p3','N','Cada persona que se suscribe es un vecino nuevo. Y cada vecino pide cómo quiere ser.',.35),
('p4','N','Aquí vive Ian. Pidió una piscina, y no ha vuelto a salir. Ya está más arrugado que la abuela.',.12),
('p4b','A','¡Te he oído!',.4),
('p5','N','Este es Darlex. Es el rey, pero es un rey humilde. Se friega el palacio él solo.',.35),
('p6','N','Este pidió ser una casa. Y ahora cobra alquiler.',.35),
('p7','N','Y este es Zoquete, el alcalde. Nadie lo votó. Es que llegó el primero.',.45),
('p8','N','En el pueblo solo hay una norma. La tapa de la fuente no se abre.',.3),
('p9','N','¿Por qué? Nadie lo sabe. Lo pone en el cartel, y el cartel ya estaba.',.35),
('p10','N','Hasta que seamos cincuenta mil, no se toca.',.7),
# --- la manana
('m1','N','A la mañana siguiente, Zoquete sale a pasear.',.3),
('m2','Z','Qué raro. He dormido de maravilla.',.3),
('m3','X','Yo también.',.15),
('m4','D','Pues yo también.',.15),
('m5','E','Yo, como un tronco.',.4),
('m6','N','Todos han dormido bien. Y en un pueblo con mil vecinos, eso es imposible.',.4),
('m7','N','Entonces lo ve. En mitad de la plaza. Un tambor. Solo.',.7),
('m8','Z','¿Y dónde está Periko?',1.0),
('m9','N','En el suelo hay una baqueta rota, y una mancha roja.',.35),
('m10','A','¡Sangre!',.4),
('m11','N','Zoquete la mira. Se agacha. Y la prueba.',.4),
('m12','A','¿Pero qué haces?',.4),
('m13','Z','No es sangre. Es kétchup. Y del bueno.',.6),
('m14','H','hus hus hus hus hus',.35),
('m15','N','Cuando hay un misterio en el pueblo, solo se puede llamar a una persona.',.3),
('m16','N','A Mateo. El jefe de policía. Su último caso fue encontrar su propia gorra.',.4),
('m17','N','La llevaba puesta.',.5),
('m17b','O','Caso cerrado.',.6),
('m18','O','¡Que nadie salga del pueblo!',.25),
('m19','Z','Mateo, somos más de mil.',.35),
('m20','O','Pues que nadie salga muy deprisa.',.6),
# --- los sospechosos
('s1','N','Mateo reúne a los sospechosos. Y empieza por la pregunta más fácil.',.3),
('s2','O','¿Quién quería que Periko dejara de tocar?',.5),
('s3','N','Levanta la mano el pueblo entero.',.7),
('s3b','N','Mateo también.',.7),
('a1','N','Primera sospechosa. La abuela.',.3),
('a2','O','¿Dónde estaba usted a las cuatro de la mañana?',.3),
('a3','A','Tirándole una almohada.',.35),
('a4','O','¿Y cinco minutos después?',.4),
('a5','A','Tirándole otra.',.45),
('a6','N','Inocente. Pero con muy buena puntería.',.5),
('d1','N','Segundo sospechoso. El rey humilde.',.3),
('d2','O','Majestad, ¿tiene usted coartada?',.3),
('d3','D','No, pero si quiere, le hago una. Y se la plancho.',.45),
('d4','N','Inocente. Y además, ha barrido la comisaría.',.5),
('c1','N','Tercera sospechosa. La casa.',.3),
('c2','O','¿Hay alguien dentro?',.3),
('c3','C','Cuatro personas y un gato. ¿Quiere ver la habitación? Es muy luminosa.',.4),
('c4','N','Mateo entra a buscar pistas.',.9),
('c5','N','Tres horas después, sale con un contrato de alquiler.',.6),
('c6','O','Es que tiene muchísima luz.',.55),
('e1','N','Cuarto sospechoso. Elote, el repartidor.',.3),
('e2','O','¿Usted qué reparte?',.25),
('e3','E','Reparto hamburguesas.',.25),
('e4','O','¿A quién?',.25),
('e5','E','A la fuente. Una cada noche.',.6),
('e6','O','¿Y no le parece raro?',.35),
('e7','E','Un poco. Pero deja muy buena propina.',.5),
('e8','N','Mateo lo apunta. No es sospechoso. Es muy amable.',.5),
('i1','N','Y solo queda Ian, el de la piscina.',.3),
('i2','O','¿Vio usted algo anoche?',.35),
('i3','I','Sí. Vi una mano.',.4),
('i4','O','¿Una mano de quién?',.35),
('i5','I','De nadie. Una mano sola. Verde. Muy larga. Salió de la fuente, cogió a Periko, y me saludó.',.5),
('i6','O','¿Y usted qué hizo?',.4),
('i7','I','Saludar. Soy educado.',.8),
# --- la tapa
('k1','N','La hamburguesa. El kétchup. La mano. De repente, todo encaja.',.35),
('k2','N','Zoquete sigue las migas, una a una, hasta la tapa.',.4),
('k3','N','Y encima de la tapa hay un papel.',.5),
('k4','N','Kétchup. Patatas. Y un vecino.',.8),
('k5','Z','El kétchup, ya lo tiene.',.3),
('k6','A','Las patatas me faltan a mí.',.4),
('k7','N','Y el vecino, ya sabemos quién es.',.7),
('k8','N','Hay que abrir la tapa. Pero la norma es la norma.',.3),
('k9','Z','No la abrimos. Solo una rendija.',.35),
('k10','N','Zoquete empuja él solo. Nada de nada.',.35),
('k11','N','Empujan diez vecinos. Tampoco.',.35),
('k12','N','Empuja el pueblo entero.',.2),
('k13','H','hus hus hus hus hus hus',.3),
('k14','N','Y la tapa sube. Un dedo.',.6),
('k15','N','Más de mil vecinos, y solo un dedo. Para abrirla del todo, hacen falta cincuenta mil.',.35),
('k16','N','Así que si no estás suscrito, que sepas que falta tu mano.',.7),
('k17','Z','¿Hola? ¿Periko?',1.2),
('k18','N','Nada. Y entonces, muy abajo, se oye algo.',1.6),
('k19','N','Es un tambor.',.7),
('k20','N','Alguien tiene que bajar. Más de mil vecinos dan un paso atrás.',.6),
('k21','Z','¿Por qué me miráis todos a mí?',.5),
('k22','A','Porque eres el alcalde.',.25),
('k23','Z','¡Pero si no me votó nadie!',.7),
# --- abajo
('b1','N','Le atan una cuerda, le dan una linterna, y una patata. Por si acaso.',.4),
('b2','N','Baja diez metros. Baja veinte. Baja cincuenta.',.5),
('b3','Z','Aquí huele a hamburguesa.',.5),
('b4','N','Zoquete toca el suelo. Enciende la linterna. Y ve dos ojos.',.7),
('b5','M','Llegas muy tarde.',.5),
('b6','Z','¿Tarde para qué?',.5),
('b7','M','Para la cena.',.9),
('b8','N','Y allí, al fondo, está Periko. En una silla. Con una servilleta puesta.',.4),
('b9','P','¡Zoquete! ¡Le gusta mi música!',.5),
('b10','Z','¿No te lo ibas a comer?',.35),
('b11','M','¿Comer? Qué asco. Si es de madera.',.7),
('b12','N','Zoquete vuelve a leer la lista. Kétchup. Patatas. Y un vecino.',.5),
('b13','N','No era lo que quería cenar. Era con quién quería cenar.',1.0),
('b14','M','Llevo aquí cien años. Arriba siempre hay fiesta. Y nadie me invita.',.7),
('b15','N','Cien años oyendo las risas por una rendija.',.4),
('b16','N','Hasta que una noche, alguien se puso a tocar justo encima.',.5),
('b17','M','Pensé que me llamaba a mí.',1.2),
('b18','N','Y entonces, Zoquete le enseña la patata.',.5),
('b19','Z','Creo que faltaba esto.',.9),
('b20','N','Y esa noche, por primera vez en cien años, el monstruo no cena solo.',1.4),
# --- la segunda tapa
('f1','N','Antes de irse, Zoquete le hace una pregunta.',.3),
('f2','Z','¿Por qué no sales? Con lo grande que eres, esa tapa no es nada.',.5),
('f3','N','El monstruo deja de masticar.',.7),
('f4','M','¿Quién te ha dicho que la tapa es para mí?',.9),
('f5','N','Zoquete mira hacia abajo. Debajo de la mesa hay otra tapa.',.4),
('f6','N','Más grande. Con cadenas.',.5),
('f7','N','Y desde el otro lado, alguien está llamando.',2.3),
('f8','M','Yo la sujeto. Pero solo no voy a poder siempre.',.4),
('f9','M','El día que lleguéis a cincuenta mil, bajad todos.',1.1),
# --- final
('z1','N','Zoquete y Periko vuelven al pueblo. No cuentan nada.',.35),
('z2','N','Pero esa noche, a las cuatro de la mañana, Periko vuelve a tocar.',.5),
('z3','N','Y desde abajo, alguien le contesta.',1.8),
('z4','N','Esta vez, nadie le tira una almohada.',.7),
('z5','A','Bueno. Una.',1.0),
('z6','N','Si quieres vivir en el pueblo, suscríbete, y comenta cómo quieres ser.',.3),
('z7','N','En el episodio dos, un vecino de los comentarios bajará a la segunda tapa.',.4),
('z8','N','A lo mejor eres tú. ¡Busca tu nombre, que ya vienen los vecinos!',9.5),
('z9','M','No abráis.',.8)]
K={k:i for i,(k,*_) in enumerate(G_)}
L=[(w,t,1,g) for _,w,t,g in G_]
json.dump([k for k,*_ in G_],open(os.path.dirname(os.path.abspath(__file__))+'/claves.json','w'))
HUS={K['m14']:1.3,K['k13']:1.6}
AVISO=-1
CALLA=[]
SINWH=1
SFX=[]
_=lambda n,k,w=None,o=0,g=.6,*r:SFX.append((n,K[k],w,o,g,*r))
TAM=lambda k,w,o,n,g=.5,p=.2:_('impact-medium-firm',k,w,o,g,n,p)
# noche
_('crick','n1',None,-.05,.25,3,.8);TAM('n1','fin',-.2,3,.5);TAM('n2','toca',-.1,8,.55);_('impact-heavy-firm','n3',None,-.12,.6)
_('swish-hard','n5','almohada',-.05,.9);_('impact-light-soft','n5','almohada',.4,1);_('swish-hard','n5','zapatilla',-.05,.9);_('impact-light-hard','n5','zapatilla',.4,.9);_('whoosh-fast-hard','n5','vecino',-.1,.9);_('boing','n5','entero',0,.6);TAM('n5',None,0,4,.4)
_('mechanical-ratchet-light','n6','algo',-.3,.6);_('bass-sub-drop-short','n6','fin',-.1,.6);_('cinematic-slam-big','n7','para',0,.8);_('crick','n7','fin',.35,.4,2,.55);_('crick','n9',None,.3,.25,4,1);_('bass-sub-drop-short','n10','error',-.1,.8)
_('impact-deep-hard','t1',None,0,1);_('pop-large-in','t1','episodio',0,.8);_('cinematic-slam-big','t1','¿quién',-.05,.8)
# pueblo
_('whoosh-fast-medium','p1',None,-.05,.5);_('pop','p2','hoy',.2,.5,14,.07);_('impact-deep-hard','p2','hoy',.3,.8);_('pop-medium-bubble','p3','fin',-2.2,.55,7,.34)
_('props-splash','p4',None,.1,.8);_('splash','p4','piscina',.1,.5);_('notification-success-fanfare','p5','rey',-.05,.5);_('writing-eraser','p5','friega',-.1,.8);_('writing-eraser','p5','palacio',0,.7)
_('mechanical-latch-heavy','p6','casa',-.1,.6);_('pop-large-in','p6','cobra',-.35,.7);_('ding','p6','alquiler',.1,.5);_('boing','p7','primero',0,.6);_('pop','p7','alcalde',0,.4,4,.1)
_('impact-heavy-hard','p8','tapa',-.1,.8);_('bass-sub-drop-short','p8','abre',0,.6);_('impact-deep-firm','p10','cincuenta',0,.7);_('mechanical-latch-heavy','p10','fin',.05,.8);_('boom-hit-medium','p10','fin',.42,.8)
# manana
_('foley-wood-touch','m1',None,.1,.35,7,.45);_('pop-medium-in','m3',None,-.05,.5);_('pop-medium-in','m4',None,-.05,.5);_('pop-medium-in','m5',None,-.05,.5);_('scratch','m6','imposible',-.1,.7);_('impact-deep-firm','m7','tambor',-.05,.8);_('wind','m7','solo',.2,.5);_('crick','m8','fin',.3,.5,2,.5)
_('impact-light-hard','m9','baqueta',0,.6);_('bass-sub-drop-short','m9','mancha',0,.7);_('cinematic-slam-big','m10',None,-.05,.7);_('pop-small-in','m11','prueba',.2,.7);_('boing','m13','fin',.05,.6);_('impact-heavy-firm','m14',None,-.05,.5)
_('rise','m15',None,.8,.5);_('impact-heavy-hard','m16','mateo',-.05,.9);_('sting-playful-short','m16','último',-.1,.5);_('tromb','m17','fin',.05,.7);_('impact-heavy-firm','m18',None,-.05,.6);_('crick','m20','fin',.12,.45)
# comisaria
_('mechanical-latch-heavy','s1',None,0,.6);_('whoosh-fast-hard','s3',None,.1,.6);_('pop','s3',None,.15,.5,14,.05)
for k in('a1','d1','c1','e1','i1'):_('impact-heavy-firm',k,None,0,.55);_('foley-card-slide',k,None,.1,.6)
_('foley-wood-touch','a3',None,0,.4);_('boing','a5','fin',.03,.5);_('mechanical-latch-heavy','a6','inocente',.3,.8);_('swish-hard','a6','puntería',-.25,1);_('impact-light-soft','a6','puntería',.06,1)
_('pop-large-in','d3','plancho',0,.5);_('mechanical-latch-heavy','d4','inocente',.3,.8);_('writing-eraser','d4','ha',0,.8);_('writing-eraser','d4','comisaría',0,.8)
_('props-doorbell','c2',None,-.35,.6);_('mechanical-latch-light','c3',None,-.05,.9);_('foley-wood-touch','c4',None,.3,.5,5,.2);_('impact-heavy-hard','c4','fin',.1,1);_('time-clock-fast','c5',None,0,.6);_('mechanical-latch-light','c5','sale',-.1,.8);_('ding','c5','alquiler',0,.6)
_('pop-large-bubble','e3',None,-.18,.5);_('bass-sub-drop-short','e5','fuente',0,.7);_('scratch','e6',None,-.1,.6);_('ding','e7','propina',0,.6);_('writing-marker-write','e8','apunta',0,.6);_('mechanical-latch-heavy','e8','muy',-.1,.6)
_('props-splash','i1','piscina',0,.6);_('bass-sub-drop-short','i3','mano',0,.8);_('boom-hit-medium','i5','verde',-.1,.8);_('rise','i5','muy',-.05,.6);_('swish-hard','i5','cogió',-.1,.9);_('pop-medium-bubble','i5','saludó',-.05,.7,3,.18);_('crick','i6','fin',.05,.4);_('boing','i7','educado',.1,.5)
# tapa
_('impact-heavy-firm','k1',None,0,.5);_('impact-heavy-firm','k1','kétchup',0,.5);_('impact-heavy-firm','k1','mano',0,.6);_('cinematic-slam-big','k1','encaja',-.1,.7);_('foley-wood-touch','k2',None,.1,.4,9,.33);_('foley-paper-slide','k3','papel',-.05,1)
_('writing-marker-write','k4','kétchup',-.4,.15);_('writing-marker-write','k4','patatas',-.3,.15);_('cinematic-slam-big','k4','vecino',-.25,.9);_('boing','k6','fin',0,.4);_('impact-deep-firm','k8','norma',0,.5);_('bonk','k10','nada',0,.8);_('bonk','k11','tampoco',0,.9);_('impact-heavy-firm','k12',None,0,.6)
_('scratch','k14','sube',-.1,.7);_('tromb','k14','dedo',.05,.7);_('mechanical-ratchet-heavy','k15','cincuenta',-.6,.5);_('impact-deep-firm','k15','fin',0,.6);_('click-snap-firm','k16','suscrito',.85,.9);_('notification-success-ding-ding','k16','suscrito',.95,.5)
TAM('k18','fin',.15,4,.28,.44);TAM('k19',None,0,4,.35,.44);_('whoosh-fast-medium','k20','dan',-.05,.7);_('impact-heavy-hard','k20','atrás',-.05,.7);_('crick','k21','fin',.15,.5,2,.5)
# abajo
_('foley-card-slide','b1','cuerda',-.1,.8);_('click-snap-firm','b1','linterna',0,.7);_('pop-large-in','b1','patata',0,.7);_('wind','b2',None,0,.6,4,1.0);_('thud','b4','suelo',-.1,.7);_('click-snap-firm','b4','enciende',.1,.9);_('cinematic-slam-big','b4','ojos',-.3,1)
_('bass-sub-drop-short','b5',None,0,.7);_('boom-hit-medium','b7','fin',.05,.8);_('scratch','b8','silla',-.1,.5);_('pop-large-in','b8','servilleta',0,.6);_('boing','b11','madera',0,.5);_('foley-paper-slide','b12',None,.1,.8)
_('shimmer-medium-sparkle','b13','con',0,.5);TAM('b16','tocar',0,8,.35);_('splash','b17','fin',.5,.25);_('pop-large-bubble','b18','fin',.02,.7);_('swish-soft','b19','esto',-.1,.6);_('shimmer-medium-bright','b19','fin',.1,.5);_('notification-success-sparkle','b20','solo',0,.5)
# segunda tapa
_('scratch','f3','masticar',0,.4);_('bass-sub-drop-short','f4','para',0,.7);_('impact-deep-hard','f5','otra',0,.8);_('mechanical-ratchet-heavy','f6','cadenas',-.1,.8)
for i in range(3):_('impact-deep-hard','f7','fin',.25+.42*i,1);_('impact-heavy-hard','f7','fin',.25+.42*i,.7)
_('impact-deep-firm','f8',None,0,.4);_('boom-hit-medium','f9','fin',.05,.7)
# final
_('crick','z2',None,0,.25,2,.7);TAM('z2','vuelve',0,6,.45);TAM('z3',None,0,6,.4,.21);TAM('z3','fin',.1,4,.3,.42);_('swish-hard','z5','fin',.05,1);_('impact-light-soft','z5','fin',.38,1)
_('pop-medium-bubble','z6',None,0,.45,8,.3);_('click-snap-firm','z6','suscríbete',.85,.9);_('notification-success-ding-ding','z6','suscríbete',.95,.5);_('impact-deep-firm','z7','segunda',-.2,.8);_('notification-success-sparkle','z8',None,0,.5)
for i in range(3):_('impact-deep-hard','z8','fin',8.0+.42*i,.9)
_('bass-sub-drop-short','z9',None,0,.7)
# chistes nuevos
_('impact-light-soft','n5b',None,-.1,.9);_('scratch','p4b',None,-.15,.9);_('impact-heavy-firm','p4b',None,0,.6)
_('notification-success-fanfare','m17b','cerrado',0,.45);_('foley-wood-touch','s3b',None,.5,.4,4,.18);_('boing','s3b','también',.15,.6)
_('ding','c6','luz',0,.6);_('tromb','k23','fin',.05,.7);_('impact-deep-firm','k22','alcalde',0,.6);_('pop-medium-in','m13','y',-.12,.4)
