L=[('N','Si llevas un camión de leche detrás... reza para que vaya lleno.',1.02,.1),
('Z','¡Pero si la leche es buena!',1.03,.12),
('N','Lleno, la leche no se mueve. Pero va recogiendo de granja en granja... y muchas veces va a medias.',1.04,.12),
('N','El camión frena. El camión se para. ¡La leche, no!',1.02,.2),
('Z','¡Suscríbete o me ahogo aquí dentro!',1.02,.15),
('N','Toneladas de leche chocan contra la pared... y empujan el camión. ¡Hacia ti!',1.02,.15),
('N','Con hielo en la carretera, esa ola puede mover un camión que ya estaba parado.',1.02,.12),
('N','Los camiones de gasolina tienen un truco. Por dentro llevan paredes con agujeros, que rompen la ola.',1.04,.12),
('Z','¡Pues ponédselas a la leche!',1.02,.12),
('N','No se puede. En cada esquina se quedaría leche pegada... y se pondría mala.',1.02,.15),
('N','Así que el tanque va liso. Nada para la ola. Rebota... ¡y te vuelve a empujar!',1.02,.15),
('N','¿Y quién la para? El conductor. Frena mucho antes, y muy suave... como si llevara un bebé dormido.',1.02,.15),
('N','Así que si ves uno que va despacito... no le pites.',1.02,.12),
('N','Está domando una ola.',1,.25)]
CALLA=[((0,'reza'),.4,(0,'reza'),0),((3,'para'),.35,(3,'leche'),-.05)]
SFX=[('impact-deep-hard',0,None,0,.55),('cinematic-drum-big',0,'reza',0,.6),('boing',1,None,0,.4),('transform-fill',2,'lleno',0,.4),('pop',2,'recogiendo',0,.5),('pop',2,'granja',.35,.5),
('scratch',3,'frena',0,.35),('impact-medium-hard',3,'para',0,.6),('props-splash',3,'leche',0,.8),('impact-heavy-hard',3,'leche',.35,.8),('pop',4,None,0,.5),('props-splash',4,'ahogo',0,.6),
('impact-heavy-hard',5,'chocan',0,.8),('cinematic-slam-big',5,'hacia',0,.6),('shimmer-short-bright',6,'hielo',0,.4),('props-splash',6,'ola',0,.5),('impact-deep-firm',6,'mover',0,.5),
('mechanical-slider-heavy',7,'gasolina',0,.4),('impact-medium-hard',7,'paredes',0,.6),('pop',7,'agujeros',0,.5),('boing',8,None,0,.4),('notification-failure-knock',9,None,0,.6),('notification-failure-wobble',9,'mala',0,.5),
('move-zoom-in',10,'liso',0,.4),('props-splash',10,'rebota',0,.6),('impact-heavy-hard',10,'empujar',0,.8),('notification-success-pluck',11,'conductor',0,.5),('shimmer-medium-soft',11,'dormido',0,.4),('notification-error-soft',12,'pites',0,.5),('props-splash',13,'ola',0,.6)]
AVISO=4;CTA=1;L.append(('Z','¡Con la leche no se juega! ¡Dale a laik y suscríbete!',1.06,.4,'¡Con la leche no se juega! ¡Dale a like y suscríbete!'))
