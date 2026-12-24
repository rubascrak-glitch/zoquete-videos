import warnings;warnings.filterwarnings("ignore")
"""Render con iluminación global (Cycles). python render_luz.py carpeta_planos salida ancho muestras plano [paso] [resto] [saltos]"""
import bpy,sys,json,math,os,time,numpy as np
from mathutils import Matrix
src,out,W,spp,pl=sys.argv[1:6];W=int(W);spp=int(spp);paso=int(sys.argv[6]) if len(sys.argv)>6 else 1;solo=[int(x) for x in sys.argv[7].split(',')] if len(sys.argv)>7 else None
C=Matrix(((1,0,0,0),(0,0,-1,0),(0,1,0,0),(0,0,0,1)))
def lin(c): return [((v/255)/12.92 if v/255<=.04045 else ((v/255+.055)/1.055)**2.4) for v in c]
def plano(id):
    d=f'{src}/{id}';P=json.load(open(d+'/plano.json'));B=np.memmap(d+'/datos.bin',mode='r',dtype=np.uint8)
    F=lambda s,t=np.float32:np.frombuffer(B[s[0]:s[0]+s[1]*4].tobytes(),t)
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles
    c.samples=spp;c.use_adaptive_sampling=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.denoising_quality='BALANCED'
    c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=2;c.transmission_bounces=3;c.transparent_max_bounces=8;c.caustics_reflective=False;c.caustics_refractive=False;c.sample_clamp_indirect=4;c.sample_clamp_direct=12;c.blur_glossy=1;c.seed=3
    sc.render.use_persistent_data=True;sc.render.resolution_x=W;sc.render.resolution_y=W*9//16;sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=95
    sc.view_settings.view_transform='AgX';sc.view_settings.look='AgX - High Contrast';sc.view_settings.exposure=.45
    esp=P['est'] is not None
    # mundo: degradado visible en cámara y cielo que ilumina
    w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;n=w.node_tree.nodes;l=w.node_tree.links;n.clear()
    def rampa(vec,inv):
        r=n.new('ShaderNodeValToRGB');e=r.color_ramp.elements
        while len(e)>1:e.remove(e[-1])
        cs=[lin(x) for x in P['cie']];cs=cs[::-1]
        for i,k in enumerate(cs):
            q=e[0] if i==0 else e.new(i/8);q.position=i/8;q.color=(*k,1)
        l.new(vec,r.inputs[0]);return r
    tc=n.new('ShaderNodeTexCoord');s1=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Window'],s1.inputs[0]);r1=rampa(s1.outputs[1],0)
    s2=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Generated'],s2.inputs[0]);mr=n.new('ShaderNodeMapRange');mr.inputs[1].default_value=-.25;mr.inputs[2].default_value=.9;l.new(s2.outputs[2],mr.inputs[0]);r2=rampa(mr.outputs[0],0)
    b1=n.new('ShaderNodeBackground');b2=n.new('ShaderNodeBackground');l.new(r1.outputs[0],b1.inputs[0]);l.new(r2.outputs[0],b2.inputs[0]);b1.inputs[1].default_value=.95
    lp=n.new('ShaderNodeLightPath');mx=n.new('ShaderNodeMixShader');l.new(lp.outputs[0],mx.inputs[0]);l.new(b2.outputs[0],mx.inputs[1]);l.new(b1.outputs[0],mx.inputs[2]);ow=n.new('ShaderNodeOutputWorld');l.new(mx.outputs[0],ow.inputs[0])
    imgs=[bpy.data.images.load(os.path.abspath(f'{d}/{t[0][1]}')) for t in P['tex']]
    mats=[]
    for m in P['mat']:
        x=bpy.data.materials.new('m');x.use_nodes=True;nt=x.node_tree;N=nt.nodes;K=nt.links;b=N['Principled BSDF'];o=N['Material Output'];tx=None
        if m['t']>=0: tx=N.new('ShaderNodeTexImage');tx.image=imgs[m['t']]
        if m['b']:
            em=N.new('ShaderNodeEmission');em.inputs[0].default_value=(*m['c'],1);sh=em.outputs[0]
            if tx:K.new(tx.outputs[0],em.inputs[0])
            if m['o']<1:
                tr=N.new('ShaderNodeBsdfTransparent');z=N.new('ShaderNodeMixShader');z.inputs[0].default_value=m['o'];K.new(tr.outputs[0],z.inputs[1]);K.new(sh,z.inputs[2]);sh=z.outputs[0]
        else:
            b.inputs['Base Color'].default_value=(*m['c'],1);b.inputs['Roughness'].default_value=m['r'];b.inputs['Metallic'].default_value=m['m'];b.inputs['Alpha'].default_value=m['o']
            if m['r']<.7 and m['m']<.1:b.inputs['Coat Weight'].default_value=.12;b.inputs['Coat Roughness'].default_value=.25
            if tx:
                K.new(tx.outputs[0],b.inputs['Base Color']);
                bp=N.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.12;bp.inputs['Distance'].default_value=.02;K.new(tx.outputs[0],bp.inputs['Height']);K.new(bp.outputs[0],b.inputs['Normal'])
            if max(m['e'])>0:b.inputs['Emission Color'].default_value=(*m['e'],1);b.inputs['Emission Strength'].default_value=m['ei']*2.2
            sh=b.outputs[0]
        if P['niebla']:
            fc,a,z=P['niebla'];cd=N.new('ShaderNodeCameraData');q=N.new('ShaderNodeMapRange');q.inputs[1].default_value=a;q.inputs[2].default_value=z;K.new(cd.outputs[2],q.inputs[0]);lp=N.new('ShaderNodeLightPath');mu=N.new('ShaderNodeMath');mu.operation='MULTIPLY';K.new(q.outputs[0],mu.inputs[0]);K.new(lp.outputs[0],mu.inputs[1]);e=N.new('ShaderNodeEmission');e.inputs[0].default_value=(*fc,1);z=N.new('ShaderNodeMixShader');K.new(mu.outputs[0],z.inputs[0]);K.new(sh,z.inputs[1]);K.new(e.outputs[0],z.inputs[2]);sh=z.outputs[0]
        K.new(sh,o.inputs[0]);x['b']=m['b'];mats.append((x,b))
    mes=[]
    for g in P['geo']:
        p=F(g['p']);ix=F(g['i'],np.uint32).astype(np.int32);nt=len(ix)//3;me=bpy.data.meshes.new('g');me.vertices.add(len(p)//3);me.vertices.foreach_set('co',p);me.loops.add(len(ix));me.loops.foreach_set('vertex_index',ix);me.polygons.add(nt);me.polygons.foreach_set('loop_start',np.arange(0,len(ix),3,dtype=np.int32))
        if g['g']:
            mi=np.zeros(nt,np.int32)
            for a,k,i in g['g']:mi[int(a):int(a+k)]=i
            me.polygons.foreach_set('material_index',mi)
        me.polygons.foreach_set('use_smooth',np.ones(nt,bool))
        if g['u']:u=F(g['u']).reshape(-1,2)[ix].ravel();me.uv_layers.new().data.foreach_set('uv',u)
        me.update(calc_edges=True)
        if g['n'] and not g['dyn'] and len(p)//3<20000:me.normals_split_custom_set_from_vertices(F(g['n']).reshape(-1,3).tolist())
        mes.append(me)
    col=sc.collection;obs=[]
    for o in P['obj']:
        me=mes[o['g']]
        while len(me.materials)<len(o['m']):me.materials.append(None)
        x=bpy.data.objects.new('o',me);col.objects.link(x)
        for i,m in enumerate(o['m']):x.material_slots[i].link='OBJECT';x.material_slots[i].material=mats[m][0]
        if mats[o['m'][0]][0]['b']:x.visible_shadow=False;x.visible_diffuse=False
        obs.append(x)
    est=None
    if esp:
        q=F(P['est']).reshape(-1,3);rng=np.random.default_rng(1);v=[];fa=[];O=np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
        for i,k in enumerate(q):v.append(k+O*(.05+.13*rng.random()**3));fa+=[[i*6+a for a in t] for t in((0,2,4),(2,1,4),(1,3,4),(3,0,4),(2,0,5),(1,2,5),(3,1,5),(0,3,5))]
        me=bpy.data.meshes.new('e');me.from_pydata(np.concatenate(v).tolist(),[],fa);est=bpy.data.objects.new('e',me);col.objects.link(est);m=bpy.data.materials.new('e');m.use_nodes=True;e=m.node_tree.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=2.5;m.node_tree.links.new(e.outputs[0],m.node_tree.nodes['Material Output'].inputs[0]);me.materials.append(m)
        for a in('visible_diffuse','visible_glossy','visible_shadow'):setattr(est,a,False)
    cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);col.objects.link(cam);sc.camera=cam;cd.sensor_fit='VERTICAL';cd.clip_end=400;cd.dof.use_dof=True
    luz={};os.makedirs(f'{out}/{id}',exist_ok=True);vis=[None]*len(obs)
    dyn=[(i,dict((f,s) for f,s in g['dyn'])) for i,g in enumerate(P['geo']) if g['dyn']];im=[(i,sorted(t)) for i,t in enumerate(P['tex']) if len(t)>1];ani=[(i,m['ani']) for i,m in enumerate(P['mat']) if m['ani']]
    ult={};t0=time.time();nr=0
    for k,f in enumerate(P['fr']):
        if solo is not None:
            if k not in solo:continue
        elif k%paso:continue
        fn=f'{out}/{id}/{f["f"]:05d}.jpg'
        if os.path.exists(fn) and solo is None:continue
        M=F(f['m']).reshape(-1,17);act={int(r[0]):r[1:] for r in M}
        for i,o in enumerate(obs):
            v=i in act
            if vis[i]!=v:o.hide_render=not v;vis[i]=v
            if v:o.matrix_world=C@Matrix(act[i].reshape(4,4).T.tolist())
        for i,D in dyn:
            j=max((q for q in D if q<=k),default=None)
            if j is not None and ult.get(('g',i))!=j:ult[('g',i)]=j;mes[i].vertices.foreach_set('co',F(D[j]));mes[i].update()
        for i,T in im:
            j=[q for q in T if q[0]<=k][-1]
            if ult.get(('t',i))!=j[1]:ult[('t',i)]=j[1];imgs[i].filepath=os.path.abspath(f'{d}/{j[1]}');imgs[i].reload()
        for i,A in ani:
            j=[q for q in A if q[0]<=k]
            if j and ult.get(('a',i))!=j[-1]:ult[('a',i)]=j[-1];mats[i][1].inputs['Emission Strength'].default_value=j[-1][1]*2.2;mats[i][1].inputs['Alpha'].default_value=j[-1][2]
        for q,L in enumerate(f['lu']):
            if L[0]=='est':est.matrix_world=C@Matrix(np.array(L[1:]).reshape(4,4).T.tolist());continue
            if q not in luz:
                ld=bpy.data.lights.new('l','SUN' if L[0]=='sol' else 'POINT');luz[q]=bpy.data.objects.new('l',ld);col.objects.link(luz[q])
                if L[0]=='sol':ld.angle=.045
                else:ld.shadow_soft_size=.25
            o=luz[q];v=C.to_3x3()@__import__('mathutils').Vector(L[1:4]);o.data.color=L[5:8]
            if L[0]=='sol':o.rotation_euler=v.to_track_quat('Z','Y').to_euler();o.data.energy=L[4]*1.4
            else:o.location=v;o.data.energy=L[4]*22
        b2.inputs[1].default_value=(f['ai'] or .5)*(1.35 if not esp else .9)
        cam.matrix_world=C@Matrix(np.array(f['cam']).reshape(4,4).T.tolist());cd.angle_y=math.radians(f['fov']);cd.dof.focus_distance=f['foco'];cd.dof.aperture_fstop=max(.35,3.2/max(3,f['foco'])*1.0)
        sc.render.filepath=fn;bpy.ops.render.render(write_still=True);nr+=1
    if nr:print('LISTO',id,nr,'imgs',round((time.time()-t0)/nr,2),'s/img',flush=True)
for p in pl.split(','):plano(p)
