# Idea: «In this town, everyone gets a doll of themselves» (2,2 M). Tono de humor, no de miedo.
PAUSA=.15;VOZ=.88;VELOZ=1.0;AIRE=.85;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={}
SID={'T':8,'M':8,'Z':7};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N', 'En este pueblo, todos tenemos un muñeco igual a nosotros. Y lo que le pase al muñeco, te pasa a ti.', 1, 0.12),
('N', 'El perro encontró el del cartero. Y lo enterró.', 1, 0.2),
('N', 'Mi madre lavó el mío. A sesenta grados.', 1, 0.2),
('N', 'Encogí.', 1, 0.25),
('N', 'Ahora vivo en un zapato. El izquierdo. El derecho, está alquilado.', 1, 0.2),
('N', 'Mi hermana le puso un vestido, y me casó con una patata.', 1, 0.2),
('N', 'Fue una boda bonita.', 1, 0.2),
('N', 'Duró hasta el jueves. Que hubo tortilla.', 1, 0.2),
('N', 'Así que lo escondí en lo más alto del campanario. Donde nadie lo toca.', 1, 0.15),
('N', 'Pero no pensé en las palomas.', 1, 0.35),
('N', 'Ahora, me dan de comer lombrices.', 1, 0.15),
('N', '¡Suscríbete, antes de que encuentren el tuyo!', 1, 0.15),
('N', 'Porque ayer miré hacia arriba. Y vi una mano.', 1, 0.2),
('N', 'Creo que los muñecos, somos nosotros.', 1, 0.5)]
HUS={}
AVISO=-1
CALLA=[]
SFX=[('pop', 0, 'muñeco', -0.3, 0.9),
('whoosh-fast-medium', 0, 'pase', -0.1, 0.8),
('impact-medium-hard', 0, 'pasa', -0.05, 1),
('faller-1s-soft', 0, 'pasa', 0, 0.4),
('foley-wood-touch', 1, None, 0.1, 0.6, 5, 0.18),
('bass-rumble-short', 1, 'enterró', -0.3, 0.8),
('impact-medium-firm', 1, 'enterró', 0.3, 0.9),
('transform-grow', 2, None, 0, 0.6),
('bass-rumble-short', 2, 'sesenta', -0.2, 0.8),
('pop', 3, None, 0.08, 1.1),
('pop', 4, 'zapato', -0.2, 0.8),
('impact-medium-firm', 4, 'derecho', -0.25, 0.8),
('pop', 5, 'vestido', -0.3, 0.9),
('impact-heavy-hard', 5, 'casó', -0.25, 1),
('notification-success-ding-ding', 6, None, 0, 0.6),
('impact-medium-hard', 7, 'tortilla', -0.65, 1),
('faller-1s-soft', 7, 'tortilla', -0.5, 0.4),
('whoosh-fast-medium', 8, None, 0.1, 0.7),
('notification-success-ding-ding', 8, 'donde', -0.1, 0.4),
('foley-wood-touch', 9, 'palomas', -0.4, 0.9, 8, 0.1),
('pop', 10, None, 0.05, 0.6, 3, 0.4),
('notification-failure-wobble', 10, 'lombrices', -0.2, 0.5),
('click-snap-firm', 11, None, 0.95, 0.8),
('pop', 11, 'encuentren', -0.3, 0.9),
('bass-sub-drop-short', 12, 'mano', -0.4, 1),
('whoosh-fast-hard', 12, 'mano', -0.4, 0.9),
('bass-rumble-short', 13, None, 0, 0.8),
('boom-hit-medium', 13, 'somos', -0.2, 1)]
