# «Día 4»: formula del Día 1 (cada suscriptor es un vecino) + presentar seguidores. La casa vacia abre la pregunta y se contesta en el ultimo segundo, que enlaza con el primero.
VOZ=.86;VELOZ=1.0;AIRE=.8;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={'Elliot':'Éliot'}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N','Esta casa está vacía. Y puede ser la tuya.',1,.05),
('N','Porque aquí, cada suscriptor es un vecino.',1,.08),
('N','Iván quería un cactus en la cabeza. Ya nadie lo abraza.',1,.1),
('N','Santiago es el rey del ajedrez. Y pesa como un piano.',1,.05),
('H','hus hus hus hus',1,.08),
('N','Elliot pidió ser un bloque de madera. Pues ya está.',1,.1),
('N','Uriel es astronauta. Saltó un charco, y no ha vuelto.',1,.1),
('N','Lucas tiene la mejor puntería del pueblo.',1,.35),
('N','Bueno, la segunda mejor. Su madre tiene una chancla.',1,.62),
('N','Suscríbete, y mañana esta puerta lleva tu nombre.',1,.08),
('N','Comenta cómo te hago, y búscate. ¡Hoy hay cuarenta nuevos!',1,1.5),
('N','Pero date prisa, que la casa sigue libre.',1,.4),
('M','¡Ocupado!',1,.15),
]
HUS={4:.85}
AVISO=-1
CALLA=[]
SFX=[('whoosh-fast-hard',0,None,0,.7),('mechanical-latch-heavy',0,'puede',.05,.8),('impact-deep-hard',0,'tuya',-.08,1),
('click-snap-firm',1,None,.3,.8),('pop',1,'suscriptor',-.05,.6,16,.045),('notification-success-ding-ding',1,'vecino',0,.5),
('notification-success-sparkle',2,'cactus',-.05,.5),('swish-hard',2,'nadie',-.2,1),('digital-power-down',2,'fin',-.25,.5),
('notification-success-fanfare',3,'rey',-.05,.55),('impact-heavy-hard',3,'fin',-.2,.7),
('impact-deep-hard',4,None,0,.55,4,.22),('foley-wood-touch',4,None,.05,.7,4,.22),
('whoosh-fast-medium',5,'bloque',-.3,.7),('cinematic-slam-big',5,'bloque',-.05,.8),('pop-medium-bubble',5,'fin',-.4,.8),
('props-splash',6,'saltó',0,.6),('whoosh-fast-hard',6,'charco',-.1,.9),('notification-success-sparkle',6,'fin',-.05,.7),
('impact-medium-firm',7,'mejor',0,.9),('impact-deep-hard',7,'mejor',.4,.8),('notification-success-fanfare',7,'fin',-.05,.6),
('bass-sub-drop-short',8,'madre',-.35,.9),('swish-hard',8,'chancla',-.1,1),('whoosh-fast-hard',8,'chancla',.05,.9),('cinematic-slam-big',8,'chancla',.34,1),
('click-snap-firm',9,'suscr',.3,.9),('notification-success-ding-ding',9,'suscr',.4,.4),('impact-deep-hard',9,'nombre',-.1,.9),
('pop',10,None,.05,.5,8,.13),('whoosh-fast-medium',10,'búscate',-.1,.6),('whoosh-fast-medium',10,'fin',.25,.5),
('impact-medium-firm',11,'fin',.05,1,3,.16),
('mechanical-latch-heavy',12,None,-.1,.8),('bass-sub-drop-short',12,None,-.05,.8),('cinematic-slam-big',12,'fin',.12,1)]
for i in(2,3,5,6,7):SFX.append(('swish-hard',i,None,.0,.7))

