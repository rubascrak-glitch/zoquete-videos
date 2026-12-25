"""Fondo 3D de la miniatura 01. python mini.py S salida.jpg ancho muestras"""
import sys,os;S,SAL,W_,N_=sys.argv[1:5];sys.argv=['x',S,'mini',S+'/x',W_,N_];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import planos as p
from planos import *;R=random.Random(11)
sc,T,NU=p.globo((-.55,-.85,.55),4.6,centro=(.6,1,.1),giro=40);p.ajusta(.55,.4,'AgX - High Contrast')
C=Vector((-.10,0,-.62));giro=math.radians(-68)
for o in bpy.context.scene.objects:
    if o.type=='MESH' and not o.parent:o.location=C;o.scale=(1.28,)*3
T.rotation_euler=(math.radians(26),0,giro)
with bpy.data.libraries.load(S+'/bl/c48.blend') as (a,b):b.collections=['coche','coche_azul','coche_plata','coche_blanco','painted_wooden_bench','street_lamp_01','metal_trash_can','outdoor_table_chair_set_01','island_tree_02','cardboard_box_01','covered_car']
def pon(k,q,rot,s):o=bpy.data.objects.new('v',None);o.instance_type='COLLECTION';o.instance_collection=bpy.data.collections[k];o.location=q;o.rotation_euler=rot;o.scale=(s,)*3;sc.collection.objects.link(o)
pon('coche',(.52,-1.55,.62),(.5,-.55,.45),.165);pon('coche_azul',(1.22,-1.0,.92),(1.0,-.5,.5),.135);pon('coche_blanco',(1.30,-1.2,.36),(.7,-.9,2.4),.135)
pon('painted_wooden_bench',(.62,-1.3,1.12),(.8,.6,.5),.15);pon('metal_trash_can',(.98,-1.5,.30),(1.2,.6,.3),.16);pon('outdoor_table_chair_set_01',(1.75,-.8,.72),(.9,.8,.4),.13);pon('island_tree_02',(1.72,-.4,1.25),(.3,1.2,.2),.075);pon('cardboard_box_01',(.80,-1.5,.98),(.4,.9,.3),.24);pon('covered_car',(1.95,.2,.15),(.4,-1,.6),.12)
# señal de stop: octógono rojo con borde blanco, clavada y frenando en seco
def octo(r,h,m,y):
    bpy.ops.mesh.primitive_cylinder_add(vertices=8,radius=r,depth=h);o=bpy.context.object;o.rotation_euler=(math.pi/2,0,0);bpy.ops.object.transform_apply(rotation=True)
    o.data.transform(Matrix.Rotation(math.pi/8,4,'Y'));bv=o.modifiers.new('b','BEVEL');bv.width=.006;bv.segments=3;o.data.materials.append(m);o.location=(0,y,0);o.parent=E;return o
E=bpy.data.objects.new('señal',None);sc.collection.objects.link(E);ro=mt('rojo',(.50,.003,.006),.4)[0];bl=mt('blanco',(.86,.86,.86),.35)[0];me=mt('acero',(.45,.46,.48),.3,1)[0]
octo(.50,.035,bl,0);octo(.462,.035,ro,-.006)
cu=bpy.data.curves.new('t','FONT');cu.body='STOP';cu.align_x='CENTER';cu.align_y='CENTER';cu.size=.36;cu.extrude=.006;cu.offset=.0085
f=next((x for x in ('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','/usr/share/fonts/truetype/liberation/LiberationSansNarrow-Bold.ttf') if os.path.exists(x)),None)
if f:cu.font=bpy.data.fonts.load(f);cu.offset=.002;cu.size=.33
t=bpy.data.objects.new('t',cu);sc.collection.objects.link(t);cu.materials.append(bl);t.rotation_euler=(math.pi/2,0,0);t.location=(0,-.028,0);t.scale=(1.04,1.62,1);t.parent=E
bpy.ops.mesh.primitive_cylinder_add(radius=.026,depth=1.5,location=(0,.035,-.72));q=bpy.context.object;q.data.materials.append(me);q.parent=E;bpy.ops.object.shade_smooth()
E.location=(-.80,-1.25,.60);E.rotation_euler=(math.radians(-4),math.radians(-9),math.radians(9));E.scale=(.88,)*3
rl=bpy.data.lights.new('r','AREA');rl.energy=80;rl.size=2.5;rl.color=(1,.93,.85);o=bpy.data.objects.new('r',rl);sc.collection.objects.link(o);o.location=(-2.2,-4,2.6);o.rotation_euler=(Vector((0,-.8,.4))-o.location).to_track_quat('-Z','Y').to_euler()
for o in E.children:o.visible_shadow=False
f=bpy.data.lights.new('f','AREA');f.energy=70;f.size=2;f.color=(.6,.8,1);o=bpy.data.objects.new('f',f);sc.collection.objects.link(o);o.location=(2.6,-3.6,1.6);o.rotation_euler=(Vector((.9,-1.2,.6))-o.location).to_track_quat('-Z','Y').to_euler()
cam((.12,-4.6,.50),(.12,0,.40),45);sc.render.use_motion_blur=False;sc.render.filepath=SAL;sc.render.image_settings.quality=96;bpy.ops.render.render(write_still=True);print('OK mini')
