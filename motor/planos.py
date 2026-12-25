"""Planos realistas. python planos.py S PLANO SALIDA ancho muestras [k1,k2,...|paso N] — se puede cortar y reanudar."""
import sys,os,json;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from real import *
import random
S,ID,OUT,W,SPP=sys.argv[1:6];W=int(W);SPP=int(SPP);FPS=24
L=next((p for p in json.load(open(S+'/out/linea.json'))['planos'] if p['id']==ID),dict(dur=float(os.environ.get('DUR',4)),lin=[[0,1]]*4));DUR=L['dur'];N=math.ceil(DUR*FPS)+1
PH=S+'/real/ph';TJ='/home/user/mrdoob/three.js/examples/textures/planets';BM=S+'/real/npm/node_modules/three-globe/example/img'
cl=lambda x,a=0,b=1:max(a,min(b,x))
def ss(t,a,b):x=cl((t-a)/(b-a));return x*x*(3-2*x)
mix=lambda a,b,k:a+(b-a)*k
def temblor(t,s,f=1):return sum(math.sin(t*f*(3.1+k*2.7)+s*(k+1.7))/(k+1) for k in range(4))
def lineal(o):
    a=o.animation_data.action if o.animation_data else None
    if not a:return
    for cu in (a.fcurves if hasattr(a,'fcurves') else [c for la in a.layers for st in la.strips for bag in st.channelbags for c in bag.fcurves]):
        for k in cu.keyframe_points:k.interpolation='LINEAR'
def anima(o,f):
    """f(t)->(pos, euler) o None; clave en cada fotograma para que haya desenfoque de movimiento"""
    q=None
    for i in range(-1,N+1):
        r=f(max(0,i/FPS));o.location=r[0]
        if r[1] is not None:o.rotation_euler=r[1];o.keyframe_insert('rotation_euler',frame=i)
        o.keyframe_insert('location',frame=i)
    lineal(o)
def camara(f,**k):
    """f(t)->(pos, mira, lente, alabeo)"""
    o=bpy.context.scene.camera;q0=None
    for i in range(-1,N+1):
        p,m,le,al=f(max(0,i/FPS));q=(Vector(m)-Vector(p)).to_track_quat('-Z','Y')@Matrix.Rotation(al,3,'Z').to_quaternion();e=q.to_euler('XYZ',q0) if q0 else q.to_euler();q0=e;o.location=p;o.rotation_euler=e;o.data.lens=le
        if o.data.dof.use_dof:o.data.dof.focus_distance=(Vector(m)-Vector(p)).length;o.data.dof.keyframe_insert('focus_distance',frame=i)
        o.keyframe_insert('location',frame=i);o.keyframe_insert('rotation_euler',frame=i);o.data.keyframe_insert('lens',frame=i)
    lineal(o);lineal(o.data)
def ajusta(exp,obt=.5,look='AgX - Medium High Contrast'):
    sc=bpy.context.scene;sc.cycles.samples=SPP;sc.render.resolution_x=W;sc.render.resolution_y=W*9//16;sc.render.fps=FPS;sc.view_settings.exposure=exp;sc.view_settings.look=look;sc.render.use_motion_blur=ID in RAPIDOS;sc.render.motion_blur_shutter=obt;sc.cycles.use_animated_seed=True;return sc
RAPIDOS=['freno','farola','bus','bici','ras','ras2','salto','aire','sonido','escombros'];P={};CADA=[];MARCAS={}
def marca(nm,f):MARCAS[nm]=f
def abre_calle(g=160):
    bpy.ops.wm.open_mainfile(filepath=S+'/bl/c48.blend');sc=bpy.context.scene;sc.world.node_tree.nodes['giro'].inputs['Rotation'].default_value[2]=sc['sol_az']-math.radians(g);return sc
def vuelo(o,t0,v,R,sube=1.2,giro=2.0,ret=0):
    """lanza un objeto hacia el este (+X) con vueltas; física de proyectil a cámara lenta"""
    p=o.location.copy();e=o.rotation_euler.copy();vy=R.uniform(-.7,.7)*(.4 if abs(p.y)>4 else 1)-p.y*.09;vz=R.uniform(.5,1)*sube;w=[R.uniform(-1,1)*giro for _ in range(3)]
    def f(t):
        u=max(0,t-t0-ret);k=u*u/(u+.12) if u else 0;return (p+Vector((v*k,vy*k,max(0,vz*k-.28*k*k))),(e.x+w[0]*k,e.y+abs(w[1])*k*.8,e.z+w[2]*k))
    anima(o,f)
