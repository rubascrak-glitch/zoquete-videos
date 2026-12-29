"""Videoclip plano a plano: mismos cortes, encuadres, gestos y transiciones que el original.
uso: original.py lista <ancho> <spp> | toma <id> <ancho> <spp> [fotograma] | monta <cancion> <salida.mp4>"""
import sys,os,math,subprocess,json,numpy as np
S=os.environ.get('TRABAJO','/tmp/claude-0/s/480136050049/scratchpad'); DIR=S+'/v2'; DESF=14; FIN=4137     # el original va 14 fotogramas por delante de la cancion
C=[round(float(x)*24) for x in open(S+'/cortes.txt').read().split()]
# --- tabla: indice de corte del original -> (escena, parametros)
P_={'pe':((.45,-5.6,1.05),(.15,-5.2,1.08),1.02,33,0),'pe2':((-2.4,-5.4,.60),(-1.7,-5.1,.70),1.05,33,.03),'pa':((.45,-4.6,1.15),(.15,-4.3,1.20),1.16,35,0),'pa2':((-1.3,-4.4,.95),(-.9,-4.2,1.05),1.18,35,-.05),'pa3':((1.25,-4.3,1.25),(.85,-4.1,1.25),1.18,35,.04),
    'pm':((-.75,-3.8,1.35),(-.45,-3.5,1.40),1.28,33,.08),'pm2':((.70,-3.75,1.20),(.40,-3.5,1.25),1.28,33,-.06),'pm3':((-.15,-3.5,1.15),(-.10,-3.8,1.20),1.27,32,0),'pp':((.15,-3.25,1.40),(-.05,-3.1,1.42),1.40,33,.03),'pp2':((-.45,-3.2,1.15),(-.30,-3.0,1.22),1.38,33,-.07)}
T={0:'negro',1:'torre',2:'recta',3:'pista',4:'puerta',6:'puerta2',7:'d_capo',8:'d_aleron',9:'d_faro',10:'d_puerta',11:'d_optica',12:'pa',13:'d_trasera',14:'pe',15:'d_aleron2',16:'n_paso',17:'pm',18:'d_piloto',19:'pa3',20:'pe2',21:'pp',23:'l_balcon',24:'l_ancho',25:'l_monitor',26:'l_teclado',28:'pm2',29:'pa',30:'pm3',31:'l_trio',33:'l_silla',34:'l_silla',35:'pe',36:'pp2',37:'l_silla',38:'l_nuca',39:'l_cable',40:'t_faro',42:'t_espejo',44:'t_aleron',46:'e_torre',48:'e_rueda',49:'e_lado',51:'e_frente',52:'e_aleron',53:'e_capo',54:'e_capo',55:'e_aleron2',
   56:'c_lado',57:'c_frente',58:'c_dentro',59:'m_aleron',60:'l_teclado',61:'l_trio2',62:'l_perfil',63:'l_perfil2',64:'m_aleron2',65:'c_lado',67:'m_espejo',68:'m_capo',69:'c_dentro',70:'m_capo',71:'l_perfil2',73:'l_perfil',74:'l_nuca',75:'c_frente',76:'c_lado',77:'pista',78:'m_espejo2',79:'c_mano',81:'d_linea',82:'recta',83:'o_cenital',84:'o_ancho',85:'l_monitor',86:'o_cenital',87:'l_silla2',88:'l_ancho2',89:'b_medio',90:'cartel',92:'o_cenital',93:'n_recta',94:'n_recta',95:'l_aparato',96:'b_medio2',98:'n_lejos',99:'l_ancho',101:'l_trio',103:'l_perfil',104:'l_guante',105:'ojo',106:'n_lado',107:'l_guante',109:'l_perfil',110:'c_frente',111:'l_ventana',112:'o_cenital',113:'n_paso',114:'l_vista',115:'l_ancho2',116:'l_teclado',117:'l_vista',118:'c_frente',120:'c_lado',121:'c_frente2',122:'b_medio',123:'c_dentro',124:'n_lejos2',125:'pp',127:'pp',128:'pe2',129:'pm3',130:'pe',132:'c_frente2',133:'c_frente',134:'pe',135:'n_lejos',136:'n_faros',138:'n_faros2',140:'n_trasera',141:'c_lado',142:'m_capo',143:'pp2',144:'pa3',145:'o_cenital',146:'c_dentro',147:'n_atras',148:'c_lado',149:'pa',150:'c_frente',151:'pp',153:'n_atras2',154:'n_lado2',155:'pm2',156:'e_frente',157:'e_aleron',158:'pm',159:'n_faros',160:'n_atras',161:'pa2',162:'c_frente2',163:'pe2',164:'n_lado2',165:'n_trasera',166:'m_capo',167:'c_lado',168:'o_cenital',169:'n_faros2',170:'n_paso',172:'pm3',173:'pp2',174:'b_box',175:'n_trasera',176:'b_box',177:'o_cenital',178:'pp',179:'b_box',180:'o_cenital',182:'pa2',183:'n_atras3',184:'b_box2',185:'b_box',186:'l_nuca',187:'l_trio2',188:'pe',189:'l_guante',190:'d_linea',191:'ojo',193:'l_monitor',194:'pa3',195:'l_ancho2',196:'l_cara',198:'l_cara2',199:'l_ancho',200:'pe',201:'pm2',202:'e_lado2',204:'e_capo',206:'pe',208:'pm',209:'m_capo',210:'c_lado',211:'c_frente',212:'o_ancho',214:'o_ancho',215:'o_ancho'}
# frases explicitas (segundos de la cancion): ahi no sale la mascota y se usa un plano equivalente del coche
VETO=[(6.67,10.65),(18.34,19.8),(41.58,44.35),(53.76,55.58),(61.42,63.11),(95.56,102.65),(117.02,118.73),(124.01,128.52)]
CAMBIO={'c_lado':'m_lateral','c_frente':'m_delante','c_frente2':'m_rueda','c_dentro':'m_trasera'}
def tabla():
    ini=[0]+C; out=[]; k=0; bor=ini+[99999]
    while k<len(ini):
        j=k
        while j+1<len(ini) and ini[j+1]-ini[j]<=2: j+=1            # un fotograma suelto es el destello, no un plano
        a,b=ini[k],bor[j+1]; e=T.get(k) or next(T[q] for q in range(j,-1,-1) if q in T)
        if k==20: out+= [dict(id=200+k,a=a,b=a+4,e='pe'),dict(id=k,a=a+4,b=b,e=e)]
        else: out.append(dict(id=k,a=a,b=b,e=e))
        k=j+1
    r=[]
    for p in out:
        p['a']=max(p['a'],DESF); p['b']=min(p['b'],FIN+DESF); 
        if p['b']<=p['a']: continue
        t,u=(p['a']-DESF)/24,(p['b']-DESF)/24; p['ts']=t; p['n']=p['b']-p['a']; fam=p['e'].split('_')[0]; canta=p['e'] in P_ or fam in('c','b','o')
        if canta and sum(max(0,min(u,y)-max(t,x)) for x,y in VETO)>.25*min(1,u-t):
            p['sin']=1; p['e']=CAMBIO.get(p['e'],p['e'])
        p['canta']=canta and not p.get('sin'); r.append(p)
    # la ultima toma cenital es continua: se parte para poder renderizarla en paralelo
    return r
