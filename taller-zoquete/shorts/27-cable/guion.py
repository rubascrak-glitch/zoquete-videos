L=[('N','Un cable de la luz cae encima de tu coche. ¿Te bajas?',1.04,.08),
('Z','¡Yo me largo de aquí!',1.05,.12),
('N','¡Quieto! Si pones un pie en el suelo... puede ser tu último paso.',1.02,.12),
('N','Dentro estás a salvo. La electricidad va por la chapa, y baja al suelo sin tocarte.',1.02,.12),
('Z','¡Suscríbete antes de que me fría!',1.02,.15),
('N','Pero si tocas el coche y el suelo a la vez... el cable eres tú.',1.02,.15),
('N','Y hay algo peor. El suelo también tiene corriente.',1.02,.12),
('N','Se reparte en anillos, como una piedra en un charco. Cerca, muchísima. Lejos, casi nada.',1.02,.12),
('N','Si das un paso, cada pie pisa un anillo distinto. ¡Y te sube por una pierna y te baja por la otra!',1.04,.2),
('Z','¿Y entonces qué hago?',1,.1),
('N','Quédate dentro, llama al ciento doce... y que nadie se acerque.',1.02,.15),
('N','¿Y si el coche se quema? Cruza los brazos, junta los pies... ¡y salta! Sin tocar el coche.',1.02,.15),
('N','Ahora aléjate diez metros, arrastrando los pies. Siempre juntos.',1.02,.12),
('Z','¡Parezco un pingüino!',1,.12),
('N','Ríete. Pero el pingüino llega a casa.',1,.15),
('N','Mándaselo a alguien que conduzca. Un día le puede salvar la vida.',1.02,.2)]
CALLA=[((2,'suelo'),.45,(2,'puede'),0),((5,'vez'),.35,(5,'cable'),-.1)]
SFX=[('cinematic-thunder-big',0,None,0,.6),('impact-heavy-hard',0,'encima',.05,.75),('digital-interference',0,'coche',.1,.35),('click-latch-firm',1,'largo',0,.5),
('impact-deep-hard',2,None,0,.7),('cinematic-drum-big',2,'último',0,.6),('digital-power-down',3,'electricidad',0,.35),('pop',4,None,0,.5),('digital-interference',4,'fría',0,.35),
('impact-heavy-hard',5,'cable',0,.6),('digital-interference',5,'cable',.05,.5),('cinematic-metal-big',6,None,0,.4),('bass-rumble-medium',6,'suelo',0,.5),('props-splash',7,'piedra',0,.5),('digital-static',7,'muchísima',0,.3),
('impact-medium-hard',8,'paso',0,.6),('digital-interference',8,'sube',0,.5),('impact-heavy-hard',8,'baja',.1,.6),('phone-keypad',10,'llama',0,.5),('notification-failure-knock',10,'nadie',0,.5),
('riser-1s-soft',11,'cruza',0,.4),('move-spring',11,'salta',0,.6),('impact-deep-firm',11,'salta',.55,.7),('foley-wood-slide',12,'arrastrando',0,.6),('boing',13,None,0,.4),('notification-success-ding-ding',14,'llega',0,.5),
('swipe-fast-firm',15,None,0,.5),('celebration-popper',15,'salvar',0,.5)]
AVISO=4;CTA=1;L.append(('Z','¡Me he librado! ¡Dale a laik y suscríbete!',1.06,.4,'¡Me he librado! ¡Dale a like y suscríbete!'))
