L=[('N','En mi pueblo, si ves una cola... ¡te pones en la cola!',1,.05),
('Z','¿Y qué dan?',1,.1),
('N','Ni idea. Pero de ahí no se mueve nadie.',1,.1),
('Z','¡Uy! ¡Entonces es algo buenísimo!',1,.1),
('N','Detrás se pone el alcalde. Y una vaca. Y tres patos.',1,.1),
('Z','¡Eh, tú! ¡A la cola!',1,.1),
('N','Pasa un día. Pasa una semana. Y a Zoquete... le sale barba.',1,.12),
('N','Hasta que por fin... ¡le toca!',1,.12),
('Z','¡Hola! ¡Póngame dos!',1,.1),
('N','Y el primero de la cola le dice: yo solo me estaba atando el zapato.',1,.12),
('Z','¿El zapato?',1,.3),
('N','Entonces Zoquete se agacha a mirar... ¡y todos se ponen detrás de él!',1,.1),
('Z','¡Quedaos! ¡Es buenísimo!',1,.45)]
CALLA=[((2,'pero'),-.1,(2,'fin'),0),((10,None),-.05,(11,None),.1)]
SFX=[('pop',0,'ves',0,.5),('boing',0,'pones',0,.4),('crick',2,'pero',0,.06),('pop',4,'alcalde',0,.6),('pop',4,'vaca',0,.6),('pop',4,'patos',0,.6,3,.09),('whoosh-fast-medium',5,None,0,.5),
('time-clock-fast',6,None,0,.5),('whoosh-medium-medium',6,'semana',-.1,.5),('transform-grow',6,'barba',0,.5),('riser-1s-soft',7,None,0,.4),('notification-success-fanfare',7,'toca',0,.5),('props-shop-bell',8,None,0,.6),
('notification-failure-deflate',9,'zapato',0,.6),('crick',10,'fin',.05,.07),('foley-wood-touch',11,'agacha',0,.6),('pop',11,'ponen',0,.6,6,.08),('boing',12,None,0,.35)]
CTA=1;L.append(('Z','Dale a laik y suscríbete... ¡y no te cueles!',1.1,.45,'Dale a like y suscríbete... ¡y no te cueles!'))
