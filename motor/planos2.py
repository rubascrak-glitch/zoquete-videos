"""Resto de planos del vídeo 01 (planeta, maqueta, espacio). Lo carga planos.py cuando el plano no está allí."""
import sys,os
def monta(g):
    globals().update({k:v for k,v in g.items() if not k.startswith('__')})
    for k,f in list(globals().items()):
        if k.startswith('p_'):P[k[2:]]=f
    import planos3;planos3.monta({**g,**{k:v for k,v in globals().items() if not k.startswith('__')}})
lin=lambda i:L['lin'][min(i,len(L['lin'])-1)][0]
def esf(la,lo,r=1.0,rot=0):a,b=math.radians(la),math.radians(lo+rot);return Vector((r*math.cos(a)*math.cos(b),r*math.cos(a)*math.sin(b),r*math.sin(a)))
def tubo(pts,m,r=.004,t0=None,t1=None):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=2;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for q,p in zip(s.points,pts):q.co=(*p,1)
    o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);c.materials.append(m);o.visible_shadow=False
    if t0 is not None:
        for v,t in((0,t0),(1,t1)):c.bevel_factor_end=v;c.keyframe_insert('bevel_factor_end',frame=t*FPS)
    return o
def aparece(o,t0,t1=.35):
    s=o.scale.copy()
    for v,t in((1e-3,t0),(1,t0+t1)):o.scale=s*v;o.keyframe_insert('scale',frame=t*FPS)
def cara(la,lo,rot):
    """marca pegada al globo: visible solo si mira a cámara"""
    def f(t):
        p=esf(la,lo,1.01,rot(t));c=bpy.context.scene.camera.matrix_world.translation;return p,cl((p.normalized().dot((c-p).normalized())-.12)*8)
    return f
gira=lambda T,f:anima(T,lambda t:((0,0,0),(0,0,math.radians(f(t)))))
# ---------- planeta ----------
def p_planetabus():
    sc,T,NU=globo((-.5,-.8,.3),centro=(-.6,1,.0),giro=30);ajusta(.25);f=lambda t:-92+6*t+3*ss(t,2,DUR)*t;gira(T,f);marca('MADRID',cara(40.4,-3.7,f))
    camara(lambda t:(lambda k:((mix(.15,.9,k),mix(-1.95,-4.4,k),mix(1.35,.9,k)),(0,0,mix(.45,0,k)),40,mix(.1,-.05,k)))(ss(t,.2,DUR)))
def p_suave():
    sc,T,NU=globo((-.6,-.75,.3),centro=(-.75,1,.1),giro=20);ajusta(.25);am=luz('am',(1,.55,.08),5);anillo(0,1.035,am);D=DUR
    f=lambda t:-140+16*(min(t,D-3)-min(t,D-3)**2/2/(D-3));gira(T,f)
    for j in range(3):o=punto(am,.018-.004*j);anima(o,lambda t,j=j:(esf(0,-150-j*3.2+34*(min(t,D-3)-min(t,D-3)**2/2/(D-3)),1.035),None))
    camara(lambda t:((mix(.9,.3,t/D),mix(-3.6,-3.2,t/D),.55),(-.62,0,0),40,-.06))
def p_barras():
    sc,T,NU=globo((-.5,-.82,.28),centro=(-.8,1,0),giro=30);ajusta(.25);T.rotation_euler=(0,0,math.radians(-95));bl=luz('bl',(.75,.9,1),2.6)
    NU.rotation_mode='XYZ';anima(NU,lambda t:((0,0,0),(0,0,math.radians(13*t))))
    R=random.Random(3)
    for i in range(90):
        la=R.uniform(-66,66);l0=R.uniform(-215,-55);n=R.uniform(9,24);o=tubo([esf(la,j*n/12,1.012+.010*(i%3)) for j in range(13)],bl,.0011);w=17*R.uniform(.75,1.3);anima(o,lambda t,l0=l0,w=w:((0,0,0),(0,0,math.radians(l0+w*t))))
    camara(lambda t:((mix(-.5,.4,t/DUR),mix(-3.0,-2.6,t/DUR),mix(.7,.4,t/DUR)),(-.45,0,0),40,.05))
