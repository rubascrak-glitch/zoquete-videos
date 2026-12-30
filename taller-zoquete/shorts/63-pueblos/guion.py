# Idea: «In this town, there is a town» (6 M, 11 segundos, bucle).
PAUSA=.15;VOZ=.88;VELOZ=1.0;AIRE=.85;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={}
SID={'T':8,'M':8,'Z':7};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N', 'En este pueblo, hay un pueblo. Está en una maceta.', 1, 0.1),
('N', 'Y en ese pueblo, hay otro pueblo. Está encima de un sombrero.', 1, 0.1),
('N', 'Y en ese pueblo, hay otro. Está dentro de una croqueta.', 1, 0.1),
('N', 'Y en ese, hay un vecino que mira una maceta.', 1, 0.12),
('N', 'Y en esa maceta, hay otro pueblo. Pero ahí no va nadie. No hay donde aparcar.', 1, 0.12),
('N', 'Ayer regaron la maceta. Y ahora, van al colegio en barco.', 1, 0.15),
('N', 'Al del sombrero, se le voló. Ahora ese pueblo tiene vistas al mar.', 1, 0.12),
('N', 'Y a alguien, le entró hambre. Y se comió la croqueta.', 1, 0.15),
('N', 'Qué pena. Acababan de estrenar la piscina.', 1, 0.25),
('N', 'Hemos puesto un cartel. Prohibido comerse los pueblos.', 1, 0.15),
('N', '¿Cuántos pueblos has contado? Suscríbete, que en el siguiente vives tú.', 1, 0.12),
('N', 'Ah. Y no mires arriba. Porque este pueblo,', 1, 0.2)]
HUS={}
AVISO=-1
CALLA=[]
SFX=[('pop', 0, 'pueblo', 0, 0.5),
('pop', 0, 'maceta', -0.4, 0.9),
('whoosh-fast-hard', 0, 'maceta', 0.15, 0.8),
('pop', 1, 'sombrero', -0.65, 0.9),
('whoosh-fast-hard', 1, 'sombrero', 0.2, 0.8),
('pop', 2, 'croqueta', -0.5, 0.9),
('whoosh-fast-hard', 2, 'croqueta', 0.15, 0.8),
('pop', 3, 'mira', 0, 0.8),
('whoosh-fast-hard', 3, 'maceta', 0.15, 0.8),
('impact-medium-firm', 4, None, -0.05, 0.8),
('pop', 4, 'nadie', -0.2, 0.6),
('notification-failure-wobble', 4, 'aparcar', -0.5, 0.6),
('swish-soft', 5, None, 0.1, 0.8, 4, 0.25),
('notification-success-ding-ding', 5, 'colegio', -0.7, 0.5),
('whoosh-fast-medium', 6, 'voló', -0.3, 1),
('swish-soft', 6, 'ahora', 0, 0.7, 3, 0.5),
('pop', 7, None, 0, 0.6),
('impact-heavy-hard', 7, 'comió', -0.1, 1),
('foley-wood-touch', 7, 'comió', 0.15, 0.8, 5, 0.14),
('impact-medium-firm', 8, 'estrenar', -0.35, 0.7),
('swish-soft', 8, 'estrenar', -0.2, 0.8, 2, 0.4),
('impact-medium-hard', 9, None, 0.1, 0.9),
('pop', 10, None, 0.05, 0.8, 4, 0.16),
('click-snap-firm', 10, 'suscríbete', 0.95, 0.8),
('pop', 10, 'vives', -0.4, 0.8),
('bass-sub-drop-short', 11, 'arriba', -0.3, 1),
('boom-hit-medium', 11, 'arriba', -0.1, 0.9)]
