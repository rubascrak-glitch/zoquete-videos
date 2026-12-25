"""Planos del vídeo 01 a pie de calle, en interiores, Madrid y Polo Sur."""
def monta(g):
    globals().update({k:v for k,v in g.items() if not k.startswith('__')})
    for k,f in list(globals().items()):
        if k.startswith('p_') and f.__module__==__name__:P[k[2:]]=f
import bmesh
# ---------- piezas ----------
def tex(nm,k,esc=1,r=None,tinte=None,nor=1):
    """material de Poly Haven con proyección de caja (esc = metros por repetición)"""
    x,n,l,b=mt(nm);tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/esc,)*3;l.new(tc.outputs['Object'],mp.inputs[0])
    def im(f,cs):
        q=n.new('ShaderNodeTexImage');q.image=bpy.data.images.load(f'{PH}/{k}/{f}.jpg',check_existing=True);q.image.colorspace_settings.name=cs;q.projection='BOX';q.projection_blend=.15;l.new(mp.outputs[0],q.inputs[0]);return q.outputs[0]
    c=im('Diffuse','sRGB')
    if tinte:h=n.new('ShaderNodeMix');h.data_type='RGBA';h.blend_type='MULTIPLY';h.inputs[0].default_value=1;l.new(c,h.inputs[6]);h.inputs[7].default_value=(*tinte,1);c=h.outputs[2]
    l.new(c,b.inputs['Base Color'])
    if os.path.exists(f'{PH}/{k}/Rough.jpg') and r is None:l.new(im('Rough','Non-Color'),b.inputs['Roughness'])
    elif r is not None:b.inputs['Roughness'].default_value=r
    if os.path.exists(f'{PH}/{k}/Displacement.jpg'):bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6*nor;bp.inputs['Distance'].default_value=.02*esc;l.new(im('Displacement','Non-Color'),bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    return x
def pieza(bm,p,m,pa=None,rot=(0,0,0),bis=0,seg=3,liso=True):
    me=bpy.data.meshes.new('p');bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',np.full(len(me.polygons),liso));me.materials.append(m);o=bpy.data.objects.new('p',me);bpy.context.scene.collection.objects.link(o);o.location=p;o.rotation_euler=rot
    if bis:q=o.modifiers.new('b','BEVEL');q.width=bis;q.segments=seg;w=o.modifiers.new('n','WEIGHTED_NORMAL');w.keep_sharp=True
    if pa:o.parent=pa
    return o
def caja(a,b,m,bis=.02,pa=None,seg=3):
    a,b=Vector(a),Vector(b);bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,verts=bm.verts,vec=[abs(v) for v in b-a]);return pieza(bm,(a+b)/2,m,pa,(0,0,0),bis,seg,bool(bis))
def cil(p,r,h,m,pa=None,rot=(0,0,0),v=32):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=v,radius1=r,radius2=r,depth=h);o=pieza(bm,p,m,pa,rot);o.data.polygons.foreach_set('use_smooth',[len(f.vertices)==4 for f in o.data.polygons]);return o
def bola(p,r,m,pa=None,sub=0,esc=(1,1,1),rot=(0,0,0)):
    bm=bmesh.new()
    if sub:bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=r)
    else:bmesh.ops.create_uvsphere(bm,u_segments=48,v_segments=24,radius=r)
    o=pieza(bm,p,m,pa,rot,liso=not sub or sub>1);o.scale=esc;return o
def toro(p,R_,r,m,pa=None,rot=(0,0,0)):
    o=torno([(R_+r*math.cos(a/16*2*math.pi),r*math.sin(a/16*2*math.pi)) for a in range(17)],m,p,96,pa);o.rotation_euler=rot;return o
def torno(perf,m,p=(0,0,0),n=64,pa=None):
    pf=np.array(perf,float);a=np.arange(n)/n*2*np.pi;k=len(pf);v=np.stack([np.outer(np.cos(a),pf[:,0]),np.outer(np.sin(a),pf[:,0]),np.tile(pf[:,1],(n,1))],-1).reshape(-1,3);i=np.arange(n*k).reshape(n,k);j=np.roll(i,-1,0);f=np.stack([i[:,:-1],j[:,:-1],j[:,1:],i[:,1:]],-1).reshape(-1,4);o=malla('torno',v,f,m,None,True);o.location=p
    if pa:o.parent=pa
    return o
def taza(p,s=1,pa=None,lleno=True):
    e=bpy.data.objects.new('taza',None);bpy.context.scene.collection.objects.link(e);w=mt('loza',(.50,.022,.016),.2,0)[0];w.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=.6
    torno([(0,.0),(.030,0),(.036,.004),(.040,.02),(.041,.09),(.0405,.094),(.038,.092),(.0375,.02),(.03,.008),(0,.008)],w,pa=e);tubo([(.040+.030*math.sin(q*math.pi),0,.022+.052*q) for q in [i/24 for i in range(25)]],w,.0052).parent=e
    if lleno:c=mt('cafe',(.022,.009,.004),.06)[0];torno([(0,.080),(.0377,.080)],c,pa=e)
    e.location=p;e.scale=(s,)*3
    if pa:e.parent=pa
    return e
def gltf(nm,p=(0,0,0),rz=0,s=1,pa=None):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{PH}/{nm}/{nm}.gltf');nu=[o for o in bpy.data.objects if o not in a];e=bpy.data.objects.new(nm,None);bpy.context.scene.collection.objects.link(e)
    for o in nu:
        if o.parent is None:o.parent=e
    if nm=='vintage_suitcase':
        q=[o for o in nu if o.type=='MESH'];print('PIEZAS',[(o.name,[round(v,2) for v in o.matrix_world.translation],[round(v,2) for v in o.dimensions]) for o in q])
        bpy.context.view_layer.update();cx=lambda o:sum((o.matrix_world@Vector(c)).x for c in o.bound_box)/8
        if len(q)>1:
            a_=min(q,key=cx);x0=cx(a_)
            for o in q:
                if cx(o)-x0>.3:bpy.data.objects.remove(o)
                elif o.parent==e or True:o.location.x-=x0
    e.location=p;e.rotation_euler=(0,0,math.radians(rz));e.scale=(s,)*3
    if pa:e.parent=pa
    return e
def cielo_hdr(h,rot=0,f=1.0,tinte=None):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;n,l=nodos(w);e=n.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(f'{PH}/{h}.hdr');mp=n.new('ShaderNodeMapping');tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs[0],mp.inputs[0]);l.new(mp.outputs[0],e.inputs[0]);mp.inputs['Rotation'].default_value[2]=math.radians(rot);c=e.outputs[0]
    if tinte:m=n.new('ShaderNodeMix');m.data_type='RGBA';m.blend_type='MULTIPLY';m.inputs[0].default_value=1;l.new(c,m.inputs[6]);m.inputs[7].default_value=(*tinte,1);c=m.outputs[2]
    l.new(c,n['Background'].inputs[0]);n['Background'].inputs[1].default_value=f;return n,l
def vacio(nm='e'):e=bpy.data.objects.new(nm,None);bpy.context.scene.collection.objects.link(e);return e
def instancia(k,p,rz=0,s=1):o=bpy.data.objects.new('i_'+k,None);o.instance_type='COLLECTION';o.instance_collection=bpy.data.collections[k];o.location=p;o.rotation_euler=(0,0,rz);o.scale=(s,)*3;bpy.context.scene.collection.objects.link(o);return o
def viento_arboles(t0,f):
    for o in bpy.context.scene.collection.objects:
        if o.name.startswith('arbol_') and -30<o.location.x<80:
            r0=o.rotation_euler.copy();s=o.location.x*1.7;p=o.location.copy();anima(o,lambda t,r0=r0,s=s,p=p:(p,(r0.x,r0.y+f*ss(t,t0,t0+.8)*(1+.3*math.sin(9*t+s)),r0.z)))