def cargar():
    global E,L_,bpy,Vector; sys.argv=['original']; import escenas as E; bpy=E.bpy; Vector=E.Vector
GANCHOS=[]
def fuera(*n):
    for o in bpy.data.objects:
        if o.name.startswith(n): o.hide_render=True
def sin_mascota():
    for o in bpy.data.objects:
        if o.name.startswith('Esqueleto') or (o.parent and o.parent.name.startswith('Esqueleto')): o.hide_render=True
def cam(a,b,la,lb,lens,f=None,foco=None,roll=0,m=.006,par=None): return E.camino((a,b),E.N,(la,lb),lens,f,foco,roll,m,par)
def patio_(e,ref,sin):
    a,b,z,lens,r=P_[e]; real=E.camino; E.camino=lambda *a_,**k_: None; E.patio(True,3,ref); E.camino=real; x=-.15
    if sin: sin_mascota(); cam((a[0]*1.5,a[1]+.4,a[2]),(b[0]*1.5,b[1]+.2,b[2]),(.3,1.2,.75),(.2,1.3,.75),36,2.8,(.2,.8,.7),r)
    else: cam(a,b,(x,-1.75,z),(x,-1.75,z+.02),lens,2.2 if e[1] in'mp' else 2.8,(x,-1.95,1.40),r,.012)
def puerta(abre):
    E.patio(False,3,24.0); bpy.data.objects.remove(bpy.context.scene.camera); sin_mascota(); m=E.pbr('box_profile_metal_sheet',.38,(.55,1.1,1.75),True,.7,.55); st=E.mat('Marco',(.10,.20,.30),.4,.7); R=math.pi/2; y=-8.6
    for x in(-6.6,6.6): E.plane('Fach',10,5,m,(x,y,2.5),(R,0,0))
    E.plane('Dintel',3.4,2,m,(0,y,4.0),(R,0,0)); 
    for x in(-1.65,1.65): E.box('Jamba',(.16,.2,3.1),(x,y,1.55),st)
    E.box('Dint',(3.5,.2,.18),(0,y,3.05),st); ho=[E.plane('Hoja',1.65,3.0,m,(s*.8,y-.12,1.5),(R,0,0)) for s in(-1,1)]
    for h,s in zip(ho,(-1,1)):
        for z in(-1.35,0,1.35): E.box('Refuerzo',(1.62,.08,.09),(0,z,-.03),st,parent=h)
    n0=58
    for fr in range(E.N+1):
        u=np.clip(((fr if not abre else fr+n0)-28)/52,0,1); u=u*u*(3-2*u)
        for h,s in zip(ho,(-1,1)): h.location.x=s*(.8+1.62*u); h.keyframe_insert('location',frame=fr)
    E.area((0,-13,5),(0,-8,1.5),5,260,(.55,.8,1)); 
    if abre: cam((0,-13.0,1.55),(0,-11.4,1.5),(0,0,1.3),(0,0,1.2),30)
    else: cam((0,-14.2,1.7),(0,-13.0,1.55),(0,0,1.5),(0,0,1.3),30)
def negro_garaje(a,b,la,lb,lens,x=0,rojo=1,foco=None):
    E.cielo(0,.004); E.plane('Suelo',30,30,E.pbr('hangar_concrete_floor',.3,(.5,.6,.7),rough_mul=.4)); m=E.pbr('box_profile_metal_sheet',.38,(.35,.6,.8),True,.8,.6); E.plane('F',16,5,m,(0,6,2.5),(math.pi/2,0,0)); E.plane('F2',16,5,m,(0,-7,2.5),(math.pi/2,0,math.pi)); E.gt()
    for i,(lx,p) in enumerate(((-1.7,95),(1.7,95),(0,50))):
        l=E.area((lx,0,3.2),(lx*.4,0,0),.10,p,(.62,.86,1)); l.data.shape='RECTANGLE'; l.data.size=.10; l.data.size_y=4.6
        for fr in range(E.N+1): l.location.x=lx+.5*math.sin(fr*.05+i); l.keyframe_insert('location',frame=fr)
    cam(a,b,la,lb,lens,2.2,foco or la,0,.004)
D={'capo':((.5,-3.6,1.1),(-.2,-3.4,1.25),(0,-1.2,.8),(0,-1.0,.85),50),'aleron':((1.5,3.5,1.0),(1.2,3.6,1.1),(.3,2.0,1.15),(.2,2.0,1.15),50),'faro':((-2.2,-3.4,.95),(-1.9,-3.5,.95),(-.7,-1.6,.65),(-.6,-1.6,.68),58),'puerta':((2.6,-1.6,1.25),(2.4,-1.2,1.3),(.9,-.2,.75),(.9,0,.75),50),'optica':((.75,-3.3,.85),(.95,-3.1,.88),(.68,-1.95,.65),(.68,-1.9,.66),75),
   'trasera':((.10,5.2,.95),(-.05,4.7,.92),(0,0,.80),(0,0,.80),36),'aleron2':((-1.4,3.9,1.35),(-1.0,3.8,1.3),(0,2.0,1.0),(.1,2.0,1.0),42),'piloto':((-.95,3.1,.95),(.55,3.0,.92),(-.35,2.1,.82),(.25,2.1,.80),52),'linea':((1.35,3.1,.80),(.9,3.3,.82),(.75,2.1,.76),(.55,2.1,.78),80)}
def luz_dia(az=35): E.dia(az,24,1.0)
Q={'torre':((9,-22,1.5),(4.5,-22.0,1.7),(23,-60,5.5),(24,-60,5.5),30),'recta':((-9.6,8,3.4),(-9.4,2,3.2),(-6,-60,.5),(-5,-60,.5),26)}
EST={'torre':((-6.5,-1.2,1.0),(-5.4,-1.6,1.0),(1.5,-.3,1.4),(1.5,-.5,1.4),34),'rueda':((-2.0,-1.6,.55),(-1.85,-1.4,.5),(.6,-1.2,.40),(.6,-1.2,.38),38),'lado':((-6.6,.2,.8),(-6.6,0,.8),(1.5,0,1.0),(1.5,0,1.0),32),'frente':((-.6,-3.9,1.75),(-.3,-3.8,1.8),(1.2,-1.3,.55),(1.25,-1.3,.55),36),'aleron':((3.4,4.4,1.5),(3.2,4.5,1.55),(1.6,2.0,1.1),(1.6,2,1.1),40),'capo':((1.1,-3.2,1.65),(1.4,-3.1,1.60),(1.45,-1.6,.8),(1.55,-1.6,.8),48),'aleron2':((.2,4.4,1.1),(.5,4.3,1.1),(1.5,2.0,1.1),(1.5,2,1.1),42),'lado2':((-4.8,-3.0,.75),(-5.0,-2.2,.75),(1.5,.2,.7),(1.5,.1,.7),34)}
def estatico(k):
    luz_dia(-150 if k!='aleron2' else -60); E.circuito(); c=E.gt(); c.location.x=1.5; a,b,la,lb,l=EST[k]; cam(a,b,la,lb,l,4,la)
    if k=='torre':
        t=bpy.data.objects.new('G',None); po=E.box('PosteNegro',(.22,.22,4),(-3.4,-.6,2),E.mat('Neg',(.01,.01,.012),.4,.5))
        c.rotation_euler=(0,0,.0); E.dia(-150,24,.3)
    # el plano 'lado' va del reves en el original: se gira en el montaje
