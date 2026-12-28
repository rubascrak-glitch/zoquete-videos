"""Prepara el coche aportado por el usuario: materiales nuevos, ruedas separadas y chasis para la suspension."""
import sys; from lib import *; import bmesh
def nod(m): return m.node_tree.nodes,m.node_tree.links,next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def noise_bump(m,scale,dist,strg,det=2):
    N,L,b=nod(m); t=N.new('ShaderNodeTexCoord'); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=det; u=N.new('ShaderNodeBump'); u.inputs['Distance'].default_value=dist; u.inputs['Strength'].default_value=strg; L.new(t.outputs['Object'],n.inputs['Vector']); L.new(n.outputs[0],u.inputs['Height']); L.new(u.outputs[0],b.inputs['Normal']); return m
def pintura(col=(.006,.018,.060)):
    m=mat('PinturaGT',col,.30,.65,1); N,L,b=nod(m); b.inputs['Coat Roughness'].default_value=.015; b.inputs['Coat IOR'].default_value=1.6; t=N.new('ShaderNodeTexCoord'); v=N.new('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=1400; L.new(t.outputs['Object'],v.inputs['Vector'])
    s=N.new('ShaderNodeSeparateColor'); L.new(v.outputs['Color'],s.inputs[0]); r=N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.55; r.inputs['From Max'].default_value=1; L.new(s.outputs[0],r.inputs['Value']); f=N.new('ShaderNodeLayerWeight'); f.inputs['Blend'].default_value=.35
    a=N.new('ShaderNodeMix'); a.data_type='RGBA'; a.inputs[6].default_value=(*col,1); a.inputs[7].default_value=(.030,.095,.26,1); L.new(r.outputs[0],a.inputs[0]); c=N.new('ShaderNodeMix'); c.data_type='RGBA'; L.new(f.outputs['Facing'],c.inputs[0]); L.new(a.outputs[2],c.inputs[6]); c.inputs[7].default_value=(.002,.004,.018,1); L.new(c.outputs[2],b.inputs['Base Color'])
    n=N.new('ShaderNodeMix'); n.data_type='VECTOR'; n.inputs[0].default_value=.10; g=N.new('ShaderNodeNewGeometry'); x=N.new('ShaderNodeVectorMath'); x.operation='SUBTRACT'; x.inputs[1].default_value=(.5,.5,.5); L.new(v.outputs['Color'],x.inputs[0]); L.new(g.outputs['Normal'],n.inputs[4]); L.new(x.outputs[0],n.inputs[5]); z=N.new('ShaderNodeVectorMath'); z.operation='NORMALIZE'; L.new(n.outputs[1],z.inputs[0]); L.new(z.outputs[0],b.inputs['Normal']); L.new(g.outputs['Normal'],b.inputs['Coat Normal']); return m
def carbono():
    m=mat('CarbonoGT',(.01,.01,.011),.32,.3,1); N,L,b=nod(m); t=N.new('ShaderNodeTexCoord'); s=N.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Object'],s.inputs[0]); a1=N.new('ShaderNodeMath'); a1.operation='ADD'; L.new(s.outputs[0],a1.inputs[0]); L.new(s.outputs[2],a1.inputs[1]); cb=N.new('ShaderNodeCombineXYZ'); L.new(a1.outputs[0],cb.inputs[0]); L.new(s.outputs[1],cb.inputs[1]); mp=N.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value=(0,0,.785); L.new(cb.outputs[0],mp.inputs[0]); c=N.new('ShaderNodeTexChecker'); c.inputs['Scale'].default_value=170; c.inputs[1].default_value=(.030,.031,.034,1); c.inputs[2].default_value=(.006,.006,.007,1); L.new(mp.outputs[0],c.inputs[0]); L.new(c.outputs[0],b.inputs['Base Color'])
    r=N.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value=.28; r.inputs['To Max'].default_value=.55; L.new(c.outputs[1],r.inputs['Value']); L.new(r.outputs[0],b.inputs['Roughness']); return m
def cristal(name,col,tr=1):
    m=bpy.data.materials.new(name); m.use_nodes=True; N,L=m.node_tree.nodes,m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); x=N.new('ShaderNodeMixShader'); f=N.new('ShaderNodeFresnel'); f.inputs[0].default_value=1.5; t=N.new('ShaderNodeBsdfTransparent'); t.inputs[0].default_value=(*col,1); g=N.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value=.0; L.new(f.outputs[0],x.inputs[0]); L.new(t.outputs[0],x.inputs[1]); L.new(g.outputs[0],x.inputs[2]); L.new(x.outputs[0],o.inputs[0]); return m
