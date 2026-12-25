"""Utilidades de escenas realistas para Cycles: cielo físico, Madrid real, Tierra desde el espacio, agua."""
import warnings;warnings.filterwarnings('ignore')
import bpy,math,numpy as np,time,os
from mathutils import Vector,Matrix
def ini(W=1280,spp=16,exp=0,look='AgX - Medium High Contrast'):
    bpy.ops.wm.read_factory_settings(use_empty=True);sc=bpy.context.scene;sc.render.engine='CYCLES';c=sc.cycles
    c.samples=spp;c.use_adaptive_sampling=False;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.denoising_prefilter='FAST';c.denoising_quality='BALANCED'
    c.max_bounces=5;c.diffuse_bounces=3;c.glossy_bounces=3;c.transmission_bounces=4;c.transparent_max_bounces=8;c.caustics_reflective=c.caustics_refractive=False;c.sample_clamp_indirect=5;c.seed=3
    r=sc.render;r.use_persistent_data=True;r.resolution_x=W;r.resolution_y=W*9//16;r.image_settings.file_format='JPEG';r.image_settings.quality=95
    sc.view_settings.view_transform='AgX';sc.view_settings.look=look;sc.view_settings.exposure=exp
    cd=bpy.data.cameras.new('c');sc.camera=bpy.data.objects.new('c',cd);sc.collection.objects.link(sc.camera);cd.clip_end=1e6;return sc
def cam(p,q,lente=35,f=None,foco=None):
    o=bpy.context.scene.camera;o.location=p;o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();o.data.lens=lente
    if f:o.data.dof.use_dof=True;o.data.dof.aperture_fstop=f;o.data.dof.focus_distance=foco or (Vector(q)-Vector(p)).length
def nodos(m):m.use_nodes=True;return m.node_tree.nodes,m.node_tree.links
def cielo(elev=18,rot=200,fuerza=.12,polvo=1.5,aire=1.0,sol=1.0):
    w=bpy.data.worlds.new('w');bpy.context.scene.world=w;n,l=nodos(w);s=n.new('ShaderNodeTexSky')
    for t in('MULTIPLE_SCATTERING','NISHITA'):
        try:s.sky_type=t;break
        except TypeError:pass
    s.sun_elevation=math.radians(elev);s.sun_rotation=math.radians(rot);s.sun_intensity=sol
    for a,v in(('air_density',aire),('dust_density',polvo),('aerosol_density',polvo)):
        if hasattr(s,a):setattr(s,a,v)
    l.new(s.outputs[0],n['Background'].inputs[0]);n['Background'].inputs[1].default_value=fuerza;return s
def malla(nm,v,f,mat,uv=None,suave=False,col=None):
    f=np.asarray(f,np.int32);k=f.shape[1];me=bpy.data.meshes.new(nm);me.vertices.add(len(v));me.vertices.foreach_set('co',np.asarray(v,np.float32).ravel());me.loops.add(f.size);me.loops.foreach_set('vertex_index',f.ravel());me.polygons.add(len(f));me.polygons.foreach_set('loop_start',np.arange(0,f.size,k,dtype=np.int32));me.polygons.foreach_set('use_smooth',np.full(len(f),suave))
    if uv is not None:me.uv_layers.new(name='uv').data.foreach_set('uv',np.asarray(uv,np.float32)[f.ravel()].ravel())
    if col is not None:me.attributes.new('tono','FLOAT','FACE').data.foreach_set('value',np.asarray(col,np.float32))
    me.update(calc_edges=True);me.materials.append(mat);o=bpy.data.objects.new(nm,me);bpy.context.scene.collection.objects.link(o);return o
def mt(nm,c=(.5,.5,.5),r=.6,m=0,**k):
    x=bpy.data.materials.new(nm);n,l=nodos(x);b=n['Principled BSDF'];b.inputs['Base Color'].default_value=(*c,1);b.inputs['Roughness'].default_value=r;b.inputs['Metallic'].default_value=m
    for a,v in k.items():b.inputs[a.replace('_',' ')].default_value=v
    return x,n,l,b
def mate(n,l,op,a,b=None,c=None):
    q=n.new('ShaderNodeMath');q.operation=op
    for i,v in enumerate((a,b,c)):
        if v is None:continue
        if hasattr(v,'links'):l.new(v,q.inputs[i])
        else:q.inputs[i].default_value=v
    return q.outputs[0]
def niebla(x,n,l,color=(.62,.70,.80),ini_=1500,fin=16000,maxi=.75):
    """perspectiva aérea barata: mezcla con el color del horizonte según la distancia"""
    o=n['Material Output'];s=o.inputs[0].links[0].from_socket;cd=n.new('ShaderNodeCameraData');k=n.new('ShaderNodeMapRange');k.interpolation_type='SMOOTHSTEP';k.inputs[1].default_value=ini_;k.inputs[2].default_value=fin;k.inputs[4].default_value=maxi;l.new(cd.outputs[2],k.inputs[0]);lp=n.new('ShaderNodeLightPath');e=n.new('ShaderNodeEmission');e.inputs[0].default_value=(*color,1);z=n.new('ShaderNodeMixShader');l.new(mate(n,l,'MULTIPLY',k.outputs[0],lp.outputs[0]),z.inputs[0]);l.new(s,z.inputs[1]);l.new(e.outputs[0],z.inputs[2]);l.new(z.outputs[0],o.inputs[0]);return e