MV={'aleron':((-1.25,.10,1.30),(-1.2,.2,1.32),(.2,3.4,1.10),36,48,0),'aleron2':((1.3,.2,1.28),(1.25,.3,1.30),(-.2,3.4,1.10),36,48,0),'espejo':((1.75,.75,1.10),(1.65,.7,1.08),(.95,-.35,.93),48,44,0),'espejo2':((-1.75,.75,1.12),(-1.65,.7,1.10),(-.95,-.35,.93),48,44,0),'capo':((0,-3.05,1.22),(0,-2.85,1.18),(0,0,.95),27,46,1),'lateral':((-5.4,-1.6,.8),(-5.4,-.8,.75),(0,.1,.7),33,54,0),'delante':((-1.6,-6.0,.5),(-.8,-5.4,.55),(0,0,.65),36,48,0),'rueda':((-2.2,-2.7,.42),(-2.1,-2.3,.40),(-.75,-1.0,.40),32,56,0),'trasera':((1.6,6.6,.62),(.9,5.4,.70),(-.2,-3,.75),32,52,0)}
def movil(k):
    a,b,la,l,v,co=MV[k]; E.dia({'capo':100,'aleron':-150,'aleron2':-60,'espejo':-150,'espejo2':-60,'trasera':-60,'delante':100}.get(k,35),16); c,ch,tr=E.movil(v,x=1.5,cond=bool(co)); d=np.array((1.5,0,0)); ca=E.camera(np.array(a)+d,np.array(la)+d,l,4 if 'espejo' in k else None,tuple(np.array(la)+d)); E.sigue(ca,tr,np.array(a)+d,np.array(b)+d,E.N)
def coche_canta(k):
    if k=='lado': return E.conduce()
    E.VIENTO=4; E.GIRO=-34 if k=='dentro' else None; E.dia(100 if 'frente' in k else -60,18,.7); c,ch,tr=E.movil(40,x=-1); X=-1+.275
    if k=='dentro':
        E.fuera_=[setattr(o,'hide_render',True) for o in ch.children if o.name.startswith('VentanillaIzq')]; E.area((-.25,-.55,1.05),(.275,.2,.95),.3,5,(.9,.95,1)).parent=ch; a,b,la,l=(-.30,-.36,.94),(-.27,-.33,.95),(.27,.22,.95),27
    elif k=='mano': E.area((-.2,.1,1.1),(.275,-.25,.78),.25,4,(1,.92,.85)).parent=ch; a,b,la,l=(-.16,.12,.98),(-.12,.10,.97),(.22,-.30,.76),32
    else:
        E.area((.40,-.62,.98),(.275,.2,.92),.30,5,(1,.9,.8)).parent=ch
        for m in bpy.data.materials:
            if m.name.startswith('Cristal'): next(n for n in m.node_tree.nodes if n.type=='FRESNEL').inputs[0].default_value=1.08
        a,b,la,l=((.42,-1.95,1.13),(.38,-1.85,1.12),(.26,.2,.93),46) if k=='frente' else ((-.15,-1.95,1.18),(-.05,-1.8,1.16),(.27,.2,.93),46)
    d=np.array((-1,0,0)); ca=E.camera(np.array(a)+d,np.array(la)+d,l); ca.data.clip_start=.02; E.sigue(ca,tr,np.array(a)+d,np.array(b)+d,E.N)
def aereo(k,ref,sin):
    E.dia(35,20,1.0); E.circuito(); c=E.gt(); c.location=(1.5,-2,0); m=E.mascota(); m.scale=(.92,)*3; m.location=(1.25,-4.75,0)
    if k=='cenital': E.actuar(m,E.TS,E.N,4,ref); cam((3.2,-9.4,7.6),(2.7,-8.9,6.6),(1.6,-3.0,.4),(1.55,-3.3,.5),34,m=.012)
    else:
        E.MUDO=E.MUDO or E.TS>164; E.actuar(m,E.TS,E.N,4,None); m.location=(-1.5,-4.2,0)       # se aleja andando por la recta
        for fr in range(E.N+1):
            t=E.TS+fr/24; d=max(0,t-165)*.85; m.location=(-1.6-.06*d,-4.0-d,0); m.keyframe_insert('location',frame=fr)
            if t>165:
                w=2*math.pi*.92*(t-165)
                for s_,q in(('L',0),('R',math.pi)):
                    i=bpy.data.objects.get('IK_espinilla'+s_); 
                    if i: b=np.array(E.BN['espinilla'+s_][1]); i.location=(b[0],b[1]-.30*math.sin(w+q),b[2]+.13*max(0,math.cos(w+q))); i.keyframe_insert('location',frame=fr)
        zt=min(1,max(0,(E.TS-150)/20)); cam((5.5,8.5,9.5+zt),(5.3,8.0,9.9+zt),(-1.2,-9,0),(-1.3,-10,0),26,m=.012)
    if sin: sin_mascota()
def boxes(k,ref):
    E.dia(-60,16,.9); E.circuito(); c=E.gt(); c.location=(2.2,-3.0,0); c.rotation_euler=(0,0,.55); m=E.mascota(); m.scale=(.92,)*3; m.location=(.35,-5.4,0); m.rotation_euler=(0,0,-.05); E.actuar(m,E.TS,E.N,2,ref); E.area((-1.6,-8,2.4),(.35,-5.4,1.4),1.5,60,(1,.93,.85))
    if k.startswith('box'):
        te=E.pbr('box_profile_metal_sheet',.4,(.8,.8,.75),True,.6,.8); ro=E.mat('Viga roja',(.45,.03,.02),.45,.2); E.plane('Techo',14,16,te,(6.2,0,3.9),(math.pi,0,0)); E.plane('Muro',16,4,te,(12,0,2),(math.pi/2,0,-math.pi/2))
        for y in np.arange(-7.5,8,2.5): E.tube('v',[(-.8,y,3.75),(12,y,3.75)],.06,ro); E.tube('v',[(-.8,y,3.35),(12,y,3.35)],.045,ro); [E.tube('v',[(x,y,3.35),(x+.6,y,3.75),(x+1.2,y,3.35)],.03,ro) for x in np.arange(-.8,11,1.2)]
        for y in(-7.5,7.5): E.box('col',(.18,.18,3.9),(-.6,y,1.95),ro)
    cam(*{'medio':((.0,-7.4,1.30),(.12,-7.1,1.34),(.42,-5.3,1.34),(.40,-5.3,1.36),36),'medio2':((.95,-7.3,1.22),(.75,-7.1,1.28),(.42,-5.3,1.33),(.38,-5.3,1.36),36),'box':((-.55,-7.7,.95),(-.30,-7.5,1.0),(.55,-5.3,1.24),(.50,-5.3,1.26),31),'box2':((-.9,-9.3,.9),(-.5,-9.0,.95),(1.0,-4.8,1.1),(1.0,-4.8,1.1),33)}[k],2.6,(.35,-5.6,1.4),.03 if k=='medio2' else -.02,.008)
