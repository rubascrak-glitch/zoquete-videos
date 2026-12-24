L=[('N','¡Prohibido despertarse el primero!',1,.05),
('Z','¿Y qué pasa si me despierto?',1,.1),
('N','En mi pueblo, el primero que abre un ojo... ¡trabaja por todos!',1,.1),
('N','Así que nadie se mueve. Le toca cantar al gallo... ¡y se hace el dormido!',1,.1),
('N','Pasa un día. Pasan dos. Pasan cinco. ¡Y todos roncando de mentira!',1,.1),
('Z','Yo puedo estar así un año.',1,.12),
('N','Pero Zoquete... tiene que ir al baño.',1,.2),
('Z','¡No, no, no! ¡Ahora no!',1,.1),
('N','Se levanta con los ojos cerrados. Pisa al gato. Pisa al pato. Pisa al alcalde.',1,.1),
('N','¡Y todos callados!',1,.1),
('N','Llega a la puerta. Ya casi está. Y entonces... suena su despertador.',1,.15),
('N','Todo el pueblo... abre un ojo.',1,.35),
('Z','Eh... ¿buenos días?',1,.15),
('N','Lleva tres semanas... fregando platos.',1,.3)]
CALLA=[((6,'tiene'),-.2,(6,'fin'),.1),((10,'suena'),-.3,(10,'suena'),0),((11,'abre'),-.2,(11,'fin'),.3)]
SFX=[('time-alarm',0,None,.02,.5),('impact-heavy-hard',0,'prohibido',.1,.8),('boing',1,None,0,.3),('pop',2,'ojo',0,.7),('impact-deep-firm',2,'trabaja',0,.7),('scratch',3,'dormido',-.3,.5),
('time-clock-fast',4,None,0,.45),('boing',5,None,0,.2),('notification-failure-wobble',6,'baño',0,.7),('foley-wood-touch',7,None,0,.5,6,.12),('impact-medium-hard',8,'gato',0,.7),('pop-large-bubble',8,'pato',0,.7),('impact-medium-hard',8,'alcalde',0,.8),
('crick',9,'fin',-.05,.05),('foley-wood-touch',10,None,.1,.4,4,.25),('time-alarm',10,'suena',0,.8),('pop',11,'ojo',0,.8,5,.09),('crick',12,'fin',.02,.05),('props-splash',13,'fregando',0,.5)]
AVISO=2;CTA=1;L.append(('Z','¡Dale a laik y suscríbete! ¡Pero sin hacer ruido!',1.1,.45,'¡Dale a like y suscríbete! ¡Pero sin hacer ruido!'))