def p_escape():
    sc,T,NU=globo((-.75,-.45,.35),centro=(.2,1,.35),giro=60);ajusta(.25);f=lambda t:-88+1.2*t;gira(T,f);az=luz('az',(.12,.6,1),4);ro=luz('ro',(1,.07,.02),4)
    a=[esf(10,-88+3+q*46,1.005+q*q*2.1+q*.02) for q in [i/60 for i in range(61)]];tubo(a,az,.006,lin(1),lin(1)+3.4)
    b=[esf(10,-88+3+q*17,1.004+.045*math.sin(q*math.pi)) for q in [i/40 for i in range(41)]];tubo(b,ro,.007,lin(0)+.6,lin(0)+2.2)
    marca('ESPACIO',lambda t:(a[34],ss(t,lin(1)+1.6,lin(1)+2.1)));marca('TÚ',lambda t:(b[24],ss(t,1.5,2)))
    camara(lambda t:(lambda k:((mix(.35,.9,k),mix(-1.75,-3.3,k),mix(.62,.95,k)),(mix(.42,.55,k),mix(-.7,-.1,k),mix(.28,.22,k)),36,-.08))(ss(t,lin(1)-1,lin(1)+2.5)))
def p_circulos():
    sc,T,NU=globo((-.5,-.7,.5),centro=(-.8,1,.1),giro=30);ajusta(.25);f=lambda t:-100+4*t;gira(T,f);am=luz('am',(1,.55,.08),5);az=luz('az',(.12,.6,1),5);bl=luz('bl',(.9,.95,1),5)
    t1,t2,t3=lin(1),lin(2),lin(3)
    for la,m,t0,w in((0,am,.3,30),(20,am,1.1,30),(40.4,az,1.9,30),(60,az,2.7,30),(75,bl,3.5,30),(85,bl,4.3,30)):
        aparece(anillo(la,1.035,m,.0045),t0);o=punto(m,.02);anima(o,lambda t,la=la,w=w:(esf(la,-150+w*t,1.035),None));aparece(o,t0)
    marca('POLO',lambda t:((0,0,1.05),ss(t,t2+.1,t2+.5)))
    camara(lambda t:(lambda k:((mix(.4,.15,k),mix(-3.5,-1.55,k),mix(.9,2.75,k)),(mix(-.45,-.12,k),0,mix(.15,.55,k)),40,-.05))(ss(t,t1+1.5,t3)))
def p_pollo():
    sc,T,NU=globo((-.7,.35,-.6),centro=(-.5,.3,1),giro=30);ajusta(.35);gira(T,lambda t:20-22*t);ro=luz('ro',(1,.35,.05),5);bpy.ops.mesh.primitive_cylinder_add(radius=.006,depth=.5,location=(0,0,-1.2));bpy.context.object.data.materials.append(ro);bpy.context.object.visible_shadow=False
    for r in(.05,.12):anillo(-math.degrees(math.acos(r)),1.02,ro,.004)
    camara(lambda t:((mix(1.0,.7,t/DUR),-1.2,-2.7),(-.25,0,-.35),40,.1+.02*t))
