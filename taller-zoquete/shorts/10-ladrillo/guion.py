L=[('N','En mi pueblo, por cada suscriptor te dan un ladrillo.',1,.05),
('Z','¡Pues yo tendré un castillo!',1,.1),
('N','El vecino tiene cien mil. Vive en un palacio... ¡con piscina!',1,.08),
('N','La panadera tiene diez mil. ¡Y se ha hecho un ascensor!',1,.08),
('Z','¿Y mi casa? ¿Cuál es mi casa?',1,.12),
('N','Y Zoquete... tiene uno. Solo uno.',1,.35),
('Z','¿Un ladrillo?',1,.25),
('N','Intenta dormir debajo... y se le mojan los pies.',1,.1),
('N','Intenta cerrar la puerta. Pero no tiene puerta.',1,.1),
('N','Y entonces pasa un pato. ¡Y le da a suscribirse!',1,.08),
('Z','¡Dos ladrillos! ¡Ya tengo pasillo!',1,.1),
('N','Pero el pato se queda a vivir. Y ahora... no cabe Zoquete.',1,.35)]
CALLA=[((5,'un'),-.25,(7,None),0),((11,'no'),-.2,(11,'fin'),.3)]
SFX=[('pop',0,'cada',0,.4),('foley-wood-touch',0,'ladrillo',0,.7),('impact-medium-hard',0,'ladrillo',.02,.5),('boing',1,None,0,.3),
('transform-grow',2,'vive',-.1,.5),('impact-deep-firm',2,'palacio',0,.6),('props-splash',2,'piscina',0,.7),('transform-grow',3,'panadera',0,.45),('props-shop-bell',3,'ascensor',0,.35),
('swish-soft',4,'cuál',0,.5),('impact-light-hard',5,'un',0,.9),('crick',5,'fin',.05,.06),('notification-failure-fall',6,'fin',.02,.35),('props-drip',7,None,.1,.5),('props-splash',7,'mojan',0,.6),
('swish-medium',8,'cerrar',0,.5),('crick',8,'fin',0,.05),('foley-fabric-touch',9,'pasa',0,.5,3,.16),('click-snap-firm',9,'suscrib',0,.8),('notification-success-ding-ding',9,'suscrib',.08,.4),
('impact-medium-hard',10,'dos',0,.7),('celebration-popper',10,'pasillo',0,.4),('foley-fabric-touch',11,'pato',0,.5,2,.15),('impact-medium-hard',11,'no',0,.5),('notification-failure-wobble',11,'fin',-.05,.35)]
CTA=1;L.append(('Z','Dale a laik y suscríbete... ¡que llueve en mi casa!',1.1,.45,'Dale a like y suscríbete... ¡que llueve en mi casa!'))
