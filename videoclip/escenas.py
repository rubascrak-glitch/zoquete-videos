"""Escenas del videoclip.  uso: escenas.py <patio|pista|noche|lateral> <salida> <ini> <fin> <ancho> <spp>"""
import sys; from lib import *
import coche,fisica,movimiento; from personaje import pose,mano,cara,BN,mirar,dedos,MANOS,pose_m,HO
S=os.path.dirname(A); SOL=-.6274
def cielo(az_sol, k=1.0):              # gira el cielo para que el sol quede en az_sol
    world(S+'/cielo.exr', rot=SOL-az_sol, strength=k)
def ruido(name,c1,c2,scale,rough=.9):   # material de ruido procedural
    m=mat(name,c1,rough); N=m.node_tree.nodes; L=m.node_tree.links; b=next(n for n in N if n.type=='BSDF_PRINCIPLED'); t=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=9
    x=N.new('ShaderNodeMix'); x.data_type='RGBA'; x.inputs[6].default_value=(*c1,1); x.inputs[7].default_value=(*c2,1); r=N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.35; r.inputs['From Max'].default_value=.65
    L.new(t.outputs['Object'],n.inputs['Vector']); L.new(n.outputs[0],r.inputs['Value']); L.new(r.outputs[0],x.inputs[0]); L.new(x.outputs[2],b.inputs['Base Color']); return m

VIENTO=0; GIRO=None; MUDO=False; REF=None; VAR=0
VOZ=np.load(S+'/voz.npz'); BPM=129.2; T0=.209
def mascota():
    with bpy.data.libraries.load(S+'/mascota.blend') as (a,b): b.objects=a.objects
    for o in b.objects: bpy.context.scene.collection.objects.link(o)
    return next(o for o in b.objects if o.name.startswith('Esqueleto'))
def ik(arm,hueso,punta,par=None):
    e=bpy.data.objects.new('IK_'+hueso,None); bpy.context.scene.collection.objects.link(e); e.location=punta; e.parent=par; c=arm.pose.bones[hueso].constraints.new('IK'); c.target=e; c.chain_count=2; return e
# gestos de rap: angulos de brazo, antebrazo y manos (derecha R / izquierda L)
G=[dict(bR=(-38,-8,20),aR=(-78,0,42),bL=(-12,20,0),aL=(-42,0,-22),mR='abierta',mL='relax'),dict(bR=(-20,-14,10),aR=(-50,0,30),bL=(-52,6,-14),aL=(-70,0,-34),mR='relax',mL='punta'),
   dict(bR=(-62,-20,10),aR=(-58,10,20),bL=(-26,14,-6),aL=(-84,0,-46),mR='punta',mL='puno'),dict(bR=(-34,-4,16),aR=(-96,0,50),bL=(-34,4,-16),aL=(-96,0,-50),mR='abierta',mL='abierta'),
   dict(bR=(-10,-22,0),aR=(-30,0,16),bL=(-66,14,-8),aL=(-52,-6,-18),mR='puno',mL='cuernos'),dict(bR=(-48,-34,0),aR=(-88,20,10),bL=(-48,34,0),aL=(-88,-20,-10),mR='abierta',mL='abierta')]
def boca(t,fr):
    if MUDO: cara(abrir=0,o=0,serio=.5,fr=fr); return
    i=np.clip(t*24,0,len(VOZ['abrir'])-1); a=float(np.interp(i,np.arange(len(VOZ['abrir'])),VOZ['abrir'])); o=float(np.interp(i,np.arange(len(VOZ['o'])),VOZ['o'])); cara(abrir=min(1,.06+.95*a),o=.75*o*a,serio=.45*(1-a),fr=fr); q=(t*.31)%1; cara(parpadeo=max(0,1-abs(q-.5)/.018) if abs(q-.5)<.018 else 0,fr=fr)