NO={'recta':((-2.6,14,1.15),(-2.2,12.5,1.15),(.8,-40,1.4),27,14,0,(1.5,18.5)),'lejos':((-9,-6,1.3),(-9,-6,1.3),(1.5,-26,1.0),28,34,0,(1.5,-16)),'lejos2':((-9,4,1.0),(-9,3,1.0),(2,-30,1.2),24,30,0,(1.5,-24)),'lado':((-5.2,2.6,.75),(-5.0,2.0,.72),(1.5,0,.75),36,40,1,(1.5,0)),'lado2':((-6.2,-1.8,.8),(-6.0,-1.2,.8),(1.5,-.5,.75),36,40,1,(1.5,0)),'paso':((-3.6,-9,.7),(-3.6,-9,.7),(1.5,0,.7),28,46,2,(1.5,6)),'faros':((-1.4,-8.0,.55),(-1.0,-7.4,.55),(1.5,0,.6),34,36,1,(1.5,0)),'faros2':((-4.2,-10.5,.7),(-3.8,-10,.7),(1.5,0,.8),34,36,1,(1.5,0)),'trasera':((2.6,5.4,.85),(2.2,4.8,.82),(1.4,0,.85),40,30,1,(1.5,0)),'atras':((1.5,16,1.1),(1.5,18,1.2),(1.5,-10,.9),36,34,1,(1.5,0)),'atras2':((1.2,9,1.6),(1.2,10,1.6),(1.5,-6,.8),36,34,1,(1.5,0)),'atras3':((4.2,8.5,.9),(3.8,7.8,.9),(1.0,-4,1.0),32,30,1,(1.5,0))}
def noche(k):
    a,b,la,l,v,sg,p0=NO[k]; E.FOCO=60; E.cielo(math.radians(-100 if 'faros' not in k else 80),.05); E.circuito(); c=E.gt(); tr=E.suspension(c,E.N,speed=v,amp=1.2,accel=lambda t:5*math.sin(t*3)); g=bpy.data.objects.new('Base',None); bpy.context.scene.collection.objects.link(g); g.location=(p0[0],p0[1],0); c.parent=g; ch=next(o for o in c.children if o.name.startswith('Chasis'))
    def spot(loc,look,p,ang,col,par=None):
        q=bpy.data.lights.new('Spot','SPOT'); q.energy=p; q.spot_size=ang; q.spot_blend=.5; q.shadow_soft_size=.12; q.color=col; o=bpy.data.objects.new('Spot',q); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.parent=par
    for s in(-1,1): spot((s*.66,-2.30,.62),(s*.9,-30,-.1),6000,.62,(.86,.93,1),ch); E.box('Halo',(.20,.02,.12),(s*.66,-2.24,.64),E.mat('Faro%d'%s,(1,1,1),.3,emit=(.9,.95,1),power=60),parent=ch)
    spot((-6.8,9,5.5),(0,1.4,.6),7000,.8,(.35,.55,1),c); spot((6.2,7,4),(.1,1.5,.7),2500,.6,(1,.55,.3),c)
    if k in('trasera','atras2','atras3','faros'): E.fog((60,300,14),(0,-80,6.9),.010,color=(.9,.95,1),g=.45)
    ca=E.camera(a,la,l)
    if sg==1: E.sigue(ca,tr,a,b,E.N)
    elif sg==2:
        for fr in range(E.N+1): ca.rotation_euler=(Vector((1.5,p0[1]-tr[fr][3],.7))-ca.location).to_track_quat('-Z','Y').to_euler(); ca.keyframe_insert('rotation_euler',frame=fr)
    else: bpy.data.objects.remove(ca); cam(a,b,la,la,l)
    E.rapido()
def cartel():
    E.dia(100,8,.35); E.circuito(); w=E.mat('Chapa',(.7,.7,.66),.6); r=E.mat('Rojo',(.5,.02,.02),.5); n=E.mat('Tinta',(.02,.02,.02),.6); E.box('Panel',(2.2,.05,1.45),(-14,-6,1.75),w); E.box('Franja',(2.2,.052,.42),(-14,-6.002,2.26),r)
    for x in(-15.0,-13.0): E.box('Pata',(.09,.09,3.2),(x,-5.95,1.6),w)
    def tx(s,z,h,m): c=bpy.data.curves.new('Tx','FONT'); c.body=s; c.size=h; c.align_x='CENTER'; c.extrude=.004; o=bpy.data.objects.new('Tx',c); c.materials.append(m); bpy.context.scene.collection.objects.link(o); o.location=(-14,-6.035,z); o.rotation_euler=(math.pi/2,0,0)
    tx('ZONA RESTRINGIDA',2.18,.21,w); tx('PROHIBIDO EL PASO',1.72,.19,n); tx('PRUEBAS EN CURSO',1.32,.19,n); E.area((-12,-11,3),(-14,-6,1.7),1.5,260,(1,.75,.6)); cam((-13.2,-11.4,1.2),(-13.4,-10.8,1.25),(-14,-6,1.6),(-14,-6,1.6),38)
def lona_fuera(k):
    luz=E.patio; E.patio(True,3,24.0); bpy.data.objects.remove(bpy.context.scene.camera); sin_mascota(); a=math.radians(62); c=E.gt(); c.location=(.15,1.9,0); c.rotation_euler=(0,0,a); lo=next(o for o in bpy.data.objects if o.name.startswith('Lona')); V=np.array([v.co for v in lo.data.vertices]); R=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]]); U=(V-[.15,1.9,0])@R; w=lambda *p:tuple(np.array(p)@R.T+[.15,1.9,0]); N=E.N
    y0,vel={'faro':(-2.7,1.7),'espejo':(-1.5,1.7),'aleron':(.8,1.8)}[k]
    def tira(f):
        fr=y0+vel*(f+2)/max(N,8)*1.3; d=np.clip((fr-U[:,1])/1.0,0,3); X=U.copy(); X[:,1]+=d*1.25; X[:,2]+=.55*np.sin(np.clip(d,0,1.6)/1.6*math.pi)+.05*np.sin(U[:,0]*9+f*.8)*np.clip(d,0,1)+np.clip(d-1,0,2)*.35; lo.data.vertices.foreach_set('co',(X@R.T+[.15,1.9,0]).ravel().astype(np.float32)); lo.data.update()
    GANCHOS.append(tira); p={'faro':((1.7,-3.4,1.15),(1.5,-3.3,1.1),(.6,-1.8,.70),42),'espejo':((2.5,-1.7,1.35),(2.4,-1.6,1.3),(.9,-.55,.95),46),'aleron':((1.75,2.9,1.50),(1.6,2.85,1.48),(.1,1.9,1.1),30)}[k]; cam(w(*p[0]),w(*p[1]),w(*p[2]),w(*p[2]),p[3],2.8,w(*p[2]))
