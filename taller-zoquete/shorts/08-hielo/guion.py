L=[('N','El hielo de la pista de patinaje no es blanco... ¡está pintado!',1,.05),
('Z','¿Pintado? ¡Anda ya!',1,.1),
('N','Una capa fina de hielo es transparente. Debajo, solo verías cemento gris.',1,.08),
('Z','Pues qué feo.',1,.1),
('N','Y sobre el gris... el disco negro casi no se vería.',1,.08),
('N','Así que primero enfrían el suelo, con tubos helados por dentro.',1,.08),
('N','Echan agua. Se congela... ¡y pintan el hielo de blanco!',1,.1),
('Z','¿Pintar encima del hielo? ¡Que me caigo!',1,.12),
('N','Luego dibujan las líneas y los escudos. También sobre el hielo.',1,.08),
('N','Y lo tapan con más capas de agua. Una, y otra, y otra.',1,.1),
('N','O sea, que la pintura está atrapada dentro... ¡como en un sándwich!',1,.1),
('Z','¿Un sándwich? ¡Me lo como!',1,.45),
('Z','¡Se me ha pegado la lengua!',1,.7,'¡Ze me ha pegado la lengua!')]
CALLA=[((3,'fin'),-.1,(4,None),0),((11,'fin'),0,(12,None),.05)]
SFX=[('swipe-fast-firm',0,None,.2,.5),('swipe-fast-firm',0,'pista',.1,.5),('writing-wipe',0,'pintado',-.1,.8),('props-splash',0,'pintado',.1,.4),('boing',1,None,0,.3),
('freeze',2,None,0,.35),('appear-flip-quick',2,'debajo',0,.5),('impact-medium-hard',2,'cemento',0,.5),('crick',3,'fin',-.1,.06),('foley-plastic-slide',4,'disco',0,.6),('notification-attention-soft',4,'vería',0,.3),
('digital-power-up',5,'enfrían',0,.35),('freeze',5,'tubos',0,.4),('props-splash',6,'agua',0,.7),('freeze',6,'congela',0,.4),('writing-wipe',6,'pintan',0,.8),
('swipe-fast-firm',7,'caigo',-.1,.6),('impact-heavy-hard',7,'fin',.05,.8),('writing-marker-draw',8,'dibujan',0,.7),('pop',8,'escudos',0,.5),('props-splash',9,'agua',0,.5),('tone-step-1',9,'una',0,.35),('tone-step-2',9,6,0,.0),('pop',9,'otra',0,.5,2,.35),
('foley-glass-touch',10,'atrapada',0,.7),('pop',10,'como',0,.4,5,.09),('notification-success-pluck',10,'sándwich',0,.35),('move-bounce',11,'como',0,.4),('foley-glass-touch',11,'fin',.1,.8),('freeze',11,'fin',.15,.5),
('transform-stretch',12,None,.2,.6),('transform-stretch',12,'lengua',0,.6),('notification-failure-wobble',12,'fin',.05,.4)]
# cierre: pedir like y suscripcion
CTA=1;L.append(('Z','¡Dale a laik y suscríbete, que no me despego!',1.1,.45,'¡Dale a like y suscríbete, que no me despego!'))
