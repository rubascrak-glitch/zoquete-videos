L=[('N','Esta pista de bolos hace trampa... ¡para que ganes tú!',1,.08),
('Z','¡Ya decía yo que era muy bueno!',1,.15),
('N','Está cubierta de aceite. Una capa tan fina... que casi no se ve.',1,.12),
('N','Una máquina lo echa en los primeros doce metros. Pero el final... se queda seco.',1,.12),
('N','Por eso la bola primero patina. ¡Y de pronto, se agarra y gira!',1,.15),
('Z','¡Suscríbete o se me cae en el pie!',1,.2),
('N','Y aquí viene la trampa. En el centro ponen muchísimo aceite. En los lados, casi nada.',1,.12),
('N','¿Tu bola con efecto se va hacia fuera? El lado seco la frena... y la devuelve al centro.',1,.15),
('Z','¡Toma ya! ¡Soy buenísimo!',1,.15),
('N','No. Es el aceite.',1,.25),
('N','Porque en los torneos lo reparten casi igual por toda la pista. Y ahí... nadie te ayuda.',1,.12),
('N','Mismo tiro. Misma bola. ¡Y directa al canal!',1,.2),
('N','Y hay algo peor. Cada bola que lanzas se lleva un poco de aceite.',1,.12),
('N','La pista cambia mientras juegas. El tiro que antes funcionaba... ya no funciona.',1,.15),
('N','Así que si hoy pierdes, ya tienes excusa.',1,.25)]
CALLA=[((9,'aceite'),-.2,(9,'fin'),.1),((10,'nadie'),-.3,(10,'nadie'),0)]
SFX=[('impact-heavy-hard',0,'trampa',0,.4),('celebration-popper',0,'ganes',0,.5),('boing',1,None,0,.3),('props-splash',2,'aceite',0,.5),('mechanical-ratchet-heavy',3,None,0,.35),('impact-medium-hard',3,'seco',0,.6),
('scratch',4,'patina',0,.3),('impact-heavy-hard',4,'gira',.35,.6),('pop',5,None,0,.5),('impact-deep-firm',5,'pie',.1,.8),('cinematic-metal-big',6,None,0,.35),('props-splash',6,'muchísimo',0,.5),
('notification-failure-wobble',7,'fuera',0,.4),('impact-heavy-hard',7,'centro',.1,.7),('celebration-popper',8,None,0,.7),('impact-heavy-hard',9,'aceite',0,.6),
('foley-paper-touch',10,'torneos',0,.5),('impact-deep-firm',11,'canal',0,.8),('notification-failure-wobble',11,'canal',.25,.5),('scratch',12,'lleva',0,.3),('time-clock-fast',13,'cambia',0,.35),('boing',13,'ya',0,.5),('pop',14,'excusa',0,.6)]
AVISO=5;CTA=1;L.append(('Z','¡Ha sido el aceite! ¡Dale a laik y suscríbete!',1.08,.4,'¡Ha sido el aceite! ¡Dale a like y suscríbete!'))
