L=[('N','Hubo gente que inventó ataúdes... ¡con campana!',1,.05),
('Z','¿Para qué, si estás muerto?',1,.1),
('N','Pues por si acaso... no lo estabas.',1,.12),
('N','En el siglo diecinueve, muchísima gente tenía miedo a que la enterraran viva.',1,.08),
('N','Y en Estados Unidos, un tal Franz Vester patentó la solución.',1,.08),
('N','Un ataúd con un tubo, una escalera... ¡y una campana para pedir ayuda!',1,.08),
('Z','¡Eso no va a funcionar!',1,.1),
('N','Así que se metió él... ¡y dejó que lo enterraran!',1,.1),
('N','Estuvo más de una hora bajo tierra. Y de repente... ¡salió por el tubo!',1,.1),
('Z','¡Toma ya! ¡Pues funciona!',1,.1),
('N','Pero que se sepa, esas campanas nunca salvaron a nadie.',1,.12),
('Z','Entonces... ¿quién está tocando?',1,.5)]
CALLA=[((2,'acaso'),0,(2,'fin'),0),((8,'repente'),0,(8,'salió'),0),((11,None),-.05,(11,'fin'),.1)]
SFX=[('dong',0,None,.02,.5),('dong',0,'campana',0,.6),('crick',2,'acaso',.1,.06),('faller-1s-soft',2,'lo',0,.4),('cinematic-thunder-big',3,'miedo',0,.5),('pop',4,'franz',0,.5),('foley-paper-touch',4,'patentó',0,.8),('ding',4,'solución',0,.35),
('pop',5,'tubo',0,.6),('foley-wood-touch',5,'escalera',0,.6,4,.08),('dong',5,'campana',0,.55),('foley-wood-slide',7,'metió',0,.7),('scratch',7,'enterraran',0,.4),('impact-medium-hard',7,'enterraran',.25,.6),
('time-clock',8,'hora',0,.6),('riser-1s-soft',8,'repente',0,.5),('pop-large-out',8,'salió',0,.9),('celebration-popper',8,'salió',.1,.45),('notification-failure-fall',10,'nadie',0,.45),('dong',10,'fin',.05,.4),('dong',11,'fin',-.15,.6),('dong',11,'fin',.25,.6)]
CTA=1;L.append(('Z','Dale a laik y suscríbete... ¡y deja de tocar la campana!',1.1,.45,'Dale a like y suscríbete... ¡y deja de tocar la campana!'))