def p_bulto():
    sc,T,NU=globo((-.6,-.75,.25),centro=(-.75,1,.05),giro=25);ajusta(.25);A=next(o for o in sc.objects if o.type=='MESH' and o.data.materials[0].name=='atm');az=luz('az',(.12,.6,1),4);am=luz('am',(1,.5,.06),4);t1,t3=lin(1),lin(3);anillo(0,1.12,az,.006)
    w=lambda t:-120+26*t if t<t3 else -120+26*t3+4*(1-math.exp(-(t-t3)*6));gira(T,w)
    q=lambda t:ss(t,1.2,3.4)
    def e(t):
        for o in(T,A):o.scale=(1+.07*q(t),1+.07*q(t),1-.09*q(t))
    CADA.append(e)
    tubo([(0,0,0.92),(0,0,1.35)],am,.004);tubo([(0,0,-.92),(0,0,-1.35)],am,.004)
    marca('ECUADOR',lambda t:((.55,-.97,0),ss(t,t1,t1+.5)));marca('POLOS',lambda t:((0,0,1.0),ss(t,t1+3.2,t1+3.7)))
    camara(lambda t:((mix(.5,-.3,t/DUR),mix(-4.4,-3.9,t/DUR),mix(.5,.25,t/DUR)),(-.35,0,0),40,-.03))
def p_sol_grande():
    sc=ini(W,SPP);galaxia(sc,(-.3,1,.2),30);x,n,l,b=mt('sol');n.remove(b);e=n.new('ShaderNodeEmission');l.new(e.outputs[0],n['Material Output'].inputs[0]);z=n.new('ShaderNodeTexNoise');z.noise_dimensions='4D';z.inputs['Scale'].default_value=1.6;z.inputs['Detail'].default_value=9;z.inputs['Roughness'].default_value=.68;z.inputs['Distortion'].default_value=1.2;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],z.inputs['Vector'])
    c=n.new('ShaderNodeValToRGB');E=c.color_ramp.elements;E[0].position=.36;E[0].color=(.35,.012,.0,1);E[1].position=.66;E[1].color=(3.2,1.5,.35,1);E.new(.5).color=(1.0,.13,.004,1);l.new(z.outputs[0],c.inputs[0]);l.new(c.outputs[0],e.inputs[0]);e.inputs[1].default_value=1.15;CADA.append(lambda t:setattr(z.inputs['W'],'default_value',t*.10))
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=5,location=(-5.6,3.5,0));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(x);anima(o,lambda t:((-5.6,3.5,0),(0,.1,t*.02)))
    a,n,l,b=mt('cor');n.remove(b);g=n.new('ShaderNodeNewGeometry');d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';l.new(g.outputs['Incoming'],d.inputs[0]);l.new(g.outputs['Normal'],d.inputs[1]);em=n.new('ShaderNodeEmission');em.inputs[0].default_value=(1,.33,.05,1);em.inputs[1].default_value=2.2;tr=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');l.new(mate(n,l,'MULTIPLY',mate(n,l,'POWER',mate(n,l,'ABSOLUTE',d.outputs['Value']),3.2),mate(n,l,'SUBTRACT',1,g.outputs['Backfacing'])),mx.inputs[0]);l.new(tr.outputs[0],mx.inputs[1]);l.new(em.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=64,radius=6.6,location=(-5.6,3.5,0));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(a);o.visible_shadow=False
    m,n,l,b=mt('ti');i=n.new('ShaderNodeTexImage');i.image=bpy.data.images.load(S+'/real/nasa/dia_10k.jpg');l.new(i.outputs[0],b.inputs['Base Color']);bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=.16,location=(2.3,-1.0,.25));T=bpy.context.object;bpy.ops.object.shade_smooth();T.data.materials.append(m);s=bpy.data.lights.new('s','SUN');q=bpy.data.objects.new('s',s);sc.collection.objects.link(q);s.energy=5;q.rotation_euler=Vector((-1,.3,0)).to_track_quat('Z','Y').to_euler();anima(T,lambda t:((2.3,-1.0,.25),(0,0,t*.25)))
    ajusta(.1);marca('TIERRA',lambda t:((2.3,-1.0,.25),ss(t,.4,.9)));camara(lambda t:((mix(1.7,.9,t/DUR),mix(-8.6,-9.4,t/DUR),.6),(mix(.4,-.1,t/DUR),0,0),34,.03))