def fachada():
    x,n,l,b=mt('muro',r=.8);uv=n.new('ShaderNodeUVMap');s=n.new('ShaderNodeSeparateXYZ');l.new(uv.outputs[0],s.inputs[0]);at=n.new('ShaderNodeAttribute');at.attribute_name='tono';t=at.outputs[2]
    r=n.new('ShaderNodeValToRGB');e=r.color_ramp;e.interpolation='CONSTANT';cs=[(0,(.62,.50,.36)),(.18,(.50,.33,.22)),(.34,(.70,.62,.50)),(.5,(.42,.22,.15)),(.63,(.66,.56,.40)),(.78,(.55,.50,.45)),(.9,(.74,.70,.62))]
    e.elements[0].color=(*cs[0][1],1);e.elements[1].position=cs[1][0];e.elements[1].color=(*cs[1][1],1)
    for p,c in cs[2:]:e.elements.new(p).color=(*c,1)
    l.new(t,r.inputs[0]);fu=mate(n,l,'FRACT',mate(n,l,'DIVIDE',s.outputs[0],2.7));fv=mate(n,l,'FRACT',mate(n,l,'DIVIDE',s.outputs[1],3.2))
    en=lambda f,a,c:mate(n,l,'MULTIPLY',mate(n,l,'GREATER_THAN',f,a),mate(n,l,'LESS_THAN',f,c))
    ve=mate(n,l,'MULTIPLY',en(fu,.3,.7),en(fv,.22,.80));ba=en(fv,.14,.21)
    wn=n.new('ShaderNodeTexWhiteNoise');cb=n.new('ShaderNodeCombineXYZ');l.new(mate(n,l,'FLOOR',mate(n,l,'DIVIDE',s.outputs[0],2.7)),cb.inputs[0]);l.new(mate(n,l,'FLOOR',mate(n,l,'DIVIDE',s.outputs[1],3.2)),cb.inputs[1]);l.new(t,cb.inputs[2]);l.new(cb.outputs[0],wn.inputs[0])
    vc=n.new('ShaderNodeMix');vc.data_type='RGBA';vc.inputs[6].default_value=(.03,.04,.05,1);vc.inputs[7].default_value=(.30,.24,.17,1);l.new(mate(n,l,'GREATER_THAN',wn.outputs[0],.62),vc.inputs[0])
    m1=n.new('ShaderNodeMix');m1.data_type='RGBA';l.new(ve,m1.inputs[0]);ho=n.new('ShaderNodeHueSaturation');ho.inputs[1].default_value=.85;ho.inputs[2].default_value=.55;l.new(r.outputs[0],ho.inputs[4]);l.new(ho.outputs[0],m1.inputs[6]);l.new(vc.outputs[2],m1.inputs[7]);m2=n.new('ShaderNodeMix');m2.data_type='RGBA';l.new(mate(n,l,'MULTIPLY',ba,.45),m2.inputs[0]);l.new(m1.outputs[2],m2.inputs[6]);m2.inputs[7].default_value=(.1,.09,.08,1);l.new(m2.outputs[2],b.inputs['Base Color']);l.new(mate(n,l,'SUBTRACT',.85,mate(n,l,'MULTIPLY',ve,.7)),b.inputs['Roughness']);return x,n,l,b
