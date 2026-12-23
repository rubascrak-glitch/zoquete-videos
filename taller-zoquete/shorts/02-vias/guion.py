L=[('N','Unas vías de tren perfectas... ¡pueden hacer descarrilar el tren!',1.2,.05),
('Z','¡Qué tontería!',1.1,.1),
('N','Lo lógico sería poner los raíles bien pegados. Sin un solo hueco.',1.24,.08),
('Z','¡Claro! ¡Pegaditos!',1.12,.1),
('N','Pero llega el verano. El acero se calienta... ¡y crece!',1.2,.08),
('N','Y si no tiene sitio... ¡la vía se dobla como un espagueti!',1.22,.1),
('Z','¡Paren el tren, por favor!',1.1,.1),
('N','¿La solución? Dejar huecos, a propósito, entre raíl y raíl.',1.22,.08),
('Z','¿Vías... rotas?',1.05,.12),
('N','En invierno, el hueco se abre. En verano, el raíl crece... y lo rellena.',1.24,.08),
('N','Ese era el famoso clac, clac, del tren. ¡Las ruedas pasando por los huecos!',1.24,.1),
('N','Hoy muchas van soldadas. Pero las estiran antes, para que el calor no las doble.',1.27,.12),
('Z','Vale. Todos necesitamos espacio.',1.08,.6)]
BPM=150;ROOT=[45,43,41,43]
MEL=[[69,69,None,72,76,None,72,None],[67,67,None,71,74,None,71,None],[65,65,None,69,72,None,69,72],[67,None,71,74,None,79,78,76]]
CALLA=[((8,None),-.05,(9,None),0),((12,None),0,(12,'fin'),.1)]
SFX=[('clac',0,None,0,.6,6,.17),('scratch',0,'descarrilar',0,.4),('thud',0,'descarrilar',.1,1),('crack',0,'descarrilar',.12,.5),('thud',0,'tren!',.15,.7),('boing',1,None,0,.25),
('clac',2,'poner',0,.6,4,.16),('ding',2,'hueco',0,.2),('ding',3,None,0,.1),('rise',4,'calienta',-.1,.13),('boing',4,'crece',0,.35),
('crack',5,'dobla',0,.5),('boing',5,'dobla',.05,.5),('boing',5,'espagueti',0,.3),('scratch',6,None,0,.4),('scratch',6,'favor',0,.5),
('magic',7,'solución',0,.3),('pop',7,'huecos',0,.6),('pop',7,'raíl',0,.4),('crick',8,'fin',-.2,.05),('freeze',9,'invierno',0,.3),('pop',9,'abre',0,.4),('rise',9,'crece',-.1,.1),('ding',9,'rellena',0,.2),
('clac',10,None,.1,.7,12,.27),('drill',11,'soldadas',-.1,.16),('rise',11,'estiran',0,.12),('ding',11,'fin',-.1,.18),('rise',12,'necesitamos',0,.14),('boing',12,'espacio',.1,.4),('bonk',12,'fin',.2,.7),('transform-stretch',5,'dobla',0,.4),('time-alarm',6,None,0,.18),('celebration-popper',9,'rellena',.1,.3),('impact-medium-firm',7,'huecos',0,.4)]