def p_luna():
    sc,T,NU=globo((-.8,-.5,.25),centro=(-.5,1,.1),giro=30);ajusta(.3);gira(T,lambda t:-60+3*t);luna((1.35,-3.3,-.35),.5,40);camara(lambda t:((mix(1.0,.55,t/DUR),mix(-5.6,-5.1,t/DUR),mix(-.15,.15,t/DUR)),(mix(.5,.25,t/DUR),0,0),40,.04))
def p_siglos():
    sc,T,NU=globo((-.7,-.6,.3),centro=(-.7,1,.1),giro=30);ajusta(.25);n,l=nodos(bpy.data.materials['tierra']);h=next(q for q in n if q.type=='HUE_SAT');h.inputs[1].default_value=.5;h.inputs[0].default_value=.485;n['Principled BSDF'].inputs['Emission Strength'].default_value=0
    for k in list(n['Principled BSDF'].inputs['Emission Strength'].links):l.remove(k)
    n['Principled BSDF'].inputs['Emission Strength'].default_value=0;gira(T,lambda t:60+11*t);luna((2.4,3.0,.75),.42,60);camara(lambda t:((mix(.2,.75,t/DUR),mix(-3.5,-4.0,t/DUR),mix(.7,.2,t/DUR)),(mix(-.5,.45,ss(t,3,9)),0,.05),40,-.05))
def p_final():
    sc,T,NU=globo((-.45,-.88,.25),centro=(.5,1,.15),giro=-30);ajusta(.3);gira(T,lambda t:-70+3*t);m=luna((-.82,-2.3,.12),.52,30);m.visible_shadow=False;x=m.data.materials[0];n,l=nodos(x);b=n['Principled BSDF'];z=n.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=5;z.inputs['Detail'].default_value=8;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs['Object'],z.inputs['Vector']);u=n.new('ShaderNodeValue');u.outputs[0].default_value=0;kr=n.new('ShaderNodeMapRange');l.new(z.outputs[0],kr.inputs[0]);kr.inputs[1].default_value=-1;kr.inputs[2].default_value=-.7;l.new(kr.outputs[0],b.inputs['Alpha']);t2=lin(1)+2.3
    def e(t):q=-1+2.0*ss(t,t2,t2+1.7);kr.inputs[1].default_value=q;kr.inputs[2].default_value=q+.3
    CADA.append(e)
    camara(lambda t:((mix(.1,.35,t/DUR),mix(-5.9,-5.2,t/DUR),.2),(mix(-.15,.1,t/DUR),0,.05),40,.03))
def p_estacion():
    sc,T,NU=globo((-.45,-.85,.35),centro=(0,1,.4),giro=70);ajusta(.3);gira(T,lambda t:-150+2.6*t);sc.camera.data.clip_start=.001;a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=S+'/real/nasa/iss/iss.glb');nu=[o for o in bpy.data.objects if o not in a];e=bpy.data.objects.new('iss',None);sc.collection.objects.link(e)
    for o in nu:
        if o.parent is None:o.parent=e
    e.scale=(.0011,)*3;C=Vector((0,-1.42,.42))
    anima(e,lambda t:((C.x+.006*t,C.y,C.z),(math.radians(28),math.radians(12+.6*t),math.radians(24+1.4*t))));t2=lin(2)
    camara(lambda t:(lambda k,q:((mix(-.10,.09,k),mix(-1.60,-1.545,k),mix(.50,.52,k)),(mix(.02,.05,k),-1.0,mix(.29,.16,q)+.0),mix(30,26,q),.08-.1*k))(t/DUR,ss(t,t2,t2+2)))
