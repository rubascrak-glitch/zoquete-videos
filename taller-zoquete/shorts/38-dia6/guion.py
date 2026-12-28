# «Día 6» (nuevo, 30 de diciembre): el gigante duerme la siesta y nadie puede hacer ruido. Marcador de ruido; el ultimo segundo contesta y enlaza con el primero.
VOZ=.86;VELOZ=1.0;AIRE=.8;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={'Eider':'Éider'}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N', 'Este pueblo tiene más de mil vecinos. Y un gigante dormido.', 1, 0.05),
('N', 'Si se despierta, nos quedamos sin pueblo.', 1, 0.08),
('N', 'Aquí, cada suscriptor es un vecino. Así que hoy, todos callados.', 1, 0.05),
('N', 'Chamba pidió una armadura. Suena como un cajón de cucharas.', 1, 0.3),
('N', 'Antuan toca la guitarra. Hoy, sin cuerdas.', 1, 0.45),
('N', 'Eider pidió ser una chancla. No sabe andar flojito.', 1, 0.6),
('N', 'Olga es la villana. Hoy se ríe bajito.', 1, 0.35),
('N', 'Ángela es un gatito con chupete. Que nadie se lo quite.', 1, 0.2),
('T', '¡Miau, miau, miau!', 1, 0.12),
('N', 'Marce es una hamburguesa. No hace ruido, pero huele.', 1, 0.08),
('N', 'El gigante duerme. Su nariz, no.', 1, 0.45),
('N', 'Alfredo trepó a ponerle tapones. Solo había pan.', 1, 0.2),
('N', 'Y entre todos, lo mecemos.', 1, 0.05),
('H', 'hus hus hus hus', 1, 0.12),
('N', 'Perfecto. No se oye ni una mosca.', 1, 0.15),
('N', 'Y entonces, pisé un pato.', 1, 0.75),
('N', 'Silencio. Nadie respira.', 1, 0.3),
('N', 'Suscríbete. Pero flojito, que lo despiertas.', 1, 0.08),
('N', 'Y cuando seamos cincuenta mil, abriremos lo que hay debajo de la fuente.', 1, 0.08),
('N', 'Comenta cómo te hago, y búscate. ¡Hoy salen veinte más!', 1, 1.1),
('N', '¿El gigante? Nada, duerme como un tronco.', 1, 0.25),
('M', 'Te estoy oyendo.', 1, 0.2),
]
HUS={13:1.25}
AVISO=-1
CALLA=[]
SFX=[('impact-heavy-hard',0,None,0,.8),('whoosh-fast-hard',0,'gigante',-.2,.8),('bass-rumble-short',0,'dormido',-.1,.8),
('swish-hard',1,None,0,.7),('impact-deep-hard',1,'sin',-.05,1),('bass-sub-drop-short',1,'despierta',-.1,.8),
('click-snap-firm',2,None,.3,.8),('pop',2,'suscriptor',-.05,.6,16,.045),('swish-soft',2,'callados',0,.7),
('impact-medium-firm',3,None,.1,.5),('cinematic-metal-big',3,'armadura',.1,.7),('foley-glass-touch',3,'cajón',-.1,1,8,.08),('cinematic-metal-big',3,'fin',.02,.9),('bass-rumble-short',3,'fin',.05,.6),
('notification-success-sparkle',4,None,.1,.45),('swish-soft',4,'sin',-.05,.9),('swish-soft',4,'fin',0,.8,2,.2),
('pop-medium-bubble',5,'chancla',-.05,.7),('impact-medium-hard',5,'fin',.02,1,3,.18),('click-clap-firm',5,'fin',.02,1.2,3,.18),
('notification-success-sparkle',7,None,.1,.5),('pop-large-out',7,'quite',.1,1),
('transform-stretch',8,None,-.05,.8),('bass-rumble-short',8,'fin',-.1,.8),
('notification-success-fanfare',9,'hamburguesa',-.05,.4),('swish-medium',9,'huele',-.1,.9),
('bass-rumble-short',10,None,0,.6),('reverse-whoosh-short-strong',10,'nariz',-.1,.9),('reverse-whoosh-short-strong',10,'fin',.02,1),
('foley-wood-touch',11,None,.1,.6,5,.16),('pop-large-in',11,'pan',-.12,1,2,.14),
('whoosh-fast-medium',12,None,0,.7),('impact-deep-hard',13,None,0,.6,4,.3),('foley-wood-touch',13,None,.05,.7,4,.3),
('notification-success-ding-ding',14,None,.05,.4),
('bonk',15,'pato',.18,1.2),('notification-failure-wobble',15,'pato',.2,1),('bass-sub-drop-short',15,'fin',.12,1),
('click-snap-soft',17,None,.3,1),('notification-success-ding-ding',17,None,.42,.3),('impact-deep-hard',17,'despiertas',-.05,.8),
('notification-success-ding-ding',18,'mil',0,.5),('mechanical-ratchet-heavy',18,'abriremos',0,.7),('mechanical-latch-heavy',18,'debajo',-.1,.9),('boom-hit-medium',18,'debajo',0,.8),('bass-sub-drop-short',18,'fuente',0,.8),
('pop',19,None,.05,.5,8,.13),('whoosh-fast-medium',19,'búscate',-.1,.6),('whoosh-fast-medium',19,'fin',.25,.5),
('swish-hard',20,'gigante',-.1,.6),('bass-rumble-short',20,'duerme',0,.5),
('bass-sub-drop-short',21,None,-.12,1),('impact-deep-hard',21,None,-.05,1),('boom-hit-medium',21,'fin',.05,.9)]
SFX+=[('bass-rumble-short',6,None,0,.7),('swish-soft',6,'bajito',-.05,.8),('time-clock',16,None,0,.8),('props-drip',16,'fin',-.1,.9)]
for i in(3,4,5,6,7,9,11,14,15):SFX.append(('swish-hard',i,None,0,.6))
