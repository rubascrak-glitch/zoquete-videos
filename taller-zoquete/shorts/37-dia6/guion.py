# «Día 8» (30 de diciembre, segundo del dia; antes iba a ser el 6 y el 7): el reloj se ha parado y faltan doce campanadas. El contador 0/12 tira del video hasta el ultimo segundo.
VOZ=.86;VELOZ=1.0;AIRE=.8;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={'Manu':'Mánu'}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N', 'El reloj del pueblo se ha parado. Y faltan doce campanadas.', 1, 0.05),
('N', 'Si este reloj no da las doce, no hay año nuevo.', 1, 0.05),
('N', 'Aquí, cada suscriptor es un vecino. Así que han venido todos.', 1, 0.08),
('N', 'El juez da la primera, con su mazo.', 1, 0.2),
('N', 'Rossita, la segunda, con su único diente.', 1, 0.25),
('N', 'El pollo con gafas solo ha venido a bailar. Pero vale.', 1, 0.2),
('N', 'La empanada con sombrero iba a dar la seis. Hasta que la vio el perro de Manu.', 1, 0.3),
('N', 'El Rayo vino corriendo a dar la seis. Frenó con la cara.', 1, 0.4),
('N', 'El bebé no llega. Pero tiene unos pulmones…', 1, 0.75),
('N', 'La dragona estornudó. ¡Ocho! Y ahora la campana quema.', 1, 0.15),
('N', 'El bombero trajo agua. Y Don Pozole, sopa.', 1, 0.3),
('N', 'Pues empujamos todos.', 1, 0.05),
('H', 'hus hus hus', 1, 0.12),
('N', '¡Once! Falta una. Suscríbete, y la das tú.', 1, 0.1),
('N', 'Y cuando seamos cincuenta mil, abriremos lo que hay debajo de la fuente.', 1, 0.08),
('N', 'Comenta cómo te hago, y búscate. ¡Rápido!', 1, 0.85),
('N', '¡Que se acaba el año! ¡Quedan cinco segundos!', 1, 0.08),
('N', 'El arquitecto está dibujando un plano.', 1, 0.08),
('N', 'La costurera le hace un vestido a la campana.', 1, 0.08),
('N', 'Y el pollo, sigue bailando.', 1, 0.25),
('N', '¿Quién da la última?', 1, 0.5),
('M', '¡Feliz año, vecinos!', 1, 0.45),
('N', 'Vaya. Se ha vuelto a parar.', 1, 0.5),
]
HUS={12:.95}
AVISO=-1
CALLA=[]
SFX=[('time-clock',1,None,0,.6),('mechanical-latch-heavy',1,None,.25,.6),('digital-power-down',1,'doce',.1,.6),('impact-deep-hard',1,'año',-.08,1),
('click-snap-firm',2,None,.3,.8),('pop',2,'han',0,.6,14,.045),('notification-success-ding-ding',2,'vecino',.05,.45),
('swish-hard',3,'mazo',-.32,1),('impact-heavy-hard',3,'mazo',-.03,.7),
('whoosh-fast-hard',4,'único',.05,.7),('foley-wood-touch',4,'diente',.12,.9),
('impact-medium-firm',5,'ha',-.05,.6,4,.21),
('whoosh-fast-medium',6,'seis',-.4,.8),('whoosh-fast-hard',6,'perro',-.12,.9),('pop-medium-bubble',6,'perro',.3,.9),('cinematic-slam-big',6,'perro',.32,.7),
('whoosh-fast-medium',11,None,0,.7),('foley-wood-touch',11,'fin',0,.6),
('click-snap-firm',13,'suscr',.3,.9),('notification-success-ding-ding',13,'suscr',.42,.4),('notification-success-sparkle',13,'tú',-.2,.6),
('pop',15,None,.05,.5,7,.13),('whoosh-fast-medium',15,'búscate',-.1,.6),('time-clock',15,'fin',.1,.6),
('time-clock',20,None,0,.7),('bass-sub-drop-short',20,'quién',-.1,.9),('whoosh-fast-hard',20,'última',0,.8),
('cinematic-slam-big',21,None,-.12,1),('celebration-fireworks',21,None,0,.9),('celebration-confetti',21,None,.05,.8),('notification-success-fanfare',21,None,.1,.6)]
# las doce campanadas (mismos momentos que GO en la escena)
for i,w,o in((3,'mazo',-.02),(4,'único',.42),(5,'bailar',-.1),(5,'bailar',.32),(5,'vale',.02),(21,None,-.12)):SFX+=[('cinematic-metal-big',i,w,o,.75),('tone-ding-low',i,w,o,1)]
SFX+=[('tone-ding-low',12,None,0,.9,6,.21),('impact-deep-hard',12,None,0,.5,6,.21)]

SFX+=[('whoosh-fast-hard',7,None,.1,.7,3,.3),('impact-heavy-hard',7,'cara',-.04,.9),('bonk',7,'cara',0,.9),
('notification-error-soft',8,'llega',0,.5),('boom-hit-medium',8,'fin',.04,.9),('transform-stretch',8,'fin',.04,.8),
('whoosh-fast-hard',9,'estornudó',.1,1),('impact-deep-hard',9,'quema',-.1,.9),
('props-splash',10,'agua',.1,.9),('whoosh-fast-medium',10,'agua',.2,.8),('pop-medium-bubble',10,'sopa',0,.8),
('impact-deep-hard',16,'quedan',-.1,1),('time-clock',16,None,0,.7),('time-clock',17,None,0,.6),('time-clock',18,None,0,.6),('time-clock',19,None,0,.6),
('swish-hard',18,'vestido',-.1,.9),('notification-success-sparkle',18,'vestido',.1,.6),('impact-medium-firm',19,None,.05,.6,5,.21)]
for i,w,o in((7,'cara',-.02),(8,'fin',.2),(9,'ocho',-.03)):SFX+=[('cinematic-metal-big',i,w,o,.75),('tone-ding-low',i,w,o,1)]
SFX+=[('impact-heavy-hard',0,None,0,.7),('time-clock-fast',0,None,.1,.7),('whoosh-fast-hard',0,'pueblo',-.1,.6),('mechanical-latch-heavy',0,'parado',-.02,1.1),('digital-power-down',0,'parado',.1,.7),('cinematic-metal-big',0,'doce',0,.6),('mechanical-latch-heavy',22,None,-.12,1.1),('digital-power-down',22,None,0,.7),('bonk',22,'parar',.05,.8)]
SFX+=[('notification-success-ding-ding',14,'mil',0,.5),('mechanical-ratchet-heavy',14,'abriremos',0,.7),('mechanical-latch-heavy',14,'debajo',-.1,.9),('boom-hit-medium',14,'debajo',0,.8),('bass-sub-drop-short',14,'fuente',0,.8)]