# ---------- maqueta con el mar de verdad ----------
def maqueta(kf,foco=6.5,f=.3,gh=-150,seco=True):
    """kf(t): 0 = Tierra girando, 1 = parada. El nivel del mar sale de la fuerza centrífuga perdida y conserva el volumen de agua."""
    sc=ini(W,SPP);D=np.fromfile(os.path.join(os.path.dirname(os.path.abspath(__file__)),'datos/relieve.bin'),'<i2').reshape(720,1440).astype(np.float32);galaxia(sc,(.45,1,.12),62,1.1,1.2,'qwantani_late_afternoon_puresky',-36+gh,.9)
    H,Wd=D.shape;la=np.radians(90-(np.arange(H)+.5)/4);X=(np.arange(Wd)+.5)/Wd*36-18;Y=9-(np.arange(H)+.5)/H*18;GX,GY=np.meshgrid(X,Y);E_=6e-5;Z=np.where(D>0,D*E_+.012,D*E_-.012);v=np.column_stack([GX.ravel(),GY.ravel(),Z.ravel()]);i=np.arange(H*Wd).reshape(H,Wd);f_=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1,4)
    x,n,l,b=mt('rel',r=.85);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+'/real/nasa/dia_10k.jpg');t.interpolation='Cubic';h=n.new('ShaderNodeHueSaturation');h.inputs[1].default_value=1.05;h.inputs[2].default_value=1.7;l.new(t.outputs[0],h.inputs[4])
    # fondo marino al descubierto: barro y arena, más oscuro cuanto más hondo
    at=n.new('ShaderNodeAttribute');at.attribute_name='tono';nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=2.2;nz.inputs['Detail'].default_value=9;ge=n.new('ShaderNodeNewGeometry');l.new(ge.outputs['Position'],nz.inputs['Vector']);cr=n.new('ShaderNodeValToRGB');q=cr.color_ramp.elements;q[0].position=0;q[0].color=(.50,.37,.21,1);q[1].position=1;q[1].color=(.10,.075,.055,1);q.new(.45).color=(.27,.19,.115,1);l.new(mate(n,l,'ADD',at.outputs[2],mate(n,l,'MULTIPLY',mate(n,l,'SUBTRACT',nz.outputs[0],.5),.55)),cr.inputs[0])
    mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(mate(n,l,'GREATER_THAN',at.outputs[2],.0001),mx.inputs[0]);l.new(h.outputs[0],mx.inputs[6]);l.new(cr.outputs[0],mx.inputs[7]);l.new(mx.outputs[2],b.inputs['Base Color'])
    ca=(D[1:,:-1]+D[1:,1:]+D[:-1,1:]+D[:-1,:-1])/4;malla('relieve',v,f_,x,np.column_stack([(GX.ravel()+18)/36,(GY.ravel()+9)/18]),True,np.clip(-ca/6500,0,1).ravel())
    A=np.cos(la);s2=np.sin(la)**2;hist=[np.sort(r_) for r_ in D];vol=sum(a*np.clip(-r_,0,None).sum() for a,r_ in zip(A,D))
    def nivel(k):
        lo,hi=-12000,3000
        for _ in range(26):
            c=(lo+hi)/2
            if (A[:,None]*np.clip(c+21400*k*s2[:,None]-D,0,None)).sum()>vol:hi=c
            else:lo=c
        return c+21400*k*s2
    tb=np.array([nivel(k) for k in np.linspace(0,1,9)]);nv=lambda k:np.array([np.interp(k,np.linspace(0,1,9),tb[:,j]) for j in range(0,H,4)]+[np.interp(k,np.linspace(0,1,9),tb[:,-1])])
    a,n,l,b=mt('agua',(.012,.10,.19),.06);b.inputs['Alpha'].default_value=.86;b.inputs['IOR'].default_value=1.33;nz=n.new('ShaderNodeTexNoise');nz.noise_dimensions='4D';nz.inputs['Scale'].default_value=26;nz.inputs['Detail'].default_value=4;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.02;g=n.new('ShaderNodeNewGeometry');l.new(g.outputs['Position'],nz.inputs['Vector']);l.new(nz.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    yy=np.append(Y[::4],Y[-1]);yy[0]=9;yy[-1]=-9;n_=len(yy);vv=np.zeros((2*n_,3),np.float32);vv[:n_,0]=-18;vv[n_:,0]=18;vv[:n_,1]=vv[n_:,1]=yy;wa=malla('agua',vv,[(j+1,n_+j+1,n_+j,j) for j in range(n_-1)],a,None,True)
    def e(t):
        z=nv(kf(t))*E_;vv[:n_,2]=vv[n_:,2]=z;wa.data.vertices.foreach_set('co',vv.ravel());wa.data.update();nz.inputs['W'].default_value=t*.25
    CADA.append(e);e(0);ma=mt('marco',(.10,.055,.03),.35)[0]
    for q in(((-18.6,-9.6,-1),(18.6,-9,1.0)),((-18.6,9,-1),(18.6,9.6,1.0)),((-18.6,-9,-1),(-18,9,.12)),((18,-9,-1),(18.6,9,.12))):
        (x0,y0,z0),(x1,y1,z1)=q;malla('m',[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],ma)
    ajusta(.3);o=sc.camera.data;o.dof.use_dof=True;o.dof.aperture_fstop=f;o.dof.focus_distance=foco
    def alt(la_,lo_,t):
        j=int(cl((90-la_)*4,0,719));k=int((lo_+180)*4)%1440;return max(D[j,k]*E_+.012,float(np.interp(-la_/10,-yy,nv(kf(t))*E_)))
    return sc,lambda la_,lo_,t=0,h=0:Vector((lo_/10,la_/10,alt(la_,lo_,t)+h))
def alfiler(pos,m,t0=0,h=.55,r=.06):
    p=Vector(pos);bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=r,location=p+Vector((0,0,h)));o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(m);aparece(o,t0);q=tubo([(0,0,-.2),(0,0,h)],mt('v',(.75,.75,.78),.25,1)[0],.011);q.location=p;aparece(q,t0)
