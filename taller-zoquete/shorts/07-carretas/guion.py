L=[('N','Unos campesinos frenaron a un ejército de caballeros... ¡con carretas!',1,.05),
('Z','¿Con carretas? ¡Los aplastan!',1,.1),
('N','Bohemia, hacia mil cuatrocientos veinte. Venían caballeros con armadura, al galope.',1,.08),
('N','Y ellos tenían herramientas del campo... y carros de carga.',1,.1),
('Z','Yo me voy a casa.',1,.12),
('N','Pero su jefe, un general tuerto, tuvo una idea. Poner los carros en círculo... ¡y encadenarlos!',1,.1),
('N','De golpe, tenían un castillo. ¡Un castillo con ruedas!',1,.08),
('Z','¿Eso es legal?',1,.12),
('N','Los caballos no podían pasar. Y desde dentro... ¡llovían flechas!',1,.1),
('N','Y cuando el enemigo se cansaba... ¡abrían los carros, y salían a por él!',1,.1),
('N','Así ganaron, una y otra vez, a ejércitos más grandes.',1,.08),
('N','Su jefe acabó ciego del todo... ¡y siguió ganando!',1,.12),
('Z','Vale. Quiero una carreta.',1,.8)]
DESDE=22
CALLA=[((4,None),-.05,(5,None),0),((7,'fin'),-.1,(8,None),0),((12,None),0,(12,'fin'),.1)]
SFX=[('clac',0,None,0,.35,9,.13),('impact-heavy-hard',0,'carretas',0,.9),('crack',0,'carretas',.05,.5),('notification-failure-wobble',0,'fin',-.15,.35),('boing',1,None,0,.3),
('props-page-turn',2,None,0,.4),('clac',2,'venían',0,.4,14,.12),('mechanical-ratchet-heavy',2,'armadura',0,.3),('pop',3,'herramientas',0,.5),('pop',3,'carros',0,.5),('crick',3,'fin',-.2,.06),('whoosh-medium-medium',4,'voy',0,.5),
('tone-ding-high',5,'idea',0,.4),('foley-wood-slide',5,'poner',0,.8),('foley-wood-slide',5,'círculo',0,.8),('mechanical-lock-heavy',5,'encadenarlos',0,.9),('cinematic-drum-big',6,'castillo',0,.6),('notification-success-fanfare',6,'ruedas',0,.35),
('impact-heavy-firm',8,'pasar',0,.8),('swish-hard',8,'llovían',0,.5,6,.13),('transform-deflate',9,'cansaba',0,.35),('mechanical-latch-heavy',9,'abrían',0,.9),('whoosh-fast-hard',9,'salían',0,.6),('clac',9,'salían',0,.35,8,.1),
('impact-deep-hard',10,'ganaron',0,.6),('impact-deep-hard',10,'otra',0,.7),('celebration-applause-small',10,'ejércitos',0,.35),('digital-power-down',11,'ciego',0,.35),('celebration-popper',11,'ganando',0,.5),('notification-success-fanfare',11,'siguió',0,.3),
('foley-wood-slide',12,'carreta',0,.6),('mechanical-ratchet-light',12,'fin',.05,.5),('impact-heavy-hard',12,'fin',.42,.8),('money-coin-spin',12,'fin',.45,.35)]
# cierre: pedir like y suscripcion
CTA=1;L.append(('Z','¡Dale a laik y suscríbete, que me quedo sin carreta!',1.1,.45,'¡Dale a like y suscríbete, que me quedo sin carreta!'))
