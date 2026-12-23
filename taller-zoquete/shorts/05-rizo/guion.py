L=[('N','Una de las primeras montañas rusas con rizo... ¡lesionaba el cuello!',1,.05),
('Z','¡Si es solo un círculo!',1,.1),
('N','Nueva York, año mil ochocientos noventa y cinco. El rizo era un círculo perfecto.',1,.08),
('Z','¿Y qué tiene de malo?',1,.1),
('N','Que entras de golpe. Pasas de ir recto... ¡a que te aplaste el asiento!',1,.1),
('Z','¡Mi cuello! Ah, no... no tengo cuello.',1,.12),
('N','Aquello no duró. Y los rizos casi desaparecieron, durante décadas.',1,.1),
('N','Hasta que un ingeniero alemán lo estiró... ¡como una lágrima!',1,.08),
('Z','¿Una lágrima? Qué triste.',1,.1),
('N','Abajo, la curva es ancha. Entras poco a poco.',1,.06),
('N','Arriba, es cerrada. Vas más lento... ¡y pasas sin caerte!',1,.08),
('N','Por eso, los rizos de hoy casi nunca son redondos.',1,.12),
('Z','Vale, me subo. ¡Paren esto, que me bajo!',1,.7)]
CALLA=[((5,'ah'),-.1,(6,None),0),((12,None),0,(12,'¡paren'),0)]
SFX=[('mechanical-ratchet-light',0,None,0,.4,3,.4),('whoosh-slow-hard',0,'montañas',.1,.7),('impact-heavy-hard',0,'lesionaba',.1,.7),('crack',0,'cuello',0,.4),('boing',1,None,0,.3),
('props-shop-bell',2,None,0,.3),('writing-marker-draw',2,'rizo',0,.7),('tone-ding-high',2,'perfecto',.1,.25),
('whoosh-fast-hard',4,'entras',0,.5),('impact-heavy-hard',4,'golpe',0,.9),('transform-shrink',4,'aplaste',0,.5),('boing',4,'asiento',0,.35),('crack',5,None,0,.35),('notification-failure-deflate',5,'fin',-.15,.35),
('digital-power-down',6,None,.1,.35),('impact-medium-hard',6,'duró',.05,.7),('crick',6,'décadas',-.1,.06),('wind',6,'desaparecieron',0,.5),
('transform-stretch',7,'estiró',0,.7),('boing',7,'estiró',.2,.4),('shimmer-medium-bright',7,'lágrima',0,.35),('props-drip',8,'lágrima',.1,.6),
('whoosh-slow-soft',9,None,.3,.6),('tone-step-1',9,'ancha',0,.35),('tone-step-3',10,'cerrada',0,.35),('whoosh-fast-medium',10,'lento',.2,.5),('notification-success-pluck',10,'fin',-.1,.35),
('notification-failure-knock',11,'eso',.1,.3),('notification-success-ding-ding',11,'redondos',-.1,.35),('whoosh-medium-hard',12,'¡paren',0,.6),('notification-failure-wobble',12,'bajo',0,.4),('notification-failure-fall',12,'fin',.05,.4)]
# cierre: pedir like y suscripcion
CTA=1;L.append(('Z','¡Dale a laik y suscríbete, que yo no puedo más!',1.1,.45,'¡Dale a like y suscríbete, que yo no puedo más!'))
