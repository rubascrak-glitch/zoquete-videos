L=[('N','En plena tormenta, estos marineros echaban aceite al mar... ¡para salvarse!',1.22,.05),
('Z','¿Es que van a freír el barco?',1.12,.1),
('N','Las olas rompían justo encima. Un golpe así podía hundirlos.',1.24,.08),
('N','Entonces colgaban bolsas de aceite por fuera... y las dejaban gotear.',1.22,.1),
('Z','¿Cuatro gotas contra el mar?',1.12,.1),
('N','¡Pues sí! El aceite se extiende solo, en una capa finísima.',1.22,.08),
('N','El viento ya no agarra bien el agua... y las olas dejan de romper con tanta fuerza.',1.25,.15),
('Z','Eso es magia.',1.05,.12),
('N','No paraba la tormenta. Pero cambiaba un muro de agua... por un sube y baja.',1.24,.1),
('N','Tan útil era, que muchos botes salvavidas lo llevaban por norma.',1.24,.1),
('N','Contra el mar más bestia del mundo... unas gotas de aceite.',1.18,.15),
('Z','Vale, funciona. ¡Pero qué mareo!',1.06,.6)]
BPM=142;ROOT=[45,41,43,40]
MEL=[[69,None,None,72,76,None,76,74],[72,None,None,69,65,None,69,72],[74,None,None,71,67,None,71,74],[76,None,75,76,None,71,None,68]]
CALLA=[((4,None),-.05,(5,None),0),((6,'fin'),-.1,(8,None),0),((11,None),0,(11,'fin'),.1)]
SFX=[('cinematic-thunder-big',0,None,.05,.7),('cinematic-thunder-big',10,None,0,.5),('props-drip',3,'gotear',0,.7,3,.25),('celebration-popper',10,'gotas',.4,.35),('impact-heavy-hard',9,'norma',0,.6),('wind',0,None,0,.8),('splash',0,None,.05,.6),('splash',0,'aceite',0,.5),('magic',0,'salvarse',0,.3),('splash',1,'freír',0,.35),
('wind',2,None,0,.6),('splash',2,'rompían',0,.8),('thud',2,'golpe',0,1),('crack',2,'golpe',.03,.5),('tromb',2,'fin',-.2,.12),
('pop',3,'colgaban',0,.4,3,.12),('pop',3,'gotear',0,.4,4,.12),('crick',4,'fin',-.2,.05),('magic',5,None,0,.25),('rise',5,'extiende',0,.13),('ding',5,'finísima',0,.18),
('wind',6,'viento',-.1,.9),('scratch',6,'agarra',0,.3),('magic',6,'romper',0,.3),('ding',7,'magia',0,.2),('wind',8,None,0,.6),('thud',8,'muro',0,1),('splash',8,'muro',0,.7),('boing',8,'sube',0,.4),
('ding',9,'útil',0,.15),('thud',9,'norma',0,.9),('thud',10,'bestia',0,.8),('splash',10,'mundo',0,.6),('pop',10,'gotas',0,.5,3,.13),('boing',11,'mareo',0,.4),('tromb',11,'fin',0,.13)]
# cierre: pedir like y suscripcion
CTA=1;L.append(('Z','Dale a laik y suscríbete... ¡que me hundo!',1.1,.45,'Dale a like y suscríbete... ¡que me hundo!'))
