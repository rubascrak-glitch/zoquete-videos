# «En mi pueblo, si presumes...». Estructura inspirada en un Reel de @xpolartv; textos, chistes y dibujos propios.
VOZ=.9;VELOZ=1.0;AIRE=.9
SID={'P':6,'A':1,'T':8,'G':9,'D':7}          # panadero, abuela, pueblo, gigante, padre
VEL={k:[1.14,1.08,1.2,1.03] for k in SID}
TONO={'P':104,'A':108,'T':100,'G':84,'D':95}   # <100 = mas grave
AGUDO={'N':3.5}   # narrador con tono parecido al del Reel de referencia (voz sintetica propia, no clonada)
h=lambda n:' '.join(['hus']*n)
L=[('N','En mi pueblo, si presumes, te hinchas como un globo.',1,.1),
('N','Y para bajarte, te tienen que estrujar la barriga. Así.',1,.08),
('H',h(9),1,.12),
('N','El panadero dijo:',1,.06),
('P','¡Mi pan es el mejor de España!',1,.1),
('N','Y salió volando, con el pan y con el horno.',1,.1),
('N','Lo tuvo que bajar su mujer, a tirones,',1,.05),
('H',h(6),1,.06),
('N','y aterrizó en la fuente.',1,.18),
('N','Mi abuela salió a la puerta y dijo:',1,.06),
('A','¡Tengo ochenta años, y ni una termita!',1,.1),
('N','Se hinchó tanto que se quedó atascada. Empujó mi abuelo, empujó el cura,',1,.05),
('H',h(6),1,.05),
('N','y salió disparada por la chimenea.',1,.18),
('N','Y eso no es lo más loco. En las fiestas ganamos el concurso de tortillas, y el pueblo entero gritó:',1,.06),
('T','¡Somos los mejores zoquetes del mundo!',1,.1),
('N','Cuatrocientos zoquetes flotando. Abajo solo quedó la cabra.',1,.12),
('N','Y se desinflaron todos a la vez.',1,.05),
('H',h(9),1,.1),
('N','A mi primo lo encontramos en Pisa.',1,.2),
('N','¿Y ves al gigante del fondo? Era un zoquete normal, hasta que un día dijo:',1,.06),
('G','¡Las croquetas de mi madre son las mejores del mundo!',1,.12),
('N','Cada domingo lo estrujamos entre todos,',1,.05),
('H',h(6),1,.08),
('N','pero no se desinfla. Porque es verdad.',1,.25),
('N','Aunque el más raro es mi padre. Nunca se ha hinchado. Trabaja todo el día, y nunca presume de nada.',1,.2),
('N','Ayer le enseñé un dibujo que hice de él. Me salió fatal.',1,.3),
('N','Lo miró. Me miró. Y le gritó a toda la calle:',1,.12),
('D','¡Esto lo ha hecho mi hijo!',1,.2),
('N','Y por primera vez, mi padre flotó.',1,.6),
('N','Todos me dijeron: ¡estrújalo!',1,.15),
('N','Y yo les dije: no. Dejadlo un ratito.',1,.95),
('N','Comenta de quién presumes tú. Pero agárrate a algo.',1,.1),
('H',h(4),1,.3)]
HUS={2:2.01,7:1.416,12:1.596,18:2.243,23:1.415,33:1.002}   # duracion fija de cada «hus»
AVISO=-1;CORO={'T':6}
CALLA=[((27,'me'),0,(27,'gritó'),-.1)]
SFX=[('impact-medium-firm',0,'presumes',0,.4),('transform-inflate',0,'hinchas',-.15,.9),('pop-large-bubble',0,'hinchas',.05,.8),('transform-grow',0,'globo',0,.6),
('notification-failure-wobble',1,'bajarte',0,.4),('transform-stretch',1,'estrujar',0,.6),('impact-heavy-firm',1,'así',0,.6),('pop-medium-bubble',3,None,-.05,.6),
('shimmer-short-bright',4,'mejor',0,.4),('transform-inflate',5,None,0,.8),('whoosh-fast-hard',5,'volando',-.1,.8),('mechanical-ratchet-heavy',5,'horno',-.2,.5),('mechanical-ratchet-heavy',6,None,.1,.5),('mechanical-ratchet-heavy',6,'tirones',0,.5),
('notification-failure-fall',8,'aterrizó',0,.7),('impact-deep-hard',8,'fuente',-.03,.9),('props-splash',8,'fuente',-.03,1.2),('props-splash',8,'fuente',.15,.8),
('bonk',9,'puerta',0,.4),('shimmer-short-sparkle',10,'termita',0,.4),('transform-inflate',11,'hinchó',-.1,.9),('impact-heavy-hard',11,'atascada',-.05,.9),('bonk',11,'atascada',.05,.7),('foley-wood-touch',11,'mi',-.1,.9),('foley-wood-touch',11,'cura',-.1,.9),
('boom-hit-medium',13,'disparada',-.1,1),('whoosh-fast-hard',13,'disparada',-.05,1),('notification-success-sparkle',13,'chimenea',.1,.5),
('impact-deep-hard',14,'loco',-.02,.8),('notification-success-ding-ding',14,'ganamos',0,.7),('shimmer-medium-bright',14,'ganamos',.1,.6),('impact-heavy-firm',15,None,0,.7),
('pop',16,None,.1,.55,12,.11),('transform-grow',16,'flotando',-.4,.6),('beee',16,'cabra',.35,.9),
('notification-failure-deflate',17,'vez',0,.7),('notification-failure-deflate',18,None,.6,.7),('notification-failure-fall',18,None,1.2,.6),
('impact-heavy-hard',19,None,0,1),('bonk',19,None,.05,.8),('click-snap-firm',19,'pisa',0,.8,3,.22),('pop-large-in',20,'gigante',0,.6),('pop-small-in',20,'normal',0,.5),
('shimmer-short-bright',21,'croquetas',0,.4),('transform-inflate',21,'mejores',-.1,1),('bass-sub-drop-short',21,'mejores',.3,.9),('transform-grow',21,'del',0,.8),('boom-hit-medium',21,'mundo',.3,.8),
('dong',22,'domingo',0,.4),('notification-error-soft',24,'desinfla',0,.5),('shimmer-medium-sparkle',24,'verdad',0,.7),
('foley-wood-touch',25,None,.1,.35,6,.4),('pop-medium-in',26,'dibujo',0,.5),('notification-failure-wobble',26,'fatal',0,.5),('impact-medium-firm',28,None,0,.5),
('shimmer-medium-bright',29,'flotó',-.3,.5),('impact-heavy-firm',30,'estrújalo',-.02,.6),('pop-large-in',32,None,.05,.6),('click-snap-firm',32,None,1.2,.9),('notification-success-pluck',32,None,1.22,.6),('transform-inflate',32,'agárrate',.15,.9)]
