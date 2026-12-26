# «Este pueblo solo tiene 200 vecinos», versión de YouTube. Formato popular «cada seguidor es un habitante»; textos, chistes y dibujos propios.
VOZ=.92;VELOZ=1.0;AIRE=.9
AGUDO={'N':3.5}
SID={'T':8};VEL={'T':[1.14,1.08,1.2,1.03]}
L=[('N','Este pueblo es enorme, pero solo tiene doscientos vecinos.',1,.1),
('N','Porque aquí, cada suscriptor es un vecino.',1,.12),
('N','Somos tan pocos, que el alcalde también es el cartero, el cura, y la abuela.',1,.12),
('N','En el fútbol, el portero es un árbol.',1,.25),
('T','¡Paradón!',1,.3),
('N','Y al gigante hay que estrujarlo entre cuatrocientos. Hoy han venido cinco.',1,.08),
('H','hus hus hus hus hus hus',1,.15),
('N','Pero si te suscribes, mañana hay un vecino más. Con su casa, y con tu nombre en la puerta.',1,.15),
('N','Y cuando seamos cincuenta mil, abriremos lo que hay debajo de la fuente.',1,.25),
('N','Suscríbete, y comenta cómo te hago: ¿con boina, con gafas, o con bigote?',1,.12),
('N','Y date prisa. Que se está abriendo solo.',1,.08),
('H','hus hus hus hus hus hus',1,.45)]
HUS={6:1.6,11:1.6}
AVISO=-1
SFX=[('impact-heavy-hard',0,None,0,.8),('wind',0,'pero',-.1,.5),('whoosh-fast-hard',0,'pero',-.1,.6),('pop-large-in',0,'doscientos',0,.8),
('click-snap-firm',1,None,.97,.9),('transform-grow',1,None,.95,.4),('impact-deep-hard',1,None,1.27,.9),('notification-success-ding-ding',1,None,1.5,.7),
('pop-large-bubble',2,'alcalde',-.05,.8),('pop-medium-bubble',2,'cartero',-.05,.8),('dong',2,'cura',-.05,.5),('pop-medium-in',2,'cura',-.05,.7),('pop-large-in',2,'abuela',-.05,.9),('notification-success-bubble',2,'abuela',.05,.5),
('impact-medium-firm',3,'portero',0,.8),('whoosh-fast-hard',3,'portero',.02,.7),('bonk',3,'árbol',.12,1),('shimmer-medium-bright',4,None,0,.6),('bonk',4,None,.42,1.1),('notification-failure-fall',4,None,.5,.7),
('impact-heavy-hard',5,'cuatrocientos',-.05,.8),('notification-failure-deflate',5,'cinco',0,.7),
('transform-stretch',6,None,.1,.5),('notification-error-soft',6,'fin',0,.5),
('click-snap-firm',7,None,1.0,.9),('pop',7,'vecino',-.08,.6,7,.17),('magic',7,'vecino',-.05,.6),('whoosh-fast-hard',7,'casa',-.35,.6),('impact-heavy-firm',7,'nombre',-.1,.8),('notification-success-sparkle',7,'nombre',0,.6),
('notification-success-ding-ding',8,'mil',0,.5),('mechanical-ratchet-heavy',8,'abriremos',0,.7),('mechanical-latch-heavy',8,'debajo',-.1,.9),('boom-hit-medium',8,'debajo',0,.8),('bass-sub-drop-short',8,'fuente',0,.8),
('click-snap-firm',9,None,.97,.8),('pop-large-in',9,'boina',-.05,.7),('pop-large-in',9,'gafas',-.05,.7),('pop-large-in',9,'bigote',-.05,.7),
('mechanical-ratchet-heavy',10,None,.1,.7),('mechanical-latch-heavy',10,'abriendo',-.05,1),('boom-hit-medium',10,'abriendo',0,.9),('bass-sub-drop-short',10,'solo',0,.9),('bonk',11,None,0,.6,6,.27),('impact-heavy-hard',11,'fin',.12,1),('boom-hit-medium',11,'fin',.12,.9)]
CALLA=[]
