L=[('N','Si te suscribes... ¡le cae un ladrillo!',1,.05),
('Z','¡Ay! ¡Quiero más, quiero más!',1,.1),
('N','Cada suscriptor es un ladrillo para su casa. Ayer tenía uno... ¡y hoy tiene setenta!',1,.06),
('N','Pero ojo al final... ¡que se lía!',1,.08),
('Z','¡Primero, la piscina!',1,.1),
('N','No. Primero, las paredes.',1,.1),
('N','Pone diez. Pone treinta. ¡Y se acabaron!',1,.1),
('N','La casa le llega... por la rodilla.',1,.3),
('Z','¡Es que es minimalista!',1,.12),
('N','Se tumba dentro... y se le salen los pies.',1,.1),
('N','Y llega el pato. ¡Con catorce primos!',1,.1),
('Z','¡Aquí no cabe nadie más!',1,.1),
('N','¡Suscríbete y pon el tuyo! Con cien, tendrá paredes. Y con mil... ¡techo!',1,.1),
('Z','¿Techo? ¿Y para qué quiero yo un...?',1,.3)]
CALLA=[((7,'por'),-.2,(7,'fin'),.2),((13,'un'),.1,(13,'fin'),.35)]
SFX=[('faller-1s-soft',0,'cae',0,.4),('click-snap-firm',0,None,.3,.7),('click-snap-firm',0,'suscribes',.12,.8),('notification-success-ding-ding',0,'suscribes',.16,.35),('impact-heavy-hard',0,'cae',.1,1),('bonk',0,'cae',.1,.7),('foley-wood-touch',1,None,0,.6,6,.13),('cinematic-thunder-big',3,'lía',-.1,.8),('riser-1s-soft',3,None,.5,.3),('click-snap-firm',12,'suscríbete',.1,.7),('pop',2,'uno',0,.5),('impact-deep-hard',2,'setenta',0,.8),('celebration-popper',2,'setenta',.05,.45),
('props-splash',4,'piscina',0,.7),('notification-failure-knock',5,None,0,.5),('foley-wood-touch',6,'diez',0,.7,5,.09),('foley-wood-touch',6,'treinta',0,.7,6,.08),('notification-failure-fall',6,'acabaron',.1,.4),
('crick',7,'fin',.02,.06),('transform-shrink',7,'rodilla',0,.5),('boing',8,None,0,.3),('foley-fabric-touch',9,'tumba',0,.7),('pop',9,'pies',0,.6),('pop',10,'pato',0,.5),('pop',10,'primos',-.1,.5,9,.06),
('impact-medium-hard',11,'nadie',0,.6),('tone-step-1',12,'cien',0,.4),('tone-step-3',12,'mil',0,.4),('transform-grow',12,'techo',-.1,.6),('cinematic-thunder-big',13,'fin',.02,.8),('props-splash',13,'fin',.2,.8)]
AVISO=7;CTA=1;L.append(('Z','¡Que me mojo! ¡Dale a laik y suscríbete!',1.1,.45,'¡Que me mojo! ¡Dale a like y suscríbete!'))
