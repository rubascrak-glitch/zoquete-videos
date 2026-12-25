"""Calle fotorrealista con piezas escaneadas de Poly Haven (CC0). Uso: python calle.py CARPETA_PH COCHE.gltf SALIDA.blend"""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from real import *
import random
def importa(ruta):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=ruta);bpy.context.view_layer.update();return [o for o in bpy.data.objects if o not in a]
def coge(ruta,nombre):
    """importa un modelo y lo deja como colección instanciable, apoyado en z=0 y centrado"""
    os_=importa(ruta);c=bpy.data.collections.new(nombre);c.use_fake_user=True
    for o in os_:
        for k in list(o.users_collection):k.objects.unlink(o)
        c.objects.link(o)
    return c
def pon(c,p,rz=0,e=1,n=None):
    o=bpy.data.objects.new(n or c.name,None);o.instance_type='COLLECTION';o.instance_collection=c;o.location=p;o.rotation_euler=(0,0,rz);o.scale=(e,)*3;bpy.context.scene.collection.objects.link(o);return o
def pbr(nm,D,esc,mancha=.35,gan=1,rug=0):
    x,n,l,b=mt(nm);tc=n.new('ShaderNodeNewGeometry');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1/esc,)*3;l.new(tc.outputs['Position'],mp.inputs[0])
    def im(f,cs):t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(f'{D}/{f}.jpg',check_existing=True);t.image.colorspace_settings.name=cs;l.new(mp.outputs[0],t.inputs[0]);return t.outputs[0]
    nz=n.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=.23;nz.inputs['Detail'].default_value=5;l.new(tc.outputs['Position'],nz.inputs['Vector']);k=n.new('ShaderNodeMapRange');k.inputs[1].default_value=.3;k.inputs[2].default_value=.7;k.inputs[3].default_value=gan*(1-mancha);k.inputs[4].default_value=gan*(1+mancha);l.new(nz.outputs[0],k.inputs[0])
    h=n.new('ShaderNodeHueSaturation');l.new(im('Diffuse','sRGB'),h.inputs[4]);l.new(k.outputs[0],h.inputs[2]);l.new(h.outputs[0],b.inputs['Base Color']);l.new(mate(n,l,'ADD',im('Rough','Non-Color'),rug),b.inputs['Roughness'])
    nm_=n.new('ShaderNodeNormalMap');nm_.inputs[0].default_value=1;l.new(im('nor_gl','Non-Color'),nm_.inputs[1]);l.new(nm_.outputs[0],b.inputs['Normal']);return x
def caja(nm,a,b,m,bis=0):
    x0,y0,z0=a;x1,y1,z1=b;v=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)];o=malla(nm,v,[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],m)
    if bis:q=o.modifiers.new('b','BEVEL');q.width=bis;q.segments=3
    return o
