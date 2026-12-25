"""Fondos 3D de miniatura en la calle. python mini_calle.py S salida.jpg ancho alto muestras calma|caos|heroe"""
import sys,os;S,SAL,W_,H_,N_,MODO=sys.argv[1:7];sys.argv=['x',S,'mini',S+'/x',W_,N_];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import planos as p
from planos import *;R=random.Random(5);sc=p.abre_calle(38);p.ajusta(1.0,.4,'AgX - High Contrast');sc.render.use_motion_blur=False;sc.render.resolution_x=int(W_);sc.render.resolution_y=int(H_)
def rot(yaw,pit,rol):return (Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(pit),4,'X')@Matrix.Rotation(math.radians(rol),4,'Y')).to_euler()
def pon(k,q,r=(0,0,0),s=1):o=bpy.data.objects.new('v',None);o.instance_type='COLLECTION';o.instance_collection=bpy.data.collections[k];o.location=q;o.rotation_euler=rot(*r);o.scale=(s,)*3;sc.collection.objects.link(o);return o
CX=24
for o in list(sc.collection.objects):
    if o.name.startswith(('coche_','mob_')) and o.instance_type=='COLLECTION':
        d=CX-o.location.x
        if d<13 and d>-20:bpy.data.objects.remove(o);continue   # despeja el primer término
        if o.name.startswith('coche_') and o.instance_collection.name=='covered_car':o.instance_collection=bpy.data.collections[R.choice(['coche_blanco','coche_azul','coche_plata'])]
        if MODO!='calma':
            c=o.name.startswith('coche_');o.location.z+=R.uniform(.8,5.5) if c else R.uniform(2,7);o.location.y*=R.uniform(.35,.95);e=o.rotation_euler;o.rotation_euler=(e.x+R.uniform(-.9,.9),e.y+R.uniform(-1.2,1.2),e.z+R.uniform(-.7,.7))
VAR=dict(q.split('=') for q in os.environ.get('VAR','').split(',') if q);g=lambda k,d:float(VAR.get(k,d))
if MODO=='calma':pon('coche',(CX-6.6,.1,0),(97,0,0))
elif MODO=='caos':pon('coche',(CX-6.3,.05,g('z',1.75)),(g('y',72),g('p',24),g('r',-34)));pon('coche_azul',(CX-15,-2.9,4.6),(60,20,-40));pon('coche_blanco',(CX-17,2.9,3.4),(120,25,40))
else:pon('coche',(CX-5.7,-.75,g('z',1.95)),(g('y',66),g('p',24),g('r',-32)));pon('coche_azul',(CX-15,3.4,4.2),(120,20,40));pon('coche_blanco',(CX-19,-3.4,5.2),(60,20,-40))
v=int(W_)<int(H_)
cam((CX,0,1.05),(CX-10,0,1.75 if v else 2.0),23 if v else 26)
if v:sc.camera.data.sensor_fit='HORIZONTAL';sc.camera.data.lens=36
f=bpy.data.lights.new('f','AREA');f.energy=900;f.size=5;o=bpy.data.objects.new('f',f);sc.collection.objects.link(o);o.location=(CX+1,-4,5);o.rotation_euler=(Vector((CX-6.5,0,1.8))-o.location).to_track_quat('-Z','Y').to_euler()
sc.render.filepath=SAL;sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=96;bpy.ops.render.render(write_still=True);print('OK',MODO)