def p_ola1():
    sc,q=maqueta(lambda t:0,3.4,.5);camara(lambda t:((mix(-2.9,-2.2,t/DUR),mix(3.0,3.3,t/DUR),mix(1.5,1.15,t/DUR)),(mix(-.4,-.1,t/DUR),4.1,0),34,-.05))
def p_migra():
    sc,q=maqueta(lambda t:ss(t,lin(1)-1.2,DUR-.6),11,.9);camara(lambda t:(lambda k:((mix(-1,1.5,k),mix(-9.5,-10.5,k),mix(8.2,10.2,k)),(mix(0,.6,k),mix(.8,.2,k),0),mix(30,27,k),0))(t/DUR))
def p_esri():
    sc,q=maqueta(lambda t:1,9,.6);marca('NORTE',lambda t:((3,6.6,.6),ss(t,3.9,4.4)));marca('SUR',lambda t:((3,-6.4,.6),ss(t,4.9,5.4)));marca('CENTRO',lambda t:((3,.1,0),ss(t,7.0,7.5)))
    camara(lambda t:(lambda k,u:((mix(-9.5,3.0,k),mix(-3.2,-11.4,u),mix(3.2,10.8,u)),(mix(-5.5,3.0,k),mix(1.4,.1,u),0),mix(32,29,u),mix(-.05,0,u)))(ss(t,-1.5,6.5),ss(t,1.5,6)))
def p_micuenta():
    sc,q=maqueta(lambda t:1,5.5,.35);camara(lambda t:(lambda k:((mix(8.5,13.0,k),mix(-4.4,-3.6,k),mix(2.6,3.2,k)),(mix(10,13.4,k),mix(.3,1.2,k),-.2),32,mix(.05,-.04,k)))(ss(t,-1,DUR+1)))
def p_alto():
    sc,q=maqueta(lambda t:1,3.6,.35);ro=mt('ro',(.9,.05,.03),.3)[0];t1=lin(1)+2.6;b=q(4.7,-74.1);alfiler(b,ro,t1);marca('BOGOTÁ',lambda t:(b+Vector((0,0,.62)),ss(t,t1+.2,t1+.6)))
    camara(lambda t:(lambda k:((mix(-11.8,-9.6,k),mix(-4.6,-3.0,k),mix(2.6,2.0,k)),(mix(-7.4,-7.3,k),mix(-.2,.45,k),mix(-.1,.1,k)),mix(28,32,k),mix(-.06,.03,k)))(ss(t,-1,DUR)))
