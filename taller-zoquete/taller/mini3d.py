# Miniaturas en 3D real (Blender/Cycles). uso: bl/bin/python mini3d.py salida.png [ancho] [muestras]
import bpy,sys,math,random
from mathutils import Vector,Matrix,Euler
from shapely.geometry import Polygon
from math import sin,cos,pi,radians as R
OUT=sys.argv[1];AN=int(sys.argv[2]) if len(sys.argv)>2 else 960;MU=int(sys.argv[3]) if len(sys.argv)>3 else 48
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;C=S.collection;random.seed(3)
lin=lambda h:tuple((lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(1,3,5))+(1,)
MA={}
def mat(n,col,r=.5,coat=0,sheen=0,bump=0,bs=40,metal=0,sss=0,emi=0):
    if n in MA:return MA[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree;b=N.nodes['Principled BSDF'];I=b.inputs
    I['Base Color'].default_value=lin(col);I['Roughness'].default_value=r;I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.12;I['Sheen Weight'].default_value=sheen;I['Metallic'].default_value=metal
    if sss:I['Subsurface Weight'].default_value=sss;I['Subsurface Radius'].default_value=(.12,.2,.05);I['Subsurface Scale'].default_value=.4
    if emi:I['Emission Color'].default_value=lin(col);I['Emission Strength'].default_value=emi
    if bump:
        t=N.nodes.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=bs;t.inputs['Detail'].default_value=5;u=N.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;u.inputs['Distance'].default_value=.02;q=N.nodes.new('ShaderNodeTexCoord')
        N.links.new(q.outputs['Object'],t.inputs['Vector']);N.links.new(t.outputs['Fac'],u.inputs['Height']);N.links.new(u.outputs['Normal'],I['Normal'])
    MA[n]=m;return m
def madera(n,a,b,c):
    if n in MA:return MA[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;N=m.node_tree;L=N.links;p=N.nodes['Principled BSDF'];nn=lambda t:N.nodes.new('ShaderNode'+t)
    q=nn('TexCoord');mp=nn('Mapping');mp.inputs['Scale'].default_value=(1,1,.16);mp.inputs['Location'].default_value=(.18,.1,0);L.new(q.outputs['Object'],mp.inputs['Vector'])
    w=nn('TexWave');w.wave_type='RINGS';w.rings_direction='Z';w.inputs['Scale'].default_value=1.15;w.inputs['Distortion'].default_value=3.2;w.inputs['Detail'].default_value=3;w.inputs['Detail Scale'].default_value=1.1;L.new(mp.outputs[0],w.inputs['Vector'])
    m2=nn('Mapping');m2.inputs['Scale'].default_value=(26,26,1.1);L.new(q.outputs['Object'],m2.inputs['Vector']);f=nn('TexNoise');f.inputs['Scale'].default_value=1.6;f.inputs['Detail'].default_value=6;L.new(m2.outputs[0],f.inputs['Vector'])
    x=nn('Math');x.operation='MULTIPLY_ADD';x.inputs[1].default_value=.62;L.new(w.outputs['Fac'],x.inputs[0]);y=nn('Math');y.operation='MULTIPLY';y.inputs[1].default_value=.42;L.new(f.outputs['Fac'],y.inputs[0]);L.new(y.outputs[0],x.inputs[2])
    r=nn('ValToRGB');e=r.color_ramp;e.elements[0].position=.05;e.elements[0].color=lin(a);e.elements[1].position=.92;e.elements[1].color=lin(c);k=e.elements.new(.55);k.color=lin(b);L.new(x.outputs[0],r.inputs[0]);L.new(r.outputs[0],p.inputs['Base Color'])
    p.inputs['Roughness'].default_value=.46;p.inputs['Coat Weight'].default_value=.22;p.inputs['Coat Roughness'].default_value=.28
    u=nn('Bump');u.inputs['Strength'].default_value=.22;u.inputs['Distance'].default_value=.02;L.new(x.outputs[0],u.inputs['Height']);L.new(u.outputs['Normal'],p.inputs['Normal']);MA[n]=m;return m
def tinta():
    m=bpy.data.materials.new('tinta');m.use_nodes=True;N=m.node_tree;N.nodes.clear();o=N.nodes.new('ShaderNodeOutputMaterial');g=N.nodes.new('ShaderNodeNewGeometry');t=N.nodes.new('ShaderNodeBsdfTransparent');e=N.nodes.new('ShaderNodeEmission');e.inputs[0].default_value=lin('#150805');e.inputs[1].default_value=1;x=N.nodes.new('ShaderNodeMixShader')
    L=N.links;L.new(g.outputs['Backfacing'],x.inputs[0]);L.new(t.outputs[0],x.inputs[1]);L.new(e.outputs[0],x.inputs[2]);L.new(x.outputs[0],o.inputs[0]);return m
TINTA=tinta();NEG=mat('negro','#150805',.6);BLA=mat('blanco','#FBF8F2',.22,.5,emi=.12);TRAZO=[]
def pone(o,m,pa,loc=(0,0,0),rot=(0,0,0),esc=(1,1,1),tr=.045,liso=1):
    o.data.materials.clear();o.data.materials.append(m);o.parent=pa;o.location=loc;o.rotation_euler=rot;o.scale=esc if hasattr(esc,'__len__') else (esc,)*3
    if liso and o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
    if tr:TRAZO.append((o,tr))
    return o
def malla(f,**k):
    f(**k);o=bpy.context.object
    for c in o.users_collection:c.objects.unlink(o)
    C.objects.link(o);return o
esfera=lambda r=1:malla(bpy.ops.mesh.primitive_uv_sphere_add,segments=48,ring_count=28,radius=r)
def caja(x,y,z,b=.12):
    o=malla(bpy.ops.mesh.primitive_cube_add,size=1);o.data.transform(Matrix.Diagonal((x,y,z,1)));m=o.modifiers.new('b','BEVEL');m.width=b;m.segments=6;m.limit_method='NONE';return o
def cil(r1,r2,h,b=.03):
    o=malla(bpy.ops.mesh.primitive_cone_add,vertices=64,radius1=r1,radius2=r2,depth=h);m=o.modifiers.new('b','BEVEL');m.width=b;m.segments=4;return o
def losa(pts,ex=.03,bi=.02):  # figura plana con grosor, mirando a la camara (-Y)
    c=bpy.data.curves.new('l','CURVE');c.dimensions='2D';c.fill_mode='BOTH';c.extrude=ex;c.bevel_depth=bi;c.bevel_resolution=3;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(q[0],q[1],0,1)
    s.use_cyclic_u=True;o=bpy.data.objects.new('l',c);C.objects.link(o);return o
def tubo(pts,r,m,pa,tr=.045,radios=None):
    c=bpy.data.curves.new('t','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=8;c.use_fill_caps=True;c.resolution_u=16;s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for i,(b,p) in enumerate(zip(s.bezier_points,pts)):b.co=p;b.handle_left_type=b.handle_right_type='AUTO';b.radius=radios[i] if radios else 1
    o=bpy.data.objects.new('t',c);C.objects.link(o);return pone(o,m,pa,tr=tr)
el=lambda cx,cy,a,b,n=48:[(cx+a*cos(i*2*pi/n),cy+b*sin(i*2*pi/n)) for i in range(n)]
def quad(d):  # trazado SVG de curvas cuadraticas -> puntos (unidades de zq: 210 = 1)
    v=[float(x) for x in d.replace(',',' ').split()];p=(v[0],v[1]);o=[p]
    for i in range(2,len(v),4):
        c,e=(v[i],v[i+1]),(v[i+2],v[i+3])
        for k in range(1,9):t=k/8;o.append(tuple((1-t)**2*p[j]+2*t*(1-t)*c[j]+t*t*e[j] for j in(0,1)))
        p=e
    return [(x/210,-y/210) for x,y in o]
FR=(pi/2,0,0)
def pieza(pts,m,pa,y,ex=.04,bi=.025,bo=.042):
    if bo:
        g=list(Polygon(pts).buffer(bo+bi).simplify(.002).exterior.coords)[:-1];pone(losa(g,.012,.006),NEG,pa,(0,y,0),FR,tr=0)
    return pone(losa(pts,ex,bi),m,pa,(0,y-.012-ex,0),FR,tr=0)
def ojo(pa,x,z,r,px,pz,Y,pr=.31):
    pone(losa(el(0,0,r+.045,r+.045),.02,.01),NEG,pa,(x,Y-.01,z),FR,tr=0);pone(esfera(r),BLA,pa,(x,Y-.02,z),esc=(1,.42,1),tr=0)
    q=r*.52;dx,dz=px*q,pz*q;h=.42*r*math.sqrt(max(0,1-(dx*dx+dz*dz)/r/r));n=Vector((dx/r**2,-h/(.42*.42*r*r),dz/r**2)).normalized();o=pone(esfera(r*pr),mat('pupila','#0E0706',.12,.8),pa,(x+dx,Y-.02-h,z+dz),esc=(1,.28,1),tr=0);o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((0,-1,0)).rotation_difference(n)
    pone(esfera(r*pr*.3),mat('brillo','#FFFFFF',.2,emi=1.2),pa,(x+dx-r*pr*.32,Y-.02-h-r*pr*.26,z+dz+r*pr*.36),esc=(1,.4,1),tr=0)
MAD={'pino':('#EFA653','#DA8230','#A6581C'),'nogal':('#9A633C','#7B4828','#4E2A17'),'miel':('#F3D181','#DDB256','#AE7F2E'),'gris':('#D8CCBF','#BDAE9F','#8E7F72'),'abedul':('#F1E0C0','#DEC79E','#B79A6C'),'cerezo':('#D28460','#B86444','#84402A')}
def bloque(loc,rz=0,s=1,m='pino',mira=(0,0),boca='o',ceja=24,brazos=None,rx=0,ry=0,ojoz=.3,pr=.31,asom=1):
    e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=loc;e.rotation_euler=(R(rx),R(ry),R(rz));e.scale=(s,)*3;Y=-.8
    pone(caja(2,1.6,2.05,.2),madera(m,*MAD[m]),e,tr=.055)
    for x in(-.42,.42):ojo(e,x,ojoz,.37,mira[0],mira[1],Y,pr)
    for k in(-1,1):
        a=R(ceja)*-k;pt=[(-.36,-.05),(-.33,.07),(-.15,.13),(.12,.14),(.33,.08),(.37,-.03),(.18,.0),(-.05,.02),(-.2,.0)];pt=[(x*cos(a)-z*sin(a)+k*.43,x*sin(a)+z*cos(a)+ojoz+.5) for x,z in pt];pieza(pt,mat('ceja','#4A2716',.75,sheen=.4,bump=.5,bs=60),e,Y-.06,.04,.03)
    pone(esfera(.13),madera(m,*MAD[m]),e,(0.02,Y-.05,ojoz-.32),esc=(1,.8,.95),tr=.035)
    ro=mat('boca','#6E1320',.6);den=mat('diente','#FBF7EC',.3,.3);le=mat('lengua','#E2646C',.4,.3)
    if boca=='o':pieza(el(.02,-.52,.17,.23),ro,e,Y-.005,.01,.008,.05)
    if boca=='grito':
        g=Polygon(el(.02,-.56,.36,.36,96));pieza(list(g.exterior.coords)[:-1],ro,e,Y-.005,.008,.005,.055)
        for a,mm in((Polygon([(-1,-.36),(1,-.36),(1,1),(-1,1)]),den),(Polygon(el(.03,-.98,.29,.21)),le)):pieza(list(g.buffer(-.004).intersection(a).exterior.coords)[:-1],mm,e,Y-.02,.012,.006,0)
    for k in(-1,1):pone(losa(el(k*.74,-.22,.13,.075),.002,.001),mat('colorete','#E58A62',.7),e,(0,Y-.003,0),FR,tr=0)
    if brazos:
        for k,(x,z) in zip((-1,1),brazos):
            tubo([(k*.96,-.1,-.25),(k*(.96+(x)*.45),-.3,-.25+z*.35),(k*(.96+x),-.45,-.25+z)],.075,madera(m,*MAD[m]),e,.04);pone(esfera(.2),mat('guante','#F6F1E8',.55,sheen=.3),e,(k*(.96+x),-.5,-.25+z),tr=.045)
    return e
def gota(e,x,z,s):
    o=esfera(.1)
    for v in o.data.vertices:
        if v.co.z>0:k=v.co.z/.1;v.co.x*=(1-k*.75);v.co.y*=(1-k*.75);v.co.z*=2.1
    pone(o,mat('gota','#7CC8EA',.08,1),e,(x,-.92,z),esc=s,tr=.03)
TELA=lambda n,c:mat(n,c,.85,sheen=.55,bump=.55,bs=90)
def boina(e):
    o=esfera(1)
    for v in o.data.vertices:
        if v.co.z<0:v.co.z*=.55
    pone(o,TELA('boina','#2B3A5E'),e,(.05,.02,1.17),(R(4),R(-6),0),(1.12,.98,.3));pone(cil(.99,.99,.13,.05),TELA('boina2','#1F2B48'),e,(.02,-.02,1.05),(R(3),R(-3),0),(.93,.78,1));tubo([(.08,-.1,1.4),(.1,-.12,1.56),(.15,-.13,1.62)],.045,TELA('boina',''),e,.035)
def poli(e):
    a=TELA('poli','#2C4F94');pone(cil(.88,.93,.26,.05),TELA('poli2','#1F3768'),e,(0,-.02,1.12),esc=(1,.86,1))
    o=esfera(1);pone(o,a,e,(0,-.08,1.42),(R(9),0,0),(1.2,1.02,.3))
    v=esfera(1)
    for q in v.data.vertices:q.co.y=min(q.co.y,.1)
    pone(v,mat('visera','#141A2B',.18,.8),e,(0,-.78,1.03),(R(8),0,0),(.84,.66,.07))
    st=[(.21*(1 if i%2==0 else .45)*sin(i*pi/5),.21*(1 if i%2==0 else .45)*cos(i*pi/5)) for i in range(10)];h=losa(st,.03,.02);pone(h,mat('oro','#E8B73A',.28,.3,metal=.75),e,(0,-1.08,1.47),(R(78),0,0),tr=.035)
def hoja(e):
    v=mat('hoja','#6FA83A',.42,.25,bump=.25,bs=18,sss=.15);tubo([(.1,0,1.0),(.08,0,1.25),(.13,0,1.5)],.05,mat('tallo','#5C8F30',.5),e,.04)
    for k,s,rz in((1,1,10),(-1,.78,170)):
        o=esfera(1)
        for q in o.data.vertices:
            x=min(1,max(0,(q.co.x+1)/2));w=max(0,sin(pi*x**.8))**.8;q.co.y*=w/max(.15,math.sqrt(max(0,1-q.co.x**2))) if abs(q.co.x)<.995 else 0;q.co.z=q.co.z*.12+(.35*x-.55*x*x)-abs(q.co.y)*-.18;q.co.x+=1
        pone(o,v,e,(.13,0,1.48),(R(38),R(-24),R(rz)),(.42*s,.34*s,.5*s),tr=.04)
def corona(e):
    n=60;b=bpy.data.meshes.new('c');V=[];F=[]
    for i in range(n):
        a=i*2*pi/n;f=(i%12)/12;h=.24+.42*(1-abs(f-.5)*2)
        for r,z in((.86,0),(.93,h),(.86,h),(.79,0)):V.append((r*cos(a),r*.82*sin(a),z))
    for i in range(n):
        j=(i+1)%n
        for k in range(4):F.append((i*4+k,j*4+k,j*4+(k+1)%4,i*4+(k+1)%4))
    b.from_pydata(V,[],F);b.update();o=bpy.data.objects.new('c',b);C.objects.link(o);pone(o,mat('oro2','#E2AE3C',.25,.3,metal=.85),e,(0,0,1.0),liso=0)
    for i,c in enumerate(('#B8323A','#2F6FB0','#B8323A','#2F6FB0','#B8323A')):
        a=-pi/2+(i-2)*.52;pone(esfera(.1),mat('gema'+c,c,.08,1),e,(.92*cos(a),.76*sin(a),1.17),tr=.03)
def abuela(e):
    b=mat('pelo','#E9E6E2',.8,sheen=.5,bump=.9,bs=9);o=esfera(1)
    for v in o.data.vertices:v.co.z=max(v.co.z,-.12)
    pone(o,b,e,(0,.05,.95),esc=(1.1,.92,.42));pone(esfera(.36),b,e,(.05,.1,1.6))
    for x in(-.42,.42):
        t=malla(bpy.ops.mesh.primitive_torus_add,major_segments=56,minor_segments=14,major_radius=.44,minor_radius=.04);pone(t,mat('gafa','#6B2F2A',.2,.6),e,(x,-1.0,.3),FR,tr=.02)
def lazo(e):
    r=TELA('lazo','#CF5C86')
    for k in(-1,1):
        o=esfera(1)
        for v in o.data.vertices:x=(v.co.x+1)/2;v.co.z*=.35+.75*x;v.co.x+=1
        pone(o,r,e,(0,-.2,1.25),(0,R(-14) if k>0 else R(194),0),(.36,.2,.34))
    pone(esfera(.16),r,e,(0,-.25,1.25))
def paja(e):
    p=mat('paja','#DDBE7E',.8,bump=.9,bs=55);o=esfera(1);pone(o,p,e,(0,0,1.1),(R(6),0,0),(1.45,1.2,.09));o=esfera(1);pone(o,p,e,(0,.02,1.2),(R(6),0,0),(.78,.68,.55));pone(cil(.8,.78,.16,.03),TELA('cinta','#A8453A'),e,(0,0,1.25),(R(6),0,0),(1,.88,1))
# ---- escena
Z=bloque((-2.15,-.7,-.84),20,1.24,'pino',(.8,.3),'grito',26,((.46,1.0),(.3,1.05)),ry=-5,ojoz=.36,pr=.27);hoja(Z);gota(Z,-.86,.62,1.2)
# pozo, bicho y mano
g=bpy.data.objects.new('mano',None);C.objects.link(g);PX,PY,SU=2.75,1.6,-2.6
G=mat('piel','#43902A',.5,.25,bump=.5,bs=7,sss=.2);G2=mat('una','#EFE6B8',.3,.5);PI=mat('piedra','#A39A8E',.85,bump=.9,bs=6)
for k in range(16):
    a=k*2*pi/16;pone(caja(.66,.42,.42,.09),PI,g,(PX+1.75*cos(a),PY+1.75*sin(a),SU+.16),(0,0,a+pi/2),tr=.035)
pone(cil(1.6,1.6,.02,.002),mat('hondo','#1F5C12',.6,emi=.5),g,(PX,PY,SU+.02),tr=0)
t=cil(1.75,1.75,.2,.06);pone(t,mat('tapa','#4A4F58',.45,bump=.6,bs=9,metal=.6),g,(PX+.75,PY+2.3,SU+1.35),(R(-66),0,R(-12)),tr=.05)
o=esfera(1);pone(o,mat('bicho','#0F2409',.6,sheen=.4),g,(PX-.35,PY-.1,SU+.35),esc=(1.02,.9,1.0),tr=.05)
for k in(-1,1):
    x=PX-.35+k*.37;pone(esfera(.3),mat('ojob','#F2DC3A',.25,.5,emi=.9),g,(x,PY-.86,SU+.72),esc=(1,.35,1.05),tr=.03);pone(esfera(.1),mat('pupilab','#0A0A06',.2,.6),g,(x-.09,PY-.98,SU+.74),esc=(.75,.3,1.9),tr=0)
    pone(caja(.62,.12,.17,.05),mat('cejab','#0A1A06',.7),g,(x,PY-1.0,SU+1.06),(0,R(k*-22),0),tr=0)
tubo([(PX+.75,PY,SU-.4),(PX+1.5,PY-.5,-1.0),(PX+1.25,PY-1.3,.45),(PX+.05,PY-1.7,.98),(PX-.5,PY-1.75,.88)],.4,G,g,.055,(1.15,1,.95,.95,1.0))
H0=Vector((PX-.62,PY-1.78,.82));pone(esfera(.62),G,g,H0,(0,R(18),0),(1.05,.8,.86),tr=.055)
for dx,dz,ex,ez,dy,rr in((-.30,.38,-1.62,.62,-.1,.2),(-.42,.1,-1.95,-.12,-.32,.215),(-.34,-.2,-1.62,-.95,-.3,.21),(.05,-.4,-.55,-1.28,-.35,.215)):
    a=H0+Vector((dx,dy,dz));b=H0+Vector((ex,dy-.12,ez));m=(a+b)/2+Vector((-.12,-.28,.34 if ez>-1 else -.02))
    c=b+Vector((-.12,.06,-.34));tubo([a,m,b,c],rr,G,g,.05,(1.1,1.12,1.0,.88));pone(esfera(rr*.9),G,g,c,tr=.05)
    u=esfera(1)
    for v in u.data.vertices:
        k=(v.co.z+1)/2;v.co.x*=(1-k)**.55*1.25;v.co.y*=(1-k)**.55*1.25
    pone(u,G2,g,c+Vector((-.03,-.05,-.22)),(R(180),R(-10),0),(.14,.12,.24),tr=.035)
# pueblo
MU_=mat('muro','#EDE3D0',.9,bump=.4,bs=12);TE=mat('teja','#B4573C',.8,bump=.8,bs=16);VE=mat('ventana','#3B4A5E',.2);PU=mat('puerta','#6B4630',.7);AR=mat('arbol','#5B8A3C',.8,bump=1,bs=4);ST=mat('suelo','#B9A78E',.9,bump=.8,bs=5)
W=bpy.data.objects.new('pueblo',None);C.objects.link(W)
o=malla(bpy.ops.mesh.primitive_plane_add,size=160);pone(o,ST,W,(0,40,-2.6),tr=0)
def casa(x,y,a,h,p,m=MU_):
    pone(caja(a,p,h,.06),m,W,(x,y,h/2-2.6),tr=0);b=bpy.data.meshes.new('t');q=a/2+.35;w=p/2+.35;b.from_pydata([(-q,-w,0),(q,-w,0),(q,w,0),(-q,w,0),(-q,0,1.7),(q,0,1.7)],[],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)]);t=bpy.data.objects.new('t',b);C.objects.link(t);pone(t,TE,W,(x,y,h-2.6),tr=0,liso=0)
    for i in range(int(a//1.9)):
        for j in range(int(h//2.3)):pone(caja(.75,.2,1.05,.03),VE if j or i%3 else PU,W,(x-a/2+1.2+i*1.9,y-p/2,-1.5+j*2.3),tr=0)
am=mat('muro2','#E3C9A0',.9,bump=.4,bs=12);ro=mat('muro3','#D9B7A2',.9,bump=.4,bs=12)
casa(-11.5,13,7,6.2,6,am);casa(11.5,13,7,5.8,6);casa(-5.6,21,5.2,4.6,5);casa(6.6,21,5.4,5,5,ro);casa(-1.0,30,4.6,4.4,4,am);casa(-14,26,8,7,6,ro);casa(14,26,8,7.4,6,am)
pone(caja(2.6,2.6,7.4,.08),MU_,W,(2.4,25,1.1),tr=0);pone(cil(.62,.62,.12),mat('reloj','#F6F0E0',.4),W,(2.4,23.6,3.6),FR,tr=0);pone(caja(.09,.1,.5,.01),NEG,W,(2.4,23.5,3.8),tr=0);pone(caja(.36,.1,.09,.01),NEG,W,(2.55,23.5,3.6),tr=0);t=cil(2.1,.02,2.0,.01);pone(t,TE,W,(2.4,25,5.8),(0,0,R(45)),tr=0)
for x,y,z,r in((-7.8,10,.2,1.7),(-9,10.6,-.6,1.4),(8,10,.1,1.7),(9.2,10.5,-.7,1.4),(-3.3,19,-.4,1.3),(4,19,-.5,1.2)):pone(esfera(r),AR,W,(x,y,z),tr=0)
for x,y,r in((-30,75,16),(5,90,22),(38,78,17)):pone(esfera(r),mat('monte','#7D9A6A',.95),W,(x,y,-10),esc=(1.6,1,.9),tr=0)
# trazo negro exterior
bpy.context.view_layer.update();dg=bpy.context.evaluated_depsgraph_get()
for o,t in TRAZO:
    ev=o.evaluated_get(dg);me=bpy.data.meshes.new_from_object(ev);me.transform(o.matrix_world);me.update()
    import bmesh
    bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.normal_update()
    dv=[(v,v.co+v.normal*t) for v in bm.verts]
    for v,c in dv:v.co=c
    bm.to_mesh(me);bm.free();me.materials.clear();me.materials.append(TINTA);h=bpy.data.objects.new('h',me);C.objects.link(h);h.visible_shadow=h.visible_diffuse=h.visible_glossy=h.visible_transmission=False
# luz
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;N=w.node_tree;L=N.links;bg=N.nodes['Background'];tc=N.nodes.new('ShaderNodeTexCoord');sp=N.nodes.new('ShaderNodeSeparateXYZ');r=N.nodes.new('ShaderNodeValToRGB');L.new(tc.outputs['Generated'],sp.inputs[0]);L.new(sp.outputs['Z'],r.inputs[0])
r.color_ramp.elements[0].position=0;r.color_ramp.elements[0].color=lin('#A9D0EA');r.color_ramp.elements[1].position=.42;r.color_ramp.elements[1].color=lin('#2C76C2')
mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.6,2.6,7);nz=N.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.5;nz.inputs['Detail'].default_value=6;cr=N.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.52;cr.color_ramp.elements[1].position=.68;mx=N.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(1,.98,.95,1)
L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],nz.inputs[0]);L.new(nz.outputs[0],cr.inputs[0]);L.new(cr.outputs[0],mx.inputs[0]);L.new(r.outputs[0],mx.inputs[6]);L.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.95
def sol(e,rot,c,an):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=lin(c)[:3];l.angle=R(an);o=bpy.data.objects.new('s',l);C.objects.link(o);o.rotation_euler=[R(x) for x in rot];return o
sol(3.9,(48,0,-34),'#FFE9C8',5)
def area(loc,e,t,c,al=(0,0,0)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=t;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(al)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
area((5.5,5,5.5),650,2.5,'#FFD9A0');area((-5.5,5.5,5),420,2.5,'#FFE6C0');area((0,-9,1.5),130,5,'#FFFFFF');area((PX,PY-.2,SU+.3),170,1.6,'#8CFF4A',(PX,PY-.6,4))
cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);C.objects.link(co);S.camera=co;co.location=(0,-10.2,.7);co.rotation_euler=(R(88),0,0);cd.lens=37.5;cd.dof.use_dof=True;cd.dof.focus_distance=9.0;cd.dof.aperture_fstop=2.0;cd.clip_end=400
S.render.engine='CYCLES';cy=S.cycles;cy.samples=MU;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.max_bounces=6;cy.transparent_max_bounces=24;cy.caustics_reflective=cy.caustics_refractive=False
try:cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE'
except Exception as x:print('sin filtro',x)
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.22
S.render.resolution_x=AN;S.render.resolution_y=AN*9//16;S.render.filepath=OUT;S.render.image_settings.file_format='PNG'
S.render.threads_mode='FIXED';S.render.threads=4
bpy.ops.render.render(write_still=True);print('HECHO3D')
