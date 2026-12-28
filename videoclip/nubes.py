"""Cielo panoramico con nubes volumetricas (se renderiza una vez y sirve de entorno)."""
import sys; from lib import *
s=reset(); world(A+'/h/qwantani_sunset_puresky.hdr'); im=bpy.data.images[0]; a=np.empty(len(im.pixels),np.float32); im.pixels.foreach_get(a); w,h=im.size; a=a.reshape(h,w,4)[...,:3].sum(-1); i=np.unravel_index(a.argmax(),a.shape); az=-(i[1]/w-.5)*2*math.pi; el=(i[0]/h-.5)*math.pi; print('SOL',az,el)
sun(az,math.radians(7),5,(1,.62,.35))
m=bpy.data.materials.new('Nube'); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; N.clear(); o=N.new('ShaderNodeOutputMaterial'); v=N.new('ShaderNodeVolumePrincipled'); v.inputs['Anisotropy'].default_value=.55
t=N.new('ShaderNodeTexCoord'); mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(.0011,.0011,.0024); n=N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=1; n.inputs['Detail'].default_value=7; n.inputs['Roughness'].default_value=.57
r=N.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value=.545; r.inputs['From Max'].default_value=.70; r.inputs['To Max'].default_value=.012
L.new(t.outputs['Object'],mp.inputs[0]); L.new(mp.outputs[0],n.inputs['Vector']); L.new(n.outputs[0],r.inputs['Value']); L.new(r.outputs[0],v.inputs['Density']); L.new(v.outputs[0],o.inputs['Volume'])
box('Dominio',(14000,14000,450),(0,0,1150),m,bevel=0)
c=camera((0,0,2),(0,10,2)); c.data.type='PANO'; c.data.panorama_type='EQUIRECTANGULAR'; c.data.clip_end=1e5; c.rotation_euler=(math.pi/2,0,-math.pi/2)
s.cycles.volume_max_steps=128; s.render.resolution_x=2048
import lib
def go(p):
    x=s.render; x.engine='CYCLES'; k=s.cycles; k.samples=24; k.use_denoising=True; k.volume_bounces=2; k.max_bounces=4; x.resolution_x=1920; x.resolution_y=960; x.image_settings.file_format='OPEN_EXR'; x.image_settings.color_depth='16'; x.filepath=p; bpy.ops.render.render(write_still=True)
    s.view_settings.view_transform='AgX'; x.image_settings.file_format='PNG'; bpy.data.images['Render Result'].save_render(p.replace('.exr','.png'))
go(sys.argv[1])