def lanza(t0,v,xs,xe,R):
    C=bpy.data.collections
    for o in list(bpy.context.scene.collection.objects):
        if o.name.startswith(('coche_','mob_')) and o.instance_type=='COLLECTION' and xs<o.location.x<xe:vuelo(o,t0,v*R.uniform(.82,1.12),R,1.5 if o.name.startswith('coche_') else 2.4,1.1 if o.name.startswith('coche_') else 3)
def sueltos(n,x0,x1,R,t0,v):
    ks=['outdoor_table_chair_set_01','metal_trash_can','cardboard_box_01','trashbag','painted_wooden_bench','cardboard_box_01','trashbag','concrete_road_barrier'];r=[]
    for i in range(n):
        k=ks[i%len(ks)];o=bpy.data.objects.new('suelto',None);o.instance_type='COLLECTION';o.instance_collection=bpy.data.collections[k];s=R.choice([-1,1]);o.location=(R.uniform(x0,x1),s*R.uniform(5,7.2),.15);o.rotation_euler=(0,0,R.uniform(0,6));bpy.context.scene.collection.objects.link(o);vuelo(o,t0,v*R.uniform(.85,1.15),R,3.2,3.5);r.append(o)
    return r
def freno():
    sc=abre_calle();ajusta(.95,.45);R=random.Random(7);t0=L['lin'][0][0]+1.15;v=21;lanza(t0,v,-60,70,R);sueltos(26,-20,16,R,t0,v)
    def c(t):
        u=max(0,t-t0);k=u*u/(u+.12) if u else 0;a=min(1,u*3);x=-15+t*.35+v*k;y=-1.0+.5*math.sin(k*1.1)*a;z=1.65+ss(u,.1,1.6)*1.1
        return ((x,y+.012*temblor(t,1)*(1+4*a),z+.012*temblor(t,2)*(1+4*a)),(x+30,y*.3+.5*temblor(t,3,1.2)*a,z+mix(1.6,.2,ss(u,0,1))+.4*temblor(t,4,1.3)*a),mix(24,17,ss(u,0,.5)),.0+.16*math.sin(u*1.7)*a)
    camara(c)
P['freno']=freno
def farola():
    sc=abre_calle();ajusta(.95,.45);R=random.Random(12);v=17;lanza(-.6,v,-70,60,R);sueltos(20,-40,8,R,-.8,v)
    fa=min((o for o in sc.collection.objects if o.name.startswith('farola_')),key=lambda o:abs(o.location.x-24)+(0 if o.location.y<0 else 90));fx,fy=fa.location.x,fa.location.y;t1=1.5;t2=L['lin'][1][0]+.7
    def f(t):
        d=.10*ss(t,t1,t1+.12)*(1+.4*math.sin((t-t1)*22)*math.exp(-max(0,t-t1)*3))+.35*ss(t,t1+.5,t2)**2;u=max(0,t-t2);k=u*u/(u+.1) if u else 0;return ((fx+12*k,fy+k*.8,.15+max(0,2.2*k-.3*k*k)),(0.22*k,d+.85*k,.25*k))
    anima(fa,f)
    from mathutils import Euler
    def med(t):p,e=f(t);return p,Vector(p)+Euler(e).to_matrix()@Vector((0,0,2.9))
    m2=med(t2)[1]
    def c(t):
        q=ss(t,0,t1);k=1-(1-cl(t/t1))**1.25;b=math.exp(-max(0,t-t1)*4)*(t>t1);w=med(max(t,t2))[1]-m2;s=ss(t,.4,t1)
        P0=Vector((mix(fx-24,fx-3.3,k),mix(-1.2,fy+1.6,q),mix(2.6,2.5,q)))+w*.97+Vector((.25*b*math.sin((t-t1)*30),.02*temblor(t,3),.03*temblor(t,1)+.12*b*math.sin((t-t1)*26)))
        A=Vector((P0.x+20,P0.y,2.7)).lerp(med(t)[1]+Vector((0,.5,.35)),s);return (P0,A,mix(17,19,q),.10*math.sin(t*2.2)-.3*ss(t,t2,DUR))
    camara(c)
