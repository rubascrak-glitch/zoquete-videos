L=[('N','Esta vasija avisó de un terremoto... ¡que nadie había sentido!',1.2,.05),
('Z','¡Si es un jarrón!',1.1,.1),
('N','China, año ciento treinta y dos. Un inventor la lleva a la corte.',1.24,.08),
('N','Tiene ocho dragones, con una bola en la boca. Y debajo... ocho sapos.',1.22,.1),
('Z','¿Y el sapo qué cobra?',1.12,.1),
('N','Si la tierra temblaba lejos, un dragón soltaba su bola... ¡y marcaba la dirección!',1.25,.12),
('N','Y un día... ¡clonc! Cayó una. Pero en la ciudad, nadie notó nada.',1.2,.08),
('Z','¡Ja! ¡No funciona!',1.12,.12),
('N','Hasta que, días después, llegó un mensajero agotado.',1.24,.08),
('N','¡Terremoto! A cientos de kilómetros de allí.',1.18,.15),
('Z','¡No puede ser!',1.0,.12),
('N','Lo cuentan las crónicas chinas. Y casi dos mil años después...',1.24,.05),
('N','todavía se discute cómo era por dentro.',1.2,.15),
('Z','Vale. El jarrón es más listo que yo.',1.1,.75)]
BPM=136;ROOT=[45,43,40,43]
MEL=[[69,None,72,74,None,76,None,79],[79,None,76,74,None,72,None,69],[64,None,67,69,None,72,None,74],[74,72,None,69,None,67,69,None]]
CALLA=[((6,None),0,(6,'cayó'),0),((6,'pero'),0,(7,None),0),((9,'fin'),-.1,(11,None),0),((13,None),0,(13,'fin'),.1)]
SFX=[('ding',0,None,0,.25),('thud',0,'terremoto',0,.9,4,.12),('crick',0,'nadie',.1,.06),('boing',1,None,0,.3),('ding',2,None,0,.2),('magic',2,'inventor',0,.25),
('pop',3,'ocho',0,.35,8,.07),('pop',3,'sapos',-.3,.4,8,.06),('boing',3,'sapos',.1,.25),('boing',4,'sapo',0,.25),
('thud',5,'tierra',0,.8,5,.12),('whoosh',5,'soltaba',0,.5),('bonk',5,'bola',.1,.6),('rise',5,'dirección',-.2,.12),
('bonk',6,'¡clonc',0,1),('cinematic-metal-big',6,'¡clonc',0,.45),('props-page-turn',11,None,.1,.6),('appear-poof',2,'inventor',.35,.4),('ding',6,'¡clonc',.03,.3),('crick',6,'nadie',0,.07,2,.5),('pop',8,'mensajero',0,.4),('clac',8,None,.1,.35,7,.2),
('thud',9,None,0,1,3,.14),('crack',9,None,0,.5),('thud',10,'no',0,.8),('thud',10,'puede',0,.8),('thud',10,'ser',0,.9),('magic',11,'crónicas',0,.25),('whoosh',11,'después',-.1,.5),('pop',12,'discute',0,.4,4,.12),
('bonk',13,'fin',.2,1.1),('ding',13,'fin',.23,.3)]
# cierre: pedir like y suscripcion
CTA=1;L.append(('Z','¡Dale a laik y suscríbete! Lo dice el sapo.',1.1,.45,'¡Dale a like y suscríbete! Lo dice el sapo.'))