# ---------- calle ----------
def p_bus():
    sc=abre_calle();ajusta(1.05,.45);B=vacio('bus');az=tex('tela','denim_fabric',.35,.95,(.35,.5,1.0));gr=mt('gr',(.30,.31,.33),.5)[0];cl_=mt('cl',(.62,.62,.60),.45)[0];ne=mt('ne',(.02,.02,.022),.5)[0];am=mt('ama',(.95,.62,.02),.3)[0];su=mt('su',(.10,.10,.11),.7)[0]
    y0,y1,z0,z1=-1.2,1.2,.95,3.05
    caja((-10,y0,z0-.1),(0,y1,z0),su,0,B);caja((-10,y0,z1),(0.05,y1,z1+.08),cl_,0,B);caja((-10,y0-.06,z0-.1),(-9.95,y1+.06,z1),gr,0,B)
    for s in(y0,y1):
        caja((-10,s-.03,z0-.1),(0,s+.03,z0+.72),cl_,.01,B);caja((-10,s-.03,z1-.28),(0,s+.03,z1),cl_,.01,B)
        for x in(-9.9,-8.2,-6.5,-4.8,-3.1,-1.4,-.02):caja((x-.045,s-.03,z0),(x+.045,s+.03,z1),ne,.01,B)
    for x in(-8.6,-7.5,-6.4,-5.3,-4.2,-3.1):
        for y in(-.98,-.52,.52,.98):
            if x>-3.5 and y<0:continue
            caja((x,y-.21,z0+.38),(x+.44,y+.21,z0+.50),az,.05,B);q=caja((x-.10,y-.21,z0+.42),(x+.0,y+.21,z0+1.12),az,.045,B);q.rotation_euler=(0,-.12,0);caja((x+.12,y-.05,z0),(x+.2,y+.05,z0+.4),gr,.01,B)
    for x in(-7,-4.7,-2.4):
        for y in(-.28,.28):cil((x,y,(z0+z1)/2),.017,z1-z0,am,B)
    for y in(-.28,.28):cil((-4.7,y,z1-.22),.015,9,am,B,(0,math.pi/2,0))
    # frente: salpicadero, parabrisas, volante
    caja((-.55,y0,z0),(0,y1,z0+.78),ne,.06,B);caja((-.08,y0,z1-.30),(.03,y1,z1),ne,.02,B);caja((-.03,-.025,z0+.7),(.02,.025,z1),ne,.01,B)
    for s in(y0,y1):caja((-.06,s-.06,z0),(.04,s+.06,z1),ne,.02,B)
    toro((-.72,.62,z0+.90),.23,.017,ne,B,(0,math.radians(-62),0));cil((-.62,.62,z0+.82),.03,.3,ne,B,(0,math.radians(-62),0));caja((-1.62,.38,z0+.36),(-1.1,.86,z0+.50),az,.05,B);q=caja((-1.74,.38,z0+.46),(-1.62,.86,z0+1.25),az,.05,B)
    caja((-.7,-.30,z0),(-.45,-.05,z0+1.0),gr,.03,B)
    tb=lin(1)+.25;v=8.5;D=.55;X=lambda t:-44+v*min(t,tb)+(v*(min(t,tb+D)-tb)-v*(min(t,tb+D)-tb)**2/2/D if t>tb else 0)
    anima(B,lambda t:((X(t),-.75,.015*temblor(t,1,2)*(t<tb)),(.003*temblor(t,2),.003*temblor(t,4)+(.035*math.exp(-(t-tb)*2.2)*math.cos((t-tb)*7) if t>tb else 0),0)))
    def c(t):
        u=max(0,t-tb);k=1-math.exp(-u*1.9) if u else 0;x=X(t)-5.6+4.45*k;z=2.42+.02*temblor(t,3,1.6)-.12*k;y=-.75+mix(-.02,.26,k)
        return ((x,y,z),(x+10,y+mix(.4,2.2*ss(u,.3,1.4),1 if u else 0),z-mix(.5,2.6,ss(u,0,.5)*(1-.35*ss(u,.9,2.4)))),mix(22,20,k),.16*math.sin(u*3)*math.exp(-u*1.2))
    camara(c)
def bici_(sc,pos):
    """manillar, horquilla y rueda delantera vistos por quien pedalea"""
    B=vacio('bici');ne=mt('ne',(.02,.02,.022),.55)[0];cr=mt('cr',(.75,.76,.78),.18,1)[0];ro=mt('rojo',(.65,.03,.02),.25)[0]
    tubo([(-.10-.03*math.cos(a*3),y,1.02+.05*(1-abs(a))) for a,y in [(i/20,.31*i/20) for i in range(-20,21)]],cr,.0125).parent=B
    for s in(-1,1):cil((-.078,s*.262,1.028),.0175,.13,ne,B,(math.pi/2,0,0));tubo([(-.06,s*.20,1.0),(.0,s*.17,.985),(.02,s*.21,.96),(.01,s*.29,.95)],cr,.005).parent=B
    cil((.03,0,.97),.018,.20,cr,B,(0,-.32,0));cil((.02,0,1.06),.022,.05,ne,B);trasera(B,ro,cr,ne)
    for s in(-1,1):tubo([(.06,s*.04,.86),(.16,s*.055,.55),(.26,s*.055,.345)],ro,.013).parent=B
    q=toro((.26,0,.345),.325,.021,ne,B,(math.pi/2,0,0));toro((.26,0,.345),.303,.010,cr,B,(math.pi/2,0,0))
    W_=vacio('rueda');W_.location=(.26,0,.345);W_.parent=B
    for i in range(14):a=i/14*math.pi;cil((0,0,0),.0011,.60,cr,W_,(0,a,0),8)
    return B,W_
def trasera(B,ro,cr,ne):
    """cuadro completo, sillín, transmisión y rueda de atrás"""
    cu=mt('cuero',(.05,.028,.018),.5)[0];go=mt('goma',(.018,.018,.02),.8)[0];BB=(-.33,0,.29);SI=(-.50,0,.80);DI=(.025,0,.87);EJ=(-.76,0,.345)
    for q,r in(([DI,SI],.016),([(.035,0,.80),BB],.019),([BB,SI],.017)):tubo(q,ro,r).parent=B
    tubo([SI,(-.525,0,.90)],cr,.0135).parent=B
    for s in(-1,1):
        tubo([(SI[0],s*.012,.77),(EJ[0],s*.06,EJ[2])],ro,.008).parent=B;tubo([(BB[0],s*.03,BB[2]),(EJ[0],s*.06,EJ[2])],ro,.009).parent=B
        w=1.0 if s>0 else 1.0+math.pi;q=(BB[0]+.17*math.cos(w),s*.075,BB[2]+.17*math.sin(w));tubo([(BB[0],s*.06,BB[2]),q],cr,.010).parent=B;caja((q[0]-.045,min(q[1],q[1]+s*.10),q[2]-.012),(q[0]+.045,max(q[1],q[1]+s*.10),q[2]+.012),go,.006,B)
    bola((-.545,0,.925),.075,cu,B,0,(1.75,.62,.42));bola((-.615,0,.930),.085,cu,B,0,(.85,1.0,.42))
    toro(EJ,.325,.021,ne,B,(math.pi/2,0,0));toro(EJ,.303,.010,cr,B,(math.pi/2,0,0))
    for i in range(14):a=i/14*math.pi;cil(EJ,.0011,.60,cr,B,(0,a,0),8)
    toro((BB[0],-.045,BB[2]),.085,.006,cr,B,(math.pi/2,0,0));toro((EJ[0],-.045,EJ[2]),.035,.006,cr,B,(math.pi/2,0,0))
    for z in(-1,1):tubo([(BB[0],-.045,BB[2]+z*.085),(EJ[0],-.045,EJ[2]+z*.035)],go,.005).parent=B
def bache_(x,y,R=.42):
    rn=np.random.default_rng(4);a=np.linspace(0,2*np.pi,48,endpoint=False);r=R*(1+.16*np.sin(a*3+1)+.10*np.sin(a*7+2)+.05*rn.normal(size=48));m,n,l,b=mt('hoyo',(.016,.015,.014),.95);nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=22;nz.inputs['Detail'].default_value=8;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.05;l.new(nz.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);z=.012
    v=[(x,y,z)]+[(x+q*math.cos(w),y+q*.8*math.sin(w),z) for q,w in zip(r,a)];malla('hoyo',v,[(0,i+1,(i+1)%48+1) for i in range(48)],m)
    g=mt('grava',(.09,.088,.085),.95)[0]
    for i in range(90):
        w=rn.uniform(0,2*np.pi);q=R*rn.uniform(.75,1.5);s=rn.uniform(.008,.036);bola((x+q*math.cos(w),y+q*.8*math.sin(w),z+s*.35),s,g,None,1,(1,rn.uniform(.6,1),rn.uniform(.4,.8)),rn.uniform(0,6,3))
