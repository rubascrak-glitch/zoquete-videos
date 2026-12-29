# Miniaturas en 3D real (Blender/Cycles). uso: bl/bin/python mini3d.py salida.png [ancho] [muestras]
import bpy,sys,math,random
from mathutils import Vector,Matrix,Euler
from shapely.geometry import Polygon
from math import sin,cos,pi,radians as R
import os
V2=os.environ.get('V2')=='1';B=os.environ['M']=='B';F=os.environ['K']=='f'  # M: A=dia B=malo; K: f=fondo c=personaje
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
MALO=[0]
def ojo(pa,x,z,r,px,pz,Y,pr=.31):
    BLA=mat('ojomalo','#FFD800',.2,.8,emi=.9) if MALO[0] else mat('blanco','')
    pone(losa(el(0,0,r+.045,r+.045),.02,.01),NEG,pa,(x,Y-.01,z),FR,tr=0);pone(esfera(r),BLA,pa,(x,Y-.02,z),esc=(1,.42,1),tr=0)
    q=r*.52;dx,dz=px*q,pz*q;h=.42*r*math.sqrt(max(0,1-(dx*dx+dz*dz)/r/r));n=Vector((dx/r**2,-h/(.42*.42*r*r),dz/r**2)).normalized();o=pone(esfera(r*pr),mat('pupila','#0E0706',.12,.8),pa,(x+dx,Y-.02-h,z+dz),esc=(1,.28,1),tr=0);o.rotation_mode='QUATERNION';o.rotation_quaternion=Vector((0,-1,0)).rotation_difference(n)
    if MALO[0]:o.scale=(.52,.28,1.75)
    pone(esfera(r*pr*.3),mat('brillo','#FFFFFF',.2,emi=1.2),pa,(x+dx-r*pr*.32,Y-.02-h-r*pr*.26,z+dz+r*pr*.36),esc=(1,.4,1),tr=0)
MAD={'mal':('#B45CFF','#8A2BE8','#4A0FA0'),'pino':('#EFA653','#DA8230','#A6581C'),'nogal':('#9A633C','#7B4828','#4E2A17'),'miel':('#F3D181','#DDB256','#AE7F2E'),'gris':('#D8CCBF','#BDAE9F','#8E7F72'),'abedul':('#F1E0C0','#DEC79E','#B79A6C'),'cerezo':('#D28460','#B86444','#84402A')}
def bloque(loc,rz=0,s=1,m='pino',mira=(0,0),boca='o',ceja=24,brazos=None,rx=0,ry=0,ojoz=.3,pr=.31,asom=1):
    e=bpy.data.objects.new('e',None);C.objects.link(e);e.location=loc;e.rotation_euler=(R(rx),R(ry),R(rz));e.scale=(s,)*3;Y=-.8
    pone(caja(2,1.6,2.05,.2),madera(m,*MAD[m]),e,tr=.055)
    for x in(-.42,.42):ojo(e,x,ojoz,.41,mira[0],mira[1],Y,pr)
    for k in(-1,1):
        a=R(ceja)*-k;pt=[(p*1.12,q*1.35) for p,q in [(-.36,-.05),(-.33,.07),(-.15,.13),(.12,.14),(.33,.08),(.37,-.03),(.18,.0),(-.05,.02),(-.2,.0)]];pt=[(x*cos(a)-z*sin(a)+k*.43,x*sin(a)+z*cos(a)+ojoz+.52) for x,z in pt];pieza(pt,mat('ceja','#4A2716',.75,sheen=.4,bump=.5,bs=60),e,Y-.06,.04,.03)
    pone(esfera(.13),madera(m,*MAD[m]),e,(0.02,Y-.05,ojoz-.32),esc=(1,.8,.95),tr=.035)
    ro=mat('boca','#6E1320',.6);den=mat('diente','#FBF7EC',.3,.3);le=mat('lengua','#E2646C',.4,.3)
    if boca=='o':pieza(el(.02,-.52,.17,.23),ro,e,Y-.005,.01,.008,.05)
    if boca=='grito':
        g=Polygon(el(.02,-.55,.56,.39,96));pieza(list(g.exterior.coords)[:-1],ro,e,Y-.005,.008,.005,.055)
        for a,mm in((Polygon([(-1,-.36),(1,-.36),(1,1),(-1,1)]),den),(Polygon(el(.03,-.98,.42,.22)),le)):pieza(list(g.buffer(-.004).intersection(a).exterior.coords)[:-1],mm,e,Y-.02,.012,.006,0)
    if boca=='malo':
        G0=Polygon([(-.62,-.28),(-.3,-.40),(.02,-.44),(.34,-.40),(.66,-.28),(.6,-.56),(.38,-.8),(.02,-.89),(-.34,-.8),(-.56,-.56)]).buffer(.03);pieza(list(G0.exterior.coords)[:-1],mat('fauce','#3A0618',.6),e,Y-.005,.008,.005,.055)
        for ar in(1,0):
            for i in range(7):
                x=-.6+i*.205;tt=[(x-.1,-.1),(x+.1,-.1),(x+.1,-.47),(x,-.66),(x-.1,-.47)] if ar else[(x,-1.1),(x+.2,-1.1),(x+.2,-.8),(x+.1,-.62),(x,-.8)];g=G0.buffer(-.004).intersection(Polygon(tt))
                if g.geom_type=='Polygon' and g.area>.006:pieza(list(g.exterior.coords)[:-1],den,e,Y-.02,.012,.006,.012)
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

