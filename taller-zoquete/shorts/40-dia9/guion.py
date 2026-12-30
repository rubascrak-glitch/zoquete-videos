# Sin numero de Dia (30 de diciembre, se sube en cuanto esta): espejo del Día 1, el que más suscriptores dio. Allí eran tan POCOS que…; aquí son TANTOS que… y solo hay un baño. La pregunta (¿quién está dentro?) se abre en la primera frase y se contesta en la última.
PAUSA=.17;VOZ=.86;VELOZ=1.0;AIRE=.85;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={'Stevan':'Estevan'}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N','Este pueblo tiene casi dos mil vecinos. Y un solo baño.',1,.1),
('N','Porque aquí, cada suscriptor es un vecino. Y hace tres días, éramos doscientos.',1,.12),
('N','Ahora somos tantos, que para dormir nos apilamos.',1,.12),
('N','Y hoy, el de abajo está resfriado.',1,.25),
('T','¡Achís!',1,.75),
('N','Y si das los buenos días a todos, terminas de noche.',1,.12),
('N','Buenos días, Salomé. Buenos días, Stevan. Buenos días, Samuel. Buenas noches, Marta.',1,.2),
('N','Y la cola del baño da tres vueltas a la fuente. Porque hay alguien dentro, desde el lunes.',1,.15),
('M','¡Ocupado!',1,.2),
('N','Nadie sabe quién es. Así que hoy, empujamos todos.',1,.08),
('H','hus hus hus hus hus hus',1,.15),
('N','No se ha abierto. Pero ahora el baño está en otro pueblo.',1,.35),
('N','Si te suscribes, mañana hay un vecino más. Con tu casa, con tu nombre en la puerta, y con el último puesto de la cola.',1,.15),
('N','Y cuando seamos cincuenta mil, abriremos lo que hay debajo de la fuente. Ojalá sea otro baño.',1,.2),
('N','Suscríbete, y comenta cómo te hago: ¿con corona, con cuernos, o con pizza?',1,.15),
('N','Y date prisa. Que se está abriendo.',1,.35),
('M','¿Queda papel?',1,.6)]
HUS={10:1.6}
AVISO=-1
CALLA=[]
SFX=[('whoosh-fast-medium',0,None,.05,.6),('pop',0,'mil',0,.5,10,.05),('impact-heavy-hard',0,'baño',-.05,1),('bass-rumble-short',0,'baño',0,.5),
('click-snap-firm',1,None,.95,.9),('notification-success-ding-ding',1,None,1.05,.4),('impact-medium-hard',1,None,1.27,.9),('faller-1s-soft',1,None,.6,.5),('notification-failure-wobble',1,'doscientos',.3,.4),
('faller-1s-soft',2,None,-.1,.6),('pop',2,None,.1,.6,20,.045),('foley-wood-touch',2,'tantos',0,.5,8,.06),('swish-soft',2,'dormir',-.4,.8),('transform-stretch',2,'apilamos',-.1,.4),
('notification-failure-deflate',3,'resfriado',.35,.6),('bass-sub-drop-short',3,'fin',-.1,.7),
('celebration-popper',4,None,-.02,1.3),('boom-hit-medium',4,None,0,1),('impact-deep-hard',4,None,.02,.9),('whoosh-fast-hard',4,None,.05,.9),('bonk',4,'fin',.05,.9,4,.13),
('foley-wood-touch',5,None,0,.5,12,.13),('swish-soft',5,'noche',-.1,.9),('shimmer-short-sparkle',5,'noche',.05,.5),
('impact-heavy-hard',7,'tres',0,.7),('whoosh-fast-medium',7,'tres',-.15,.7),('bass-rumble-short',7,'dentro',0,.8),('impact-deep-hard',7,'lunes',-.05,.9),
('impact-heavy-hard',8,None,-.02,1.1),('impact-medium-firm',8,None,.1,.8,3,.12),
('swish-hard',9,'así',-.1,.7),('impact-medium-hard',9,'empujamos',-.04,.8),
('impact-medium-firm',10,None,.12,.7,6,.27),('foley-wood-touch',10,None,.05,.6,10,.15),
('notification-failure-deflate',11,'abierto',.2,.8),('whoosh-fast-hard',11,'baño',-.35,1),('impact-heavy-hard',11,'baño',.1,1),('bonk',11,'baño',.12,.8),
('click-snap-firm',12,None,1.0,.8),('notification-success-ding-ding',12,'vecino',-.05,.5),('appear-poof',12,'vecino',-.08,.7),('swish-hard',12,'casa',-.38,.7),('impact-medium-hard',12,'nombre',-.15,.8),('whoosh-fast-medium',12,'último',-.32,.7),('notification-failure-wobble',12,'fin',-.1,.6),
('notification-success-ding-ding',13,'mil',0,.5),('mechanical-ratchet-heavy',13,'abriremos',0,.7),('mechanical-latch-heavy',13,'debajo',-.1,.9),('boom-hit-medium',13,'debajo',0,.8),('bass-sub-drop-short',13,'fuente',0,.8),('swish-soft',13,'ojalá',-.05,.7),
('pop',14,'corona',-.05,.8),('pop',14,'cuernos',-.05,.8),('pop',14,'pizza',-.05,.8),('click-snap-firm',14,None,.95,.7),
('mechanical-latch-heavy',15,None,.05,.5),('mechanical-ratchet-heavy',15,'abriendo',-.12,1),('bass-rumble-short',15,'abriendo',0,1),
('boom-hit-medium',16,None,-.08,.9),('impact-heavy-hard',16,None,-.08,1),('bass-sub-drop-short',16,'fin',.05,.9)]
for n,h in(('salomé','move-spin'),('stevan','appear-poof'),('samuel','impact-medium-firm'),('marta','notification-failure-wobble')):SFX+=[('swish-hard',6,n,-.45,.6),(h,6,n,-.1,.5)]
