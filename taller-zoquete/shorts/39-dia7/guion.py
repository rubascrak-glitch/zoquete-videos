# «Día 7» (30 de diciembre, primero de los dos): el gigante del Dia 6 se despierta y reta al pueblo a penaltis. Marcador de cinco tiros; el balon que hace desaparecer Luis (tiro 4) vuelve en el ultimo segundo. «Que se repita» enlaza con el principio.
VOZ=.86;VELOZ=1.0;AIRE=.8;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={'Arthuro':'Arturo','William':'Uiliam'}
SID={'T':8,'M':8};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N', 'El gigante se ha despertado. Y quiere jugar a penaltis.', 1, 0.05),
('N', 'Si los para todos, se queda con el pueblo.', 1, 0.08),
('N', 'Aquí, cada suscriptor es un vecino. Así que tiran los vecinos.', 1, 0.08),
('N', 'William pidió ser portero. Se ha ido con el gigante.', 1, 0.25),
('N', 'Arthuro pidió ser futbolista. Chutó fortísimo. El zapato.', 1, 0.4),
('N', 'Martín pidió salir resbalándose. Concedido.', 1, 0.45),
('N', 'El kiwi pidió unos brazos enormes. Abrazó el balón. Adiós, balón.', 1, 0.25),
('N', 'Miguel trajo una pizza. El gigante se despistó. Pero no había balón.', 1, 0.25),
('N', 'Luis, el mago, sacó otro. Y lo hizo desaparecer.', 1, 0.35),
('N', 'La chismosa ya cuenta que hemos perdido.', 1, 0.15),
('N', 'Pero queda un tiro. Suscríbete, y lo tiras tú.', 1, 0.1),
('N', 'Y cuando seamos cincuenta mil, abriremos lo que hay debajo de la fuente.', 1, 0.08),
('N', 'Comenta cómo te hago, y búscate. ¡Rápido!', 1, 1.25),
('N', 'Último tiro. Y no hay balón.', 1, 0.3),
('N', 'Solo queda una patata, que grita hus.', 1, 0.08),
('H', 'hus hus hus hus', 1, 0.12),
('N', 'La paró. Con un dedo.', 1, 0.35),
('N', 'El gigante ya está eligiendo casa.', 1, 0.3),
('N', 'Y entonces, volvió el balón.', 1, 0.45),
('T', '¡Gol!', 1, 1.2),
('M', '¡Que se repita!', 1, 0.85),
]
HUS={15:1.3}
AVISO=-1
CALLA=[]
SFX=[('impact-heavy-hard',0,None,.18,1),('bass-rumble-short',0,None,.2,.7),('whoosh-fast-hard',0,'quiere',-.12,.7),('impact-deep-hard',0,'penaltis',-.08,.9),
('bass-sub-drop-short',1,'queda',-.12,.9),
('click-snap-firm',2,None,.3,.8),('pop',2,'suscriptor',-.05,.6,16,.045),('swish-hard',2,'tiran',-.12,.7),('notification-success-ding-ding',2,'vecino',.05,.35),
('click-clap-firm',3,None,.1,.8,3,.16),('whoosh-fast-hard',3,'ido',-.2,.8),('foley-wood-touch',3,'ido',-.1,.7,5,.09),('notification-failure-wobble',3,'fin',0,.6),
('foley-wood-touch',4,'chutó',-.15,.7,5,.07),('impact-medium-hard',4,'fortísimo',.05,1),('whoosh-fast-hard',4,'fortísimo',.08,.9),('bonk',4,'zapato',.3,1.2),('pop-large-out',4,'zapato',.3,.7),
('foley-wood-touch',5,None,.1,.6,8,.09),('move-spin',5,'concedido',-.1,1),('faller-1s-soft',5,'concedido',-.05,.5),('impact-heavy-hard',5,'concedido',.5,1),('bonk',5,'concedido',.52,.8),
('impact-medium-firm',6,'brazos',0,.6,2,.2),('transform-stretch',6,'abrazó',.05,.9),('celebration-popper',6,'adiós',-.09,1.2),('impact-deep-hard',6,'adiós',-.08,.7),
('notification-success-sparkle',7,None,.15,.5),('swish-soft',7,'gigante',-.1,.9),('transform-stretch',7,'gigante',0,.5),('notification-failure-deflate',7,'fin',.0,.7),
('appear-poof',8,'sacó',-.05,1),('notification-success-sparkle',8,'otro',-.1,.6),('appear-poof',8,'desaparecer',.06,1.2),('shimmer-short-sparkle',8,'desaparecer',.1,.7),
('digital-radio',9,None,0,.4),('notification-error-soft',9,'fin',.02,.7),
('impact-deep-hard',10,'tiro',-.05,.6),('click-snap-firm',10,'suscr',.8,.9),('notification-success-ding-ding',10,'suscr',.92,.4),
('notification-success-ding-ding',11,'mil',0,.5),('mechanical-ratchet-heavy',11,'abriremos',0,.7),('mechanical-latch-heavy',11,'debajo',-.1,.9),('boom-hit-medium',11,'debajo',0,.8),('bass-sub-drop-short',11,'fuente',0,.8),
('pop',12,None,.05,.5,7,.13),('whoosh-fast-medium',12,'búscate',-.1,.6),('time-clock-fast',12,'fin',.05,.5),
('impact-deep-hard',13,None,0,.6),('swish-soft',13,'hay',-.1,.8),
('faller-1s-soft',14,None,0,.4),('impact-heavy-hard',14,'patata',0,1),
('impact-medium-firm',15,None,.12,.7,4,.22),
('impact-heavy-hard',16,None,.02,1.1),('boom-hit-medium',16,None,.03,.7),
('bass-rumble-short',17,None,0,.7),('foley-wood-touch',17,'eligiendo',0,.6,3,.2),
('appear-poof',18,'volvió',-.1,1),('faller-1s-soft',18,'volvió',0,.6),('bonk',18,'fin',.02,1.3),
('celebration-applause-big',19,None,0,.9),('notification-success-fanfare',19,None,.05,.6),('celebration-confetti',19,None,0,.8),('cinematic-slam-big',19,None,-.06,.9),
('impact-deep-hard',20,None,-.05,1),('bass-rumble-short',20,None,0,.7)]
for i in(3,4,5,6,7,8,9,10,16):SFX.append(('swish-hard',i,None,0,.55))