def mano(e,k,x,z,y,t,g,gi=0):
    gu=mat('guanteB','#C98BFF',.4,.3,emi=.05) if g else mat('guanteA','#FFFFFF',.45,.3,emi=.1);v=lambda a,b,c=0:(x+k*t*(a*cos(R(gi))-b*sin(R(gi))),y-c*t,z+t*(a*sin(R(gi))+b*cos(R(gi))))
    tubo([(k*.93,-.3,-.5),(k*1.12,(y-.3)/2,(z-.6)/2-.1),v(0,-.2)],.085,MA['mal' if g else 'pino'],e,.045)
    pone(esfera(.27*t),gu,e,v(0,0),esc=(1.02,.62,1),tr=.05)
    for a in(-44,-15,14,43):
        q=R(a);w=lambda d,c=0:v(d*sin(q),d*cos(q),c)
        if g:tubo([w(.16),w(.38,.1),w(.52,.26)],.088*t,gu,e,.05,[1.1,1,.85]);tubo([w(.50,.25),w(.62,.36),w(.70,.5)],.075*t,mat('una','#1A0626',.15,.9),e,.04,[1,.6,.05])
        else:tubo([w(.16),w(.36,.04),w(.5,.05)],.088*t,gu,e,.05,[1.05,1,.95]);pone(esfera(.086*t),gu,e,w(.5,.05),tr=.05)
    if not g:tubo([v(-.1,-.05),v(-.34,.02,.03),v(-.42,.14,.04)],.085*t,gu,e,.05);pone(esfera(.084*t),gu,e,v(-.42,.14,.04),tr=.05)
def cuerno(e,k=1):
    c=mat('cuerno','#FF1E32',.25,.7,emi=.45);tubo([(k*.70,-.1,.88),(k*.97,-.12,1.12),(k*1.05,-.14,1.38),(k*.93,-.16,1.66)],.22,c,e,.055,[1.15,.9,.55,.04])
# prohibido hacer ruido: el bueno se tapa la boca, el malo manda callar
def tapa(e,k,x,z,t,gi,y=-1.12):
    gu=mat('guanteA','#FFFFFF',.45,.3,emi=.1);v=lambda a,b,c=0:(x+(a*cos(R(gi))-b*sin(R(gi)))*t,y-c*t,z+(a*sin(R(gi))+b*cos(R(gi)))*t)
    tubo([(k*.97,-.25,-.35),(k*1.22,-.8,-.78),(k*.95,-1.08,-.86),v(0,-.1)],.09,MA['pino'],e,.045);pone(esfera(.27*t),gu,e,v(0,0),esc=(1.05,.6,1),tr=.05)
    for a in(-36,-12,12,36):
        q=R(a);w=lambda d,c=0:v(d*sin(q),d*cos(q),c);tubo([w(.16),w(.36,.05),w(.52,.03)],.092*t,gu,e,.05,[1.05,1,.95]);pone(esfera(.09*t),gu,e,w(.52,.03),tr=.05)
