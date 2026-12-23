L=[('N','Esta torre se caía. Y la salvaron... ¡quitándole el suelo!',1.18,.05),
('Z','¡Eso no va a funcionar!',1.1,.12),
('N','La torre de Pisa se inclinaba más cada año. Tuvieron que cerrarla.',1.25,.1),
('N','Primero probaron lo lógico: seiscientas toneladas de plomo, al otro lado.',1.25,.05),
('Z','¡Eso sí! ¡Más peso!',1.15,.1),
('N','¿Cuánto se movió? Un centímetro y medio.',1.15,.5),
('Z','Ah.',.95,.3),
('N','Entonces pensaron al revés. Si un lado se hunde... ¡hunde también el otro!',1.22,.1),
('Z','¿Quitarle tierra? ¡Se va a caer!',1.2,.1),
('N','Metieron cuarenta y un tubos bajo el lado alto... y sacaron tierra, poquito a poco.',1.22,.1),
('N','El suelo cedió. Y la torre empezó a enderezarse... sola.',1.15,.25),
('Z','¡No puede ser!',1.0,.15),
('N','¡Cuarenta centímetros! Y ahí, pararon.',1.15,.15),
('Z','¿Y por qué no recta del todo?',1.15,.1),
('N','Porque recta... sería solo una torre.',1.1,.35),
('Z','Vale, vale. ¡Pues funcionó!',1.0,.15)]
CALLA=[((6,None),-.05,(7,None),0),((11,None),0,(12,None),0),((14,1),.3,(15,None),0),((15,None),0,(15,'fin'),.1)]
SFX=[('impact-deep-hard',0,None,0,.7),('crack',0,None,.03,.35),('whoosh',0,5,0,.5),('thud',0,7,0,.7),('boing',1,None,0,.35),('crack',2,8,0,.4),('mechanical-lock-heavy',2,11,.15,.9),
('impact-heavy-firm',3,4,0,.6,6,.17),('money-coin-drop',4,None,.1,.2),('scratch',5,3,0,.3),('notification-failure-fall',5,'fin',-.1,.35),('props-drip',6,None,.15,.4),
('move-spin',7,2,0,.45),('tone-ding-high',7,2,.1,.2),('thud',7,7,0,.6),('pop',7,8,0,.5),('thud',7,11,0,.8),('crack',8,2,0,.35),('mechanical-ratchet-light',9,None,.05,.4,3,.5),('data-countup-short',9,1,0,.3),('pop',9,10,0,.35,6,.17),
('crack',10,2,0,.45),('thud',10,2,0,.6),('riser-1s-soft',10,'fin',0,.35),('notification-success-sparkle',10,'fin',.02,.35),('thud',11,0,0,.8),('thud',11,1,0,.8),('thud',11,2,0,.9),
('data-countup-short',12,None,0,.35),('data-number-land',12,1,.2,.4),('scratch',12,4,0,.3),('mechanical-latch-heavy',12,4,.1,.8),('crick',14,1,.4,.05),('crick',14,'fin',-.05,.06),('sting-playful-short',15,'fin',.05,.4)]
# cierre: pedir like y suscripcion
CTA=1;L.append(('Z','¡Dale a laik y suscríbete, que esto se cae!',1.1,.45,'¡Dale a like y suscríbete, que esto se cae!'))
