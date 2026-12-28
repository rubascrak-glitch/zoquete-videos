# «Día 6» (31 de diciembre): el reloj se ha parado y faltan doce campanadas. El contador 0/12 tira del video hasta el ultimo segundo.
VOZ=.86;VELOZ=1.0;AIRE=.8;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={'Manu':'Mánu'}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N','Si este reloj no da las doce, no hay año nuevo.',1,.05),
('N','Aquí, cada suscriptor es un vecino. Así que han venido todos.',1,.08),
('N','El juez da la primera, con su mazo.',1,.2),
('N','Rossita, la segunda, con su único diente.',1,.25),
('N','El pollo con gafas solo ha venido a bailar. Pero vale.',1,.2),
('N','La empanada con sombrero iba a dar la seis. Hasta que la vio el perro de Manu.',1,.3),
('N','Pues empujamos todos.',1,.05),
('H','hus hus hus hus hus hus',1,.12),
('N','¡Once! Falta una. Suscríbete, y la das tú.',1,.1),
('N','Comenta cómo te hago, y búscate. ¡Rápido!',1,1.2),
('N','¡Que se acaba el año! ¿Quién da la última?',1,.45),
('M','¡Feliz año, vecinos!',1,.7),
]
HUS={7:.95}
AVISO=-1
CALLA=[]
SFX=[('time-clock',0,None,0,.6),('mechanical-latch-heavy',0,None,.25,.6),('digital-power-down',0,'doce',.1,.6),('impact-deep-hard',0,'año',-.08,1),
('click-snap-firm',1,None,.3,.8),('pop',1,'han',0,.6,14,.045),('notification-success-ding-ding',1,'vecino',.05,.45),
('swish-hard',2,'mazo',-.32,1),('impact-heavy-hard',2,'mazo',-.03,.7),
('whoosh-fast-hard',3,'único',.05,.7),('foley-wood-touch',3,'diente',.12,.9),
('impact-medium-firm',4,'ha',-.05,.6,4,.21),
('whoosh-fast-medium',5,'seis',-.4,.8),('whoosh-fast-hard',5,'perro',-.12,.9),('pop-medium-bubble',5,'perro',.3,.9),('cinematic-slam-big',5,'perro',.32,.7),
('whoosh-fast-medium',6,None,0,.7),('foley-wood-touch',6,'fin',0,.6),
('click-snap-firm',8,'suscr',.3,.9),('notification-success-ding-ding',8,'suscr',.42,.4),('notification-success-sparkle',8,'tú',-.2,.6),
('pop',9,None,.05,.5,7,.13),('whoosh-fast-medium',9,'búscate',-.1,.6),('time-clock',9,'fin',.1,.6),
('time-clock',10,None,0,.7),('bass-sub-drop-short',10,'quién',-.1,.9),('whoosh-fast-hard',10,'última',0,.8),
('cinematic-slam-big',11,None,-.12,1),('celebration-fireworks',11,None,0,.9),('celebration-confetti',11,None,.05,.8),('notification-success-fanfare',11,None,.1,.6)]
# las doce campanadas (mismos momentos que GO en la escena)
for i,w,o in((2,'mazo',-.02),(3,'único',.42),(4,'bailar',-.1),(4,'bailar',.32),(4,'vale',.02),(11,None,-.12)):SFX+=[('cinematic-metal-big',i,w,o,.75),('tone-ding-low',i,w,o,1)]
SFX+=[('tone-ding-low',7,None,0,.9,6,.21),('impact-deep-hard',7,None,0,.5,6,.21)]