def calla(e,x,z,t):
    gu=mat('guanteB','#C98BFF',.4,.3,emi=.05);y=-1.2;un=mat('una','#1A0626',.15,.9)
    tubo([(1.0,-.2,-.3),(1.5,-.8,-.75),(1.1,-1.15,-1.05),(x+.05,y,z)],.12,MA['mal'],e,.045);pone(esfera(.33*t),gu,e,(x,y,z),esc=(1.08,.7,1),tr=.05)
    for i in range(3):pone(esfera(.125*t),gu,e,(x+.02+i*.2*t,y-.2*t,z+.16*t-.05*i),tr=.045)
    tubo([(x-.16*t,y-.08,z+.15*t),(x-.17*t,y-.12,z+.5*t),(x-.16*t,y-.1,z+.82*t)],.115*t,gu,e,.05,[1.1,1,.9]);tubo([(x-.16*t,y-.11,z+.78*t),(x-.15*t,y-.13,z+.98*t),(x-.13*t,y-.1,z+1.2*t)],.1*t,un,e,.045,[1,.62,.05])
if not F:
    if B:
        MALO[0]=1;Z=bloque((0,0,-.30),-20,1.9,'mal',(-.66,-.5),'malo',-38,None,rx=14,ry=13,ojoz=.24,pr=.3);MALO[0]=0;calla(Z,.16,-1.0,.92);cuerno(Z);cuerno(Z,-1)
        mat('hoja','#FF2E8A',.4,.25,bump=.25,bs=18,emi=.15);mat('tallo','#8A1560',.5)
    else:
        Z=bloque((0,0,-.42),20,1.9,'pino',(.66,.55),'',36,None,rx=-7,ry=-13,ojoz=.27,pr=.13);gota(Z,-.93,.92,1.6);gota(Z,1.12,.78,1.35);gota(Z,-1.28,.42,1.0)
        tapa(Z,-1,-.20,-.70,.98,-52,-1.1);tapa(Z,1,.26,-.50,1.0,50,-1.42)
    hoja(Z)
# pueblo
MU_=mat('muro','#F1E4CC',.9,bump=.35,bs=10);am=mat('muro2','#F0C476',.9,bump=.35,bs=10);ro=mat('muro3','#EBA58A',.9,bump=.35,bs=10);az=mat('muro4','#A9CFE0',.9,bump=.35,bs=10)
TE=mat('teja','#C2512F',.7);TE2=mat('teja2','#A63F24',.7);VE=mat('ventana','#FFC23A',.4,emi=4) if B else mat('ventana','#2F4A66',.12,.6);PU=mat('puerta','#7A4526',.6);MAR=mat('marco','#FBF4E6',.6);PIE=mat('zocalo','#B5A48E',.9,bump=.8,bs=7);TI=mat('maceta','#A6522F',.7)
FL=[mat('flor'+c,c,.6) for c in('#E8437A','#F6C531','#E5432F','#F08CC0')];VEc=[mat('contra'+c,c,.6) for c in('#2F8F7A','#2E6FB0','#B8402E','#4E8F3A')]
W=bpy.data.objects.new('pueblo',None);C.objects.link(W)
def empedrado():
    m=bpy.data.materials.new('suelo');m.use_nodes=True;N=m.node_tree;L=N.links;p=N.nodes['Principled BSDF'];nn=lambda t:N.nodes.new('ShaderNode'+t);q=nn('TexCoord');v=nn('TexVoronoi');v.feature='DISTANCE_TO_EDGE';v.inputs['Scale'].default_value=1.25;c=nn('TexVoronoi');c.inputs['Scale'].default_value=1.25;L.new(q.outputs['Object'],v.inputs['Vector']);L.new(q.outputs['Object'],c.inputs['Vector'])
    e=nn('ValToRGB');e.color_ramp.elements[0].position=.02;e.color_ramp.elements[0].color=lin('#3A1590' if B else '#C4AE94');e.color_ramp.elements[1].position=.09;e.color_ramp.elements[1].color=(1,1,1,1);L.new(v.outputs['Distance'],e.inputs[0])
    sp=nn('SeparateColor');L.new(c.outputs['Color'],sp.inputs[0]);t=nn('ValToRGB');t.color_ramp.elements[0].color=lin('#6A35E0' if B else '#C9A57C');t.color_ramp.elements[1].color=lin('#9A5CFF' if B else '#EACB9E');L.new(sp.outputs[0],t.inputs[0])
    x=nn('Mix');x.data_type='RGBA';x.blend_type='MULTIPLY';x.inputs[0].default_value=1;L.new(t.outputs[0],x.inputs[6]);L.new(e.outputs[0],x.inputs[7]);L.new(x.outputs[2],p.inputs['Base Color']);p.inputs['Roughness'].default_value=.8;b=nn('Bump');b.inputs['Strength'].default_value=.35;b.inputs['Distance'].default_value=.08;L.new(e.outputs[0],b.inputs['Height']);L.new(b.outputs[0],p.inputs['Normal']);return m