# --- laboratorio de la torre de control
def persona(nm,x,y,g,sent=False,tono=(.45,.60,.72),pelo=0,brazo=0,k=1.0):
    import personaje as pj; sm,ell,cap=pj.sm,pj.ell,pj.cap; dz=-.42 if sent else 0; e=bpy.data.objects.new(nm,None); bpy.context.scene.collection.objects.link(e); e.location=(x,y,0); e.rotation_euler=(0,0,g); e.scale=(k,)*3; h=.022
    def bata(p):
        d=sm(ell(p,(0,0,1.28+dz),(.215,.135,.26)),ell(p,(0,.01,1.0+dz),(.19,.135,.30)),.08); d=sm(d,cap(p,(-.16,0,1.43+dz),(.16,0,1.43+dz),.075),.06)
        if not sent: d=sm(d,cap(p,(0,0,.98),(0,.01,.55),.17,.205),.06)
        for s in(-1,1): b=brazo if s>0 else brazo*.6; el=(s*.29,-.05-.12*b,1.13+dz+.05*b); m=(s*(.27-.10*b),-.16-.30*b,.94+dz+.22*b); d=sm(d,cap(p,(s*.20,0,1.42+dz),el,.085,.070),.06); d=sm(d,cap(p,el,m,.068,.056),.04)
        return d
    def piel(p):
        d=sm(ell(p,(0,-.02,1.665+dz),(.094,.116,.135)),cap(p,(0,.01,1.58+dz),(0,.01,1.45+dz),.062),.03); d=sm(d,ell(p,(0,-.135,1.650+dz),(.016,.022,.026)),.02)
        for s in(-1,1): b=brazo if s>0 else brazo*.6; d=np.minimum(d,ell(p,(s*(.265-.10*b),-.20-.31*b,.92+dz+.22*b),(.036,.062,.030)))
        return d
    def cab(p):
        d=ell(p,(0,.012,1.692+dz),(.108,.126,.126)); d=np.maximum(d,-(p[...,1]+.045+(p[...,2]-1.69-dz)*.60)*1.0)
        if pelo==1: d=sm(d,ell(p,(0,.145,1.72+dz),(.050,.055,.055)),.03)
        return d
    lo,hi=(-.45,-.62,.30),(.45,.32,1.90)
    for q,fn,mt in(('bata',bata,E.mat(nm+'b',tono,.8)),('piel',piel,E.mat(nm+'p',(.42,.25,.18),.5,Subsurface_Weight=.2)),('pelo',cab,E.mat(nm+'h',(.02,.015,.012),.55))): v,f=pj.sdf(fn,lo,hi,h); E.mesh(nm+q,v,f,[mt],parent=e)
    pt=E.mat(nm+'t',(.02,.025,.035),.8)
    for s in(-1,1): E.tube(nm+'pie',[(s*.09,0,.62),(s*.09,-.42,.60),(s*.09,-.44,.05)] if sent else [(s*.09,0,.75),(s*.09,.0,.06),(s*.09,-.10,.04)],.075,pt,parent=e)
    ph=x*3+y
    for fr in range(E.N+1): e.rotation_euler=(.018*math.sin(fr*.06+ph),.014*math.sin(fr*.045+ph),g+.05*math.sin(fr*.035+ph)); e.keyframe_insert('rotation_euler',frame=fr)
    return e
def piloto(x,y,g,bajo=True):
    e=persona('Piloto',x,y,g,True,(.03,.035,.045)); fuera('Pilotopelo','Pilotopiel'); import personaje as pj
    v,f=pj.sdf(lambda p: pj.sm(pj.ell(p,(0,0,1.33),(.135,.160,.150)),pj.cap(p,(0,-.10,1.25),(0,-.11,1.24),.075),.05),(-.25,-.3,1.1),(.25,.3,1.6),.012); E.mesh('Casco',v,f,[E.mat('CascoP',(.75,.45,.01),.18,coat=1)],parent=e)
    v,f=pj.sdf(lambda p: np.maximum(pj.ell(p,(0,-.006,1.335),(.139,.164,.150)),np.maximum(p[...,1]+.03,np.abs(p[...,2]-1.35)-.045)),(-.25,-.3,1.1),(.25,.3,1.6),.010); E.mesh('Visera',v,f,[E.mat('ViseraP',(.004,.006,.01),.04,.4,coat=1)],parent=e)
    q=E.mat('Asiento',(.012,.013,.016),.5); E.box('Resp',(.52,.12,.80),(0,.19,.95),q,parent=e,bevel=.05); E.box('Base',(.52,.55,.12),(0,-.05,.50),q,parent=e,bevel=.05); E.tube('Pie',[(0,0,0),(0,0,.45)],.05,q,parent=e); E.box('Reposa',(.25,.08,.16),(0,.17,1.44),q,parent=e,bevel=.03)
    if bajo: bpy.data.objects.remove(next(o for o in bpy.data.objects if o.name.startswith('Reposa'))); rs=next(o for o in bpy.data.objects if o.name.startswith('Resp')); rs.scale.z=.72; rs.location.z=.84
    for s in(-1,1): E.box('Br',(.07,.42,.05),(s*.30,-.08,.72),q,parent=e,bevel=.02)
    for i in range(4): E.tube('Cable',[(.12-.08*i,.10,1.42-.04*i),(.25+.05*i,.30,1.30),(.42+.06*i,.45,.80),(.6,.7,.02)],.006,E.mat('Cb%d'%i,(.02,.02,.02) if i%2 else (.4,.02,.02),.4),parent=e)
    return e
def pantalla(x,y,z,g,k=1.0,dibujo=0):
    e=bpy.data.objects.new('Mon',None); bpy.context.scene.collection.objects.link(e); e.location=(x,y,z); e.rotation_euler=(0,0,g); e.scale=(k,)*3; n=E.mat('Marco',(.008,.009,.011),.35); E.box('Caja',(.60,.035,.38),(0,0,.32),n,parent=e); E.box('Pie',(.06,.05,.18),(0,.03,.08),n,parent=e); E.box('Peana',(.24,.18,.015),(0,.03,.0),n,parent=e); E.box('Luz',(.56,.004,.34),(0,-.019,.32),E.mat('Scr',(.0,.0,.0),.25,emit=(.01,.05,.12),power=1.0),parent=e,bevel=0); li=E.mat('Trazo',(0,0,0),.5,emit=(.15,.75,1),power=2.2)
    if dibujo==0:
        he=[]
        for s in(0,math.pi): he.append(E.tube('ADN',[(-.24+.48*i/60,-.026,.32+.085*math.sin(i*.21+s)) for i in range(61)],.0035,li,parent=e))
        for i in range(3,60,5): he.append(E.tube('ADNb',[(-.24+.48*i/60,-.026,.32+.085*math.sin(i*.21)),(-.24+.48*i/60,-.026,.32-.085*math.sin(i*.21))],.0018,li,parent=e))
    else: [E.tube('Onda',[(-.25+.5*i/90,-.026,.42-.09*q+.028*math.sin(i*(.3+.13*q))*math.exp(-((i%30)-12)**2/40)) for i in range(91)],.002,li,parent=e) for q in range(3)]
    return e