def ruta(q,ps,t):return [q(la,lo,t,.06) for la,lo in ps]
def p_pasos():
    t1,t2=lin(1),lin(2);sc,q=maqueta(lambda t:ss(t,t1,DUR),7,.5);ro=mt('ro',(.9,.05,.03),.3)[0];am=luz('am',(1,.42,.04),3.2);alfiler((-.3,8.6,.0),ro,.5,1.25,.09);marca('1',lambda t:((-.3,8.6,1.3),ss(t,.6,1)*(1-ss(t,t1+2,t1+2.5))))
    tubo([(-.3+.0*s,8.6-s*4.55,.95-.75*s+.25*math.sin(s*3.14)) for s in [i/50 for i in range(51)]],am,.022,t1+.4,t2+2.5);o=tubo([(x/10-9,4.04,.10) for x in range(181)],am,.028,t2+1.2,t2+3.4)
    marca('3',lambda t:((1.2,4.04,.1),ss(t,t2+2.2,t2+2.7)));camara(lambda t:(lambda k:((mix(-3.0,1.4,k),mix(3.6,-3.2,k),mix(2.9,4.6,k)),(mix(-.3,.2,k),mix(8.2,4.3,k),mix(.5,.1,k)),30,0))(ss(t,t1-.8,t2+2)))
def p_franja():
    sc,q=maqueta(lambda t:1,6,.5);t1,t2=lin(1),lin(2);am=luz('am',(1,.42,.04),3.2);ro=mt('ro',(.9,.05,.03),.3)[0];az=mt('azz',(.03,.25,.9),.3)[0];ve=luz('ve',(.1,1,.25),1.6);tubo([(x/10-9,4.04,.12) for x in range(181)],am,.02,-2,1.6)
    for nm,la,lo,m,t0 in(('PARÍS',48.9,2.35,az,t1+.7),('BOGOTÁ',4.7,-74.1,ro,t1+3.6),('MADRID',40.4,-3.7,ve,t2+1.6)):
        p=q(la,lo);alfiler(p,m,t0,.5,.05);marca(nm,lambda t,p=p,t0=t0:(p+Vector((0,0,.56)),ss(t,t0+.1,t0+.5)))
    def c(t):
        a=ss(t,t1-.6,t1+1.6);b=ss(t,t1+2.6,t1+4.0);d=ss(t,t2-.6,t2+1.6);p=Vector((-1.5,-.6,4.6)).lerp(Vector((-.6,1.9,2.0)),a).lerp(Vector((-6.6,-2.6,2.3)),b).lerp(Vector((-.9,2.1,1.35)),d);m=Vector((-1.5,4.2,0)).lerp(Vector((.1,4.8,.1)),a).lerp(Vector((-7.2,.6,.0)),b).lerp(Vector((-.32,4.1,.2)),d);return (p,m,32,0)
    camara(c)
def p_camino():
    sc,q=maqueta(lambda t:ss(t,-1,5.5),6,.5);am=luz('am',(1,.42,.04),3.2);tubo([(-.3,8.6-s*4.55,.95-.78*s+.22*math.sin(s*3.14)) for s in [i/50 for i in range(51)]],am,.022,0,4.6);ro=mt('ro',(.9,.05,.03),.3)[0];p=q(40.4,-3.7);alfiler(p,ro,3.6,.5,.06);marca('5.500 km',lambda t:((-.3,6.5,.95),ss(t,1.8,2.3)))
    camara(lambda t:(lambda k:((mix(2.6,1.9,k),mix(6.4,.8,k),mix(2.6,2.2,k)),(-.35,mix(7.6,4.3,k),.35),30,.04))(ss(t,0,5.2)))