o=malla(bpy.ops.mesh.primitive_plane_add,size=160);pone(o,empedrado(),W,(0,40,-2.6),tr=0)
UE=None
def teja_fila(x,y,z,largo,ang):
    pone(malla(bpy.ops.mesh.primitive_cylinder_add,vertices=14,radius=.17,depth=largo),TE if int(x*7)%2 else TE2,W,(x,y,z),(ang,0,0),tr=0)
def ventana(x,y,z,k,fl=1):
    pone(caja(1.0,.16,1.3,.03),MAR,W,(x,y-.02,z),tr=0);pone(caja(.76,.1,1.06,.02),VE,W,(x,y-.1,z),tr=0);pone(caja(.07,.06,1.06,.01),MAR,W,(x,y-.17,z),tr=0);pone(caja(.76,.06,.07,.01),MAR,W,(x,y-.17,z+.1),tr=0)
    for q in(-1,1):pone(caja(.42,.1,1.3,.03),VEc[k%4],W,(x+q*.76,y-.08,z),tr=0)
    if fl:
        pone(caja(1.1,.34,.26,.05),TI,W,(x,y-.28,z-.76),tr=0)
        for q in range(5):pone(esfera(.17),FL[(q+k)%4] if q%2==0 else mat('verde','#4F9A33',.7),W,(x-.42+q*.21,y-.32,z-.54+.05*(q%2)),tr=0)