def build(src,out):
    reset(); bpy.ops.wm.usd_import(filepath=src); bpy.context.view_layer.update(); W='Wheel_Paint_Red_'
    R={W+'35':pintura(),W+'4':cristal('Cristal',(.80,.86,.86)),W+'9':carbono(),W+'2':mat('PilotoGT',(.25,0,0),.15,emit=(1,.0,.0),power=6,coat=1),W+'59':mat('PilotoGT2',(.25,0,0),.2,emit=(1,0,0),power=3),W+'50':mat('FaroGT',(.9,.9,.92),.12,1,emit=(.85,.93,1),power=5),W+'51':mat('FaroFondo',(.02,.02,.022),.25,.6),
       'EXT_Tyre_001':noise_bump(mat('Caucho',(.013,.013,.014),.78),220,.0012,.5),W+'47':noise_bump(mat('Bajos',(.012,.012,.012),.8),150,.001,.4),'SSR_Rim':mat('LlantaGT',(.055,.050,.045),.20,.95,.7),W+'7':noise_bump(mat('Alcantara',(.018,.018,.020),.92,Sheen_Weight=.5),900,.0006,.5),W+'10':noise_bump(mat('PlasticoGT',(.022,.022,.024),.50),1300,.0004,.4),W+'12':carbono(),W+'30':noise_bump(mat('Cuero',(.016,.016,.017),.45,coat=.15),700,.0008,.5),W+'48':mat('AluminioGT',(.42,.42,.44),.24,1),'INT_PLASTIC':mat('PlasticoInt',(.02,.02,.02),.45)}
    M=[o for o in bpy.data.objects if o.type=='MESH']; keep=[]
    for o in M:
        mw=o.matrix_world.copy(); o.parent=None; o.data=o.data.copy() if o.data.users>1 else o.data; o.data.transform(mw); o.matrix_world.identity()
        for s in o.material_slots:
            if s.material and s.material.name in R: s.material=R[s.material.name]
    dl=mat('Diurna',(.9,.9,.9),.2,emit=(.9,.95,1),power=8)
    for o in M:
        if len(o.data.vertices) and np.mean([v.co.y for v in o.data.vertices[:50]])<-1:
            for s in o.material_slots:
                if s.material and s.material.name.startswith('Piloto'): s.material=dl
    off=np.array((.0957,.0,-.0628))
    def bb(o): a=np.empty(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',a); a=a.reshape(-1,3); return a.min(0),a.max(0)
    B={o.name:bb(o) for o in M if len(o.data.vertices)}; T=[o for o in M if o.data.materials and o.data.materials[0].name=='Caucho']; used=set(); groups=[]
    for t in T:
        a,b=B[t.name]; c=(a+b)/2; r=(b[2]-a[2])/2; g=[t]; cal=[]
        for o in M:
            if o in T or o.name not in B: continue
            p,q=B[o.name]; e=(p+q)/2
            if (p>a-.03).all() and (q<b+.03).all():
                (g if max(abs(e[1]-c[1]),abs(e[2]-c[2]))<.03 else cal).append(o)
        groups.append((c,r,g,cal)); used|={o.name for o in g+cal}
    rest=[o for o in M if o.name not in used and o.name in B]; paint=[o for o in rest if o.data.materials and o.data.materials[0].name=='PinturaGT']; oth=[o for o in rest if o not in paint]
    def join(objs,name,c):
        bpy.ops.object.select_all(action='DESELECT')
        for o in objs: o.select_set(True)
        bpy.context.view_layer.objects.active=objs[0]
        if len(objs)>1: bpy.ops.object.join()
        o=bpy.context.object; o.name=name; o.data.transform(__import__('mathutils').Matrix.Translation(-Vector(c))); return o
    E=lambda n,p=None: (lambda o:(bpy.context.scene.collection.objects.link(o),setattr(o,'parent',p),o)[2])(bpy.data.objects.new(n,None))
    root=E('Coche'); ch=E('Chasis',root); print('ruedas',[(round(float(c[0]),2),round(float(c[1]),2),round(float(r),3),len(g),len(k)) for c,r,g,k in groups])
    for i,(c,r,g,cal) in enumerate(groups):
        w=E('Rueda',root); w.location=c-off; w['rueda']=1; w['radio']=float(r); join(g,'Neumatico%d'%i,c).parent=w
        if cal: k=join(cal,'Pinza%d'%i,c); k.parent=root; k.location=c-off
    P_=join(paint,'Carroceria',off); P_.parent=ch
    if P_.data.has_custom_normals: bpy.context.view_layer.objects.active=P_; bpy.ops.mesh.customdata_custom_splitnormals_clear()
    bm=bmesh.new(); bm.from_mesh(P_.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=.00015); bm.to_mesh(P_.data); bm.free(); bpy.ops.object.select_all(action='DESELECT'); P_.select_set(True); bpy.context.view_layer.objects.active=P_; bpy.ops.object.shade_smooth_by_angle(angle=math.radians(32)); w_=P_.modifiers.new('wn','WEIGHTED_NORMAL'); w_.keep_sharp=True
    vi=[o for o in oth if o.data.materials[0].name=='Cristal' and (lambda a,b:(a[0]+b[0])/2>.55 and a[2]>.60 and abs(a[1]+b[1])/2<.45)(*B[o.name])]; oth=[o for o in oth if o not in vi]; print('ventanilla',[o.name for o in vi])
    if vi: join(vi,'VentanillaIzq',off).parent=ch
    join(oth,'Resto',off).parent=ch
    for o in list(bpy.data.objects):
        if o.type=='EMPTY' and o.name not in('Coche','Chasis') and not o.name.startswith('Rueda'): bpy.data.objects.remove(o)
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=out)
def load(path):
    with bpy.data.libraries.load(path) as (a,b): b.objects=a.objects
    for o in b.objects: bpy.context.scene.collection.objects.link(o)
    return next(o for o in b.objects if o.name.startswith('Coche'))
if __name__=='__main__':
    if sys.argv[1]=='build': build(sys.argv[2],sys.argv[3])
    else:
        v,f,out=sys.argv[1:4]; reset(); world(os.path.dirname(A)+'/cielo.exr',rot=1.0); sun(-1.6,.3,3,(1,.75,.5)); plane('Suelo',60,60,pbr('asphalt_track',.25)); load(f)
        camera(dict(front=(-3.3,-4.4,1.15),rear=(2.9,4.9,1.3),int=(-1.9,-1.9,1.25))[v],dict(int=(.1,.1,.85)).get(v,(0,0,.55)),dict(int=38).get(v,44)); render(out,800,450,24,.2)