def p_bici():
    sc=abre_calle();ajusta(.95,.45);t1=lin(1)+.12;v=5.2;xb=-8;yb=-1.0;bache_(xb+.45,yb);B,W_=bici_(sc,0);X=lambda t:xb-.1+v*(min(t,t1)-t1);t2=lin(2)-.18;t4=lin(3)+3.35
    anima(W_,lambda t:((.26,0,.345),(0,(X(t))/.345,0)))
    def f(t):
        u=max(0,t-t1);p=.95*(1-math.exp(-u*3.2))*(u>0) if u<9 else 0;return ((X(t),yb+.02*math.sin(t*3),.0+.25*p),(.02*math.sin(t*3)+.5*ss(u,.4,1.2),p*.75,.03*math.sin(t*2.2)+.7*ss(u,.3,1.1)))
    anima(B,f);R=random.Random(5);lanza(t4+.1,15,-60,60,R);sueltos(18,-10,18,R,t4+.1,15)
    def c(t):
        u=max(0,t-t1);w=max(0,t-t2);z=max(0,t-t4);k=z*z/(z+.12) if z else 0;d=ss(w,0,.75)
        x=X(t)-.74+.25*ss(u,0,.35)+4.6*d+ss(w,.75,1.6)*.5+17*k;y=yb+.55*d+.02*temblor(t,1);h=1.56+.02*temblor(t,2,1.8)*(t<t1)-.25*ss(u,0,.18)+.25*ss(u,.18,.5)+(1.1*math.sin(min(w/.75,1)*math.pi)*.75-1.22*d if w else 0)+1.6*ss(z,0,1.2)+2.2*ss(z,.5,1.9)
        j=.06*math.exp(-max(0,w-.72)*5)*math.sin(w*40)*(w>.72);pit=mix(-3.9,-7.5,ss(u,0,.4)*(1-ss(w,.1,.7)));pit=mix(pit,1.4,ss(w,.55,1.1));return ((x,y,h+j),(x+9,y+mix(0,-1.4,d)+1.4*ss(z,0,.6),h+pit),mix(20,18,d),1.32*ss(w,.25,.8)*(1-.85*ss(z,0,.7))+.05*math.sin(t*1.3)*d)
    camara(c)
def p_cafe():
    sc=abre_calle();ajusta(.8);o=instancia('outdoor_table_chair_set_01',(12,-6.4,.15),.3);bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get();h=max((i.matrix_world@Vector(c)).z for i in dg.object_instances if i.parent and i.parent.original==o for c in i.object.bound_box if abs((i.matrix_world@Vector(c)).x-12)<.25 and abs((i.matrix_world@Vector(c)).y+6.4)<.25) if False else None
    ok,loc,*_=sc.ray_cast(dg,Vector((12,-6.4,1.6)),Vector((0,0,-1)));z=loc.z if ok else .87;print('MESA',ok,z);q=taza((12.0,-6.42,z+.002),1.15);q.rotation_euler=(0,0,2.2);d=sc.camera.data;d.clip_start=.02;d.dof.use_dof=True;d.dof.aperture_fstop=2.0;d.sensor_width=36
    camara(lambda t:(lambda k:((12-.62*math.cos(k),-6.42+.62*math.sin(k),z+mix(.33,.22,t/DUR)),(12.05,-6.40,z+.065),38,0))(mix(-.10,.45,t/DUR)))
def p_ras2():
    sc=abre_calle();ajusta(.95,.5);R=random.Random(9);v=16;lanza(-.5,v,-50,60,R);sueltos(18,-20,20,R,-.6,v)
    camara(lambda t:(lambda k:((mix(-26,13.6,k),mix(-.5,-6.35,k**1.6),mix(3.2,4.6,k)+.05*temblor(t,1)),(mix(0,16.0,k)+mix(8,0,k),mix(-3,-9.5,ss(t,.2,DUR*.8)),mix(3.2,4.9,k)),mix(18,20,k),.14*math.sin(t*2.6)))(cl(t/(DUR-.05))**1.35))
def p_salto():
    sc=abre_calle();ajusta(.95,.45);R=random.Random(21);tj=1.75;t0=lin(1)-.35;v=17;lanza(t0,v,-60,70,R);sueltos(26,-20,16,R,t0,v)
    def c(t):
        u=max(0,t-t0);k=u*u/(u+.12) if u else 0;a=min(1,u*3);h=1.65-.38*ss(t,tj-.5,tj-.1)*(1-ss(t,tj-.08,tj+.1))+.62*ss(t,tj-.05,tj+.75)+ss(u,.2,3)*1.4-3.0*ss(u,3.6,5.6);x=-15+v*k-.3*v*max(0,u-3.4);q=ss(t,tj-.7,tj-.2)*(1-ss(t,tj,tj+.5))
        return ((x,.9+.012*temblor(t,1),max(.35,h)+.012*temblor(t,2)*(1+4*a)),(x+30,.9*.3+.5*temblor(t,3,1.2)*a,h+mix(1.2,0,a)-11*q),mix(24,17,ss(u,0,.5)),.18*math.sin(u*1.5)*a)
    camara(c)
def p_aire():
    sc=abre_calle();ajusta(.85,.45);R=random.Random(31);t0=lin(1)-.35;viento_arboles(t0,.22);sueltos(34,-26,10,R,t0,13);lanza(t0+.5,11,-60,60,R)
    camara(lambda t:((-14+.4*t,1.2,1.35+.03*temblor(t,1)*(t>t0)),(10,-2.0,2.2+.25*temblor(t,2,1.3)*ss(t,t0,t0+.5)),22,.04*temblor(t,4)*(t>t0)))
def p_sonido():
    sc=abre_calle();ajusta(.85,.45);R=random.Random(41);t0=lin(1)-1.0;viento_arboles(t0+.2,.3);C=[o for o in sc.collection.objects if o.name.startswith(('coche_','mob_')) and o.instance_type=='COLLECTION' and -75<o.location.x<8]
    for o in C:vuelo(o,t0+max(0,(o.location.x+75)/75),24*R.uniform(.8,1.15),R,1.9,1.4)
    sueltos(46,-70,-8,R,t0,27)
    camara(lambda t:((9.5,-.6,1.5+.03*temblor(t,1)*ss(t,t0+.5,t0+1)),(-20,.3,2.0+.4*temblor(t,2,1.4)*ss(t,t0+.4,t0+1.2)),mix(30,24,t/DUR),.05*temblor(t,4)*ss(t,t0+.4,t0+1.2)))
def p_escombros():
    sc=abre_calle();ajusta(.95,.45);n,l=nodos(sc.world);bg=n['Background'];s=bg.inputs[0].links[0].from_socket;m=n.new('ShaderNodeMix');m.data_type='RGBA';m.blend_type='MULTIPLY';m.inputs[0].default_value=.85;l.new(s,m.inputs[6]);m.inputs[7].default_value=(.95,.72,.48,1);l.new(m.outputs[2],bg.inputs[0]);viento_arboles(-1,.45);R=random.Random(51)
    for x in(-52,-38,-24,-10):lanza(R.uniform(0,3.2),20,x-7,x+7,R)
    for k in range(5):sueltos(16,-60,-5,R,-.5+k*1.15,25)
    la=mt('ladr',(.32,.12,.07),.9)[0]
    for i in range(170):
        s=R.uniform(.05,.28);P_=Vector((R.uniform(-60,0),R.uniform(-7,7),R.uniform(.5,6)));q=Vector((s*.9,s*.5,s*.4));o=caja(P_-q,P_+q,la,0);vuelo(o,R.uniform(-.5,4.5),R.uniform(22,30),R,1.2,4)
    camara(lambda t:((9,1.2,4.6+.04*temblor(t,1)),(-18,-.8,1.6+.35*temblor(t,2,1.4)),22,.05*temblor(t,4)))
