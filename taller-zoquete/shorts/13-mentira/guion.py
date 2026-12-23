L=[('N','En mi pueblo, si mientes... ¡te crece la hoja!',1,.05),
('Z','¡Yo no miento nunca!',1,.1),
('N','Y zas. La hoja crece un palmo.',1,.1),
('Z','Bueno... casi nunca.',1,.08),
('N','¡Y crece otro palmo!',1,.12),
('N','Y la panadera pregunta: ¿quién se ha comido la tarta?',1,.1),
('Z','¡Ha sido el pato!',1,.1),
('N','¡Pum! Ya no es una hoja. ¡Es un árbol!',1,.1),
('Z','¡Qué va! ¡Si no pesa nada!',1,.1),
('N','Y crece tanto... ¡que tapa el sol de todo el pueblo!',1,.12),
('Z','¡Vale, vale! ¡La tarta me la comí yo!',1,.1),
('N','Y el árbol encoge... y todo vuelve a la normalidad.',1,.1),
('Z','Además, estaba malísima.',1,.5)]
CALLA=[((3,None),-.05,(3,'fin'),.1),((12,None),-.05,(12,'fin'),.1)]
SFX=[('transform-grow',0,'crece',0,.6),('boing',1,None,0,.3),('transform-stretch',2,'crece',-.05,.7),('pop',2,'palmo',0,.4),('transform-stretch',4,None,.1,.7),('foley-glass-touch',5,'tarta',0,.6),('notification-attention-clear',5,'quién',0,.35),
('impact-heavy-hard',7,None,0,.8),('transform-grow',7,'árbol',-.1,.7),('foley-wood-touch',8,'pesa',0,.5),('crick',8,'fin',-.4,.05),('riser-1s-soft',9,None,0,.4),('transform-grow',9,'tanto',0,.6),('boom-drop-medium',9,'tapa',0,.6),
('move-bounce',10,'comí',0,.5),('transform-shrink',11,'encoge',0,.7),('notification-success-soft',11,'normalidad',0,.35),('transform-grow',12,'fin',.05,.8),('boing',12,'fin',.1,.5)]
CTA=1;L.append(('Z','Dale a laik y suscríbete... ¡que esto pesa muchísimo!',1.1,.45,'Dale a like y suscríbete... ¡que esto pesa muchísimo!'))
