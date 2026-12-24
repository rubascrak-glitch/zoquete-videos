L=[('N','Si no te gusta tu regalo... ¡te conviertes en él!',1,.05),
('Z','¡Pues a mí me gusta todo!',1,.1),
('N','Navidad en mi pueblo. Al vecino le tocan calcetines. Pone mala cara... ¡y puf! ¡Calcetín!',1,.1),
('N','Al cartero le toca una sartén. Suspira... ¡y puf! ¡Sartén!',1,.1),
('Z','¡Que nadie ponga mala cara!',1,.1),
('N','A mediodía, en el pueblo solo queda Zoquete. Y abre su regalo.',1,.15),
('N','Es una sierra.',1,.35),
('Z','Qué... bonita. Me encanta. De verdad.',1,.12),
('N','Tiene que sonreír hasta medianoche. ¡O será una sierra para siempre!',1,.1),
('N','Pasa una hora. Pasan diez. Le tiembla toda la cara.',1,.12),
('N','Tres segundos. Dos segundos. Un segundo...',1,.2),
('Z','¡Lo conseguí! ¡Qué regalo más feo!',1,.12),
('N','Pero el reloj... iba adelantado.',1,1.9)]
CALLA=[((6,'sierra'),.35,(6,'fin'),.3),((12,'iba'),-.2,(12,'fin'),.3)]
SFX=[('impact-medium-firm',0,None,.02,.5),('foley-paper-slide',0,None,.05,.6),('appear-poof',0,'conviertes',0,.9),('boing',1,None,0,.3),('foley-paper-slide',2,'tocan',0,.5),('notification-failure-minor',2,'mala',0,.5),('appear-poof',2,'puf',0,.9),
('foley-paper-slide',3,'toca',0,.5),('notification-failure-minor',3,'suspira',0,.5),('appear-poof',3,'puf',0,.9),('cinematic-metal-big',3,'sartén!',0,.35),('wind',5,None,0,.4),('foley-paper-slide',5,'abre',0,.7),('impact-deep-hard',6,'sierra',0,.8),('crick',6,'fin',.02,.06),
('boing',7,None,0,.25),('time-clock-fast',8,None,.1,.4),('impact-deep-firm',8,'siempre',0,.7),('time-clock-fast',9,None,0,.45),('mechanical-ratchet-light',9,'tiembla',0,.5),
('dong',10,'tres',0,.6),('dong',10,2,0,.6),('dong',10,4,0,.6),('celebration-popper',11,None,0,.6),('scratch',12,None,-.25,.3),('time-clock',12,'fin',.05,.4),('appear-poof',12,'fin',.08,1),('cinematic-metal-big',12,'fin',.2,.35)]
AVISO=2;CTA=1;L.append(('Z','¡Dale a laik y suscríbete! ¡Y sonríe, por si acaso!',1.1,.45,'¡Dale a like y suscríbete! ¡Y sonríe, por si acaso!'))