def casa(x,y,a,h,p,m=MU_,k=0):
    pone(caja(a,p,h,.06),m,W,(x,y,h/2-2.6),tr=0);pone(caja(a+.12,p+.12,.7,.05),PIE,W,(x,y,-2.25),tr=0);q=a/2+.4;w=p/2+.45;al=2.0;b=bpy.data.meshes.new('t');b.from_pydata([(-q+.1,-w,0),(q-.1,-w,0),(q-.1,w,0),(-q+.1,w,0),(-q+.1,0,al),(q-.1,0,al)],[],[(0,1,5,4),(2,3,4,5),(0,4,3),(1,2,5),(0,3,2,1)]);t=bpy.data.objects.new('t',b);C.objects.link(t);pone(t,TE2,W,(x,y,h-2.6),tr=0,liso=0)
    lg=math.hypot(w,al);an=math.atan2(al,w);n=int(2*q/.36)
    for i in range(n+1):teja_fila(x-q+i*2*q/n,y-w/2-.03,h-2.6+al/2+.05,lg+.15,-(pi/2-an))
    pone(caja(.7,.7,1.6,.05),PIE,W,(x+a*.27,y+.3,h-2.6+al+.1),tr=0)
    n=max(2,int(a//2.3))
    for i in range(n):
        xx=x-a/2+a*(i+.5)/n
        for j in range(max(1,int(h//2.6))):
            if j==0 and i==n//2:pone(caja(1.35,.16,2.25,.05),MAR,W,(xx,y-p/2-.02,-1.5),tr=0);pone(caja(1.08,.14,2.05,.05),PU,W,(xx,y-p/2-.1,-1.55),tr=0);pone(esfera(.07),mat('oro','#E8B73A',.28,.3,metal=.75),W,(xx+.36,y-p/2-.22,-1.5),tr=0)
            else:ventana(xx,y-p/2,-1.05+j*2.55,k+i)
casa(-11.8,13,7.6,6.0,6,am,1);casa(12.2,14,7.6,4.6,6,ro,2);casa(-5.4,20,5.2,4.6,5,MU_,3);casa(1.2,24,5.6,4.4,5,az,0);casa(7.4,22,5.2,4.8,5,am,1);casa(-13.5,27,8,8,6,ro,0)
# torre del reloj
tx,ty=16.6,27
pone(caja(3.4,3.4,10.5,.08),MU_,W,(tx,ty,2.6),tr=0);pone(caja(3.8,3.8,.4,.08),PIE,W,(tx,ty,7.8),tr=0);b=bpy.data.meshes.new('p');b.from_pydata([(-2.1,-2.1,0),(2.1,-2.1,0),(2.1,2.1,0),(-2.1,2.1,0),(0,0,3.4)],[],[(0,1,4),(1,2,4),(2,3,4),(3,0,4)]);t=bpy.data.objects.new('p',b);C.objects.link(t);pone(t,mat('verdet','#2F8F6A',.5),W,(tx,ty,8.0),tr=0,liso=0)
pone(cil(1.15,1.15,.16),mat('oro','#E8B73A',.28,.3,metal=.75),W,(tx,ty-1.75,5.7),FR,tr=0);pone(cil(1.0,1.0,.2),MAR,W,(tx,ty-1.8,5.7),FR,tr=0);pone(caja(.13,.1,.8,.02),NEG,W,(tx,ty-1.95,6.0),tr=0);pone(caja(.6,.1,.13,.02),NEG,W,(tx+.25,ty-1.95,5.7),tr=0)
# arboles, farolas, banderines y montes
hv=[mat('copa'+c,c,.75,bump=1,bs=5) for c in('#4C8F3A','#5FA448','#3E7C34')]
def arbol(x,y,q):
    tubo([(x,y,-2.6),(x+.08,y,-1.4),(x,y,-.4)],.22*q,PU,W,tr=0)
    for k in range(13):
        a=k*2.4;d=.95*q*math.sqrt((k%7)/7);pone(esfera(random.uniform(.55,.85)*q),hv[k%3],W,(x+d*cos(a),y+d*sin(a)*.8,.35*q+random.uniform(-.55,.9)*q),tr=0)
for a in((-8.3,9.6,1.35),(9.0,10.2,1.35),(-2.6,17.5,1.1),(4.4,19.5,1.1),(11.6,9.4,1.0)):arbol(*a)
def farola(x,y):
    h=mat('hierro','#2A2F38',.4,.3,metal=.5);tubo([(x,y,-2.6),(x,y,0),(x,y,1.5)],.09,h,W,tr=0);pone(cil(.26,.36,.62,.03),mat('luz','#FFE6A0',.4,emi=.9),W,(x,y,1.8),tr=0);pone(cil(.48,.05,.32,.02),h,W,(x,y,2.26),tr=0)
farola(-5.0,9.0);farola(6.3,9.2)
def cuerda(a,b,n,cae):
    a,b=Vector(a),Vector(b);f=lambda t:a.lerp(b,t)+Vector((0,0,-cae*4*t*(1-t)));tubo([f(k/8) for k in range(9)],.03,mat('cuerda','#5A4634',.8),W,tr=0);cc=('#E5432F','#F6C531','#2E8BD8','#3FA64A','#F27AB0')
    for k in range(n):
        o=f((k+.5)/n);pone(losa([(-.3,0),(.3,0),(0,-.62)],.012,.004),mat('ban'+cc[k%5],cc[k%5],.7,sheen=.3),W,o,(pi/2,0,random.uniform(-.25,.25)),tr=0)
cuerda((-9.5,9.9,4.3),(9.8,10.5,3.9),24,1.5);cuerda((4.0,13,4.6),(16,13,6.0),13,1.1)
for x,y,q,c in((-32,80,17,'#6FA05A'),(8,95,24,'#8DB37A'),(40,82,19,'#7DAA66')):pone(esfera(q),mat('monte'+c,c,.95),W,(x,y,-9),esc=(1.6,1,.9),tr=0)
if B:
    W2=bpy.data.objects.new('pueblo2',None);C.objects.link(W2);W2.location=(0,0,6.2);W2.scale=(1,1,-1)
    for o in list(W.children):
        if (o.type=='MESH' and len(o.data.polygons)==1) or o.data.materials[0].name.startswith(('monte','ban','cuerda','hierro','luz')):continue
        n=o.copy();C.objects.link(n);n.parent=W2
    for o in list(W.children):
        if not(o.type=='MESH' and len(o.data.polygons)==1):o.hide_render=True
    vis=set()
    for o in W.children:
        for m in(o.data.materials if o.data else []):
            if m and m.name not in vis and m.name!='negro' and m.use_nodes and 'Principled BSDF' in m.node_tree.nodes:
                vis.add(m.name);q=m.node_tree.nodes['Principled BSDF'].inputs['Base Color']
                if not q.is_linked:
                    c=q.default_value;t=lin('#5A1FD8');k=.6;q.default_value=[c[i]*(1-k)+t[i]*k for i in range(3)]+[1]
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
r.color_ramp.elements[0].position=0;r.color_ramp.elements[0].color=lin('#FF3FA8' if B else '#A9D0EA');r.color_ramp.elements[1].position=.42;r.color_ramp.elements[1].color=lin('#3A0F9E' if B else '#1F7FE0')
mp=N.nodes.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(2.2,2.2,5.2);nz=N.nodes.new('ShaderNodeTexNoise');nz.inputs['Scale'].default_value=1.5;nz.inputs['Detail'].default_value=6;cr=N.nodes.new('ShaderNodeValToRGB');cr.color_ramp.elements[0].position=.5;cr.color_ramp.elements[1].position=.6;mx=N.nodes.new('ShaderNodeMix');mx.data_type='RGBA';mx.inputs[7].default_value=(.5,.1,.9,1) if B else (1,.98,.95,1)
L.new(tc.outputs['Generated'],mp.inputs[0]);L.new(mp.outputs[0],nz.inputs[0]);L.new(nz.outputs[0],cr.inputs[0]);L.new(cr.outputs[0],mx.inputs[0]);L.new(r.outputs[0],mx.inputs[6]);L.new(mx.outputs[2],bg.inputs[0]);bg.inputs[1].default_value=.95
def sol(e,rot,c,an):
    l=bpy.data.lights.new('s','SUN');l.energy=e;l.color=lin(c)[:3];l.angle=R(an);o=bpy.data.objects.new('s',l);C.objects.link(o);o.rotation_euler=[R(x) for x in rot];return o
sol(1.6 if B else 3.9,(48,0,-34),'#C9B0FF' if B else '#FFE9C8',5)
def area(loc,e,t,c,al=(0,0,0)):
    l=bpy.data.lights.new('a','AREA');l.energy=e;l.size=t;l.color=lin(c)[:3];o=bpy.data.objects.new('a',l);C.objects.link(o);o.location=loc;o.rotation_euler=(Vector(al)-Vector(loc)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False
if B:area((6,3.5,3.5),1500,2.2,'#FF3FB4',(0,0,-.6));area((4.5,-7.5,-2.2),520,2,'#FF4FC0',(0,0,-.6));area((2,-9,4),520,3,'#D9C4FF',(0,0,-.6))
else:area((5.5,3,1.5),1500,2.4,'#FF3FD0',(0,0,-.6));area((-6,2.5,3),1500,2.2,'#4FD8FF',(0,0,-.6));area((0,-5,-5),260,3,'#FF9A3A',(0,0,-.6));area((-4,-8.5,3.5),650,3,'#FFF3E0',(0,0,-.6));area((3,-9,0),220,3,'#FFE0C0',(0,0,-.6))
if not F:
    S.render.film_transparent=True
    for o in list(C.objects):
        if o.parent and o.parent.name.startswith('pueblo'):o.hide_render=True
cd=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',cd);C.objects.link(co);S.camera=co;co.location=(0,-10.2,.55 if F else .28);co.rotation_euler=(R(88.6),0,0);cd.lens=25 if F else 26.5 if B else 29.5;cd.shift_x=-.03 if (B and not F) else 0;cd.dof.use_dof=F;cd.dof.focus_distance=9.0;cd.dof.aperture_fstop=.75;cd.clip_end=400
S.render.engine='CYCLES';cy=S.cycles;cy.samples=MU;cy.use_adaptive_sampling=True;cy.adaptive_threshold=.02;cy.max_bounces=6;cy.transparent_max_bounces=24;cy.caustics_reflective=cy.caustics_refractive=False
try:cy.use_denoising=True;cy.denoiser='OPENIMAGEDENOISE'
except Exception as x:print('sin filtro',x)
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Punchy';S.view_settings.exposure=.22
S.render.resolution_x=AN;S.render.resolution_y=AN*9//16;S.render.filepath=OUT;S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGBA'
S.render.threads_mode='FIXED';S.render.threads=4
bpy.ops.render.render(write_still=True);print('HECHO3D')