def labo(k):
    E.cielo(math.radians(-150),.02); sue=E.pbr('hangar_concrete_floor',.4,(.35,.45,.55),rough_mul=.6); E.plane('Suelo',16,12,sue); osc=E.mat('Muro',(.03,.045,.06),.8); E.plane('Techo',16,12,osc,(0,0,3.0),(math.pi,0,0)); E.plane('Tras',16,3,osc,(0,-6,1.5),(math.pi/2,0,math.pi)); E.plane('Izq',12,3,osc,(-8,0,1.5),(math.pi/2,0,math.pi/2)); E.plane('Der',12,3,osc,(8,0,1.5),(math.pi/2,0,-math.pi/2))
    # ventanal a contraluz: cielo turquesa y horizonte desenfocado
    cl=E.mat('Cielo',(0,0,0),1,emit=(.34,.80,.95),power=1.9); E.plane('Cielo',40,9,cl,(0,9,4.9),(math.pi/2,0,0)); E.plane('Campo',40,2.0,E.mat('Campo',(0,0,0),1,emit=(.30,.42,.36),power=1.2),(0,8.95,.2),(math.pi/2,0,0)); E.plane('Arboles',40,.35,E.mat('Arb',(0,0,0),1,emit=(.05,.10,.09),power=1),(0,8.9,1.15),(math.pi/2,0,0))
    fr_=E.mat('Perfil',(.10,.16,.20),.5,.4); E.box('Alf',(16,.25,.85),(0,3,.42),osc)
    for x in np.arange(-7.5,8,2.5): E.box('Montante',(.16,.2,3),(x,3,1.5),fr_)
    for x in(-3.75,3.75): E.box('Diagonal',(.20,.18,3.9),(x,2.8,1.5),fr_,rot=(0,.85 if x<0 else -.85,0))
    E.box('Diag2',(.20,.18,3.6),(1.2,2.8,1.6),fr_,rot=(0,.95,0)); mesa=E.mat('Mesa',(.05,.06,.07),.4)
    for x,y,g in((-2.6,1.9,0),(0,1.9,0),(2.6,1.9,0)): E.box('Tablero',(1.9,.75,.04),(x,y,.74),mesa); [E.box('Pata',(.05,.6,.72),(x+s*.9,y,.36),mesa) for s in(-1,1)]; pantalla(x-.4,y+.05,.77,.15,1,0); pantalla(x+.42,y+.08,.77,-.2,1,1); E.box('Teclado',(.42,.15,.025),(x-.35,y-.24,.775),osc)
    E.area((0,2.6,2.2),(0,-1,1),3.2,70,(.45,.85,1)); P=persona
    B,G,V=(.55,.68,.78),(.30,.45,.60),(.62,.72,.80); m=2.0
    if k=='ancho': P('A',-1.0,.9,2.9,pelo=1,brazo=.8); piloto(.1,.4,math.pi); P('B',1.7,1.0,3.4,tono=G,brazo=.6); cam((-.9,-4.2,1.35),(-.5,-4.0,1.38),(.2,1,1.25),(.3,1,1.25),30)
    elif k=='ancho2': P('A',-2.2,1.0,3.3,brazo=.4); P('B',1.2,1.1,2.8,pelo=1,brazo=.6); P('C',1.95,1.0,3.5,tono=G); piloto(-.6,.2,math.pi); cam((.9,-4.4,1.5),(.5,-4.2,1.5),(0,1,1.25),(0,1,1.25),30)
    elif k in('trio','trio2'):
        P('A',-.62,.95,3.3,tono=B,brazo=.7); P('B',.05,.75,2.95,tono=G,pelo=1,brazo=.5); P('C',1.15,1.05,2.4,tono=V,brazo=.8); s=1 if k=='trio' else -1; cam((.5*s,-2.3,1.45),(.25*s,-2.2,1.47),(.15,1,1.38),(.15,1,1.38),35,m,(.05,.7,1.4))
    elif k in('silla','silla2'): s=1 if k=='silla' else -1; piloto(-.35*s,-.2,math.pi); P('B',.55*s,.25,math.pi+.5*s,tono=B,brazo=.9); cam((0,-2.4,1.25),(.08*s,-2.2,1.25),(.08*s,0,1.22),(.08*s,0,1.22),36,m,(-.3*s,-.2,1.3))
    elif k=='nuca': piloto(.25,-.6,math.pi); P('A',-.9,1.4,3.3); P('B',-.3,1.6,3.0,tono=G); cam((.55,-2.0,1.32),(.45,-1.9,1.32),(.05,0,1.30),(.05,0,1.30),42,1.6,(.25,-.7,1.3))
    elif k=='cable': piloto(0,-.4,math.pi+.6); P('B',.75,-.2,math.pi/2+math.pi+.2,tono=B,brazo=1); cam((.35,-1.75,1.42),(.28,-1.7,1.42),(.10,-.4,1.30),(.10,-.4,1.30),50,1.8,(.1,-.5,1.3))
    elif k in('perfil','perfil2'):
        l=k=='perfil2'; piloto(0,-.3,math.pi/2+.25); P('B',-.95 if l else .75,.55 if l else .4,math.pi+(-.8 if l else .9),tono=B,brazo=.9); E.area((.8,-1.6,1.8),(0,-.3,1.3),.6,10,(.8,.9,1)); d=1.9 if l else 1.15; cam((.25,-.3-d,1.36),(.15,-.3-d+.08,1.36),(.02,-.3,1.31 if not l else 1.18),(.02,-.3,1.31 if not l else 1.18),45,1.6,(0,-.45,1.33))
    elif k=='monitor': pantalla(.0,.35,.9,.35,2.0); cam((-.35,-1.15,1.42),(-.2,-1.1,1.46),(.02,.35,1.52),(.02,.35,1.52),38,2,(0,.3,1.5))
    elif k=='teclado':
        P('B',-.55,1.05,3.0,tono=V,brazo=1); t=E.mat('Tecla',(.03,.032,.036),.4); [E.box('T',(.026,.024,.012),(-.56+i*.031,1.60+j*.030,.795),t,bevel=.003) for i in range(14) for j in range(5)]; cam((.35,1.05,1.12),(.22,1.0,1.10),(-.42,1.62,.82),(-.42,1.62,.84),36,2,(-.4,1.55,.8))
    elif k=='aparato':
        pantalla(-.35,.5,1.15,.1,1.5,1); a=E.mat('Apar',(.16,.19,.20),.5); E.box('Osc',(.55,.40,.34),(-.3,.45,.95),a); E.box('OscP',(.24,.01,.20),(-.40,.245,.97),E.mat('OscP',(0,0,0),.2,emit=(.02,.35,.30),power=1)); [E.tube('Bot',[(-.18+.07*i,.25,.90+.07*j),(-.18+.07*i,.225,.90+.07*j)],.018,osc) for i in range(3) for j in range(3)]; E.box('Carro',(.8,.5,.04),(-.3,.45,.76),mesa); [E.tube('pt',[(-.3+s*.37,.25,.0),(-.3+s*.37,.25,.76)],.015,fr_) for s in(-1,1)]; P('B',.62,.30,math.pi/2+.1-math.pi,tono=B,brazo=1); cam((.05,-1.7,1.15),(-.02,-1.6,1.15),(-.1,.4,1.05),(-.1,.4,1.05),34,2.4,(-.2,.3,1))
    elif k=='guante':
        g=E.mat('Guante',(.015,.017,.022),.45); import personaje as pj
        v,f=pj.sdf(lambda p: np.minimum.reduce([pj.sm(pj.ell(p,(0,0,0),(.050,.060,.022)),pj.cap(p,(0,.05,.0),(.05,.36,.02),.034,.050),.03)]+[pj.sm(pj.cap(p,(-.036+.024*i,-.045,.004),(-.040+.026*i,-.095,.004),.0115),pj.cap(p,(-.040+.026*i,-.095,.004),(-.041+.027*i,-.125,-.022),.010),.008) for i in range(4)]),(-.15,-.2,-.09),(.15,.45,.12),.006); o=E.mesh('Mano',v,f,[g]); o.location=(0,0,1.05); o.rotation_euler=(-.1,0,.9); E.area((-.5,-.7,1.9),(0,.05,1.05),.35,16,(.6,.88,1)); E.lathe('Brazo',[(-.4,.0),(-.39,.06),(.39,.06),(.4,0)],E.mat('Cromo',(.5,.55,.6),.12,1)).location=(0,-.02,.965)
        for fr in range(E.N+1): o.rotation_euler=(-.1+.10*math.sin(fr*.25),.05*math.sin(fr*.2),.9); o.keyframe_insert('rotation_euler',frame=fr)
        P('A',-.9,1.5,3.2); cam((.30,-.75,1.22),(.24,-.72,1.20),(.0,.05,1.03),(.0,.05,1.03),42,1.8,(0,0,1.06))
    elif k=='balcon':
        pass
    elif k=='ventana': P('A',.35,1.2,2.6,tono=(.14,.24,.40),brazo=.3); cam((-.5,-.6,1.25),(-.4,-.5,1.28),(.25,1.2,1.42),(.25,1.2,1.42),36,2,(.35,1.1,1.5))
    elif k in('cara','cara2'): s=1 if k=='cara' else -1; P('A',0,.3,s*(math.pi/2-.35)+math.pi*(s<0)*0,tono=V,pelo=int(s>0),brazo=.7); P('C',1.0*s,1.3,3.2,tono=G); E.area((-.6*s,-1.2,1.9),(0,.2,1.6),.6,9,(.8,.92,1)); cam((.1*s,-1.1,1.60),(.05*s,-1.0,1.60),(.0,.3,1.60),(.0,.3,1.60),42,1.8,(0,.2,1.65))
