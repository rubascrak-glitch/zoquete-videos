"""La Tierra sola para miniatura. python mini_tierra.py S salida.jpg ancho alto muestras"""
import sys,os;S,SAL,W_,H_,N_=sys.argv[1:6];sys.argv=['x',S,'mini',S+'/x',W_,N_];sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import planos as p
from planos import *
g=lambda k,d:float(os.environ.get(k,d))
sc,T,NU=p.globo((-.55,-.95,.45),4.8,centro=(.6,1,.1),giro=40);p.ajusta(.6,.4,'AgX - High Contrast');sc.render.resolution_x=int(W_);sc.render.resolution_y=int(H_);sc.render.use_motion_blur=False
T.rotation_euler=(math.radians(g('INC',22)),0,math.radians(g('GIRO',-82)))
cam((0,-5.2,.0),(g('MX',.0),0,g('MZ',-.12)),g('LENTE',62));sc.camera.data.sensor_fit='HORIZONTAL'
sc.render.filepath=SAL;sc.render.image_settings.file_format='JPEG';sc.render.image_settings.quality=96;bpy.ops.render.render(write_still=True);print('OK tierra')