def madrid(D,nb=(.62,.70,.80)):
    Z=np.load(D+'/mad.npz');H=15000;im=bpy.data.images.load(D+'/sat.png');out={}
    def sat(nm,gan,r=.9,sat_=1.15):
        x,n,l,b=mt(nm,r=r);t=n.new('ShaderNodeTexImage');t.image=im;t.interpolation='Cubic';h=n.new('ShaderNodeHueSaturation');h.inputs[1].default_value=sat_;h.inputs[2].default_value=gan;l.new(t.outputs[0],h.inputs[4]);l.new(h.outputs[0],b.inputs['Base Color']);niebla(x,n,l,nb);return x
    g=Z['g'];n=len(g);X,Y=np.meshgrid(g,g);v=np.column_stack([X.ravel(),Y.ravel(),Z['gz'].ravel()]);i=np.arange(n*n).reshape(n,n);f=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
    uv=lambda v:np.column_stack([(v[:,0]+H)/2/H,(v[:,1]+H)/2/H])
    out['suelo']=malla('suelo',v,f,sat('sat',.6),uv(v),True);x,q,l,b=fachada();niebla(x,q,l,nb);out['muros']=malla('muros',Z['wv'],Z['wf'],x,Z['wu'],col=Z['wc']);out['tejados']=malla('tejados',Z['rv'],Z['rf'],sat('tej',.62,.85,1.15),uv(Z['rv']))
    # árboles: una copa irregular instanciada en miles de puntos
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3,radius=1);a=bpy.context.object;c=np.array([v.co[:] for v in a.data.vertices]);rng=np.random.default_rng(1);d=sum(.12*np.sin(c@rng.normal(0,3.2+k,3)+k) for k in range(5));c*=(1+d)[:,None];c[:,2]=c[:,2]*1.05+1.5;c*=3.4;a.data.vertices.foreach_set('co',c.astype(np.float32).ravel());a.data.update()
    m,q,l,b=mt('copa',(.055,.095,.03),.9);oi=q.new('ShaderNodeObjectInfo');hs=q.new('ShaderNodeHueSaturation');hs.inputs[4].default_value=(.06,.10,.032,1);l.new(mate(q,l,'ADD',mate(q,l,'MULTIPLY',oi.outputs[5] if len(oi.outputs)>5 else oi.outputs[4],.9),.6),hs.inputs[2]);l.new(hs.outputs[0],b.inputs['Base Color']);niebla(m,q,l,nb);a.data.materials.append(m)
    p=malla('puntos',Z['ar'],np.zeros((0,3),int).reshape(0,3) if False else np.array([[0,1,2]]),m);p.instance_type='VERTS';a.parent=p;p.show_instancer_for_render=False;out['arboles']=p;return out
def tierra(I,R=1.0,nubes=True,noche=True,seg=256):
    x,n,l,b=mt('tierra',r=.75);im=lambda f,cs='sRGB':(lambda t:(setattr(t,'image',bpy.data.images.load(I+'/'+f)),setattr(t.image.colorspace_settings,'name',cs),setattr(t,'interpolation','Cubic'),t)[-1])(n.new('ShaderNodeTexImage'))
    d=im('earth-blue-marble.jpg');h=n.new('ShaderNodeHueSaturation');h.inputs[1].default_value=1.1;h.inputs[2].default_value=1.35;l.new(d.outputs[0],h.inputs[4]);l.new(h.outputs[0],b.inputs['Base Color']);w=im('earth-water.png','Non-Color');l.new(mate(n,l,'SUBTRACT',.85,mate(n,l,'MULTIPLY',w.outputs[0],.45)),b.inputs['Roughness'])
    t=im('earth-topology.png','Non-Color');bp=n.new('ShaderNodeBump');bp.inputs['Strength'].default_value=.5;bp.inputs['Distance'].default_value=.012*R;l.new(t.outputs[0],bp.inputs['Height']);l.new(bp.outputs[0],b.inputs['Normal'])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg//2,radius=R);e=bpy.context.object;bpy.ops.object.shade_smooth();e.data.materials.append(x)
    # atmósfera: halo por ángulo rasante
    a,n,l,b=mt('atm');n.remove(b);lw=n.new('ShaderNodeLayerWeight');lw.inputs[0].default_value=.5;geo=n.new('ShaderNodeNewGeometry');em=n.new('ShaderNodeEmission');tr=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');cr=n.new('ShaderNodeValToRGB');E=cr.color_ramp.elements;E[0].position=.0;E[0].color=(0,0,0,1);E[1].position=.42;E[1].color=(1,1,1,1);E.new(.12).color=(.16,.16,.16,1)
    dt=n.new('ShaderNodeVectorMath');dt.operation='DOT_PRODUCT';l.new(geo.outputs['Incoming'],dt.inputs[0]);l.new(geo.outputs['Normal'],dt.inputs[1]);l.new(mate(n,l,'ABSOLUTE',dt.outputs[1]),cr.inputs[0])
    so=n.new('ShaderNodeVectorMath');so.operation='DOT_PRODUCT';so.inputs[1].default_value=(0,0,1);so.name='sol';l.new(geo.outputs['Normal'],so.inputs[0]);k=n.new('ShaderNodeMapRange');k.inputs[1].default_value=-.25;k.inputs[2].default_value=.5;l.new(so.outputs[1],k.inputs[0]);bk=mate(n,l,'SUBTRACT',1,geo.outputs['Backfacing'])
    em.inputs[0].default_value=(.18,.42,1,1);em.inputs[1].default_value=1.5;fa=mate(n,l,'MULTIPLY',mate(n,l,'MULTIPLY',k.outputs[0],bk),mate(n,l,'MULTIPLY',cr.outputs[0],mate(n,l,'POWER',mate(n,l,'SUBTRACT',1.0,mate(n,l,'ABSOLUTE',dt.outputs[1])),2.4)));l.new(mate(n,l,'MULTIPLY',fa,1.0),mx.inputs[0]);l.new(tr.outputs[0],mx.inputs[1]);l.new(em.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],n['Material Output'].inputs[0])
    bpy.ops.mesh.primitive_uv_sphere_add(segments=128,ring_count=64,radius=R*1.028);A=bpy.context.object;bpy.ops.object.shade_smooth();A.data.materials.append(a);A.visible_shadow=False;A.visible_diffuse=False;return e,A,so