def balcon(): luz_dia(35); E.circuito(); fr_=E.mat('Bar',(.75,.75,.72),.4,.2); E.box('Piso',(8,3,.2),(-14,-6,5.9),fr_); [E.tube('b',[(-18,-7.3,6.0+z),(-10,-7.3,6.0+z)],.025,fr_) for z in(.55,1.05)]; [E.tube('b',[(-18+i*.14,-7.3,6),(-18+i*.14,-7.3,7.05)],.010,fr_) for i in range(58)]; e=persona('A',-14,-6.5,.25,brazo=.1); e.location.z=6.0; E.box('Col',(.3,.3,4),(-15.2,-6.4,7.5),fr_); cam((-13.6,-4.0,6.6),(-13.7,-4.2,6.65),(-14,-6.6,7.35),(-14,-6.6,7.4),34)
def vista(): luz_dia(-150); E.circuito(); n=E.mat('Neg',(.004,.005,.007),.7); c=(-6,-28,5.2); cam(c,(-5.8,-27.8,5.2),(22,-48,3.5),(22,-49,3.5),40,2.2,(20,-45,4)); d=Vector((22,-48,3.5))-Vector(c); d.normalize(); s=d.cross(Vector((0,0,1))); [setattr(E.box('Mont',(.10,.10,3),tuple(Vector(c)+d*1.3+s*x),n),'rotation_euler',(0,0,math.atan2(d.y,d.x))) for x in(-.18,)]; import personaje as pj; v,f=pj.sdf(lambda p: pj.sm(pj.ell(p,(0,0,0),(.10,.11,.13)),pj.ell(p,(0,0,-.42),(.28,.16,.26)),.08),(-.4,-.3,-.75),(.4,.3,.2),.02); E.mesh('Nuca',v,f,[n]).location=tuple(Vector(c)+d*1.1+s*.42+Vector((0,0,-.05)))
def ojo():
    real=E.camino; E.camino=lambda *a_,**k_: None; E.patio(True,1,None); E.camino=real; m=next(o for o in bpy.data.objects if o.name.startswith('Esqueleto')); m.animation_data_clear(); 
    for b in m.pose.bones: b.rotation_quaternion=(1,0,0,0); b.rotation_euler=(0,0,0); b.location=(0,0,0)
    for fr in range(E.N+1): E.cara(abrir=0,o=0,serio=.4,fr=fr); E.cara(parpadeo=max(0,1-fr/4) if E.TS<100 else 0,fr=fr); E.mirar(.25*math.sin(fr*.12),.05,1.0+.25*math.exp(-fr/6),fr)
    z=.92*E.HO[2]; cam((-.36,-2.75,z+.02),(-.34,-2.70,z+.02),(-.215,-1.98,z-.005),(-.215,-1.98,z-.005),135,2.8,(-.215,-2.0,z),0,.001)
def monta_escena(p):
    e,ref,sin=p['e'],p['a']/24,p.get('sin'); f,_,k=e.partition('_')
    if e in P_: patio_(e,ref,sin); return .2
    if e=='negro': E.cielo(0,0); E.camera((0,0,0),(0,1,0)); return 0
    if e=='torre': luz_dia(-150); E.circuito(); a,b,la,lb,l=Q[e]; cam(a,b,la,lb,l); return 0
    if e=='recta': E.dia(-40,12,.8); E.circuito(); a,b,la,lb,l=Q[e]; cam(a,b,la,lb,l); return 0
    if e=='pista': E.apertura(); return -.1
    if e in('puerta','puerta2'): puerta(e=='puerta2'); return .3
    if f=='d': negro_garaje(*D[k]); return .8
    if f=='l': (balcon if k=='balcon' else vista if k=='vista' else lambda: labo(k))(); return {'balcon':0,'vista':-.1}.get(k,.1)
    if f=='t': lona_fuera(k); return .2
    if f=='e': estatico(k); return 0
    if f=='m': movil(k); return 0
    if f=='c': coche_canta(k); return .3 if k!='lado' else 0
    if f=='o': aereo(k,ref,sin); return .1
    if f=='b': boxes(k,ref); return -.2
    if f=='n': noche(k); return .55
    if e=='cartel': cartel(); return -.9
    if e=='ojo': ojo(); return .3
    raise SystemExit('sin escena '+e)
