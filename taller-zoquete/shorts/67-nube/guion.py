# Idea: «Si haces llorar a alguien, te lleva el del unicornio» (7 M en 7 días).
PAUSA=.15;VOZ=.88;VELOZ=1.0;AIRE=.85;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={}
SID={'T':8,'M':8,'Z':7};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N', 'En mi pueblo, si haces llorar a alguien, te lleva la nube.', 1, 0.1),
('N', 'Baja, pregunta quién ha sido, y al que señales, se lo lleva.', 1, 0.12),
('N', 'El lunes, lloró mi abuela. Señaló a la cebolla.', 1, 0.12),
('N', 'Se llevó la cebolla. Y al frutero. Y el huerto entero.', 1, 0.15),
('N', 'Esa noche, lloró el alcalde. Señaló a la factura de la luz.', 1, 0.15),
('N', 'Se llevó la luz.', 1, 0.2),
('N', 'El martes, lloró un bebé. Señaló a todo el mundo.', 1, 0.15),
('N', 'Nos quedamos cuatro.', 1, 0.25),
('N', 'Hasta que ayer, fui a la nube, y le pregunté: ¿y a ti, quién te hace llorar?', 1, 0.15),
('N', 'Nadie se lo había preguntado nunca.', 1, 0.2),
('N', 'Y la nube, empezó a llover.', 1, 0.3),
('N', 'Se señaló a sí misma. Y se llevó.', 1, 0.35),
('N', 'Han vuelto todos. Hasta la cebolla.', 1, 0.15),
('N', 'Pero ha dejado aquí a su hija.', 1, 0.15),
('N', '¡Suscríbete, corre! Que está buscando a alguien.', 1, 0.12),
('T', '¡Ha sido ese!', 1, 0.35)]
HUS={}
AVISO=-1
CALLA=[]
SFX=[('whoosh-fast-medium', 0, None, 0.2, 0.6),
('transform-grow', 0, 'lleva', -0.2, 0.8),
('impact-medium-firm', 0, 'lleva', -0.18, 0.9),
('bass-rumble-short', 1, None, 0, 0.7),
('impact-medium-firm', 1, 'quién', -0.1, 0.8),
('transform-grow', 1, 'lleva', -0.2, 0.7),
('pop', 2, 'cebolla', -0.1, 0.8),
('swish-soft', 3, 'llevó', -0.1, 0.6),
('whoosh-fast-medium', 3, 'frutero', -0.15, 0.7),
('transform-grow', 3, 'huerto', -0.2, 0.8),
('pop', 4, 'factura', -0.1, 0.8),
('swish-soft', 5, None, 0, 0.7),
('bass-sub-drop-short', 5, 'luz', 0, 1),
('click-snap-firm', 5, 'luz', -0.05, 1),
('pop', 5, 'luz', 0.15, 0.6, 6, 0.05),
('whoosh-fast-hard', 6, 'todo', -0.2, 1),
('bass-sub-drop-short', 6, 'todo', -0.1, 0.8),
('notification-failure-deflate', 7, None, 0.1, 0.6),
('pop', 8, 'ti', -0.2, 0.7),
('swish-soft', 11, None, 0, 0.5),
('whoosh-fast-hard', 11, 'llevó', -0.05, 1),
('pop', 11, 'llevó', 0.6, 1),
('foley-wood-touch', 12, None, 0.1, 0.7, 14, 0.03),
('celebration-popper', 12, None, 0.2, 0.8),
('impact-medium-firm', 12, 'cebolla', 0.0, 0.8),
('pop', 13, 'hija', -0.3, 1),
('click-snap-firm', 14, None, 0.65, 0.8),
('notification-success-ding-ding', 14, None, 0.72, 0.4),
('impact-heavy-hard', 15, None, -0.05, 1),
('whoosh-fast-hard', 15, None, 0.3, 0.9)]