P['farola']=farola
def galaxia(sc,centro,giro=35,via=.62,est=.8,hdr=None,gh=0,fh=1.0):
    """cielo real de la NASA (Deep Star Maps 2020). centro: hacia dónde queda el centro galáctico. hdr: iluminación aparte, invisible a cámara"""
    w=bpy.data.worlds.new('w');sc.world=w;n,l=nodos(w);g=lambda ra,de:Vector((math.cos(math.radians(de))*math.cos(math.radians(ra)),math.cos(math.radians(de))*math.sin(math.radians(ra)),math.sin(math.radians(de))))
    a=g(266.4,-28.94);b=g(192.86,27.13);b=(b-a*a.dot(b)).normalized();d=Vector(centro).normalized();u=Vector((0,0,1));u=(u-d*d.dot(u)).normalized();u=Matrix.Rotation(math.radians(giro),3,d)@u
    Sk=Matrix((a,b,a.cross(b))).transposed();Wo=Matrix((d,u,d.cross(u))).transposed();e=(Sk@Wo.transposed()).to_euler()
    tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=e;l.new(tc.outputs[0],mp.inputs[0]);o=[]
    for f,k in(('via.exr',via),('est.exr',est)):
        i=n.new('ShaderNodeTexEnvironment');i.image=bpy.data.images.load(S+'/real/nasa/'+f,check_existing=True);l.new(mp.outputs[0],i.inputs[0]);v=n.new('ShaderNodeVectorMath');v.operation='SCALE';v.inputs['Scale'].default_value=k;ga=n.new('ShaderNodeGamma');ga.inputs[1].default_value=1.75 if f=='via.exr' else 1.25;l.new(i.outputs[0],ga.inputs[0]);l.new(ga.outputs[0],v.inputs[0]);o.append(v.outputs[0])
    s=n.new('ShaderNodeVectorMath');l.new(o[0],s.inputs[0]);l.new(o[1],s.inputs[1]);lp=n.new('ShaderNodeLightPath');mx=n.new('ShaderNodeMix');mx.data_type='RGBA';l.new(lp.outputs[0],mx.inputs[0]);l.new(s.outputs[0],mx.inputs[7]);mx.inputs[6].default_value=(.0015,.002,.004,1)
    if hdr:
        i=n.new('ShaderNodeTexEnvironment');i.image=bpy.data.images.load(PH+'/'+hdr+'.hdr');m=n.new('ShaderNodeMapping');m.inputs['Rotation'].default_value[2]=math.radians(gh);l.new(tc.outputs[0],m.inputs[0]);l.new(m.outputs[0],i.inputs[0]);v=n.new('ShaderNodeVectorMath');v.operation='SCALE';v.inputs['Scale'].default_value=fh;l.new(i.outputs[0],v.inputs[0]);l.new(v.outputs[0],mx.inputs[6])
    l.new(mx.outputs[2],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=1
def luna(p,r=.2,giro=0):
    x,n,l,b=mt('luna',r=1);b.inputs['Specular IOR Level'].default_value=0;i=n.new('ShaderNodeTexImage');i.image=bpy.data.images.load(S+'/real/nasa/luna_4k.jpg');l.new(i.outputs[0],b.inputs['Base Color']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.01*r;l.new(i.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=r,location=p);o=bpy.context.object;bpy.ops.object.shade_smooth();o.data.materials.append(x);o.rotation_euler=(0,0,math.radians(giro));return o
def globo(sol=(-.75,-.55,.35),e_sol=4.2,centro=(-.6,1,.1),giro=35,**k):
    sc=ini(W,SPP);galaxia(sc,centro,giro,**k)
    v=Vector(sol).normalized();s=bpy.data.lights.new('s','SUN');o=bpy.data.objects.new('s',s);sc.collection.objects.link(o);s.energy=e_sol;s.angle=.009;o.rotation_euler=v.to_track_quat('Z','Y').to_euler()
    x,n,l,b=mt('tierra')
    def im(p,cs='sRGB'):t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(p,check_existing=True);t.image.colorspace_settings.name=cs;t.interpolation='Cubic';return t.outputs[0]
    h=n.new('ShaderNodeHueSaturation');h.inputs[1].default_value=1.12;h.inputs[2].default_value=1.55;l.new(im(S+'/real/nasa/dia_10k.jpg'),h.inputs[4]);l.new(h.outputs[0],b.inputs['Base Color']);ag=im(BM+'/earth-water.png','Non-Color');l.new(mate(n,l,'SUBTRACT',.95,mate(n,l,'MULTIPLY',ag,.5)),b.inputs['Roughness']);l.new(mate(n,l,'ADD',.08,mate(n,l,'MULTIPLY',ag,.27)),b.inputs['Specular IOR Level'])
    bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.6;bp.inputs['Distance'].default_value=.01;l.new(im(BM+'/earth-topology.png','Non-Color'),bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    # luces de ciudad solo en la noche
    g=n.new('ShaderNodeNewGeometry');d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';d.inputs[1].default_value=v;l.new(g.outputs['Normal'],d.inputs[0]);k=n.new('ShaderNodeMapRange');k.inputs[1].default_value=.02;k.inputs[2].default_value=-.18;l.new(d.outputs['Value'],k.inputs[0]);l.new(im(S+'/real/nasa/noche_8k.jpg'),b.inputs['Emission Color']);l.new(mate(n,l,'MULTIPLY',k.outputs[0],1.6),b.inputs['Emission Strength'])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=256,ring_count=128,radius=1);T=bpy.context.object;bpy.ops.object.shade_smooth();T.data.materials.append(x);T.rotation_mode='XYZ'
    c,n,l,b=mt('nubes',(1,1,1),1);q=n.new('ShaderNodeSeparateColor');t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(TJ+'/earth_bump_roughness_clouds_4096.jpg');t.image.colorspace_settings.name='Non-Color';t.interpolation='Cubic';l.new(t.outputs[0],q.inputs[0]);k=n.new('ShaderNodeMapRange');k.inputs[1].default_value=.12;k.inputs[2].default_value=.85;l.new(q.outputs[2],k.inputs[0]);l.new(mate(n,l,'MULTIPLY',mate(n,l,'POWER',k.outputs[0],.85),.95),b.inputs['Alpha']);bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.7;bp.inputs['Distance'].default_value=.012;l.new(q.outputs[2],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal']);b.inputs['Specular IOR Level'].default_value=0
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192,ring_count=96,radius=1.0045);NU=bpy.context.object;bpy.ops.object.shade_smooth();NU.data.materials.append(c)
    # atmósfera: brillo azul fino en el limbo iluminado
    a,n,l,b=mt('atm');n.remove(b);g=n.new('ShaderNodeNewGeometry');d=n.new('ShaderNodeVectorMath');d.operation='DOT_PRODUCT';l.new(g.outputs['Incoming'],d.inputs[0]);l.new(g.outputs['Normal'],d.inputs[1]);f=mate(n,l,'ABSOLUTE',d.outputs['Value']);so=n.new('ShaderNodeVectorMath');so.operation='DOT_PRODUCT';so.inputs[1].default_value=v;l.new(g.outputs['Normal'],so.inputs[0]);k=n.new('ShaderNodeMapRange');k.inputs[1].default_value=-.2;k.inputs[2].default_value=.45;l.new(so.outputs['Value'],k.inputs[0])
    cr=n.new('ShaderNodeValToRGB');E=cr.color_ramp.elements;E[0].position=0;E[0].color=(0,0,0,1);E[1].position=1;E[1].color=(.02,.02,.02,1);E.new(.16).color=(.75,.75,.75,1);E.new(.32).color=(.28,.28,.28,1);E.new(.6).color=(.07,.07,.07,1);l.new(f,cr.inputs[0])
    ca=n.new('ShaderNodeValToRGB');Q=ca.color_ramp.elements;Q[0].position=.12;Q[0].color=(.35,.07,.015,1);Q[1].position=.5;Q[1].color=(.15,.40,1,1);Q.new(.27).color=(.55,.33,.38,1);l.new(k.outputs[0],ca.inputs[0]);em=n.new('ShaderNodeEmission');l.new(ca.outputs[0],em.inputs[0]);em.inputs[1].default_value=1.25;tr=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');l.new(mate(n,l,'MULTIPLY',mate(n,l,'MULTIPLY',cr.outputs[0],k.outputs[0]),mate(n,l,'SUBTRACT',1,g.outputs['Backfacing'])),mx.inputs[0]);l.new(tr.outputs[0],mx.inputs[1]);l.new(em.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=192,ring_count=96,radius=1.022);A=bpy.context.object;bpy.ops.object.shade_smooth();A.data.materials.append(a);A.visible_shadow=A.visible_diffuse=A.visible_glossy=False
    NU.parent=T;return sc,T,NU
def luz(nm,c,f):m,n,l,b=mt(nm);b.inputs['Base Color'].default_value=(0,0,0,1);b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=f*.32;return m
def anillo(lat,r,m,g=.0035):
    a=math.radians(lat);bpy.ops.mesh.primitive_torus_add(major_radius=r*math.cos(a),minor_radius=g,major_segments=256,minor_segments=8,location=(0,0,r*math.sin(a)));o=bpy.context.object;o.data.materials.append(m);o.visible_shadow=False;return o
def punto(m,r=.014):bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=12,radius=r);o=bpy.context.object;o.data.materials.append(m);o.visible_shadow=False;return o
# en la esfera uv de Blender la longitud L cae en el ángulo L (u=0 en -180°)
def velocidades():
    sc,T,NU=globo((-.55,-.8,.35),centro=(-.75,1,-.02),giro=28);ajusta(.25,.4);am=luz('am',(1,.55,.08),5);az=luz('az',(.12,.6,1),5);t2=L['lin'][1][0];anillo(0,1.035,am);b=anillo(40.4,1.035,az)
    giro=lambda t:math.radians(-120+t*5.2)
    anima(T,lambda t:((0,0,0),(0,0,giro(t))))
    for m,la,w0,t0 in((am,0,-150,0),(az,40.4,-120,t2-.3)):
        a=math.radians(la)
        for j in range(3):
            o=punto(m,.017-.004*j);anima(o,lambda t,j=j,a=a,w0=w0,t0=t0:((lambda g:(1.035*math.cos(a)*math.cos(g),1.035*math.cos(a)*math.sin(g),1.035*math.sin(a)))(math.radians(w0+(t-t0)*24-j*3.2)),None))
    b.scale=(.001,)*3;b.keyframe_insert('scale',frame=int((t2-.4)*FPS));b.scale=(1,1,1);b.keyframe_insert('scale',frame=int((t2-.4)*FPS)+1)
    def c(t):k=ss(t,t2-1.0,t2+1.2);return ((mix(.55,.1,k),mix(-3.5,-2.55,k),mix(.5,1.35,k)),(mix(-.42,-.28,k),0,mix(.0,.42,k)),40,mix(-.08,.05,k))
    camara(c)
P['velocidades']=velocidades
def trampa():
    sc,T,NU=globo((-.72,-.68,-.06),centro=(-.42,1,.05),giro=-40);luna((-4.4,7.5,.55),.42,100);ajusta(.25,.4);ro=luz('ro',(1,.05,.02),2.2);t1=L['lin'][1][0];g=T
    anima(T,lambda t:((0,0,0),(0,0,math.radians(-20+t*4))))
    for s in(1,-1):
        bpy.ops.mesh.primitive_cylinder_add(radius=.004,depth=.32,location=(0,0,s*1.16));o=bpy.context.object;o.data.materials.append(ro);o.visible_shadow=False
        for r in(.10,.17):anillo(s*math.degrees(math.acos(r)),1.03,ro,.003)
    def c(t):k=ss(t,1.5,DUR);a=math.radians(-96+3*t);d=mix(4.3,3.1,k);h=mix(1.0,-2.0,ss(t,t1-1.6,t1+2.4));return ((d*math.cos(a),d*math.sin(a),h),(0,0,mix(.05,-.28,k)),40,.06)
    camara(c)
P['trampa']=trampa
def cuentas():
    """maqueta del relieve real con agua, iluminada con sol rasante"""
    sc=ini(W,SPP);D=np.fromfile(os.path.join(os.path.dirname(os.path.abspath(__file__)),'datos/relieve.bin'),'<i2').reshape(720,1440).astype(np.float32);from_=D
    galaxia(sc,(.45,1,.12),62,1.1,1.2,'qwantani_late_afternoon_puresky',-36-150,.9)
    H,Wd=D.shape;X=(np.arange(Wd)+.5)/Wd*36-18;Y=9-(np.arange(H)+.5)/H*18;GX,GY=np.meshgrid(X,Y);Z=np.where(D>0,D*.00006+.012,D*.00006-.012);v=np.column_stack([GX.ravel(),GY.ravel(),Z.ravel()]);i=np.arange(H*Wd).reshape(H,Wd);f=np.stack([i[1:,:-1],i[1:,1:],i[:-1,1:],i[:-1,:-1]],-1).reshape(-1,4)
    x,n,l,b=mt('rel',r=.85);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(S+'/real/nasa/dia_10k.jpg');t.interpolation='Cubic';h=n.new('ShaderNodeHueSaturation');h.inputs[1].default_value=1.05;h.inputs[2].default_value=1.7;l.new(t.outputs[0],h.inputs[4]);l.new(h.outputs[0],b.inputs['Base Color'])
    malla('relieve',v,f,x,np.column_stack([(GX.ravel()+18)/36,(GY.ravel()+9)/18]),True)
    a,n,l,b=mt('agua',(.02,.13,.20),.07);b.inputs['Alpha'].default_value=.72;b.inputs['IOR'].default_value=1.33;nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=26;nz.inputs['Detail'].default_value=4;bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.02;g=n.new('ShaderNodeNewGeometry');l.new(g.outputs['Position'],nz.inputs['Vector']);l.new(nz.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    malla('agua',[(-18,-9,0),(18,-9,0),(18,9,0),(-18,9,0)],[(0,1,2,3)],a);ma=mt('marco',(.10,.055,.03),.35)[0]
    for q in(((-18.6,-9.6,-1),(18.6,-9,.12)),((-18.6,9,-1),(18.6,9.6,.12)),((-18.6,-9,-1),(-18,9,.12)),((18,-9,-1),(18.6,9,.12))):
        (x0,y0,z0),(x1,y1,z1)=q;malla('m',[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],ma)
    ajusta(.55,.4)
    def c(t):k=ss(t,-1,DUR+1);return ((mix(-6.5,3.2,k),mix(-1.4,-.6,k),mix(2.3,3.0,k)),(mix(-1.5,5.0,k),mix(3.6,3.4,k),0),32,mix(-.05,.05,k))
    sc.view_settings.exposure=.25;camara(c);o=sc.camera.data;o.dof.use_dof=True;o.dof.aperture_fstop=.3;o.dof.focus_distance=6.5
P['cuentas']=cuentas
def titulo():
    sc=ini(W,SPP);madrid(S+'/real/mad',(.46,.50,.56));w=bpy.data.worlds.new('w');sc.world=w;n,l=nodos(w);e=n.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(PH+'/'+os.environ.get('CIELO','kloofendal_48d_partly_cloudy_puresky')+'.hdr');mp=n.new('ShaderNodeMapping');tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs[0],mp.inputs[0]);l.new(mp.outputs[0],e.inputs[0]);l.new(e.outputs[0],n['Background'].inputs[0]);mp.inputs['Rotation'].default_value[2]=math.radians(-34-float(os.environ.get('GIRO','130')))
    x,n,l,b=mt('lejos',(.35,.28,.2),1);niebla(x,n,l,(.46,.50,.56),1500,16000,.93);R_=2e5;malla('lejos',[(-R_,-R_,-160),(R_,-R_,-160),(R_,R_,-160),(-R_,R_,-160)],[(0,1,2,3)],x);ajusta(.75,.4)
    def c(t):k=t/DUR;return ((mix(-900,-420,k),mix(-1350,-700,k),mix(330,250,k)),(mix(420,560,k),mix(900,1200,k),40),mix(30,28,k),mix(.03,-.03,k))
    camara(c)
P['titulo']=titulo
def haz():
    t=time.time();P[ID]();sc=bpy.context.scene;d=f'{OUT}/{ID}';os.makedirs(d,exist_ok=True);print('PREP',round(time.time()-t,1),flush=True)
    sc.render.use_persistent_data=True;sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95;a=sys.argv[6] if len(sys.argv)>6 else '';M=math.ceil(DUR*FPS)
    if MARCAS:
        from bpy_extras.object_utils import world_to_camera_view as wc
        o={m:[] for m in MARCAS}
        for k in range(M):
            sc.frame_set(k);dg=bpy.context.evaluated_depsgraph_get()
            for m,f in MARCAS.items():
                q=f(k/FPS);v=wc(sc,sc.camera.evaluated_get(dg),Vector(q[0]));o[m].append([round(v.x,4),round(1-v.y,4),round(float(q[1]) if v.z>0 else 0,3)])
        json.dump(o,open(d+'/marcas.json','w'))
    ks=range(M) if not a else(range(int(a.split('/')[2].split('-')[0]) if a.count('/')>1 else int(a.split('/')[0]),int(a.split('/')[2].split('-')[1]) if a.count('/')>1 else M,int(a.split('/')[1])) if '/' in a else map(int,a.split(',')))
    for k in ks:
        p=f'{d}/{k:05d}.jpg'
        if os.path.exists(p):continue
        t=time.time();sc.frame_set(k);[f(k/FPS) for f in CADA];sc.render.filepath=p+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(p+'.tmp.jpg',p);print('OK',ID,k,round(time.time()-t,1),flush=True)
if __name__=='__main__':
    if ID not in P:import planos2;planos2.monta(globals())
    haz()
