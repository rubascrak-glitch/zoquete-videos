L=[('N','En mi pueblo, si te ríes de una idea... ¡la tienes que hacer tú!',1,.05),
('Z','¡Eso no va a pasar!',1,.1),
('N','Un vecino propone un puente... hecho de pan.',1,.08),
('Z','¿De pan? ¡Jajajá, qué risa!',1,.12),
('N','Tres días amasando. Y justo cuando lo acaba... ¡se lo comen los patos!',1,.1),
('N','Luego, una señora quiere paraguas... para peces.',1,.08),
('Z','No me río. No me río. ¡Jajajá, no puedo!',1,.12),
('N','Y ahí va Zoquete, buceando... repartiendo paraguas de uno en uno.',1,.1),
('Z','¡Se acabó! ¡No me río nunca más!',1,.1),
('N','Pero entonces, una niña levanta la mano.',1,.08),
('N','Mi idea es que Zoquete... ¡invite a cenar a todo el pueblo!',1,.1),
('Z','¿Yo? ¡Jajajá, sí, claro! Oh, no.',1,.2),
('N','Dicen que todavía está fregando platos.',1,.12),
('Z','Vale. Era buena idea.',1,.75)]
CALLA=[((6,None),0,(6,'¡ja'),0),((9,'fin'),-.2,(10,None),.2),((11,'oh'),-.1,(12,None),0)]
SFX=[('notification-attention-clear',0,None,0,.3),('props-shop-bell',0,'tienes',0,0.30),('impact-deep-firm',0,'tú',0,.7),('boing',1,None,0,.3),('pop',2,'propone',0,.5),('pop',2,'pan',0,.6),
('props-shop-bell',3,'fin',-.05,0.42),('impact-heavy-hard',3,'fin',.05,.5),('foley-fabric-touch',4,'amasando',-.4,.8,4,.18),('notification-success-soft',4,'acaba',0,.35),('pop',4,'comen',0,.5,8,.09),('crack',4,'patos',0,.4),
('pop',5,'paraguas',0,.5),('pop',5,'peces',0,.5),('time-clock-fast',6,None,0,.4),('props-shop-bell',6,'fin',-.05,0.42),('impact-heavy-hard',6,'fin',.05,.5),
('props-splash',7,'zoquete',0,.8),('pop-large-bubble',7,'buceando',0,.5,3,.2),('appear-flip-quick',7,'repartiendo',.1,.5),('appear-flip-quick',7,'paraguas',.1,.5),('scratch',8,'acabó',0,.3),('impact-heavy-hard',8,'nunca',0,.6),
('swish-soft',9,'levanta',0,.6),('tone-ding-high',9,'mano',0,.35),('cinematic-drum-big',10,'invite',0,.5),('celebration-applause-small',10,'cenar',0,.45),
('props-shop-bell',11,'oh',-.12,0.54),('notification-failure-fall',11,'no',.1,.4),('foley-glass-touch',12,None,.2,.6,6,.3),('props-drip',12,'fregando',0,.6),('foley-wood-touch',13,None,0,.4),('props-splash',13,'fin',.2,.6),('foley-glass-slide',13,'fin',.1,.6),('impact-medium-hard',13,'fin',.4,.7)]
# cierre: pedir like y suscripcion
CTA=1;L.append(('Z','Dale a laik y suscríbete, ¡o friegas los platos!',1.1,.45,'Dale a like y suscríbete, ¡o friegas los platos!'))
