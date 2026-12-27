# «Día 3», version de retencion: la pregunta (¿a quien se lleva la mano?) abre el video y se contesta en el ultimo segundo, que enlaza con el primero.
VOZ=.88;VELOZ=1.0;AIRE=.8
AGUDO={'N':3.5}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N','Esta mano se va a llevar a un vecino.',1,.04),
('N','Y hoy somos más de mil.',1,.04),
('H','hus hus hus',1,.08),
('N','¿Será este? Pidió ser una casa. Y ya vive gente dentro.',1,.08),
('N','¿Se lleva a Ian? No sale de la piscina.',1,.08),
('N','¿O Darlex? Es un rey. Pero humilde.',1,.08),
('N','¿O Periko? Toca el tambor a las cuatro de la mañana.',1,.12),
('T','¡Periko!',1,.25),
('N','Mateo sigue las migas, y llegan a la tapa.',1,.08),
('N','Y la mano saca una lista: kétchup, patatas, y un vecino.',1,.2),
('N','Si quieres salir mañana, suscríbete, y comenta cómo te hago.',1,.1),
('N','Hoy salen cien. ¡Para el vídeo, y búscate!',1,2.3),
('M','¡Quiero al del tambor!',1,.12),
]
HUS={2:.85}
AVISO=-1
CALLA=[]
SFX=[('impact-deep-hard',0,None,.02,1),('whoosh-fast-hard',0,None,0,.8),('bass-sub-drop-short',0,'llevar',-.1,.7),('swish-hard',0,'vecino',-.15,1),
('pop',1,None,.1,.5,14,.05),('impact-deep-hard',1,None,.2,.8),('notification-success-ding-ding',1,'mil',0,.5),
('mechanical-latch-heavy',3,None,0,.5),('props-doorbell',3,'casa',-.4,.5),('mechanical-latch-light',3,'vive',-.2,.9),('pop-medium-bubble',3,'gente',0,.8),
('props-splash',4,'piscina',-.1,.8),('notification-success-fanfare',5,'rey',-.05,.5),('writing-eraser',5,'humilde',-.1,.9),
('impact-medium-firm',6,'toca',0,.55,5,.19),('impact-medium-firm',6,'cuatro',-.3,.7,8,.17),
('impact-heavy-hard',7,None,0,.4),('swish-hard',7,'fin',-.15,1),('impact-light-soft',7,'fin',.12,1),
('foley-wood-touch',8,None,0,.4,7,.2),('bass-sub-drop-short',8,'tapa',-.1,.8),
('foley-paper-slide',9,'saca',0,1),('writing-marker-write',9,'kétchup',-.05,.35),('writing-marker-write',9,'patatas',-.05,.35),('cinematic-slam-big',9,'vecino',-.25,.9),
('click-snap-firm',10,'suscr',.25,.9),('notification-success-ding-ding',10,'suscr',.3,.4),('pop',10,'comenta',-.05,.55,8,.15),
('notification-success-sparkle',11,None,0,.5),('whoosh-fast-medium',11,None,.6,.42,4,.85),
('mechanical-latch-heavy',12,None,-.1,.7),('digital-power-down',12,'tambor',.1,.4),('swish-hard',12,'fin',-.1,1),('impact-deep-hard',12,'fin',.08,.8)]
for i in(3,4,5,6):SFX.append(('swish-hard',i,None,.02,.7))