def ojos(t,fr,semilla=0,centro=(0,0)):
    """Miradas con sacadas rapidas, micro-movimiento y pupila que late con el bombo."""
    f=lambda k: np.random.default_rng(int(k)*7+semilla*101).uniform(-1,1,2)*np.array((.75,.40))*(1 if int(k)%3 else .15)
    q=t*1.25; k=math.floor(q); u=min(1,(q-k)/.09); u=u*u*(3-2*u); v=f(k-1)*(1-u)+f(k)*u+np.array(centro); b=((t-T0)*BPM/60)%1; mirar(v[0]+.02*math.sin(t*19),v[1]+.02*math.sin(t*23),1+.16*math.exp(-b*4),fr)
MOCAP={}
def actuar(arm,t0,n,semilla=0,ref=None):
    """Interpretacion: rebote al pulso, traslado de peso, torsion contraria, cabeceo con retardo y gestos con inercia (muelle)."""
    for s_ in 'LR': ik(arm,'espinilla'+s_,BN['espinilla'+s_][1],arm); arm.data.bones['pie'+s_].use_inherit_rotation=False
    keys=('bR','aR','bL','aL'); st={k:np.array(G[semilla%6][k],float) for k in keys}; ve={k:np.zeros(3) for k in keys}; sub=8; dt=1/24/sub; H={s_:np.array([*MANOS[G[semilla%6]['m'+s_]][0],*MANOS[G[semilla%6]['m'+s_]][1:]],float) for s_ in 'LR'}; HV={s_:np.zeros(6) for s_ in 'LR'}; wd=2*math.pi*np.array((4.2,3.8,3.5,3.2,3.5,3.6))
    rn=np.random.default_rng(semilla); fz=rn.uniform(0,6.28,6)
    MC=movimiento.retarget(movimiento.carga(S),ref,n,BN,HO) if ref else None
    for fr in range(-24,n+1):
        for u in range(sub):
            t=t0+(fr+u/sub)/24; b=(t-T0+.10)*BPM/60; g=G[(int(b//2)+semilla)%6]; hit=math.exp(-(b%1)*3.2)
            for k in keys:
                tg=np.array(g[k],float)+np.array((-9*hit if k[0]=='a' else -4*hit,0,0)); w=2*math.pi*2.3; ve[k]+=(w*w*(tg-st[k])-2*.62*w*ve[k])*dt; st[k]+=ve[k]*dt
            for s_ in 'LR': tg=np.array([*MANOS[g['m'+s_]][0],*MANOS[g['m'+s_]][1:]],float); HV[s_]+=(wd*wd*(tg-H[s_])-2*.7*wd*HV[s_])*dt; H[s_]+=HV[s_]*dt
        if fr<0: continue
        t=t0+fr/24; b=(t-T0)*BPM/60; p1=2*math.pi*b; dn=.5+.5*math.cos(p1); sw=math.sin(p1/4+semilla); nz=lambda i,f: math.sin(t*f+fz[i])
        g=G[(int((b+.2)//2)+semilla)%6]
        P={'pos':(.028*sw,.006*nz(0,1.1),-.012-.030*dn),'cadera':(2+2.5*dn,3.2*sw,5*math.sin(p1/4+.5+semilla)),'columna':(3*dn-1,-2.6*sw,-3*math.sin(p1/4+.2+semilla)),'pecho':(3.5*math.cos(p1-.5)+1.0*nz(1,1.7),-2.2*sw,-6*math.sin(p1/4+.1+semilla)),
           'cuello':(3*math.cos(p1-.9),0,3*nz(2,.9)),'cabeza':(6.5*math.cos(p1-1.15)-2,3.5*math.sin(p1/4-.5)+2*nz(3,1.3),7*nz(4,.8)+4*sw),'clavR':(0,3*math.cos(p1-.4),0),'clavL':(0,-3*math.cos(p1-.4),0),
           'brazoR':st['bR'],'antebrazoR':st['aR'],'brazoL':st['bL'],'antebrazoL':st['aL'],'manoR':(-ve['aR'][0]*.05,0,12+4*nz(5,2.1)),'manoL':(-ve['aL'][0]*.05,0,-12)}
        if MC: Pm,Fm=MC[fr]; Pm['pos']=Pm['pos']+np.array(P['pos'])*np.array((.35,1,1)); pose_m(arm,Pm,fr); pose(arm,{k:P[k] for k in('clavL','clavR')},fr)
        else: pose(arm,P,fr)
        for s_ in 'LR': h=(Fm[s_].copy() if MC and Fm[s_] is not None else H[s_])+np.array([5*math.sin(t*5.1-i*.7+fz[1]+(s_=='L')) for i in range(4)]+[1.2*math.sin(t*2.3),5*math.sin(t*3.3+fz[2])]); pose(arm,dedos(s_,h[:4],h[4],h[5]),fr)
        boca(t,fr); ojos(t,fr,semilla)
def conductor(ch,t0,n):
    m=mascota(); k=.76; m.scale=(k,)*3; m.parent=ch; m.location=(.275,.26,.345-.90*k)
    for s,s_ in((1,'L'),(-1,'R')):
        e=ik(m,'antebrazo'+s_,(0,0,0),ch); e.location=(.275+s*.150,-.235,.765); pose(m,{'muslo'+s_:(-78,-s*8,0),'espinilla'+s_:(52,0,0),'pie'+s_:(-10,0,0),'brazo'+s_:(-50,0,0),'antebrazo'+s_:(-60,0,0),'mano'+s_:(-15,0,0)}); pose(m,mano(s_,'puno'))
    for fr in range(n+1):
        t=t0+fr/24; p1=2*math.pi*(t-T0)*BPM/60; pose(m,{'pecho':(4+2*math.cos(p1),0,2*math.sin(p1/4)),'cabeza':(4*math.cos(p1-.6)-3,3*math.sin(p1/4),(GIRO if GIRO else 26 if t%5>3.1 else 8)+4*math.sin(t))},fr); boca(t,fr); ojos(t,fr,5,(-.15,-.05))
    return m
def lineal(o):
    for l in o.animation_data.action.layers:
        for st in l.strips:
            for b in st.channelbags:
                for fc in b.fcurves:
                    for k in fc.keyframe_points: k.interpolation='LINEAR'
def camino(P,n,look,lens,f=None,foco=None,roll=0,mano_=.006,par=None):
    """Camara en mano: interpola entre dos posiciones con temblor organico."""
    a,b=map(np.array,P); la,lb=map(np.array,look); c=camera(a,la,lens,f,foco)
    for fr in range(n+1):
        u=fr/max(n,1); u=u*u*(3-2*u)*.5+u*.5; q=np.array((math.sin(fr*.19)+.5*math.sin(fr*.53),math.sin(fr*.23+1),math.sin(fr*.31+2)+.4*math.sin(fr*.7)))*mano_; p=a+(b-a)*u+q; l=la+(lb-la)*u; c.location=p; c.rotation_euler=(Vector(l)-Vector(p)).to_track_quat('-Z','Y').to_euler(); c.rotation_euler.rotate_axis('Z',roll); c.keyframe_insert('location',frame=fr); c.keyframe_insert('rotation_euler',frame=fr)
        if f: c.data.dof.focus_distance=(Vector(foco)-Vector(p)).length; c.data.dof.keyframe_insert('focus_distance',frame=fr)
    lineal(c); c.parent=par; return c
def patio(cerca=False,sem=0,ref=None):
    ref=ref or REF or 157.32
    cielo(math.radians(-150),1.0); sun(math.radians(-150),math.radians(26),3.4,(1,.86,.70),2.5)
    m=pbr('box_profile_metal_sheet',.38,(.95,1.35,1.75),True,.80,.60); g=pbr('worn_asphalt',.3,(.75,.8,.9),rough_mul=.75); st=mat('Acero',(.30,.40,.47),.38,.8); R=math.pi/2
    plane('Suelo',40,40,g); plane('ParedFondo',16,4.2,m,(0,5.2,2.1),(R,0,0)); plane('ParedDer',14,4.2,m,(7,-1.2,2.1),(R,0,-1.35)); plane('ParedIzq',14,4.2,m,(-7,-1.2,2.1),(R,0,1.35))
    for x in np.linspace(-6.6,6.6,6): box('Poste',(.10,.10,4.4),(x,5.05,2.2),st)
    for z in(1.5,2.9,4.2): box('Viga',(14,.07,.08),(0,5.06,z),st)
    d=np.load(S+'/lona.npz'); a=math.radians(62); Rz=np.array([[math.cos(a),-math.sin(a),0],[math.sin(a),math.cos(a),0],[0,0,1]])
    lon=mat('Satin',(.30,.38,.46),.36,.85,Anisotropic=.35); o=mesh('Lona',d['v']@Rz.T+[.15,1.9,0],d['f'],[lon]); s=o.modifiers.new('s','SUBSURF'); s.levels=1; s.render_levels=1
    c=mascota(); c.scale=(.92,)*3; c.location=(-.15,-1.75,0); c.rotation_euler=(0,0,.10); actuar(c,TS,N,sem,ref)
    area((-2.2,-4,3),(-.1,-1.7,1.4),1.6,70,(1,.9,.8)); area((2.5,-.3,3),(0,-1.7,1.5),.8,110,(.55,.80,1))
    if cerca:
        A_=[((-.75,-3.75,1.40),(-.35,-3.35,1.45),.05,32),((.95,-3.7,1.15),(.45,-3.3,1.25),-.06,32),((-.15,-3.1,1.05),(-.10,-3.5,1.15),0,30),((.60,-3.0,1.55),(.95,-3.3,1.45),.09,34)][VAR%4]
        camino(A_[:2],N,((-.12,-1.75,1.27),(-.12,-1.75,1.30)),A_[3],2.2,(-.15,-2.0,1.45),A_[2],.008)
    else:
        A_=[((1.2,-6.2,.95),(.25,-5.1,1.10)),((-2.6,-5.6,.55),(-1.6,-5.2,.70)),((0,-7.0,2.4),(.1,-5.6,1.7))][VAR%3]; camino(A_,N,((.05,0,1.15),(.0,0,1.18)),33,2.8,(-.15,-1.9,1.4),.03)
def patio2(): patio(True,3+VAR,REF or 20.66)
def circuito():
    asp=pbr('asphalt_track',.22); blanco=ruido('Blanca',(.75,.75,.72),(.45,.45,.43),6,.6); rojo=ruido('Roja',(.50,.045,.03),(.32,.03,.02),1.5,.75); Lg=1400; y0=-500
    plane('Campo',3000,Lg*2,ruido('Hierba',(.10,.105,.035),(.20,.145,.06),.06),(0,y0,-.03)); plane('Asfalto',19,Lg,asp,(0,y0,0)); plane('Banda',2.4,Lg,rojo,(6.4,y0,.006)); plane('Verde',1.6,Lg,ruido('Verde',(.02,.17,.08),(.03,.11,.06),2,.7),(-8.4,y0,.006))
    for x in(-7.3,5.0,7.8): plane('Linea',.16,Lg,blanco,(x,y0,.010))
    hor=pbr('hangar_concrete_floor',.25,(1.5,1.5,1.45)); 
    for s,x in((-1,-10),(1,17)):
        o=box('Muro',(.35,Lg,1.0),(x,y0,.5),mat('MuroP',(.60,.61,.60),.7),bevel=.03)
        for z in(1.6,2.6,3.4): tube('Cable',[(x,y0-Lg/2,z),(x,y0+Lg/2,z)],.018,mat('Cable',(.3,.32,.33),.35,.9))
        ps=np.arange(y0-Lg/2,y0+Lg/2,6.); v=[];f=[]
        for y in ps:
            b=len(v); v+=[(x+a,y+c,z) for z in(.9,3.5) for a,c in((-.05,-.05),(.05,-.05),(.05,.05),(-.05,.05))]; f+=[(b+i,b+(i+1)%4,b+4+(i+1)%4,b+4+i) for i in range(4)]
        mesh('Postes',v,f,[mat('Poste',(.35,.37,.38),.4,.8)],smooth=False)
    ker=[];kf=[];ki=[]
    for i in range(700):
        y=y0-Lg/2+i*2; b=len(ker); ker+=[(7.9,y,.012),(8.9,y,.07),(8.9,y+2,.07),(7.9,y+2,.012)]; kf.append((b,b+1,b+2,b+3)); ki.append(i%2)
    mesh('Piano',ker,kf,[blanco,rojo],ki,smooth=False)
    # torre y gradas de acero con cubierta roja
    ac=mat('Blanco acero',(.68,.68,.64),.45,.2); tej=pbr('corrugated_iron_02',.4,(1.0,.13,.08),.1); 
    def torre(cx,cy,k=1):
        W,D,Hh=9*k,6*k,11*k; lv=np.linspace(0,Hh,5)
        for x in(-W/2,0,W/2):
            for y in(-D/2,D/2): box('t',(.18,.18,Hh+1.4),(cx+x,cy+y,(Hh+1.4)/2),ac)
        for i,z in enumerate(lv[1:]):
            box('forjado',(W+1,D+1,.16),(cx,cy,z),ac)
            for y in(-D/2-.4,D/2+.4):
                for q in(.5,1.0): tube('bar',[(cx-W/2-.4,cy+y,z+q),(cx+W/2+.4,cy+y,z+q)],.03,ac)
            for y in(-D/2,D/2):
                for x in(-W/2,0): tube('cruz',[(cx+x,cy+y,lv[i]),(cx+x+W/2,cy+y,z)],.045,ac); tube('cruz',[(cx+x+W/2,cy+y,lv[i]),(cx+x,cy+y,z)],.045,ac)
        for j in range(3): plane('Cubierta',W*.52,D+3,tej,(cx+(j-1)*W*.5,cy,Hh+1.9+.25*(j%2)),(0,.16,0))
    def grada(cx,cy,Lx):
        for i in range(11): box('grada',(.8,Lx,.10),(cx+i*.8,cy,1.3+i*.45),ac,bevel=0); box('contra',(.06,Lx,.2),(cx+i*.8+.4,cy,1.5+i*.45),mat('c%d'%i,(.25,.28,.30),.5,.5),bevel=0)
        for y in np.arange(cy-Lx/2,cy+Lx/2+.1,5): tube('pie',[(cx+8,y,0),(cx+8,y,6)],.08,ac); tube('pie',[(cx,y,0),(cx+8,y,5.7)],.06,ac); tube('pie',[(cx+8,y,0),(cx+3,y,2.5)],.06,ac)
    torre(24,-62); grada(21,-20,55); grada(21,-115,70); torre(-22,-190,.8); torre(24,-300); grada(21,-230,70)
    for y in range(-900,60,60):
        for x in(-13,): 
            tube('Mastil',[(x,y,0),(x,y,13)],.09,ac); box('Foco',(1.6,.25,.7),(x+.2,y,13),mat('FocoLuz',(.8,.8,.8),.3,emit=(1,.93,.8),power=FOCO),bevel=0)
    # montanas procedurales
    from scipy.ndimage import gaussian_filter
    r=np.random.default_rng(5); n1,n2=260,40; h=sum(gaussian_filter(r.normal(size=(n1,n2)),q,mode='wrap')*q*w for q,w in((14,1),(6,.7),(2.5,.55),(1,.35))); h=(h-h.min())/np.ptp(h); v=[];f=[]
    for i in range(n1):
        a=2*math.pi*i/n1
        for j in range(n2): R_=2300+j*45; e=math.sin(math.pi*min(j/(n2*.7),1)*.5); v.append((R_*math.cos(a),y0+R_*math.sin(a),e*(40+h[i,j]*300)))
    for i in range(n1):
        for j in range(n2-1): f.append((i*n2+j,i*n2+j+1,((i+1)%n1)*n2+j+1,((i+1)%n1)*n2+j))
    mesh('Montes',v,f,[ruido('Monte',(.10,.13,.17),(.17,.18,.20),.01)])
FOCO=0
FOCO=0
def rapido(sr=False):
    s=bpy.context.scene; s.render.use_motion_blur=True; s.render.motion_blur_shutter=.5
    for o in bpy.data.objects:
        if 'rueda' in o:
            for q in o.children: q.cycles.motion_steps=5
def sigue(ca,tr,off0,off1,n):
    for fr in range(n+1): u=fr/max(n,1); q=np.array(off0)+(np.array(off1)-np.array(off0))*u; ca.location=(q[0]+.004*math.sin(fr*1.7),q[1]-tr[fr][3],q[2]+.006*math.sin(fr*1.9)); ca.keyframe_insert('location',frame=fr)
    lineal(ca)
def gt(): return coche.load(S+'/gt3.blend')
def lateral():                          # travelling a 200 km/h con desenfoque de movimiento
    cielo(math.radians(35),.8); sun(math.radians(-155),math.radians(12),4.0,(1,.66,.40),1.2); circuito(); c=gt(); tr=suspension(c,N,speed=56,accel=lambda t:9*math.sin(t*2.2),amp=1.6); c.location.x=1.5
    conductor(next(o for o in c.children if o.name.startswith('Chasis')),TS,N); ca=camera((-5.2,-1.4,.75),(1.5,.35,.70),32); sigue(ca,tr,(-5.2,-2.2,.75),(-5.2,-.6,.72),N); rapido()
def conduce():                          # la mascota al volante
    global VIENTO; VIENTO=16; cielo(math.radians(-60),.75); sun(math.radians(-38),math.radians(16),4.0,(1,.72,.48),1.5); circuito(); c=gt(); tr=suspension(c,N,speed=42,accel=lambda t:7*math.sin(t*2.6),amp=1.4); c.location.x=-1
    ch=next(o for o in c.children if o.name.startswith('Chasis')); conductor(ch,TS,N); area((.55,-.75,1.02),(.275,.15,.85),.25,3.5,(1,.9,.8)).parent=ch
    for o in list(ch.children):
        if o.name.startswith('VentanillaIzq'): o.hide_render=True
    ca=camera((1.05,-.95,1.10),(-.72,.20,.94),36,4,(-.72,.1,.95)); sigue(ca,tr,(1.10,-.85,1.10),(1.00,-1.10,1.08),N); rapido()
def noche():                            # haces volumetricos y linea de luz roja
    global FOCO; FOCO=60; cielo(math.radians(-100),.06); circuito(); c=gt(); tr=suspension(c,N,speed=14,amp=1.2,accel=lambda t:5*math.sin(t*3)); c.location.x=.8; ch=next(o for o in c.children if o.name.startswith('Chasis'))
    def spot(loc,look,p,ang,col,par=None):
        l=bpy.data.lights.new('Spot','SPOT'); l.energy=p; l.spot_size=ang; l.spot_blend=.5; l.shadow_soft_size=.12; l.color=col; o=bpy.data.objects.new('Spot',l); bpy.context.scene.collection.objects.link(o); o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); o.parent=par
    for s in(-1,1): spot((s*.66,-2.30,.62),(s*.9,-30,-.1),5000,.62,(.86,.93,1),ch)
    for y in range(-240,30,60): spot((-12.6,y,12.8),(1,y-7,0),42000,.95,(1,.80,.55))
    spot((-6.8,9,5.5),(0,1.4,.6),9000,.8,(.35,.55,1),c); spot((6.2,7,4),(.1,1.5,.7),3500,.6,(1,.55,.3),c); fog((60,500,16),(0,-200,7.9),.013,color=(.9,.95,1),g=.45); ca=camera((2.4,6.4,1.0),(.5,-6,1.0),34); sigue(ca,tr,(2.4,6.0,1.0),(1.5,4.6,.85),N); rapido()
def cristal_claro():
    for m in bpy.data.materials:
        if m.name.startswith('Cristal'): next(n for n in m.node_tree.nodes if n.type=='FRESNEL').inputs[0].default_value=1.18
def dia(az=35,el=12,k=.8): cielo(math.radians(az),k); sun(math.radians(az-190),math.radians(el),4.0,(1,.66,.40),1.2)
def movil(v,x=1.5,amp=1.5,cond=True):
    circuito(); c=gt(); tr=suspension(c,N,speed=v,accel=lambda t:9*math.sin(t*2.2),amp=amp,seed=3+VAR); c.location.x=x; ch=next(o for o in c.children if o.name.startswith('Chasis')); cristal_claro()
    if cond: conductor(ch,TS,N)
    rapido(); return c,ch,tr
def persecucion(): dia(-60,10); c,ch,tr=movil(52,cond=False); ca=camera((3.6,6.6,.62),(1.0,-4,.75),30); sigue(ca,tr,(3.6,6.9,.62),(2.4,5.2,.70),N)
def rueda(): dia(35,14); c,ch,tr=movil(56,cond=False); ca=camera((-.75,-2.55,.42),(.72,-1.0,.40),32); sigue(ca,tr,(-.80,-2.70,.42),(-.70,-2.30,.40),N)
def delante(): dia(100,12); c,ch,tr=movil(46); ca=camera((-.6,-6.2,.50),(1.4,0,.62),34); sigue(ca,tr,(-1.0,-6.6,.45),(.4,-5.2,.62),N)
def pasa():
    dia(150,9); c,ch,tr=movil(34,cond=False); y=-tr[int(N*.62)][3]; ca=camera((-3.6,y,.55),(1.5,0,.7),30)
    for fr in range(N+1): d=Vector((1.5,-tr[fr][3],.7))-ca.location; ca.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); ca.keyframe_insert('rotation_euler',frame=fr)
def parabrisas():
    global VIENTO; VIENTO=3; dia(100,18,.6); c,ch,tr=movil(40,x=-1); area((.40,-.62,.98),(.275,.2,.92),.30,5,(1,.9,.8)).parent=ch; ca=camera((-.55,-2.35,1.18),(-.80,.2,.92),40); sigue(ca,tr,(-.45,-2.35,1.18),(-.65,-2.15,1.16),N)
def cenital():
    dia(35,16); circuito(); c=gt(); c.location=(1.5,-2,0); m=mascota(); m.scale=(.92,)*3; m.location=(1.1,-5.2,0); actuar(m,TS,N,4,REF or 131.99); camino(((3.4,-9.2,7.4),(2.2,-8.6,5.4)),N,((1.4,-3.2,.4),(1.35,-3.9,.7)),34,mano_=.012)
def pista_canta():
    dia(-60,11,.8); circuito(); c=gt(); c.location=(2.2,-3.0,0); c.rotation_euler=(0,0,.55); m=mascota(); m.scale=(.92,)*3; m.location=(.35,-5.4,0); m.rotation_euler=(0,0,-.05); actuar(m,TS,N,2+VAR,REF or 28.08); area((-1.6,-8,2.4),(.35,-5.4,1.4),1.5,110,(1,.93,.85))
    A_=[((-.9,-8.6,1.0),(-.4,-8.1,1.15)),((1.5,-8.3,.75),(1.0,-7.9,.95))][VAR%2]; camino(A_,N,((.65,-5.0,1.12),(.6,-5.0,1.18)),34,2.8,(.35,-5.6,1.4),.03,.007)
def garaje():
    cielo(0,.01); plane('Suelo',30,30,pbr('hangar_concrete_floor',.3,(.6,.65,.7),rough_mul=.55)); m=pbr('box_profile_metal_sheet',.38,(.5,.7,.9),True,.8,.6); plane('F',16,5,m,(0,-6,2.5),(math.pi/2,0,math.pi)); plane('I',16,5,m,(-5.5,0,2.5),(math.pi/2,0,math.pi/2)); plane('D',16,5,m,(5.5,0,2.5),(math.pi/2,0,-math.pi/2)); c=gt()
    for x in(-1.6,1.6): l=area((x,-.5,4.4),(x,-.5,0),.25,130,(.70,.86,1)); l.data.shape='RECTANGLE'; l.data.size=.18; l.data.size_y=5
    fog((10.8,14,4.8),(0,0,2.45),.018); b=next(n for n in next(m_ for m_ in bpy.data.materials if m_.name.startswith('PilotoGT') and not m_.name.startswith('PilotoGT2')).node_tree.nodes if n.type=='BSDF_PRINCIPLED').inputs['Emission Strength']
    for fr in range(N+1): b.default_value=0 if fr<10 else 7*(1-.55*math.exp(-(fr-10)/3)*(1 if fr%4<2 else 0)); b.keyframe_insert('default_value',frame=fr)
    A_=[((2.0,5.0,.95),(.3,4.6,.85),(0,0,.7)),((-3.2,-4.0,.55),(-1.4,-4.6,.60),(0,-.6,.6))][VAR%2]; camino(A_[:2],N,(A_[2],A_[2]),36,mano_=.004)
def joyas():
    patio(True,1,REF or 144.36); c=bpy.context.scene.camera; camino(((.10,-2.62,1.22),(-.30,-2.55,1.18)),N,((-.13,-1.85,1.09),(-.13,-1.85,1.08)),62,1.8,(-.13,-1.95,1.1),.04,.004)
def lona():
    patio(True,1,20.66); [setattr(o,'hide_render',True) for o in bpy.data.objects if o.parent and (o.parent.name.startswith('Esqueleto')) or o.name.startswith('Esqueleto')]; camino(((2.9,-2.6,.75),(1.2,-2.9,1.05)),N,((.9,1.3,.65),(.1,1.6,.75)),38,2.8,(.6,.6,.7),.0,.005)
def apertura(): dia(-60,7); circuito(); camino(((-3.5,6,1.0),(-3.0,-2,2.6)),N,((9,-50,4.5),(9,-55,5.0)),30,mano_=.01)
FN={'patio':(patio,.20),'patio2':(patio2,.20),'conduce':(conduce,0),'lateral':(lateral,-.25),'noche':(noche,.95),'persecucion':(persecucion,-.1),'rueda':(rueda,.1),'delante':(delante,0),'pasa':(pasa,-.1),'parabrisas':(parabrisas,.3),'cenital':(cenital,0),'pista_canta':(pista_canta,.1),'garaje':(garaje,.6),'joyas':(joyas,.2),'lona':(lona,.2),'apertura':(apertura,-.1)}
PLANOS={'noche':(noche,28.20,.95),'patio':(patio,25.92,.20),'lateral':(lateral,24.92,-.25),'patio2':(patio2,20.62,.20),'conduce':(conduce,23.04,0)}
def toma(escena,out,n,ts,ref,var,mudo,w,spp,solo=None):
    """Renderiza una toma del plan completo (reanudable)."""
    global N,TS,REF,VAR,MUDO,STILL; N,TS,REF,VAR,MUDO=n,ts,ref,var,mudo; fn,ex=FN[escena]; fs=[f for f in(solo or range(n)) if not os.path.exists(f'{out}_{f:04d}.png')]
    if not fs: return
    s=reset(); s.render.fps=24; fn(); s.cycles.volume_max_steps=48; es=[o for o in bpy.data.objects if o.name.startswith('Esqueleto')]; F_=fisica.Fisica(es[0],S+'/mascota.npz',N,VIENTO) if es else None
    for f in fs: s.frame_set(f); F_ and F_.aplica(f); render(f'{out}_{f:04d}.png',w,w*9//16,spp,ex)
if len(sys.argv)>2 and sys.argv[1]=='toma':
    a=sys.argv[2:]; toma(a[0],a[1],int(a[2]),float(a[3]),float(a[4]) or None,int(a[5]),a[6]=='1',int(a[7]),int(a[8]),[int(a[9])] if len(a)>9 else None); sys.exit()
if __name__=='__main__':
    # uso: escenas.py plano salida n_fotogramas ini fin ancho muestras
    n,out,N,a,b,w,spp=sys.argv[1],sys.argv[2],*map(int,sys.argv[3:8]); fn,TS,ex=PLANOS[n]; s=reset(); s.render.fps=24; fn(); s.cycles.volume_max_steps=48; es=[o for o in bpy.data.objects if o.name.startswith('Esqueleto')]
    FI=fisica.Fisica(es[0],S+'/mascota.npz',N,VIENTO) if es else None
    for fr in range(a,b+1):
        f_=f'{out}_{fr:04d}.png'
        if a!=b and os.path.exists(f_): continue
        s.frame_set(fr); FI and FI.aplica(fr); render(f_,w,w*9//16,spp,ex)
