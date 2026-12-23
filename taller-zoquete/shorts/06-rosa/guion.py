L=[('N','Pintaron una celda de rosa... ¡para calmar a los presos!',1,.05),
('Z','¿Con pintura? ¡Ni de broma!',1,.1),
('N','Estados Unidos, mil novecientos setenta y nueve. Una cárcel militar.',1,.08),
('N','Un investigador decía que ese tono exacto... ¡te quitaba la fuerza!',1,.1),
('Z','¿La fuerza? ¿A mí?',1,.12),
('N','Así que pintaron la celda entera. Y según él... ¡los presos se calmaban!',1,.1),
('Z','¡No puede ser!',1,.12),
('N','La idea se hizo famosa. Y otras cárceles... ¡también se pintaron de rosa!',1,.1),
('N','Pero años después, lo probaron mejor. Unos presos en celdas rosas. Otros, en blancas.',1,.1),
('Z','¿Y quién ganó?',1,.15),
('N','Nadie. Los dos grupos estaban igual.',1,.12),
('N','O sea, que la pintura milagrosa... era solo pintura.',1,.12),
('Z','¡Lo sabía! ¡Por fin tengo razón!',1,.85)]
CALLA=[((4,'fin'),-.1,(5,None),0),((9,'fin'),-.1,(10,'los'),0),((12,'fin'),.1,(12,'fin'),.8)]
SFX=[('writing-wipe',0,None,.1,.8),('props-splash',0,'rosa',0,.5),('notification-success-soft',0,'calmar',0,.35),('boing',1,None,0,.3),
('mechanical-lock-heavy',2,None,0,.7),('mechanical-latch-heavy',2,'cárcel',0,.7),('shimmer-short-bright',3,'tono',0,.3),('transform-deflate',3,'quitaba',0,.5),('impact-heavy-hard',3,'fuerza',.1,.8),
('notification-failure-deflate',4,'fin',-.05,.45),('writing-wipe',5,'pintaron',0,.8),('props-splash',5,'entera',0,.4),('notification-success-warm',5,'calmaban',0,.35),
('impact-heavy-hard',6,'no',0,.6),('impact-heavy-hard',6,'puede',0,.6),('impact-deep-hard',6,'ser',0,.8),('pop',7,'otras',0,.45,6,.17),('notification-success-sparkle',7,'rosa',0,.3),
('appear-flip-quick',8,'rosas',-.1,.5),('appear-flip-quick',8,'blancas',-.1,.5),('time-clock-fast',9,'ganó',.1,.35),('impact-deep-firm',10,None,0,.8),('tone-ding-low',10,'igual',0,.35),
('shimmer-medium-soft',11,'milagrosa',0,.35),('impact-medium-hard',11,'solo',.05,.6),('notification-failure-thud',11,'pintura',.3,.0),('celebration-popper',12,None,.05,.5),('celebration-applause-small',12,'fin',-.6,.35),('props-splash',12,'fin',.28,1),('foley-wood-touch',12,'fin',.3,.8),('notification-failure-fall',12,'fin',.45,.35)]
# cierre: pedir like y suscripcion
CTA=1;L.append(('Z','Dale a laik y suscríbete. ¡Y no te rías de mí!',1.1,.45,'Dale a like y suscríbete. ¡Y no te rías de mí!'))
