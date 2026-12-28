# «Día 5»: uno de los cinco se ha colado sin suscribirse. El que mira lo ve antes que el narrador; se confirma en el ultimo segundo.
VOZ=.86;VELOZ=1.0;AIRE=.8;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N','Uno de estos cinco vecinos es falso.',1,.05),
('N','Aquí, cada suscriptor es un vecino. Pero uno se ha colado.',1,.1),
('N','¿Será Gelo? Pidió un gorro rojo nueve veces. Toma nueve.',1,.12),
('N','¿El mini cubo? Vive en una mini casa. ¡No lo pises!',1,.25),
('N','¿Este? Pidió ser una caca. Y huele a verdad.',1,.12),
('N','¿El forzudo? Se necesitan treinta para echarle un pulso.',1,.05),
('H','hus hus hus hus',1,.3),
('N','¿O será Paco? No, Paco es muy normal.',1,.05),
('M','Hola. Soy un vecino.',1,.12),
('N','Suscríbete, que si no, el falso eres tú.',1,.08),
('N','Comenta cómo te hago, y búscate. ¡Hoy salen veinte más!',1,1.15),
('N','¿Y quién es el falso? Ni idea.',1,.1),
('M','Ni idea.',1,.35),
]
HUS={6:.85}
AVISO=-1
CALLA=[]
SFX=[('whoosh-fast-hard',0,None,0,.7),('pop',0,None,.12,.6,5,.12),('impact-deep-hard',0,'falso',-.08,1),
('click-snap-firm',1,None,.3,.8),('pop',1,'suscriptor',-.05,.6,16,.045),('bass-sub-drop-short',1,'colado',-.1,.8),
('pop-medium-bubble',2,'toma',-.12,.8,9,.055),('notification-success-sparkle',2,'fin',.0,.5),
('notification-success-sparkle',3,None,.1,.45),('whoosh-fast-hard',3,'pises',-.55,1),('impact-heavy-hard',3,'pises',-.05,.9),
('pop-medium-bubble',4,None,.05,.7),('bass-sub-drop-short',4,'huele',-.2,.6),('whoosh-fast-medium',4,'verdad',-.1,.7),
('impact-medium-firm',5,None,.05,.9),('foley-wood-touch',5,'treinta',-.3,.8,5,.07),
('impact-deep-hard',6,None,0,.5,4,.21),('whoosh-fast-hard',6,'fin',0,1),('cinematic-slam-big',6,'fin',.02,.9),
('notification-success-ding-ding',7,'normal',0,.5),('bass-sub-drop-short',8,None,-.05,.9),('foley-wood-touch',8,'vecino',.1,.7),
('click-snap-firm',9,'suscr',.3,.9),('notification-success-ding-ding',9,'suscr',.42,.4),('impact-deep-hard',9,'falso',-.1,1),
('pop',10,None,.05,.5,8,.13),('whoosh-fast-medium',10,'búscate',-.1,.6),('whoosh-fast-medium',10,'fin',.25,.5),
('pop-medium-bubble',11,'falso',0,.9),('bass-sub-drop-short',12,None,-.05,.9),('swish-hard',12,'fin',0,.8),('impact-deep-hard',12,'fin',.06,.9)]
for i in(2,3,4,5,7):SFX.append(('swish-hard',i,None,0,.7))
