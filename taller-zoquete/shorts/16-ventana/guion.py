L=[('N','En Japón hay unas ventanitas... ¡que esquivan una ley!',1,.05),
('Z','¿Una ventana criminal?',1,.1),
('N','Allí, apostar por dinero está prohibido casi siempre.',1,.08),
('N','Pero hay miles de salas de pachinko. Metes bolas... y si ganas, te dan más bolas.',1,.08),
('Z','¿Bolas? ¡Yo quiero dinero!',1,.1),
('N','La sala no te lo puede dar. Solo puede darte un premio.',1,.1),
('N','Por ejemplo... una cajita con un pelín de oro.',1,.1),
('Z','¿Y esto dónde lo gasto?',1,.1),
('N','Sales, giras la esquina... ¡y una ventanita te la compra!',1,.1),
('Z','¡Anda! ¡Qué casualidad!',1,.1),
('N','Luego la cajita vuelve a la sala. ¡Y vuelta a empezar!',1,.1),
('N','Como son negocios distintos... sobre el papel, nadie ha apostado.',1,.1),
('Z','¿Apostar, yo? ¡Yo colecciono ventanas!',1,.45)]
CALLA=[((7,'fin'),-.05,(8,'giras'),0),((11,'papel'),0,(11,'fin'),0)]
SFX=[('pop',0,'ventanitas',0,.5),('swipe-fast-firm',0,'esquivan',0,.7),('boing',1,None,0,.3),('impact-heavy-hard',2,'prohibido',0,.7),('digital-denied',2,'prohibido',.1,.3),('money-coins-pour',3,'bolas',0,.6),('notification-success-fanfare',3,'ganas',0,.4),('money-coins-pour',3,'más',0,.6),
('notification-failure-knock',5,'puede',0,.4),('pop',5,'premio',0,.5),('shimmer-short-sparkle',6,'oro',0,.6),('foley-plastic-touch',6,'cajita',0,.6),('whoosh-fast-medium',8,'giras',0,.6),('foley-wood-slide',8,'ventanita',0,.7),('money-register',8,'compra',0,.7),
('whoosh-fast-medium',10,'vuelve',0,.6),('move-spin',10,'vuelta',0,.5),('foley-paper-touch',11,'papel',0,.8),('crick',11,'nadie',.1,.05),('pop',12,'colecciono',0,.5,4,.08)]
CTA=1;L.append(('Z','Dale a laik y suscríbete... ¡y te regalo una bola!',1.1,.45,'Dale a like y suscríbete... ¡y te regalo una bola!'))
