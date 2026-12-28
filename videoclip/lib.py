"""Utilidades comunes: materiales PBR, coche, mundo y render."""
import bpy, math, os, numpy as np
from mathutils import Vector
from scipy.interpolate import PchipInterpolator as P
A = os.environ.get('ASSETS', '/tmp/claude-0/s/480136050049/scratchpad/ph')

def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.world = bpy.data.worlds.new('W'); return s

def mat(name, color=(.8,.8,.8), rough=.5, metal=0, coat=0, emit=None, power=0, **kw):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value = (*color, 1)
    b.inputs['Roughness'].default_value = rough
    b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat
    b.inputs['Coat Roughness'].default_value = .03
    if emit:
        b.inputs['Emission Color'].default_value = (*emit, 1)
        b.inputs['Emission Strength'].default_value = power
    for k, v in kw.items(): b.inputs[k.replace('_', ' ')].default_value = v
    return m

def pbr(name, scale=1.0, tint=None, gris=False, metal=None, rough_mul=1.0, bump=1.0):
    """Material PBR (color, rugosidad, normales) proyectado en coordenadas de objeto."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    b = next(n for n in N if n.type == 'BSDF_PRINCIPLED')
    tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (scale,)*3; L.new(tc.outputs['UV'], mp.inputs[0])
    def img(k, cs):
        f = f'{A}/t/{name}/{k}.jpg'
        if not os.path.exists(f): return None
        n = N.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(f, check_existing=True)
        n.image.colorspace_settings.name = cs; L.new(mp.outputs[0], n.inputs[0]); return n
    d = img('Diffuse', 'sRGB'); out = d.outputs[0]
    if gris: q = N.new('ShaderNodeRGBToBW'); L.new(out, q.inputs[0]); out = q.outputs[0]
    if tint:
        mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'
        mx.inputs[0].default_value = 1; mx.inputs[7].default_value = (*tint, 1)
        L.new(out, mx.inputs[6]); out = mx.outputs[2]
    L.new(out, b.inputs['Base Color'])
    r = img('Rough', 'Non-Color')
    if r:
        mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; mu.inputs[1].default_value = rough_mul
        L.new(r.outputs[0], mu.inputs[0]); L.new(mu.outputs[0], b.inputs['Roughness'])
    n = img('nor_gl', 'Non-Color')
    if n:
        nm = N.new('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value = bump
        L.new(n.outputs[0], nm.inputs['Color']); L.new(nm.outputs[0], b.inputs['Normal'])
    if metal is not None: b.inputs['Metallic'].default_value = metal
    return m

def mesh(name, v, f, mats=(), idx=None, smooth=True, parent=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v], [], [tuple(map(int,q)) for q in f])
    for m in mats: me.materials.append(m)
    if idx is not None: me.polygons.foreach_set('material_index', np.asarray(idx, dtype=np.int32))
    me.polygons.foreach_set('use_smooth', [smooth]*len(me.polygons)); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; return o

def plane(name, sx, sy, m, loc=(0,0,0), rot=(0,0,0), uv=1.0):
    o = mesh(name, [(-sx/2,-sy/2,0),(sx/2,-sy/2,0),(sx/2,sy/2,0),(-sx/2,sy/2,0)], [(0,1,2,3)], [m], smooth=False)
    u = o.data.uv_layers.new()
    for i, c in enumerate([(0,0),(sx,0),(sx,sy),(0,sy)]): u.data[i].uv = (c[0]*uv, c[1]*uv)
    o.location = loc; o.rotation_euler = rot; return o

def box(name, size, loc, m, parent=None, bevel=.01, rot=(0,0,0)):
    x,y,z = [s/2 for s in size]
    v = [(a,b,c) for a in(-x,x) for b in(-y,y) for c in(-z,z)]
    f = [(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    o = mesh(name, v, f, [m], smooth=False, parent=parent); o.location = loc; o.rotation_euler = rot
    if bevel:
        b = o.modifiers.new('b','BEVEL'); b.width = bevel; b.segments = 3
    return o

def tube(name, pts, r, m, parent=None, cyclic=False, res=6):
    c = bpy.data.curves.new(name,'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = res; c.use_fill_caps = True
    s = c.splines.new('POLY'); s.points.add(len(pts)-1); s.use_cyclic_u = cyclic; s.use_smooth = True
    for p, q in zip(s.points, pts): p.co = (*map(float,q), 1)
    c.materials.append(m); o = bpy.data.objects.new(name, c); bpy.context.scene.collection.objects.link(o); o.parent = parent; return o

def lathe(name, prof, m, n=96, parent=None):
    """Revoluciona un perfil (x, radio) alrededor del eje X."""
    v, f = [], []; k = len(prof)
    for i in range(n):
        a = 2*math.pi*i/n
        for x, r in prof: v.append((x, r*math.cos(a), r*math.sin(a)))
    for i in range(n):
        for j in range(k-1):
            a, b = i*k+j, ((i+1)%n)*k+j; f.append((a, a+1, b+1, b))
    return mesh(name, v, f, [m], parent=parent)

L_CAR = 4.5; WF, WR = .92, 3.52      # ejes delantero y trasero (y desde el morro)

def car(paint=(.004,.008,.02), lights=True, tail=5, head=22):
    """Deportivo original (no reproduce ningun modelo comercial). Morro hacia -Y."""
    root = bpy.data.objects.new('Coche', None); bpy.context.scene.collection.objects.link(root)
    wheels_root = root; root = bpy.data.objects.new('Chasis', None); bpy.context.scene.collection.objects.link(root); root.parent = wheels_root
    M = dict(paint=mat('Pintura', paint, .28, .55, 1), glass=mat('Luna', (.004,.006,.008), .03, 0, 1),
             black=mat('Carbono', (.012,.012,.013), .35, 0, .4), rubber=mat('Goma', (.012,.012,.012), .75),
             rim=mat('Llanta', (.03,.03,.035), .22, .9, .5), red=mat('Pinza', (.55,.01,.01), .3, 0, 1),
             steel=mat('Disco', (.45,.45,.47), .3, 1),
             tail=mat('Piloto', (.2,0,0), .3, emit=(1,.0,.0), power=tail if lights else 0),
             head=mat('Faro', (.8,.8,.8), .1, emit=(.8,.9,1), power=head if lights else 0),
             seam=mat('Junta', (.001,.001,.001), .8))
    Y = lambda ks, vs: P(ks, vs)
    top = Y([0,.12,.5,1.0,1.38,1.9,2.3,2.75,3.3,3.9,4.3,4.5],[.50,.58,.67,.76,.85,1.17,1.265,1.245,1.09,.90,.83,.78])
    sh  = Y([0,.12,.45,.92,1.4,2.2,3.0,3.55,4.1,4.5],[.47,.56,.70,.775,.755,.77,.83,.87,.84,.74])
    wd  = Y([0,.05,.15,.4,.92,1.5,2.2,2.9,3.52,4.1,4.4,4.5],[.62,.72,.80,.89,.945,.90,.885,.92,.985,.94,.87,.80])
    bot = Y([0,.4,2,4,4.5],[.17,.14,.14,.17,.30])
    wr  = Y([0,.8,1.38,1.9,2.4,3.0,3.7,4.5],[.45,.55,.66,.60,.57,.55,.50,.50])
    n, k = 700, 150
    ys = L_CAR*(.5-.5*np.cos(np.linspace(0,np.pi,n))*.35/.35); ys = .55*ys+.45*np.linspace(0,L_CAR,n)
    t = np.linspace(0,1,k); V = np.zeros((n,k,3)); R = np.zeros((n,k), int)
    for i, y in enumerate(ys):
        w, zt, zs, zb, r = wd(y), top(y), sh(y), bot(y), wr(y)
        c = np.clip((zt-zs)/.4, 0, 1)                 # cuanto "habitaculo" hay en esta seccion
        pts = np.array([(w*.93,zb),(w*.985,zb+.06),(w*.975,.40*zs+.6*zb+.02),(w,.72*zs+.28*zb),(w*.985,zs-.05),(w*.93,zs),
                        (w*.84,zs+.012+.02*c),(r+.10+.02*(1-c), zs+(zt-zs)*(.45)+.004),(r, zt-.075*c-.012),(r*.80, zt-.022*c-.006),(r*.4,zt-.003),(0,zt)])
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; s /= s[-1]
        V[i,:,0] = P(s,pts[:,0])(t); V[i,:,2] = P(s,pts[:,1])(t); V[i,:,1] = y
        x, z = V[i,:,0], V[i,:,2]; h = (z-zs)/max(zt-zs,.01)
        # lunas laterales, parabrisas y trasera
        a = 1.52+.42*np.clip(h,0,1); b_ = 3.42-.55*np.clip(h,0,1)
        side = (h>.16)&(h<.80)&(y>a+.09)&(y<b_)&(c>.45)&(np.abs(y-2.72)>.022)
        front = (x<r-.035)&(y>1.42)&(y<1.99); rear = (x<r-.05)&(y>2.98)&(y<3.62)
        R[i][side|front|rear] = 1
        # juntas de puerta, capo y paragolpes
        lo = z < zs+.16*(zt-zs)
        seam = (lo&(z>.24)&((np.abs(y-1.55-.10*(zs-z))<.0045)|(np.abs(y-2.70-.12*(z-.4))<.0045))) | \
               ((np.abs(x-.60-.05*y)<.005)&(y>.34)&(y<1.36)) | ((np.abs(y-.34)<.0045)&(x<.62)) | ((np.abs(y-4.02)<.0045)&(z>.45))
        R[i][seam&(R[i]==0)] = 2
        # toma de aire lateral
        R[i][(np.abs(y-2.95)<.10)&(np.abs(z-.60-.25*(y-2.95))<.045)] = 3
        R[i][(z<zb+.035)] = 3
    for wy in (WF,WR):  # labio de aleta
        d = np.hypot(V[...,1]-wy, V[...,2]-.34); bump = np.exp(-((d-.40)/.05)**2)*(V[...,2]>.25)*(V[...,0]>.6); V[...,0] += .014*bump
    vid = lambda i,j,s: (i*k+j) + s*n*k
    verts = np.r_[V.reshape(-1,3), (V*[-1,1,1]).reshape(-1,3)]; faces=[]; idx=[]
    for i in range(n-1):
        for j in range(k-1):
            cy, cz, cx = V[i,j,1], V[i,j,2], V[i,j,0]
            if cx>.55 and (math.hypot(cy-WF,cz-.34)<.375 or math.hypot(cy-WR,cz-.35)<.39): continue
            for s in (0,1):
                q = (vid(i,j,s),vid(i+1,j,s),vid(i+1,j+1,s),vid(i,j+1,s)); faces.append(q if s else q[::-1]); idx.append(R[i,j])
    verts=list(verts); H=[-1]*0
    for i, sgn, zc, dep in ((0,-1,.36,.10),(n-1,1,.55,.05)):   # morro y zaga redondeados
        prev=[vid(i,j,0) for j in range(k)]+[vid(i,j,1) for j in range(k-2,-1,-1)]; ring0=np.array([verts[q] for q in prev]); m=len(prev)
        for t_ in np.linspace(.03,1,34):
            sc=math.cos(t_*math.pi/2)**.55 if t_<1 else 0.001; yo=sgn*dep*math.sin(t_*math.pi/2)
            r=ring0.copy(); r[:,0]*=sc; r[:,2]=zc+(r[:,2]-zc)*sc; r[:,1]=ring0[0,1]+yo; base=len(verts); verts+=list(r); cur=list(range(base,base+m))
            for j in range(m):
                j2=(j+1)%m; q=(prev[j],cur[j],cur[j2],prev[j2]); cx,cz=abs(r[j,0]),r[j,2]
                if sgn<0: mi=3 if (cz<.33 and cx<.56 and cz>.19) else (2 if abs(cz-.345)<.006 else 0)
                else: mi=3 if cz<.66 else 0
                faces.append(q if sgn<0 else q[::-1]); idx.append(mi)
            prev=cur
    verts=np.array(verts)
    body = mesh('Carroceria', verts-[0,L_CAR/2,0], faces, [M['paint'],M['glass'],M['seam'],M['black']], idx, parent=root)
    off = lambda p: np.asarray(p,float)-[0,L_CAR/2,0]
    # interior de pasos de rueda y labio
    for wy, zc, rr in ((WF,.34,.375),(WR,.35,.39)):
        for sg in (-1,1):
            a = np.linspace(-.42,math.pi+.42,60)
            pts=[]
            for q in a:
                yy, zz = wy+rr*math.cos(q), zc+rr*math.sin(q); i=np.argmin(abs(ys-yy)); col=V[i]; msk=col[:,0]>.55
                pts.append(off((sg*np.interp(zz,col[msk][:,2],col[msk][:,0]) ,yy,zz)))
            tube('Aleta',pts,.011,M['paint'],root)
            o = lathe('Paso',[(-.36,.01),(-.36,rr),(.0,rr)],M['seam'],64,root); o.location=off((sg*.90,wy,zc)); o.scale=(sg,1,1)
            # ---- rueda
            w = bpy.data.objects.new('Rueda',None); bpy.context.scene.collection.objects.link(w); w.parent=wheels_root; w['rueda']=1
            W = .30 if wy==WR else .25; w.location=off((sg*(.965-W/2 if wy==WR else .915-W/2),wy,.34)); w.scale=(sg,1,1)
            lathe('Neumatico',[(-W/2,.25),(-W/2-.005,.30),(-W/2+.03,.335),(-.05,.34),(-.046,.332),(-.04,.34),(.04,.34),(.046,.332),(.05,.34),(W/2-.03,.335),(W/2+.005,.30),(W/2-.003,.255),(W/2-.02,.25)],M['rubber'],96,w)
            lathe('Aro',[(-W/2,.25),(-W/2,.235),(W/2-.05,.228),(W/2-.012,.238),(W/2-.004,.252),(W/2-.02,.255)],M['rim'],96,w)
            lathe('Freno',[(-.02,.06),(-.02,.185),(.01,.185),(.01,.06)],M['steel'],64,w)
            lathe('Buje',[(W/2-.05,.05),(W/2-.03,.045),(W/2-.028,.0)],M['red'],32,w)
            for q in range(10):
                g=2*math.pi*q/10
                for d in (-.085,.085):
                    p=[(W/2-.045,.045*math.cos(g),.045*math.sin(g)),(W/2-.03,.14*math.cos(g+d*.5),.14*math.sin(g+d*.5)),(W/2-.014,.24*math.cos(g+d),.24*math.sin(g+d))]
                    tube('Radio',p,.0085,M['rim'],w,res=3)
            cal=lathe('Pinza',[(-.05,.12),(-.05,.2),(.045,.2),(.045,.12)],M['red'],96,wheels_root)
            import bmesh; bm=bmesh.new(); bm.from_mesh(cal.data)
            bmesh.ops.delete(bm,geom=[v for v in bm.verts if abs(math.atan2(v.co.z,-v.co.y))>.45],context='VERTS'); bm.to_mesh(cal.data); bm.free(); cal.location=w.location; cal.scale=(sg,1,1)
    # linea de luz trasera, siguiendo la curva de la zaga
    def wrap(z, y0, extra=.004, m=30):
        out=[]
        for y in np.linspace(y0,L_CAR,m):
            i=np.argmin(abs(ys-y)); c=V[i]; c=c[:np.argmax(c[:,0]<c[:,0].max()*.80) or k]; out.append((np.interp(z,c[:,2],c[:,0])+extra,y,z))
        return out
    r_=wrap(.70,4.22); bar=[off(p) for p in r_]+[off((x,L_CAR+.030+.022*(1-(x/.8)**2),.70)) for x in np.linspace(.78,-.78,20)]+[off((-p[0],p[1],p[2])) for p in r_[::-1]]
    tube('LuzTrasera',bar,.010,M['tail'],root)
    tube('Marco',[p-np.array([0,0,.03]) for p in bar],.012,M['black'],root)
    box('Difusor',(1.45,.35,.12),off((0,4.40,.24)),M['black'],root)
    for x in np.linspace(-.6,.6,7): box('Aleta_dif',(.012,.4,.14),off((x,4.44,.20)),M['black'],root,.003)
    for x in (-.11,.11):
        e=lathe('Escape',[(-.12,.045),(.03,.05),(.03,.043),(-.10,.040),(-.10,0)],M['steel'],40,root); e.rotation_euler=(0,0,math.pi/2); e.location=off((x,4.55,.33))
    box('Splitter',(1.62,.42,.022),off((0,.14,.125)),M['black'],root)
    for s in (-1,1): box('Faldon',(.10,1.9,.05),off((s*.89,2.2,.13)),M['black'],root)
    # aleron
    sec=[(0,0),(.05,.022),(.14,.030),(.25,.018),(.33,-.012),(.25,-.004),(.12,.002),(.03,-.008)]; v=[];f=[]
    xs=np.linspace(-.90,.90,41)
    for x in xs:
        for a,b in sec: v.append(off((x,4.16+a,1.20+.02*math.cos(x*1.6)+b+a*.22)))
    q=len(sec)
    for i in range(40):
        for j in range(q): f.append((i*q+j,i*q+(j+1)%q,(i+1)*q+(j+1)%q,(i+1)*q+j))
    mesh('Aleron',v,f,[M['black']],parent=root)
    for s in (-1,1):
        box('Deriva',(.012,.40,.17),off((s*.905,4.33,1.20)),M['black'],root,.004)
        tube('Soporte',[off((s*.42,4.05,.84)),off((s*.42,4.10,1.05)),off((s*.42,4.15,1.22)),off((s*.42,4.24,1.265)),off((s*.42,4.32,1.25))],.013,M['black'],root)
        # faros
        h=bpy.data.objects.new('g',None)
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24); o=bpy.context.object; o.name='FaroCristal'; o.scale=(.105,.16,.05); i=np.argmin(abs(ys-.36)); o.location=off((s*.665,.40,.615)); o.rotation_euler=(.42,0,s*.25); o.parent=root; o.data.materials.append(M['glass']); bpy.ops.object.shade_smooth()
        def surf(x,y,e=.006):
            c=V[np.argmin(abs(ys-y))]; q=np.argmax(c[:,0]); return (x,y,np.interp(-x,-c[q:,0],c[q:,2])+e)
        for (x0,y0,x1,y1) in ((.40,.10,.70,.20),(.70,.20,.76,.46)):
            tube('LED',[off((s*p[0],p[1],p[2])) for p in [surf(x0+(x1-x0)*u,y0+(y1-y0)*u) for u in np.linspace(0,1,12)]],.0075,M['head'],root)
        # retrovisor
        bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24); o=bpy.context.object; o.scale=(.105,.06,.062); o.location=off((s*1.0,1.83,.90)); o.parent=root; o.data.materials.append(M['paint']); bpy.ops.object.shade_smooth()
        tube('Pie',[off((s*.80,1.86,.82)),off((s*.97,1.84,.88))],.012,M['black'],root)
    return wheels_root

def world(hdr, rot=0, strength=1.0):
    w=bpy.context.scene.world; w.use_nodes=True; N=w.node_tree.nodes; L=w.node_tree.links; N.clear()
    tc=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,rot)
    e=N.new('ShaderNodeTexEnvironment'); e.image=bpy.data.images.load(hdr); b=N.new('ShaderNodeBackground'); b.inputs[1].default_value=strength; o=N.new('ShaderNodeOutputWorld')
    L.new(tc.outputs['Generated'],mp.inputs[0]); L.new(mp.outputs[0],e.inputs[0]); L.new(e.outputs[0],b.inputs[0]); L.new(b.outputs[0],o.inputs[0])

def camera(loc, look, lens=35, fstop=None, focus=None, roll=0):
    c=bpy.data.cameras.new('Cam'); c.lens=lens; o=bpy.data.objects.new('Cam',c); s=bpy.context.scene; s.collection.objects.link(o); o.location=loc
    d=Vector(look)-Vector(loc); q=d.to_track_quat('-Z','Y'); o.rotation_euler=q.to_euler(); o.rotation_euler.rotate_axis('Z',roll)
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=(Vector(focus or look)-Vector(loc)).length
    s.camera=o; return o

def area(loc, look, size, power, color=(1,1,1)):
    l=bpy.data.lights.new('Area','AREA'); l.energy=power; l.size=size; l.color=color; o=bpy.data.objects.new('Area',l); bpy.context.scene.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(Vector(look)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o

def render(path, w=1280, h=720, spp=32, exposure=0, look='AgX - Medium High Contrast'):
    s=bpy.context.scene; s.render.engine='CYCLES'; c=s.cycles; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.03
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=6; c.volume_bounces=0; c.sample_clamp_indirect=6; c.caustics_reflective=False; c.caustics_refractive=False
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.use_persistent_data=True
    s.view_settings.view_transform='AgX'; s.view_settings.look=look; s.view_settings.exposure=exposure
    s.render.image_settings.file_format='PNG'; s.render.filepath=path; bpy.ops.render.render(write_still=True)

def sun(az, el, power=3, color=(1,.72,.45), ang=1.5):
    l=bpy.data.lights.new('Sol','SUN'); l.energy=power; l.color=color; l.angle=math.radians(ang); o=bpy.data.objects.new('Sol',l); bpy.context.scene.collection.objects.link(o)
    d=Vector((math.cos(az)*math.cos(el),math.sin(az)*math.cos(el),math.sin(el))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o

def fog(size, loc, density, noise=False, color=(1,1,1), g=.55):
    m=bpy.data.materials.new('Niebla'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear()
    o=N.new('ShaderNodeOutputMaterial'); v=N.new('ShaderNodeVolumePrincipled'); v.inputs['Density'].default_value=density; v.inputs['Anisotropy'].default_value=g; v.inputs['Color'].default_value=(*color,1); L.new(v.outputs[0],o.inputs['Volume'])
    if noise:
        t=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=noise; n.inputs['Detail'].default_value=4; r=N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.40; r.inputs['From Max'].default_value=.70; r.inputs['To Max'].default_value=density
        L.new(t.outputs['Object'],n.inputs['Vector']); L.new(n.outputs[0],r.inputs['Value']); L.new(r.outputs[0],v.inputs['Density'])
    b=box('Niebla',size,loc,m,bevel=0); return b

def suspension(root, frames, fps=24, speed=0, accel=None, amp=1.0, seed=1):
    """Muelle-amortiguador para altura, cabeceo y balanceo del chasis; las ruedas copian los baches."""
    ch=next(o for o in root.children if o.name.startswith('Chasis')); W=[o for o in root.children if o.name.startswith(('Rueda','Pinza'))]
    rng=np.random.default_rng(seed); k=[(rng.uniform(.25,2.5),rng.uniform(0,6.28),rng.uniform(.3,1)) for _ in range(12)]
    road=lambda x,y: amp*.0045*sum(a*math.sin(f*y+p+x*f*.7) for f,p,a in k)
    sub=40; dt=1/fps/sub; z=vz=pt=vp=rl=vr=0.; out=[]; pos=0.
    for fr in range(frames+1):
        out.append((z,pt,rl,pos))
        for _ in range(sub):
            t=fr/fps; a=accel(t) if accel else 0.; pos+=speed*dt
            c={(sx,sy):road(sx*.8,pos-sy*1.3) for sx in(-1,1) for sy in(-1,1)}
            mz=sum(c.values())/4; mp=((c[1,-1]+c[-1,-1])-(c[1,1]+c[-1,1]))/5.2; mr=((c[1,1]+c[1,-1])-(c[-1,1]+c[-1,-1]))/3.2
            w=2*math.pi*1.9; d=2*.32*w                       # 1,9 Hz, amortiguacion 0,32
            vz+=(-w*w*(z-mz)-d*vz)*dt; z+=vz*dt; vp+=(-w*w*(pt-mp-a*.0016)-d*vp)*dt; pt+=vp*dt; vr+=(-w*w*(rl-mr)-d*vr)*dt; rl+=vr*dt
    for fr,(z,pt,rl,pos) in enumerate(out):
        root.location.y=-pos; root.keyframe_insert('location',index=1,frame=fr)
        ch.location.z=z; ch.rotation_euler=(-pt,-rl,0); ch.keyframe_insert('location',index=2,frame=fr); ch.keyframe_insert('rotation_euler',frame=fr)
        for o in W:
            if 'z0' not in o: o['z0']=o.location.z
            o.location.z=o['z0']+.6*road(math.copysign(.8,o.location.x),pos-(-1 if o.location.y<0 else 1)*-1.3); o.keyframe_insert('location',index=2,frame=fr)
            if o.name.startswith('Rueda'): o.rotation_euler.x=pos/.34; o.keyframe_insert('rotation_euler',index=0,frame=fr)
    for o in [root,ch]+W:
        for l in o.animation_data.action.layers:
            for st in l.strips:
                for bag in st.channelbags:
                    for fc in bag.fcurves:
                        for kp in fc.keyframe_points: kp.interpolation='LINEAR'
    return out
