# «Día 5»: uno de los cinco se ha colado sin suscribirse. El que mira lo ve antes que el narrador; se confirma en el ultimo segundo.
VOZ=.86;VELOZ=1.0;AIRE=.8;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N', 'Este pueblo ya tiene más de mil vecinos.', 1, 0.05),
('N', 'Porque aquí, cada suscriptor es un vecino. Y uno se ha colado.', 1, 0.1),
('N', 'Uno de estos cinco vecinos es falso.', 1, 0.05),
('N', '¿Será Gelo? Pidió un gorro rojo nueve veces. Toma nueve.', 1, 0.12),
('N', '¿El mini cubo? Vive en una mini casa. ¡No lo pises!', 1, 0.25),
('N', '¿Este? Pidió ser una caca. Y huele a verdad.', 1, 0.12),
('N', '¿El forzudo? Se necesitan treinta para echarle un pulso.', 1, 0.05),
('H', 'hus hus hus hus', 1, 0.3),
('N', '¿O será Paco? No, Paco es muy normal.', 1, 0.05),
('M', 'Hola. Soy un vecino.', 1, 0.12),
('N', 'Esta es Noa. Tiene gafas, así que investiga ella.', 1, 0.08),
('N', 'Pista uno. A Richi le han robado el bigote.', 1, 0.35),
('N', 'Pista dos. Los vecinos suenan a madera.', 1, 0.5),
('N', 'Paco suena a gelatina. Estará resfriado.', 1, 0.1),
('N', 'Pista tres. ¿Qué comen los vecinos?', 1, 0.1),
('M', 'Vecinos.', 1, 0.25),
('N', '¡Qué gracioso es Paco!', 1, 0.4),
('N', 'Última prueba. El detector de mentiras.', 1, 0.08),
('M', 'Soy de madera.', 1, 0.55),
('N', 'Vaya. Estaba roto.', 1, 0.15),
('N', 'Suscríbete, que si no, el falso eres tú.', 1, 0.08),
('N', 'Y cuando seamos cincuenta mil, abriremos lo que hay debajo de la fuente.', 1, 0.08),
('N', 'Comenta cómo te hago, y búscate. ¡Hoy salen veinte más!', 1, 1.15),
('N', '¿Y quién es el falso? Ni idea.', 1, 0.1),
('M', 'Ni idea.', 1, 0.35),
]
HUS={7:.85}
AVISO=-1
CALLA=[]
SFX=[('whoosh-fast-hard',2,None,0,.7),('pop',2,None,.12,.6,5,.12),('impact-deep-hard',2,'falso',-.08,1),
('click-snap-firm',1,None,.3,.8),('pop',1,'suscriptor',-.05,.6,16,.045),('bass-sub-drop-short',1,'colado',-.1,.8),
('pop-medium-bubble',3,'toma',-.12,.8,9,.055),('notification-success-sparkle',3,'fin',.0,.5),
('notification-success-sparkle',4,None,.1,.45),('whoosh-fast-hard',4,'pises',-.55,1),('impact-heavy-hard',4,'pises',-.05,.9),
('pop-medium-bubble',5,None,.05,.7),('bass-sub-drop-short',5,'huele',-.2,.6),('whoosh-fast-medium',5,'verdad',-.1,.7),
('impact-medium-firm',6,None,.05,.9),('foley-wood-touch',6,'treinta',-.3,.8,5,.07),
('impact-deep-hard',7,None,0,.5,4,.21),('whoosh-fast-hard',7,'fin',0,1),('cinematic-slam-big',7,'fin',.02,.9),
('notification-success-ding-ding',8,'normal',0,.5),('bass-sub-drop-short',9,None,-.05,.9),('foley-wood-touch',9,'vecino',.1,.7),
('click-snap-firm',20,'suscr',.3,.9),('notification-success-ding-ding',20,'suscr',.42,.4),('impact-deep-hard',20,'falso',-.1,1),
('pop',22,None,.05,.5,8,.13),('whoosh-fast-medium',22,'búscate',-.1,.6),('whoosh-fast-medium',22,'fin',.25,.5),
('pop-medium-bubble',23,'falso',0,.9),('bass-sub-drop-short',24,None,-.05,.9),('swish-hard',24,'fin',0,.8),('impact-deep-hard',24,'fin',.06,.9)]
for i in(3,4,5,6,8):SFX.append(('swish-hard',i,None,0,.7))

SFX+=[('notification-success-sparkle',10,None,.1,.5),('impact-deep-hard',10,'investiga',-.12,.8),
('digital-power-down',11,'bigote',0,.5),('whoosh-fast-hard',11,'fin',.02,.9),
('foley-wood-touch',12,'fin',.02,1.2,3,.15),('pop-medium-bubble',13,'gelatina',-.1,1),('transform-stretch',13,'gelatina',0,.5),
('whoosh-fast-medium',14,None,0,.6),('pop',14,'comen',0,.7),('bass-sub-drop-short',15,None,-.05,.9),('impact-deep-hard',15,None,0,.7),('pop-medium-bubble',16,'gracioso',0,.6,3,.13),
('mechanical-latch-heavy',17,'detector',-.05,.8),('mechanical-ratchet-heavy',18,'madera',-.15,.7),('cinematic-slam-big',18,'fin',.12,1),('boom-hit-medium',18,'fin',.12,1),('notification-failure-fall',19,'fin',-.05,.5)]
for i in(10,11,12,14,17):SFX.append(('swish-hard',i,None,0,.6))
SFX+=[('impact-heavy-hard',0,None,0,.8),('whoosh-fast-hard',0,'más',-.1,.6),('pop-large-in',0,'mil',0,.8)]
SFX+=[('notification-success-ding-ding',21,'mil',0,.5),('mechanical-ratchet-heavy',21,'abriremos',0,.7),('mechanical-latch-heavy',21,'debajo',-.1,.9),('boom-hit-medium',21,'debajo',0,.8),('bass-sub-drop-short',21,'fuente',0,.8)]
