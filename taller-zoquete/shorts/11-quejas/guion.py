L=[('N','En mi pueblo, si te quejas... ¡encoges!',1,.05),
('Z','¡Menuda tontería!',1,.1),
('N','Y claro, el pobre encoge un palmo.',1,.1),
('Z','¡Oye! ¡Esto es injusto!',1,.08),
('N','Otro palmo.',1,.12),
('Z','¡Qué frío hace! ¡Y qué mal huele!',1,.1),
('N','En dos minutos... ya vive en una taza.',1,.12),
('N','Una hormiga lo confunde con una miga. ¡Y se lo lleva a casa!',1,.08),
('Z','¡Socorro! Digo... ¡qué hormiga tan maja!',1,.1),
('N','Y al decir algo bueno... ¡crece!',1,.08),
('Z','¡Qué bonito es todo! ¡Qué guapos sois!',1,.1),
('N','Y crece, y crece... ¡hasta que no cabe en el pueblo!',1,.12),
('Z','Vale. Yo quiero volver a mi taza.',1,.4)]
CALLA=[((4,None),-.05,(4,'fin'),.1),((12,None),0,(12,'fin'),.1)]
SFX=[('zip-out-hard',0,'encoges',0,.6),('transform-deflate',0,'encoges',0,.4),('boing',1,None,0,.3),('transform-deflate',2,'encoge',0,.6),('pop',2,'palmo',0,.5),
('transform-deflate',4,None,.1,.6),('pop',4,'palmo',0,.5),('foley-glass-touch',6,'taza',0,.9),('props-splash',6,'taza',.1,.4),
('foley-wood-touch',7,'hormiga',0,.4,6,.1),('pop',7,'miga',0,.5),('whoosh-fast-medium',7,'lleva',0,.5),('foley-wood-touch',7,'lleva',0,.4,7,.09),('scratch',8,'digo',0,.3),
('transform-inflate',9,'crece',-.1,.7),('notification-success-soft',9,'crece',.1,.35),('transform-inflate',10,'bonito',0,.4),('transform-inflate',10,'guapos',0,.5),
('impact-heavy-hard',11,1,0,.7),('impact-deep-hard',11,3,0,.8),('boom-hit-medium',11,'cabe',0,.7),('crack',11,'pueblo',0,.5),('foley-glass-touch',12,'taza',0,.6),('zip-out-hard',12,'fin',.08,.4)]
CTA=1;L.append(('Z','Dale a laik y suscríbete... ¡o me quejo otra vez!',1.1,.45,'Dale a like y suscríbete... ¡o me quejo otra vez!'))
