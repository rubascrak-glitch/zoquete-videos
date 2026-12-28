# «Día 4»: formula del Día 1 (cada suscriptor es un vecino) + presentar seguidores. La casa vacia abre la pregunta y se contesta en el ultimo segundo, que enlaza con el primero.
VOZ=.86;VELOZ=1.0;AIRE=.8;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={'Elliot':'Éliot'}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N', 'Este pueblo ya tiene más de mil vecinos.', 1, 0.05),
('N', 'Porque aquí, cada suscriptor es un vecino.', 1, 0.08),
('N', 'Somos tantos, que solo queda una casa vacía. Y puede ser la tuya.', 1, 0.05),
('N', 'Iván quería un cactus en la cabeza. Ya nadie lo abraza.', 1, 0.1),
('N', 'Santiago es el rey del ajedrez. Y pesa como un piano.', 1, 0.05),
('H', 'hus hus hus hus', 1, 0.08),
('N', 'Elliot pidió ser un bloque de madera. Pues ya está.', 1, 0.1),
('N', 'Uriel es astronauta. Saltó un charco, y no ha vuelto.', 1, 0.1),
('N', 'Lucas tiene la mejor puntería del pueblo.', 1, 0.35),
('N', 'Bueno, la segunda mejor. Su madre tiene una chancla.', 1, 0.62),
('N', 'Pero nadie se queda la casa vacía. ¿Por qué será?', 1, 0.08),
('N', 'Bruno entró con dos maletas. Salió sin maletas.', 1, 0.25),
('N', 'Thiago entró muy valiente. Salió por el tejado.', 1, 0.3),
('N', 'Abdel llamó, por si acaso.', 1, 0.45),
('M', 'No hay nadie.', 1, 0.1),
('N', 'Ah, vale. No hay nadie.', 1, 0.1),
('N', 'Pues la sacudimos, a ver qué cae.', 1, 0.05),
('H', 'hus hus hus hus', 1, 0.1),
('N', 'Dos maletas, una chancla. Y un calcetín verde.', 1, 0.35),
('N', 'Suscríbete, y mañana esta puerta lleva tu nombre.', 1, 0.08),
('N', 'Y cuando seamos cincuenta mil, abriremos lo que hay debajo de la fuente.', 1, 0.08),
('N', 'Comenta cómo te hago, y búscate. ¡Hoy hay cuarenta nuevos!', 1, 1.15),
('N', 'Pero date prisa, que la casa sigue libre.', 1, 0.4),
('M', '¡Ocupado!', 1, 0.15),
]
HUS={5:.85,17:.9}
AVISO=-1
CALLA=[]
SFX=[('whoosh-fast-hard',2,None,0,.7),('mechanical-latch-heavy',2,'puede',.05,.8),('impact-deep-hard',2,'tuya',-.08,1),
('click-snap-firm',1,None,.3,.8),('pop',1,'suscriptor',-.05,.6,16,.045),('notification-success-ding-ding',1,'vecino',0,.5),
('notification-success-sparkle',3,'cactus',-.05,.5),('swish-hard',3,'nadie',-.2,1),('digital-power-down',3,'fin',-.25,.5),
('notification-success-fanfare',4,'rey',-.05,.55),('impact-heavy-hard',4,'fin',-.2,.7),
('impact-deep-hard',5,None,0,.55,4,.22),('foley-wood-touch',5,None,.05,.7,4,.22),
('whoosh-fast-medium',6,'bloque',-.3,.7),('cinematic-slam-big',6,'bloque',-.05,.8),('pop-medium-bubble',6,'fin',-.4,.8),
('props-splash',7,'saltó',0,.6),('whoosh-fast-hard',7,'charco',-.1,.9),('notification-success-sparkle',7,'fin',-.05,.7),
('impact-medium-firm',8,'mejor',0,.9),('impact-deep-hard',8,'mejor',.4,.8),('notification-success-fanfare',8,'fin',-.05,.6),
('bass-sub-drop-short',9,'madre',-.35,.9),('swish-hard',9,'chancla',-.1,1),('whoosh-fast-hard',9,'chancla',.05,.9),('cinematic-slam-big',9,'chancla',.34,1),
('click-snap-firm',19,'suscr',.3,.9),('notification-success-ding-ding',19,'suscr',.4,.4),('impact-deep-hard',19,'nombre',-.1,.9),
('pop',21,None,.05,.5,8,.13),('whoosh-fast-medium',21,'búscate',-.1,.6),('whoosh-fast-medium',21,'fin',.25,.5),
('impact-medium-firm',22,'fin',.05,1,3,.16),
('mechanical-latch-heavy',23,None,-.1,.8),('bass-sub-drop-short',23,None,-.05,.8),('cinematic-slam-big',23,'fin',.12,1)]
for i in(3,4,6,7,8):SFX.append(('swish-hard',i,None,.0,.7))


SFX+=[('mechanical-latch-heavy',10,'por',0,.8),('bass-sub-drop-short',10,'por',.05,.8),
('foley-wood-touch',11,None,.1,.5,5,.2),('impact-heavy-hard',11,'salió',-.6,.7),('cinematic-slam-big',11,'salió',-.12,.9),('whoosh-fast-hard',11,'salió',0,.9),('digital-power-down',11,'fin',-.05,.5),
('impact-heavy-hard',12,'salió',-.55,.7),('cinematic-slam-big',12,'salió',-.08,1),('whoosh-fast-hard',12,'tejado',0,.9),('pop-medium-bubble',12,'fin',.05,.8),
('foley-wood-touch',13,'fin',.02,1.1,3,.14),('mechanical-latch-heavy',14,None,-.1,.8),('bass-sub-drop-short',14,None,0,.7),('notification-success-ding-ding',15,None,.1,.5),
('whoosh-fast-medium',16,None,0,.7),('impact-deep-hard',17,None,0,.6,4,.22),('foley-wood-touch',17,None,.05,.7,4,.22),
('impact-medium-firm',18,'dos',0,.9,2,.24),('swish-hard',18,'chancla',-.15,.8),('impact-medium-firm',18,'chancla',0,.8),('pop-medium-bubble',18,'calcetín',-.1,.9),('bass-sub-drop-short',18,'fin',0,.8)]
SFX+=[('impact-heavy-hard',0,None,0,.8),('whoosh-fast-hard',0,'más',-.1,.6),('pop-large-in',0,'mil',0,.8)]
SFX+=[('notification-success-ding-ding',20,'mil',0,.5),('mechanical-ratchet-heavy',20,'abriremos',0,.7),('mechanical-latch-heavy',20,'debajo',-.1,.9),('boom-hit-medium',20,'debajo',0,.8),('bass-sub-drop-short',20,'fuente',0,.8)]