def p_ola():
    sc=abre_calle();ajusta(.75);R=random.Random(61);nx,ny=300,34;xs=np.linspace(-125,26,nx);ys=np.linspace(-8.2,8.2,ny);GX,GY=np.meshgrid(xs,ys,indexing='ij');i=np.arange(nx*ny).reshape(nx,ny);f=np.stack([i[:-1,:-1],i[1:,:-1],i[1:,1:],i[:-1,1:]],-1).reshape(-1,4)
    x,n,l,b=mt('riada',(.05,.075,.07),.10);b.inputs['Alpha'].default_value=.97;ge=n.new('ShaderNodeNewGeometry');at=n.new('ShaderNodeAttribute');at.attribute_name='espuma';nz=n.new('ShaderNodeTexNoise');nz.noise_dimensions='4D';nz.inputs['Scale'].default_value=1.1;nz.inputs['Detail'].default_value=10;nz.inputs['Roughness'].default_value=.68;mp=n.new('ShaderNodeMapping');l.new(ge.outputs['Position'],mp.inputs[0]);mp.inputs['Scale'].default_value=(.6,1,1);l.new(mp.outputs[0],nz.inputs['Vector'])
    fo=mate(n,l,'MULTIPLY',mate(n,l,'SUBTRACT',mate(n,l,'ADD',nz.outputs[0],mate(n,l,'MULTIPLY',at.outputs[2],.5)),.62),5);fo.node.use_clamp=True;mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(fo,mx.inputs[0]);mx.inputs[6].default_value=(.045,.07,.06,1);mx.inputs[7].default_value=(.62,.62,.56,1);l.new(mx.outputs[2],b.inputs['Base Color']);l.new(mate(n,l,'ADD',.07,mate(n,l,'MULTIPLY',fo,.7)),b.inputs['Roughness'])
    n2=n.new('ShaderNodeTexNoise');n2.noise_dimensions='4D';n2.inputs['Scale'].default_value=2.2;n2.inputs['Detail'].default_value=7;l.new(ge.outputs['Position'],n2.inputs['Vector']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.16;l.new(n2.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    o=malla('riada',np.column_stack([GX.ravel(),GY.ravel(),0*GX.ravel()]),f,x,None,True);o.data.attributes.new('espuma','FLOAT','POINT')
    xf=lambda t:-72+13.5*t+.35*t*t
    def h(X,Y,t):
        d=xf(t)-X+1.1*np.sin(Y*.9+t*1.7)+.6*np.sin(Y*2.3-t*2.2);k=np.clip(d/5,0,1);k=k*k*(3-2*k);H=(1.2+np.clip(d,0,90)*.045+.16*t)*k;w=k*(.10*np.sin(X*1.1-t*5+Y*.7)+.07*np.sin(X*2.3+Y*1.9-t*7)+.05*np.sin(Y*3.1+X*.6+t*4)+.22*np.exp(-((d-4)/2.6)**2));return H+w-.12,np.exp(-np.clip(d-1,0,None)/9)*k+.25*k
    def e(t):
        z,fm=h(GX,GY,t);v=np.column_stack([GX.ravel(),GY.ravel(),z.ravel()]).astype(np.float32);o.data.vertices.foreach_set('co',v.ravel());o.data.attributes['espuma'].data.foreach_set('value',fm.ravel().astype(np.float32));o.data.update();nz.inputs['W'].default_value=t*.45;n2.inputs['W'].default_value=t*1.1;mp.inputs['Location'].default_value[0]=-t*4
    CADA.append(e);H1=lambda X,Y,t:float(h(np.array([X]),np.array([Y]),t)[0][0])
    for q in list(sc.collection.objects):
        if q.name.startswith(('coche_','mob_')) and q.instance_type=='COLLECTION' and -110<q.location.x<20:
            p=q.location.copy();r0=q.rotation_euler.z;ph=R.uniform(0,6);pr=.35 if q.name.startswith('coche_') else .1
            def fq(t,p=p,r0=r0,ph=ph,pr=pr):
                ta=0
                for s in range(60):
                    if xf(ta)>p.x:break
                    ta+=.25
                u=max(0,t-ta-.35);X=p.x+7*u*u/(u+1.2);Y=p.y*(1-.35*ss(u,0,5))+.3*math.sin(u+ph)*ss(u,0,2);w=max(p.z,H1(X,Y,t)-pr);return ((X,Y,w),(.09*math.sin(u*2+ph)*ss(u,0,1),.10*math.sin(u*1.7+ph*2)*ss(u,0,1),r0+.5*math.sin(ph)*ss(u,0,4)))
            anima(q,fq)
    ta=next(t/20 for t in range(400) if xf(t/20)>12.5)
    def c(t):s=ss(t,ta-.7,ta+1.0);z=max(1.9,H1(14,-.6,t)+.55+.2*math.sin(t*2.4)*s);z=mix(1.9,z,s);return ((14+2*max(0,t-ta),-.6,z),(-20,.2,z+mix(.5,-.6,s)),24,.05*math.sin(t*1.6)*s)
    camara(c)
def p_farola2():
    sc=abre_calle();ajusta(.95);fa=min((o for o in sc.collection.objects if o.name.startswith('farola_')),key=lambda o:abs(o.location.x-24)+(0 if o.location.y<0 else 90));x,y=fa.location.x,fa.location.y
    camara(lambda t:(lambda k:((x-mix(5.2,3.0,k),y+mix(2.4,1.5,k),mix(1.5,1.9,k)),(x+.4,y+.15,mix(2.0,2.45,k)),24,0))(ss(t,-.3,DUR)))

# ---------- Madrid ----------
def villa(h='kloofendal_48d_partly_cloudy_puresky',rot=-164,f=1,nb=(.46,.50,.56),exp=.75,tinte=None):
    sc=ini(W,SPP);madrid(S+'/real/mad',nb);cielo_hdr(h,rot,f,tinte);x,n,l,b=mt('lejos',(.35,.28,.2),1);niebla(x,n,l,nb,1500,16000,.93);R_=2e5;malla('lejos',[(-R_,-R_,-160),(R_,-R_,-160),(R_,R_,-160),(-R_,R_,-160)],[(0,1,2,3)],x);ajusta(exp);return sc
def p_ras():
    sc=villa(exp=.7);camara(lambda t:(lambda k:((mix(-1150,-250,k),mix(-900,560,k),mix(118,58,k)+1.2*temblor(t,1,1.5)),(mix(-600,250,k),mix(300,1500,k),mix(20,35,k)+6*temblor(t,2)),19,.10*math.sin(t*1.4)))(t/6.2))
def p_idea():
    sc=villa(exp=.7);camara(lambda t:(lambda k:((-300,-600,mix(150,420,k)),(500,mix(600,900,k),mix(60,900,k)),24,0))(ss(t,0,DUR)))
def nube_(nm,c,umb,esc=1):
    """cáscara translúcida de polvo: ruido 4D en alfa"""
    x,n,l,b=mt(nm,c,1);b.inputs['Specular IOR Level'].default_value=0;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=esc if hasattr(esc,'__len__') else (esc,)*3;l.new(tc.outputs['Object'],mp.inputs[0]);z=n.new('ShaderNodeTexNoise');z.noise_dimensions='4D';z.inputs['Detail'].default_value=8;z.inputs['Roughness'].default_value=.62;z.inputs['Scale'].default_value=1;l.new(mp.outputs[0],z.inputs['Vector']);k=n.new('ShaderNodeMapRange');k.inputs[1].default_value=umb;k.inputs[2].default_value=umb+.28;l.new(z.outputs[0],k.inputs[0]);l.new(k.outputs[0],b.inputs['Alpha']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.8;bp.inputs['Distance'].default_value=20;l.new(z.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);return x,z
def p_tornado():
    sc=villa('kloofendal_overcast_puresky',40,.9,(.27,.29,.29),.75,(.66,.76,.74));E=vacio();E.location=(520,560,10)
    for j in range(5):
        x,z=nube_(f'n{j}',(.42-.03*j,.39-.03*j,.35-.03*j),.30+.035*j,(.016,.016,.0045));pf=[]
        for i in range(60):q=i/59;pf.append(((15+7*j)*(1+.5*math.exp(-q*22))+(210+36*j)*q**2.6,-5+900*q))
        o=torno(pf,x,(0,0,0),96,E);me=o.data;v=np.zeros(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',v);v=v.reshape(-1,3);q=v[:,2]/900;v[:,0]+=90*np.sin(q*3.1)-60*q;v[:,1]+=55*np.sin(q*4.3+1)*q;me.vertices.foreach_set('co',v.ravel());mo=next(n for n in x.node_tree.nodes if n.type=='MAPPING');CADA.append(lambda t,mo=mo,j=j,z=z:(setattr(z.inputs['W'],'default_value',t*.55+j*3),mo.inputs['Location'].default_value.__setitem__(2,-t*.35)))
    for j in range(4):
        x,z=nube_(f'b{j}',(.42,.35,.27),.40+.03*j,.022);o=bola((0,0,18+4*j),1,x,E,0,(95+42*j,95+42*j,44+15*j));CADA.append(lambda t,z=z,j=j:setattr(z.inputs['W'],'default_value',t*.9+j*5));anima(o,lambda t,j=j:((0,0,18+4*j),(0,0,t*(1.1-.15*j))))
    la=mt('cas',(.16,.12,.10),.9)[0];R=random.Random(4)
    for i in range(150):
        s=R.uniform(.8,3.4);o=caja((-s,-s*.6,-s*.4),(s,s*.6,s*.4),la,0);a0=R.uniform(0,6.3);r0=R.uniform(40,190);h0=R.uniform(5,190);w=R.uniform(1.0,1.9);anima(o,lambda t,a0=a0,r0=r0,h0=h0,w=w:((520+r0*math.cos(a0+w*t),560+r0*math.sin(a0+w*t),h0+9*t),(t*w*2,t*w,0)))
    camara(lambda t:((mix(-330,-190,t/DUR),mix(-420,-300,t/DUR),mix(95,78,t/DUR)+.8*temblor(t,1)),(500,560,mix(230,190,t/DUR)+4*temblor(t,2)),22,.02*temblor(t,3)))
def p_sol():
    sc=ini(W,SPP);nb=(.50,.52,.55);madrid(S+'/real/mad',nb);s=cielo(10,0,.10,1.2);x,n,l,b=mt('lejos',(.35,.28,.2),1);niebla(x,n,l,nb,1500,16000,.93);R_=2e5;malla('lejos',[(-R_,-R_,-160),(R_,-R_,-160),(R_,R_,-160),(-R_,R_,-160)],[(0,1,2,3)],x);ajusta(.15)
    def e(t):q=cl(t/lin(1));s.sun_elevation=math.radians(4+34*math.sin(math.pi*(.10+.80*q)));s.sun_rotation=math.radians(-62+124*q+25)
    CADA.append(e);camara(lambda t:((-700,-1200+20*t,300),(100,900,200+2*t),18,0))
def p_frio():
    sc=ini(W,SPP);nb=(.035,.05,.085);madrid(S+'/real/mad',nb);galaxia(sc,(.35,1,.42),75,1.5,1.4);x,n,l,b=mt('lejos',(.3,.33,.38),1);niebla(x,n,l,nb,1500,16000,.95);R_=2e5;malla('lejos',[(-R_,-R_,-160),(R_,-R_,-160),(R_,R_,-160),(-R_,R_,-160)],[(0,1,2,3)],x)
    for m in('sat','tej','copa'):
        n,l=nodos(bpy.data.materials[m]);b=n['Principled BSDF'];k=b.inputs['Base Color'].links[0].from_socket;q=n.new('ShaderNodeMix');q.data_type='RGBA';q.inputs[0].default_value=.82;l.new(k,q.inputs[6]);q.inputs[7].default_value=(.72,.78,.88,1);l.new(q.outputs[2],b.inputs['Base Color'])
    s=bpy.data.lights.new('s','SUN');o=bpy.data.objects.new('s',s);sc.collection.objects.link(o);s.energy=.55;s.color=(.55,.70,1);s.angle=.01;o.rotation_euler=Vector((-.6,-.35,.42)).to_track_quat('Z','Y').to_euler();ajusta(1.1);camara(lambda t:((-620+30*t,-1000,250),(200,900,150),20,0))
def p_madrid():
    sc=villa('qwantani_sunset_puresky',-70,1.0,(.55,.44,.36),.55);camara(lambda t:(lambda k:((mix(-1500,-560,k),mix(-1300,-560,k),mix(520,170,k)),(mix(200,420,k),mix(500,900,k),mix(0,20,k)),mix(26,24,k),mix(.05,-.02,k)))(ss(t,-1,DUR+1)))
def p_playa():
    sc=villa(rot=-120,nb=(.50,.56,.62),exp=.75);x,n,l,b=mt('mar',(.010,.075,.095),.05);b.inputs['IOR'].default_value=1.33;ge=n.new('ShaderNodeNewGeometry');h=None
    for e_,a in((.012,1.6),(.05,.55),(.21,.16)):
        z=n.new('ShaderNodeTexNoise');z.noise_dimensions='4D';z.inputs['Scale'].default_value=e_;z.inputs['Detail'].default_value=4;l.new(ge.outputs['Position'],z.inputs['Vector']);CADA.append(lambda t,z=z,e_=e_:setattr(z.inputs['W'],'default_value',t*(.35+e_*3)));q=mate(n,l,'MULTIPLY',z.outputs[0],a);h=q if h is None else mate(n,l,'ADD',h,q)
    bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=3;l.new(h,bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);niebla(x,n,l,(.50,.56,.62),3000,16000,.8);R_=6e4;malla('mar',[(-R_,-R_,-26),(R_,-R_,-26),(R_,R_,-26),(-R_,R_,-26)],[(0,1,2,3)],x)
    camara(lambda t:(lambda k:((mix(-3300,-2350,k),mix(-1500,-900,k),mix(16,62,k)),(300,mix(100,300,k),40),24,.02))(mix(.30,1,ss(t,-1,DUR+1))))
# ---------- avión ----------
def cabina(sc,mov):
    A=vacio('avion');pl=mt('panel',(.62,.61,.58),.55)[0];pl.node_tree.nodes['Principled BSDF'].inputs['Subsurface Weight'].default_value=0;go=mt('goma',(.10,.10,.11),.6)[0];N_=72;a=np.arange(N_)/N_*2*np.pi;se=lambda rx,rz:np.stack([rx*np.sign(np.cos(a))*np.abs(np.cos(a))**.55,rz*np.sign(np.sin(a))*np.abs(np.sin(a))**.55],1)
    def aro(ps,m):
        v=np.concatenate([np.column_stack([q[:,0],np.full(N_,y),q[:,1]]) for q,y in ps]);f=[(k*N_+i,k*N_+(i+1)%N_,(k+1)*N_+(i+1)%N_,(k+1)*N_+i) for k in range(len(ps)-1) for i in range(N_)];o=malla('aro',v,f,m,None,True);o.parent=A
    s=1/np.maximum(np.abs(np.cos(a))/2.4,np.abs(np.sin(a))/1.3);fu=np.stack([s*np.cos(a),s*np.sin(a)],1)
    aro([(fu,.93),(se(.225,.285),.985),(se(.205,.262),.985),(se(.185,.24),1.0),(se(.165,.215),1.05)],pl);aro([(se(.166,.216),1.05),(se(.150,.198),1.055),(se(.150,.198),1.10)],go)
    caja((-2.4,-1.2,1.15),(2.4,1.0,1.2),pl,0,A);caja((-2.4,-1.2,-1.0),(2.4,1.0,-.95),go,0,A);caja((-2.4,-1.25,-1),(2.4,-1.2,1.2),pl,0,A);caja((-2.45,-1.2,-1),(-2.4,1,1.2),pl,0,A)
    te=tex('asi','denim_fabric',.3,.95,(.25,.35,.62));cu=mt('cuero',(.09,.10,.13),.45)[0];q=caja((.62,.36,-.75),(.76,.90,.34),te,.06,A);q.rotation_euler=(0,.13,0);q=caja((.66,.44,.34),(.78,.82,.56),cu,.055,A);q.rotation_euler=(0,.13,0);caja((.575,.45,-.02),(.63,.82,.12),cu,.02,A)
    caja((.12,.42,-.262),(.58,.86,-.240),pl,.010,A)
    # zumo
    v,n,l,b=mt('vidrio',(.9,.95,1),.02);b.inputs['Alpha'].default_value=.13;torno([(0,0),(.028,0),(.034,.11),(.0325,.11),(.027,.004),(0,.004)],v,(.27,.63,-.240),pa=A);torno([(0,.006),(.0262,.006),(.0312,.084),(0,.085)],mt('zumo',(.95,.33,.012),.25)[0],(.27,.63,-.240),pa=A);tubo([(.27+.02,.63,-.225),(.27-.035,.64,-.085)],mt('paja',(.85,.08,.06),.4)[0],.0032).parent=A
    # ala
    al=mt('ala',(.62,.64,.67),.32,.4)[0];rt=[(-.2,2.2,-1.9),(-7.0,2.2,-1.9)];pt=[(-6.6,19,-1.1),(-8.2,19,-1.1)];v=[(*rt[0][:2],rt[0][2]),(*rt[1][:2],rt[1][2]),pt[1],pt[0]]+[(x,y,z-g) for (x,y,z),g in((rt[0],.45),(rt[1],.1),(pt[1],.04),(pt[0],.12))];o=malla('ala',v,[(0,3,2,1),(4,5,6,7),(0,4,7,3),(1,2,6,5),(2,3,7,6),(0,1,5,4)],al);o.parent=A;o=malla('punta',[(-6.6,19,-1.1),(-8.2,19,-1.1),(-9.3,19.5,.9),(-8.5,19.5,.9)],[(0,1,2,3)],mt('pt',(.65,.03,.03),.35)[0]);o.parent=A
    L_=bpy.data.lights.new('f','AREA');L_.energy=26;L_.size=1.2;L_.color=(1,.94,.86);o=bpy.data.objects.new('f',L_);sc.collection.objects.link(o);o.location=(-.4,-.5,1.05);o.parent=A;anima(A,mov);return A
def nubes_(z,umb=.52,esc=.00042):
    x,n,l,b=mt('nub',(1,1,1),1);b.inputs['Specular IOR Level'].default_value=0;ge=n.new('ShaderNodeNewGeometry');q=n.new('ShaderNodeTexNoise');q.inputs['Scale'].default_value=esc;q.inputs['Detail'].default_value=9;q.inputs['Roughness'].default_value=.6;l.new(ge.outputs['Position'],q.inputs['Vector']);k=n.new('ShaderNodeMapRange');k.inputs[1].default_value=umb;k.inputs[2].default_value=umb+.16;l.new(q.outputs[0],k.inputs[0])
    niebla(x,n,l,(.42,.54,.72),9000,60000,.9);tr=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');o=n['Material Output'];s=o.inputs[0].links[0].from_socket;l.new(k.outputs[0],mx.inputs[0]);l.new(tr.outputs[0],mx.inputs[1]);l.new(s,mx.inputs[2]);l.new(mx.outputs[0],o.inputs[0]);bp=n.new('ShaderNodeBump');bp.inputs['Distance'].default_value=900;bp.inputs['Strength'].default_value=1;l.new(q.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);R_=9e4
    for j in range(3):malla('nubes',[(-R_,-R_,z+130*j),(R_,-R_,z+130*j),(R_,R_,z+130*j),(-R_,R_,z+130*j)],[(0,1,2,3)],x)
def vuelo_(alt,v,cam,exp):
    sc=villa(rot=-100,nb=(.30,.42,.62),exp=exp,f=.8);sc.camera.data.clip_start=.03
    mov=lambda t:((-2600+v*t,-3300,alt(t)),(.015*math.sin(t*.7),.01*math.sin(t*.9),0));cabina(sc,mov)
    def c(t):p,m,le=cam(t);q=Vector(mov(t)[0]);return (q+Vector(p)+Vector((.002*temblor(t,1,2),0,.003*temblor(t,2,2))),q+Vector(m),le,0)
    camara(c);return sc
def p_vuelo():
    def c(t):
        a=ss(t,8.6,10.2)*(1-ss(t,13.6,15.0));k=ss(t,0,8);return ((mix(-.16,-.08,k)+.05*a,mix(.10,.34,k)-.16*a,mix(.12,.09,k)+.03*a),(mix(.14,.04,k)+.24*a,1.0-.35*a,mix(-.04,-.03,k)-.20*a),mix(27,34,k)-4*a)
    vuelo_(lambda t:5200,200,c,.2);nubes_(2500,.55)
def p_pista():
    vuelo_(lambda t:1250-52*t,210,lambda t:(lambda k:((mix(-.14,.0,k),mix(.10,.42,k),mix(.10,.12,k)),(mix(.02,.12,k),1.1,mix(-.10,-.16,k)),mix(27,33,k)))(ss(t,0,9)),.2)
# ---------- interiores ----------
def p_bunker(roto=False):
    sc=ini(W,SPP);co=tex('horm','concrete_wall_006',2.4,None,(.62,.62,.60));su=tex('suelo','concrete_wall_006',3,None,(.36,.35,.34));me_=tex('chapa','metal_plate',1.2,.45,(.42,.50,.44));te=tex('colchon','denim_fabric',.5,.95,(1.9,1.8,1.6));ne=mt('ne',(.03,.03,.03),.5)[0]
    X0,X1,Y=-2.2,3.4,1.9
    caja((X0,-Y,-.2),(X1,Y,0),su,0);caja((X0,-Y,2.5),(X1,Y,2.7),co,0);caja((X0-.2,-Y,0),(X0,Y,2.6),co,0)
    for s in(-1,1):caja((X0,s*Y-(0 if s>0 else .2),0),(X1,s*Y+(.2 if s>0 else 0),2.6),co,0)
    if not roto:
        caja((X1,-Y,0),(X1+.2,Y,2.6),co,0);caja((X1-.10,-.55,.08),(X1,.55,2.05),me_,.03);toro((X1-.18,0,1.08),.20,.018,ne,None,(0,math.pi/2,0))
        for a in range(3):cil((X1-.18,0,1.08),.011,.38,ne,None,(a*math.pi/3,0,0))
        for z in(.35,1.75):cil((X1-.10,-.58,z),.03,.22,ne)
    mc=mt('raya',(.10,.16,.34),.95)[0]
    for i,(x,y,rz,tl) in enumerate(((-.9,1.66,0,.10),(1.0,1.66,0,.13),(-.9,-1.66,0,-.10),(1.05,-1.66,0,-.13))):
        E=vacio();E.location=(x,y,.02);E.rotation_euler=(tl,0,.03*i);caja((-.88,-.10,0),(.88,.10,1.92),te,.07,E,5)
        for k in range(5):caja((-.89,-.104,.22+.36*k),(.89,.104,.25+.36*k),mc,.01,E)
    caja((-.3,-.95,0),(1.7,.55,.20),te,.08,None,5);gltf('barrel_03',(2.75,1.25,0),20,.9);gltf('portable_generator',(2.6,-1.3,0),200,.9)
    la=gltf('hanging_industrial_lamp',(1.6,0,2.5));L_=bpy.data.lights.new('b','POINT');L_.energy=62;L_.color=(1,.72,.42);L_.shadow_soft_size=.07;o=bpy.data.objects.new('b',L_);sc.collection.objects.link(o);o.location=(1.6,0,1.78);bpy.context.view_layer.update();bb=[(q.matrix_world@Vector(c)).z for q in bpy.data.objects if q.type=='MESH' and q.parent and (q.parent==la or q.parent.parent==la) for c in q.bound_box];print('LAMPARA',min(bb) if bb else None);o.location.z=(min(bb) if bb else 1.9)-.06
    w=bpy.data.worlds.new('w');sc.world=w;n,l=nodos(w);n['Background'].inputs[0].default_value=(.05,.07,.10,1);n['Background'].inputs[1].default_value=.25;ajusta(1.75);t1,t2=lin(1),lin(2)
    if roto:
        cielo_hdr('kloofendal_overcast_puresky',60,1.1,(1.0,.80,.58));L_.energy=0;sc.view_settings.exposure=1.5;R=random.Random(8);ti=tex('tierra','coast_sand_01',3,None,(.55,.45,.36));malla('t',[(X1-.4,-400,-.06),(600,-400,-6),(600,400,-6),(X1-.4,400,-.06)],[(0,1,2,3)],ti)
        for i in range(150):
            s=R.uniform(.05,.42)*(1 if i<110 else 2.6);x=X1+R.uniform(-.7,1.0) if i<60 else X1+R.uniform(1,46);q=bola((x,R.uniform(-3.4,3.4)*(1 if i<60 else 6),s*.2-(.05+max(0,x-X1)*.0099)),s,co,None,2,(1,R.uniform(.5,1),R.uniform(.4,.8)),(R.uniform(0,6),R.uniform(0,6),0));d=q.modifiers.new('d','DISPLACE');tx=bpy.data.textures.get('ro') or bpy.data.textures.new('ro','VORONOI');d.texture=tx;d.strength=s*.5
        for i in range(12):cil((X1+R.uniform(-.1,.5),R.uniform(-1.8,1.8),R.uniform(0,2.4)),.009,R.uniform(.5,1.3),ne,None,(R.uniform(-.5,.5),R.uniform(.9,1.9),0),10)
        camara(lambda t:((mix(-1.75,-1.45,t/DUR),.15,1.28),(4,mix(-.1,.05,t/DUR),1.30),20,0));return
    def e(t):q=max(0,t-t2-.2);L_.energy=62*(1 if q==0 else (.25+.75*(math.sin(q*23)*math.sin(q*9.7+1)>-.25)));sw=.05*math.sin(t*2)*ss(t,t2,t2+1);la.rotation_euler=(sw*2,sw,0);o.location.y=-1.4*sw
    CADA.append(e);camara(lambda t:(lambda k:((mix(-1.7,-.55,k),mix(.35,.0,k),mix(1.18,1.30,k)+.006*temblor(t,1)*(t>t2)),(3.4,mix(-.35,0,k),mix(1.02,1.10,k)),mix(19,25,k),mix(-.03,0,k)))(ss(t,0,DUR)))
def p_bunker2():p_bunker(True)
def piso(sc,k='floor_tiles_06',e=1.0,h='lythwood_room',rot=60,f=1.0,pared=True):
    cielo_hdr(h,rot,f);m=tex('piso',k,e);malla('piso',[(-9,-9,0),(9,-9,0),(9,9,0),(-9,9,0)],[(0,1,2,3)],m)
    if pared:caja((-9,1.75,0),(9,1.9,2.8),mt('pared',(.60,.56,.50),.9)[0],0);caja((-9,1.725,0),(9,1.752,.11),mt('rodapie',(.72,.70,.66),.4)[0],.006)
def p_barreno():
    sc=ini(W,SPP);piso(sc);me_=mt('zinc',(.50,.52,.54),.34,1)[0];B=vacio();R0=.34;torno([(0,.012),(.25,.012),(.262,.0),(.268,.012),(R0,.225),(.352,.232),(.354,.243),(.343,.246),(.332,.235),(.258,.022),(0,.020)],me_,pa=B)
    for s in(-1,1):tubo([(s*(.345+.055*math.sin(q*math.pi)),-.07+.14*q,.185) for q in [i/20 for i in range(21)]],me_,.007).parent=B
    tb=lin(1)+.10;X=lambda t:-1.75+(1.62*ss(t,1.3,tb+.55) if t<tb else 1.62*ss(tb,1.3,tb+.55));v0=(X(tb-.001)-X(tb-.05))/.049
    anima(B,lambda t:((X(t),0,0),(0,0,0)));nr,na=26,72;rr=np.linspace(0,1,nr);aa=np.arange(na)/na*2*np.pi;RR,AA=np.meshgrid(rr,aa,indexing='ij');i=np.arange(nr*na).reshape(nr,na);f_=np.stack([i[:-1],i[1:],np.roll(i[1:],-1,1),np.roll(i[:-1],-1,1)],-1).reshape(-1,4);a,n,l,b=mt('agua',(.55,.80,.85),.02);b.inputs['Transmission Weight'].default_value=.85;b.inputs['IOR'].default_value=1.33;b.inputs['Base Color'].default_value=(.45,.74,.82,1);wa=malla('agua',np.zeros((nr*na,3)),f_,a,None,True)
    n,l=nodos(a);b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(.965,.99,1,1);b.inputs['Transmission Weight'].default_value=1;b.inputs['Roughness'].default_value=.015
    # la sombra del agua deja pasar la luz (si no, los charcos salen negros)
    lp=n.new('ShaderNodeLightPath');tr=n.new('ShaderNodeBsdfTransparent');tr.inputs[0].default_value=(.90,.93,.94,1);mx=n.new('ShaderNodeMixShader');l.new(mate(n,l,'MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),mx.inputs[0]);l.new(b.outputs[0],mx.inputs[1]);l.new(tr.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0])
    w2=malla('agua2',np.zeros((3,3)),[(0,1,2)],a,None,True);w2.location=(X(tb),0,0);NQ=len([q for q in os.listdir(S+'/agua') if q.endswith('.npz')])
    def e(t):
        u=t-tb;wa.hide_render=u>=0;w2.hide_render=u<0
        if u<0:
            A_=.05*math.sin(max(0,t-1.3)*7)*math.exp(-max(0,t-1.3)*1.1)*(t>1.3)-.035*ss(t,1.3,2.2)*(1-ss(t,2.4,3.4));nv=.163;rm=.258+(R0-.262)*(nv/.23)-.004;x=RR*np.cos(AA);y=RR*np.sin(AA);z=nv+A_*x*(1+.35*x*x)+.0025*np.sin(x*14+t*9)*np.cos(y*12-t*7);v=np.column_stack([(x*rm).ravel()+X(t),(y*rm).ravel(),z.ravel()]).astype(np.float32);wa.data.vertices.foreach_set('co',v.ravel());wa.data.update();return
        q=np.load(f"{S}/agua/{min(NQ-1,int(round(u*24))):03d}.npz");o=malla('aq',q['v'],q['f'][:,::-1],a,None,True);v=w2.data;w2.data=o.data;bpy.data.objects.remove(o);bpy.data.meshes.remove(v)
    CADA.append(e);e(0);ajusta(.35);L_=bpy.data.lights.new('v','AREA');L_.energy=60;L_.size=1.4;L_.color=(1,.95,.88);o=bpy.data.objects.new('v',L_);sc.collection.objects.link(o);o.location=(-1.5,-1.6,2.3);o.rotation_euler=(Vector((-1.5,-1.6,2.3))-Vector((.2,.2,0))).to_track_quat('Z','Y').to_euler()
    camara(lambda t:(lambda k:((mix(-.75,.42,k),mix(-1.45,-1.80,k),mix(.74,.90,k)),(mix(-1.2,.40,k),.1,mix(.12,.10,k)),32,0))(ss(t,1.1,tb+.6)))
def p_peso():
    sc=ini(W,SPP);piso(sc,e=.8,rot=200);vi=mt('vid',(.05,.06,.07),.06)[0];vi.node_tree.nodes['Principled BSDF'].inputs['Coat Weight'].default_value=1;cr=mt('crr',(.72,.73,.75),.2,1)[0];E=vacio();caja((-.17,-.17,.018),(.17,.17,.032),vi,.012,E,5)
    for x in(-.12,.12):
        for y in(-.12,.12):cil((x,y,.01),.022,.018,cr,E)
    for s in(-1,1):caja((s*.085-.045,-.06,.0322),(s*.085+.045,.13,.0338),cr,.001,E)
    caja((-.062,-.155,.0322),(.062,-.095,.0335),mt('pan',(.10,.13,.10),.15)[0],.004,E);c=bpy.data.curves.new('num','FONT');c.size=.044;c.align_x='CENTER';c.align_y='CENTER';o=bpy.data.objects.new('num',c);sc.collection.objects.link(o);o.location=(0,-.125,.0340);o.parent=E;c.materials.append(luz('led',(.35,1,.45),7))
    m=gltf('vintage_suitcase',(0,.045,.034),0);bpy.context.view_layer.update();v=[q.matrix_world@Vector(k) for q in bpy.data.objects if q.type=='MESH' and q.name.startswith('vintage_suit') for k in q.bound_box];d=[max(a[i] for a in v)-min(a[i] for a in v) for i in range(3)];print('MALETA',d);s=.40/max(d);m.scale=(s,)*3;t2=lin(2)
    def e(t):
        k=ss(t,t2+2.0,t2+4.6);w=70+.24*k+(.003*math.sin(t*31) if 0<k<1 else 0);c.body=f'{w:.2f}'.replace('.',',')
    CADA.append(e);ajusta(.35);L_=bpy.data.lights.new('v','AREA');L_.energy=26;L_.size=1.1;o=bpy.data.objects.new('v',L_);sc.collection.objects.link(o);o.location=(-1.1,-.7,1.6);o.rotation_euler=Vector((-1.1,-.7,1.6)).to_track_quat('Z','Y').to_euler();q=sc.camera.data;q.clip_start=.01;q.dof.use_dof=True;q.dof.aperture_fstop=5
    camara(lambda t:(lambda k:((mix(-.52,-.05,k),mix(-.98,-.46,k),mix(.62,.40,k)),(0,mix(.02,-.105,k),mix(.12,.035,k)),38,0))(ss(t,.8,t2+2.2)))
def p_siglo():
    sc=ini(W,SPP);cielo_hdr('lythwood_room',150,.8);malla('mesa',[(-3,-3,0),(3,-3,0),(3,3,0),(-3,3,0)],[(0,1,2,3)],tex('mad','laminate_floor_02',1.1,.35));m=gltf('alarm_clock_01',(0,0,0),0);bpy.context.view_layer.update();v=[q.matrix_world@Vector(k) for q in bpy.data.objects if q.type=='MESH' and q.parent for k in q.bound_box];lo=[min(a[i] for a in v) for i in range(3)];hi=[max(a[i] for a in v) for i in range(3)];print('RELOJ',lo,hi,[q.name for q in bpy.data.objects if q.type=='MESH']);H=hi[2]-lo[2]
    for mm in bpy.data.materials:
        print('MAT',mm.name)
        if 'glass' in mm.name.lower():b=mm.node_tree.nodes['Principled BSDF'];[mm.node_tree.links.remove(k) for k in list(b.inputs['Alpha'].links)];b.inputs['Alpha'].default_value=.08;b.inputs['Transmission Weight'].default_value=0
    L_=bpy.data.lights.new('v','AREA');L_.energy=9;L_.size=.5;L_.color=(1,.86,.68);o=bpy.data.objects.new('v',L_);sc.collection.objects.link(o);o.location=(-.7,-.7,.8);o.rotation_euler=Vector((-.7,-.7,.7)).to_track_quat('Z','Y').to_euler();ajusta(.3);q=sc.camera.data;q.clip_start=.01;q.dof.use_dof=True;q.dof.aperture_fstop=2.8
    camara(lambda t:(lambda k:((mix(.75,.12,k)*H*2.2,-mix(3.4,2.2,k)*H,mix(1.25,.85,k)*H),(mix(-.35,-.28,k)*H,0,.5*H),46,0))(ss(t,-1,DUR+1)))
# ---------- Polo Sur ----------
def base(sc,agua=False):
    R_=np.random.default_rng(2);n_=220;g=np.linspace(-1,1,n_);g=np.sign(g)*np.abs(g)**2.2*420;GX,GY=np.meshgrid(g,g);Z=sum(a*np.sin(GX*k+p)*np.cos(GY*k*.8+q) for a,k,p,q in((.55,.031,1,2),(.16,.13,.3,1),(.05,.37,2,.5),(.018,1.1,1,.1)));r=np.hypot(GX,GY);Z*=np.clip((r-3)/14,.06,1);i=np.arange(n_*n_).reshape(n_,n_);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4);ni=tex('nieve','snow_02',2.2,None,(1.05,1.08,1.14),1.4);malla('nieve',np.column_stack([GX.ravel(),GY.ravel(),Z.ravel()]),f,ni,None,True)
    ro=mt('rj',(.55,.035,.02),.42)[0];gr=mt('gri',(.33,.35,.37),.5)[0];bl=mt('blan',(.70,.72,.74),.5)[0];vi=mt('ven',(.03,.05,.07),.05)[0]
    for (x,y,w_,d,h,m) in((9,17,13,4.6,3.0,ro),(24.5,20,9,4.2,2.8,bl),(-9,24,8,4,2.6,ro)):
        z=1.5
        for a in np.arange(x+.7,x+w_,2.6):
            for b_ in(y+.4,y+d-.4):caja((a-.09,b_-.09,-1),(a+.09,b_+.09,z),gr,.01)
        caja((x,y,z),(x+w_,y+d,z+h),m,.12);caja((x-.08,y-.08,z+h-.03),(x+w_+.08,y+d+.08,z+h+.16),gr,.05)
        for a in np.arange(x+1.1,x+w_-1,2.0):caja((a,y-.03,z+1.15),(a+1.0,y+.05,z+1.95),vi,.05);caja((a-.06,y-.02,z+1.09),(a+1.06,y+.02,z+2.01),bl,.03)
        for a in np.arange(x+.5,x+w_,1.0):caja((a-.025,y-.02,z+.1),(a+.025,y+.01,z+h-.1),gr,0)
    for k in range(6):caja((7.9-.3*k,18,1.35-.27*k),(8.4-.3*k,19.4,1.42-.27*k),gr,.01)
    cil((22.5,19,5),.06,10,gr);[tubo([(22.5,19,9.6-1.1*k),(22.5+a*7,19+b*7,0)],gr,.012) for k in range(2) for a,b in((-.7,-.7),(.9,-.3),(-.1,.9))]
    pf=[(1.9*math.sin(a),-1.9*math.cos(a)*.42) for a in np.linspace(0,1.25,20)];d=torno(pf,bl,(27,21,5.6));d.rotation_euler=(-.75,.35,0)
    # poste ceremonial: franjas y bola de espejo
    P0=(1.9,4.6)
    for k in range(9):cil((*P0,.06+.12*k),.052,.121,ro if k%2 else bl)
    bola((*P0,1.32),.19,mt('espejo',(.9,.9,.92),.02,1)[0])
    for k in range(9):
        a=k/9*2*math.pi+.3;x,y=P0[0]+2.5*math.cos(a),P0[1]+2.5*math.sin(a)
        if y<3.2:continue
        cil((x,y,1.2),.02,2.4,gr);c=[(.55,.03,.02),(.03,.10,.42),(.72,.70,.66),(.70,.45,.02),(.03,.28,.10)];q=np.linspace(0,1,14);v=[(x+.75*s,y+.07*math.sin(s*8+k)*s,2.36-.5*h) for h in(0,1) for s in q];malla('ban',v,[(j,j+1,14+j+1,14+j) for j in range(13)],mt(f'b{k}',c[k%5],.8)[0],None,True)
    gltf('barrel_03',(5.6,8.6,0),0);gltf('barrel_03',(6.4,8.9,0),70)
    # mesita de madera con la taza y la maleta en la nieve
    ma=tex('mdr','laminate_floor_02',.9,.7,(.62,.48,.36));caja((-.34,-.24,.50),(.34,.24,.535),ma,.008)
    for x in(-.29,.29):
        for y in(-.19,.19):caja((x-.022,y-.022,-.1),(x+.022,y+.022,.5),ma,.004)
    return R_
def p_antar():
    sc=ini(W,SPP);cielo_hdr('kloofendal_48d_partly_cloudy_puresky',95,.9,(.86,.95,1.12));base(sc);taza((0,-.02,.535),1.0).rotation_euler=(0,0,2.5);m=gltf('vintage_suitcase',(1.15,.75,.02),-28);t1=3.446;D0=next(p for p in json.load(open(S+'/out/linea.json'))['planos'] if p['id']=='polo')['dur'];q=sc.camera.data;q.clip_start=.02;q.dof.use_dof=True;q.dof.aperture_fstop=4;ajusta(.12);v=[]
    def c(t):
        a=ss(t,D0-.9,D0+1.9);b=ss(t,D0+7.6,D0+10.5);j=.012*math.sin(max(0,t-t1-.9)*30)*math.exp(-max(0,t-t1-.9)*5)*(t>t1+.9)
        p=Vector((mix(-.42,-.30,t/D0 if t<D0 else 1),-.62,.74)).lerp(Vector((.35,-1.5,.95)),a).lerp(Vector((1.0,-3.2,2.1)),b);m_=Vector((.10,.35,.60)).lerp(Vector((1.25,1.2,.42)),a).lerp(Vector((7,14,1.7)),b);return (p+Vector((j,0,j*.4)),m_+Vector((0,0,j)),mix(28,24,a),0)
    camara(c)
def p_hundido():
    sc=ini(W,SPP);base(sc);w=bpy.data.worlds.new('w');sc.world=w;n,l=nodos(w);tc=n.new('ShaderNodeTexCoord');s=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs[0],s.inputs[0]);cr=n.new('ShaderNodeValToRGB');q=cr.color_ramp.elements;q[0].position=.45;q[0].color=(.004,.030,.050,1);q[1].position=1;q[1].color=(.05,.32,.42,1);l.new(mate(n,l,'ADD',mate(n,l,'MULTIPLY',s.outputs[2],.5),.5),cr.inputs[0]);l.new(cr.outputs[0],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=1.0
    T=taza((0,-.02,.535),1,lleno=False);m=gltf('vintage_suitcase',(1.15,.75,.35),-28)
    for x in list(bpy.data.materials):
        if x.use_nodes and x.node_tree.nodes.get('Material Output') and x.node_tree.nodes['Material Output'].inputs[0].links:niebla(x,*nodos(x),(.010,.085,.120),.5,34,1.0)
    s=bpy.data.lights.new('s','SUN');o=bpy.data.objects.new('s',s);sc.collection.objects.link(o);s.energy=2.2;s.color=(.30,.80,1);s.angle=.35;o.rotation_euler=Vector((-.25,-.2,1)).to_track_quat('Z','Y').to_euler();anima(T,lambda t:((.04*math.sin(t*.6),-.02,.62+.05*t+.02*math.sin(t*1.3)),(.5*math.sin(t*.5+.4),.45*math.sin(t*.4),2.5+.12*t)));anima(m,lambda t:((1.15+.05*t,.75,.45+.09*t),(.25*math.sin(t*.45),.2*math.sin(t*.38+1),-.5+.05*t)))
    a,n,l,b=mt('burb',(1,1,1),.02);b.inputs['Alpha'].default_value=.35;b.inputs['Metallic'].default_value=1;R=random.Random(6)
    for i in range(170):
        s=R.uniform(.003,.018);x,y,z=R.uniform(-1.4,3.5),R.uniform(-.3,5),R.uniform(-1.5,2.5);w=R.uniform(.25,.5);o=bola((x,y,z),s,a,None,2);anima(o,lambda t,x=x,y=y,z=z,w=w,i=i:((x+.05*math.sin(t*2+i),y,z+w*t),None))
    ajusta(.55);q=sc.camera.data;q.clip_start=.02;q.dof.use_dof=True;q.dof.aperture_fstop=5;camara(lambda t:(lambda k:((mix(-.40,.3,k),mix(-.75,-2.6,k),mix(.70,1.5,k)),(mix(.12,3.2,k),mix(.6,9,k),mix(.68,1.7,k)),mix(28,22,k),.04*math.sin(t*.7)))(ss(t,lin(2)-1.2,DUR)))