def monta(D,coche,semilla=4,largo=150):
    R=random.Random(semilla);sc=bpy.context.scene;f=importa(f'{D}/modular_urban_apartments_facade/modular_urban_apartments_facade.gltf');K={o.name:o for o in f if o.type=='MESH'}
    # tono propio por edificio: multiplica el color de la textura por el color del objeto
    for m in {s.material for o in K.values() for s in o.material_slots if s.material}:
        n,l=nodos(m);b=next((q for q in n if q.type=='BSDF_PRINCIPLED'),None)
        if not b or not b.inputs['Base Color'].links:continue
        s=b.inputs['Base Color'].links[0].from_socket;oi=n.new('ShaderNodeObjectInfo');x=n.new('ShaderNodeMix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;hs=n.new('ShaderNodeHueSaturation');hs.inputs[1].default_value=.5;hs.inputs[2].default_value=1.9;l.new(s,hs.inputs[4]);l.new(hs.outputs[0],x.inputs[6]);l.new(oi.outputs['Color'],x.inputs[7]);l.new(x.outputs[2],b.inputs['Base Color'])
    col=lambda o:(o.matrix_world.translation.copy())
    base={k:o.matrix_world.copy() for k,o in K.items()}
    def pieza(k,org,M,c):
        o=bpy.data.objects.new(k,K[k].data);o.matrix_world=M@Matrix.Translation(-Vector(org))@base[k];o.color=c;sc.collection.objects.link(o)
    V=[('centered_large',8),('centered_small',12),('centered_double',16)];tej=mt('azotea',(.18,.17,.16),.95)[0];mur=mt('medianera',(.42,.36,.30),.95)[0]
    def edificio(x,lado,nb,np_,c):
        """nb módulos de 3 m, np_ plantas; lado +1 fachada mirando al sur, -1 al norte"""
        y=8.2*lado;P=Matrix.Translation((x if lado>0 else x+nb*3,y,.16))@Matrix.Rotation(0 if lado>0 else math.pi,4,'Z');v,vx=R.choice(V);z=0;cm=R.choice([(1,1,1,1),(1.6,1.6,1.55,1),(.55,.5,.45,1),(.6,.75,.65,1)])
        for p in range(np_):
            for i in range(nb):
                T=P@Matrix.Translation((i*3,0,z))
                if p==0 and i==nb//2:pieza('wall_door_centered_large_01',(8,0,0),T,c);pieza('door_centered_large_01',(8,0,0),T,(1,1,1,1))
                else:
                    t=1 if p==0 else(3 if p==np_-1 and np_>4 else 2);zz={1:4,2:8,3:12}[t];pieza(f'wall_window_{v}_0{t}',(vx,0,zz),T,c);pieza(f'window_{v}_0{t}',(vx,0,zz),T,cm)
                pieza('cornice_standard_standard_01' if p<np_-1 else 'crown_standard_standard_01',(-3,0,3.4 if p<np_-1 else 4),P@Matrix.Translation((i*3,0,z+3)),c)
            z+=3.2
        h=z+.5;a,b=(y+.06,y+11) if lado>0 else (y-11,y-.06);w=nb*3
        for q in((x+.02,x+.2),(x+w-.2,x+w-.02)):caja('med',(q[0],a,0),(q[1],b,h),mur)
        caja('fondo',(x,(a+b)/2,0),(x+w,(a+b)/2+.2,h),mur);caja('azotea',(x,a,h-.4),(x+w,b,h-.3),tej)
    tonos=[(1,1,.92,1),(.95,.62,.45,1),(.80,.95,1,1),(1,.92,.62,1),(.62,.66,.66,1),(.85,.45,.35,1),(.78,.86,.72,1),(1,.98,1,1)]
    for lado in(1,-1):
        x=-40;u=None
        while x<largo:
            nb=R.choice([3,4,4,5]);c=R.choice([t for t in tonos if t!=u]);u=c;edificio(x,lado,nb,R.choice([4,5,5,6]),c);x+=nb*3
    for o in K.values():
        for k in list(o.users_collection):k.objects.unlink(o)
    # firme, aceras, bordillo, pintura
    asf=pbr('asfalto',D+'/asphalt_02',3.2,.25,.62,-.12);ace=pbr('acera',D+'/concrete_pavers',2.4,.2,.9);bor=mt('bordillo',(.42,.41,.39),.85)[0];pin=mt('pintura',(.72,.72,.70),.7)[0]
    malla('calzada',[(-80,-4.6,0),(400,-4.6,0),(400,4.6,0),(-80,4.6,0)],[(0,1,2,3)],asf)
    for s in(1,-1):
        a,b=sorted((4.75*s,8.4*s));caja('acera',(-80,a,-.2),(400,b,.15),ace);a,b=sorted((4.55*s,4.77*s));caja('bordillo',(-80,a,-.2),(400,b,.155),bor,.02)
    for i in range(80):malla('raya',[(-60+i*5,-.07,.004),(-57.6+i*5,-.07,.004),(-57.6+i*5,.07,.004),(-60+i*5,.07,.004)],[(0,1,2,3)],pin)
    C={k:coge(f'{D}/{k}/{k}.gltf',k) for k in('street_lamp_01','covered_car','metal_trash_can','fire_hydrant','painted_wooden_bench','outdoor_table_chair_set_01','trashbag','cardboard_box_01','utility_box_01','concrete_road_barrier','island_tree_02','water_manhole_cover')}
    C['coche']=coge(coche,'coche');CO=['coche']
    for nm,c,me in(('blanco',(.75,.75,.73),0),('gris',(.16,.17,.18),.6),('negro',(.012,.012,.014),.2),('azul',(.02,.07,.2),.4),('plata',(.45,.46,.47),.8)):
        q=bpy.data.collections.new('coche_'+nm);cop={};dup={}
        for o in C['coche'].objects:
            d=o.copy();dup[o]=d;q.objects.link(d)
            if d.type=='MESH':
                for i_,s in enumerate(d.material_slots):
                    m=o.material_slots[i_].material
                    if m and 'paint' in m.name.lower():
                        s.link='OBJECT'
                        if m not in cop:
                            z=cop[m]=m.copy();b=next(k for k in z.node_tree.nodes if k.type=='BSDF_PRINCIPLED');i=b.inputs['Base Color']
                            for L in list(i.links):z.node_tree.links.remove(L)
                            i.default_value=(*c,1);b.inputs['Metallic'].default_value=me;b.inputs['Coat Weight'].default_value=1;b.inputs['Coat Roughness'].default_value=.03
                        s.material=cop[m]
        for o,d in dup.items():
            if o.parent in dup:d.parent=dup[o.parent];d.matrix_parent_inverse=o.matrix_parent_inverse.copy()
        C['coche_'+nm]=q;CO.append('coche_'+nm)
    for m in {s.material for o in C['covered_car'].objects if o.type=='MESH' for s in o.material_slots if s.material}:
        n,l=nodos(m);b=next(q for q in n if q.type=='BSDF_PRINCIPLED');i=b.inputs['Base Color']
        if i.links:h=n.new('ShaderNodeHueSaturation');h.inputs[1].default_value=.7;h.inputs[2].default_value=5;l.new(i.links[0].from_socket,h.inputs[4]);l.new(h.outputs[0],i)
    for i,x in enumerate(range(-30,largo,18)):
        for s in(1,-1):
            pon(C['street_lamp_01'],(x+(0 if s>0 else 9),5.3*s,.15),0,1.25,f'farola_{i}_{s}')
            pon(C['island_tree_02'],(x+(9 if s>0 else 0),5.9*s,.12),R.uniform(0,6),R.uniform(1.7,2.2),f'arbol_{i}_{s}')
    for i,x in enumerate(range(-22,largo,7)):
        for s in(1,-1):
            r=R.random()
            if r<.62:pon(C[R.choice(CO) if R.random()<.85 else 'covered_car'],(x+R.uniform(-.4,.4),3.55*s,0),math.pi/2*(1 if s<0 else -1),1,f'coche_{i}_{s}')
    for i,x in enumerate(range(-20,largo,11)):
        s=R.choice([1,-1]);k=R.choice(['metal_trash_can','painted_wooden_bench','utility_box_01','trashbag','fire_hydrant']);pon(C[k],(x+3,(5.6 if k!='utility_box_01' else 7.6)*s,.15),0 if s<0 else math.pi,1,f'mob_{i}')
    return C
if __name__=='__main__':
    D,coche,out=sys.argv[1:4];sc=ini();monta(D,coche)
    w=bpy.data.worlds.new('w');sc.world=w;n,l=nodos(w);e=n.new('ShaderNodeTexEnvironment');e.image=bpy.data.images.load(D+'/'+sys.argv[4]+'.hdr');mp=n.new('ShaderNodeMapping');mp.name='giro';I=np.array(e.image.pixels[:],np.float32).reshape(e.image.size[1],-1,4)[...,:3].sum(-1);k=np.unravel_index(I.argmax(),I.shape);az=(.5-(k[1]+.5)/I.shape[1])*2*math.pi;el=((k[0]+.5)/I.shape[0]-.5)*180;print('SOL az',round(math.degrees(az)),'elev',round(el),'max',I.max());mp.inputs['Rotation'].default_value[2]=0;sc['sol_az']=az;tc=n.new('ShaderNodeTexCoord');l.new(tc.outputs[0],mp.inputs[0]);l.new(mp.outputs[0],e.inputs[0]);l.new(e.outputs[0],n['Background'].inputs[0])
    bpy.ops.wm.save_as_mainfile(filepath=out);print('GUARDADO',len(sc.collection.objects))