def toma(i,w,spp,solo=None,dest=None):
    p=next(q for q in tabla() if q['id']==i); d=dest or DIR; fs=[f for f in(range(p['n']) if solo is None else [solo]) if not os.path.exists(f'{d}/{i:03d}_{f:04d}.png')]
    if not fs: return
    cargar(); s=E.reset(); s.render.fps=24; E.N,E.TS,E.VAR=p['n'],p['ts'],i%4; E.MUDO=bool(p.get('sin')); E.REF=None; ex=monta_escena(p); s.cycles.volume_max_steps=48; es=[o for o in bpy.data.objects if o.name.startswith('Esqueleto') and not o.hide_render]; F_=E.fisica.Fisica(es[0],S+'/mascota.npz',E.N,E.VIENTO) if es and p['e']!='ojo' else None
    for f in fs:
        s.frame_set(f); F_ and F_.aplica(f); [g(f) for g in GANCHOS]; t=f'{d}/{i:03d}_{f:04d}.tmp.png'; E.render(t,w,w*9//16,spp,ex); os.replace(t,t.replace('.tmp',''))
def letrero(txt,y,h,ancho=1.25,sub=None):
    from PIL import Image,ImageDraw,ImageFont; f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-BoldItalic.otf',h); w=int(ImageDraw.Draw(Image.new('L',(1,1))).textlength(txt,font=f))+20; t=Image.new('L',(w,int(h*1.3))); ImageDraw.Draw(t).text((8,0),txt,font=f,fill=255); t=t.resize((int(w*ancho),int(h*1.12))); im=Image.new('L',(1280,720)); im.paste(t,((1280-t.width)//2,y))
    if sub: g=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-BoldItalic.otf',24); d=ImageDraw.Draw(im); d.text(((1280-d.textlength(sub,font=g))/2,y+int(h*1.25)),sub,font=g,fill=255)
    return np.asarray(im).astype(np.float32)[...,None]/255
def ganancias(R):
    """Brillo de cada fotograma del original respecto a la parte estable de su plano: reproduce quemados y fogonazos."""
    V=np.load(S+'/o/V.npy',mmap_mode='r'); L=np.array([V[i:i+200].astype(np.float32).mean((1,2,3)) for i in range(0,len(V),200)],dtype=object); L=np.concatenate(list(L)).astype(float); G=np.ones(len(L)+9)
    for p in R:
        a,b,n=p['a'],p['b'],p['n']; base=np.median(L[a+5:b-5]) if n>=16 else np.median(L[a:b]); top=1.95 if base>25 else 1.6
        if base<4: continue
        for r in list(range(a,min(b,a+6)))+list(range(max(a,b-6),b)): g=L[r]/base; G[r]=np.clip(g,.45,top) if abs(g-1)>.05 else 1
    return G
DOBLE={781,1167,1267,2246,2282,3757}                # fotogramas con la pelicula saltada en el original
def tono(e):
    """Equilibrio por escena: exteriores de dia hacia el azul verdoso del original y luces contenidas."""
    f=e.split('_')[0]
    if e in('l_balcon','l_vista'): return (.42,.62,.76)
    if e in('torre','recta','pista'): return (.62,.82,.92)
    if f in('e','m','b'): return (.66,.86,.98)
    if f in('c','o'): return (.78,.94,1.02)
    if f=='t': return (.42,.56,.62)
    if f=='d': return (.62,.78,.86)
    if f=='l': return (.72,1.0,1.04)
    if e in P_: return (.80,.95,1.05)
    return (1,1,1)
TOPE={'t':1.35,'p':1.6}
def monta(cancion,salida,fin=FIN,ini=0):       # sin cancion: tramo mudo para unir despues
    from PIL import Image; from concurrent.futures import ThreadPoolExecutor; from scipy.ndimage import uniform_filter1d; from color import grade
    R=tabla(); G=ganancias(R); de={}; falta=[]; TON={p['id']:tono(p['e']) for p in R}
    for p in R:
        for k in range(p['n']): de[p['a']+k]=(p,k)
    ti1=letrero('RUBAS EL MEJOR',338,40); ti2=letrero('DAYTONA',300,118); ti3=letrero('DAYTONA',36,150,1.45); ti4=letrero('RUBAS EL MEJOR',640,34)
    def lee(i,k):
        f=f'{DIR}/{i:03d}_{k:04d}.png'; q=k
        while not os.path.exists(f) and q>0: q-=1; f=f'{DIR}/{i:03d}_{q:04d}.png'
        if not os.path.exists(f): falta.append((i,k)); return np.zeros((720,1280,3),np.float32)
        if q!=k: falta.append((i,k))
        return np.asarray(Image.fromarray(grade(np.asarray(Image.open(f).convert('RGB')),i*1000+k,TON[i])).resize((1280,720),Image.LANCZOS)).astype(np.float32)
    def hace(r):
        p,k=de[r]; im=lee(p['id'],k) if p['e']!='negro' else np.zeros((720,1280,3),np.float32)
        if p['e']=='e_lado': im=im[::-1]
        if r==1010: im=.5*im+.5*lee(48,max(0,de[1009][1]))
        if r==2869: im=lee(151,8)
        if p['id']==20 and k<3: im=uniform_filter1d(im,[420,300,120][k],axis=1)          # barrido
        if r==1680: im=.45*im+.55*np.maximum(im,np.roll(im,60,0))
        g=G[r]
        if r in DOBLE: q=im.copy(); q[375:]=np.clip(.5*im[375:]+.5*im[:345]+38,0,255); im=q; g=max(1,min(g,1.35))
        g=min(g,TOPE.get(p['e'][0],1.95))
        if g!=1: x=(im/255)**2.2*g**1.9; im=255*np.where(x>.7,.7+.3*np.tanh((x-.7)/.3),x)**(1/2.2)
        t=None
        if p['id']==2: t=ti1
        elif p['id']==3: t=ti2
        elif p['id'] in(214,215): t=np.maximum(ti3,ti4)
        if t is not None: im=im*(1-.28*(p['id']==3)); im=im*(1-t)+255*t
        n=r-DESF; im=im*min(1,(FIN-n)/30); return np.clip(im,0,255).astype(np.uint8).tobytes()
    ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-',*(['-ss',str(ini/24),'-i',cancion,'-t',str((fin-ini)/24)] if cancion!='-' else []),'-c:v','libx264','-crf','20','-maxrate','7M','-bufsize','14M','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',salida],stdin=subprocess.PIPE)
    with ThreadPoolExecutor(4) as ex:
        for s in range(DESF+ini,DESF+fin,48): [ff.stdin.write(b) for b in ex.map(hace,range(s,min(s+48,DESF+fin)))]
    ff.stdin.close(); ff.wait(); print('montado; fotogramas sustituidos o ausentes:',len(falta),sorted({i for i,_ in falta})[:40])
if __name__=='__main__':
    m=sys.argv[1]; a=sys.argv[2:]
    if m=='lista':
        R=tabla(); os.makedirs(DIR,exist_ok=True)
        if a and a[0]=='ver': print(len(R),'planos;',sum(p['canta'] for p in R),'con la mascota;',sum(p['n'] for p in R),'fotogramas;',len({p['e'] for p in R}),'escenas'); print('sin mascota por letra:',[(p['id'],p['e'],round(p['ts'],1)) for p in R if p.get('sin')])
        else: [print(p['id'],a[0],a[1]) for p in R if p['e']!='negro']
    if m=='toma': toma(int(a[0]),int(a[1]),int(a[2]),int(a[3]) if len(a)>3 else None,a[4] if len(a)>4 else None)
    if m=='monta': monta(a[0],a[1],int(a[2]) if len(a)>2 else FIN,int(a[3]) if len(a)>3 else 0)
