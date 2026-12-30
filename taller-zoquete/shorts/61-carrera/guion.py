# Carrera entre países. Idea: «Si te suscribes, el caracol de tu país avanza 1 mm» (3 M en 7 días). Salida según las visitas reales por país del 30 de diciembre.
PAUSA=.15;VOZ=.88;VELOZ=1.0;AIRE=.85;CLARA=1;TOMAS=6
AGUDO={'N':3.5}
DICE={}
SID={'T':8,'M':8,'Z':7};VEL={'T':[1.14,1.08,1.2,1.03],'M':[.98,1.02,1.06,.94]};TONO={'M':94}
L=[('N', 'México sale primero. Pero España le pisa los talones.', 1, 0.1),
('N', 'Y a Chile le falta un paso para adelantar a Perú.', 1, 0.12),
('N', 'El que llegue último, limpia el baño del pueblo.', 1, 0.12),
('M', '¡Ocupado!', 1, 0.12),
('N', 'Si te suscribes, el Zoquete de tu país da un paso.', 1, 0.1),
('N', '¿Y tu país? ¡Escríbelo, corre! Porque ahora mismo,', 1, 0.08)]
HUS={}
AVISO=-1
CALLA=[]
SFX=[('whoosh-fast-medium', 4, None, 0.02, 0.6),
('click-snap-firm', 4, None, 0.95, 0.8),
('notification-success-ding-ding', 4, None, 1.02, 0.4),
('boom-hit-medium', 4, 'paso', 0.12, 1),
('impact-heavy-hard', 4, 'paso', 0.12, 1),
('bass-sub-drop-short', 4, 'paso', 0.12, 0.8),
('swish-hard', 0, None, -0.05, 0.7),
('celebration-popper', 0, 'primero', 0, 0.7),
('whoosh-fast-hard', 0, 'españa', -0.35, 0.8),
('impact-medium-hard', 0, 'españa', -0.02, 0.7),
('swish-soft', 1, None, -0.05, 0.8),
('pop', 1, 'paso', 0, 0.7, 4, 0.3),
('notification-failure-wobble', 1, 'perú', 0, 0.6),
('whoosh-fast-medium', 2, None, -0.05, 0.6),
('bass-rumble-short', 2, 'último', 0, 0.7),
('impact-heavy-hard', 2, 'baño', -0.05, 1),
('impact-heavy-hard', 3, None, -0.02, 1.1),
('impact-medium-firm', 3, None, 0.1, 0.8, 3, 0.12),
('pop', 5, None, 0, 0.5, 20, 0.02),
('click-snap-firm', 5, 'escríbelo', 0.1, 0.8),
('notification-success-ding-ding', 5, 'escríbelo', 0.2, 0.45),
('whoosh-fast-medium', 5, 'porque', -0.1, 0.7)]
