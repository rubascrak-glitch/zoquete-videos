"""Estudio 3D en miniatura para vídeos explicativos: muñecos sin cara, pantallas, columnas...
python estudio.py S PLANO SALIDA ancho muestras paso|k1,k2,...   (S/atlas.jpg, S/barlow.ttf; modelos en $PHD)"""
import sys,os,random;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from real import *
S,ID,OUT,W,SPP,KS=sys.argv[1:7];W=int(W);SPP=int(SPP);FPS=24;PH=os.environ['PHD'];CADA=[];P={};R=random.Random(7)
cl=lambda x,a=0,b=1:max(a,min(b,x));mix=lambda a,b,k:a+(b-a)*k;m3=lambda a,b,k:tuple(mix(p,q,k) for p,q in zip(a,b))
def ss(t,a,b):x=cl((t-a)/(b-a));return x*x*(3-2*x)
def rebote(t,t0,d=.55):
    """0->1 con un rebote al final"""
    x=cl((t-t0)/d);return 0 if x<=0 else 1+2.4*(x-1)**3+1.4*(x-1)**2 if x<1 else 1
def cae(t,t0,h):
    """altura de algo que cae en t0 y bota dos veces"""
    u=t-t0
    if u<0:return h*(1-cl(1+u/.38)**2) if u>-.38 else h
    for b,d in((.10,.24),(.03,.14)):
        if u<d*1.0:return h*b*4*(u/d)*(1-u/d)
        u-=d
    return 0
AMA,ROJ,AZU,GRI,BLA,VER,NEG=(.95,.52,.03),(.75,.05,.03),(.03,.22,.75),(.20,.21,.24),(.80,.78,.74),(.05,.50,.20),(.02,.022,.026)
def laca(c,r=.28,nm='laca'):
    x,n,l,b=mt(nm,c,r);b.inputs['Coat Weight'].default_value=.35;b.inputs['Coat Roughness'].default_value=.12;return x
def brilla(c,f,nm='luz'):
    x,n,l,b=mt(nm,(0,0,0));b.inputs['Emission Color'].default_value=(*c,1);b.inputs['Emission Strength'].default_value=f;return x
def area(p,q,c,w,tam=4,oculta=True):
    d=bpy.data.lights.new('a','AREA');d.energy=w;d.color=c;d.size=tam;o=bpy.data.objects.new('a',d);bpy.context.scene.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(q)-Vector(p)).to_track_quat('-Z','Y').to_euler();o.visible_camera=False;return o
def plato(fondo=(.035,.055,.10),suelo=(.045,.055,.075),r=.32,clave=900,relleno=260,contra=700,ck=(1,.86,.68),cc=(.35,.6,1),esc=1.0,pared=26,halo=(.05,.16,.55),fh=.55):
    sc=ini(W,SPP,0);sc.cycles.use_animated_seed=True;w=bpy.data.worlds.new('w');sc.world=w;n,l=nodos(w);n['Background'].inputs[0].default_value=(*fondo,1);n['Background'].inputs[1].default_value=.55
    # ciclorama: suelo que sube en curva por detrás
    v=[];f=[];pf=[(-60,0),(pared*esc,0)]+[(pared*esc+9*esc*math.sin(a),9*esc*(1-math.cos(a))) for a in np.linspace(0,math.pi/2,14)[1:]]+[(pared*esc+9*esc,70)]
    for i,(y,z) in enumerate(pf):v+=[(-120,y,z),(120,y,z)]
    for i in range(len(pf)-1):f.append((2*i,2*i+1,2*i+3,2*i+2))
    ms=laca(suelo,r,'suelo');malla('suelo',v,f,ms,suave=True)
    # resplandor de color en la pared del fondo
    n,l=ms.node_tree.nodes,ms.node_tree.links;b=n['Principled BSDF'];ge=n.new('ShaderNodeNewGeometry');mp=n.new('ShaderNodeMapping');mp.vector_type='POINT';e_=pared*esc;mp.inputs['Scale'].default_value=(1/(1.25*e_),1/(1.0*e_),1/(.62*e_));mp.inputs['Location'].default_value=(0,-(e_+9*esc)/(1.0*e_),-.10);gr=n.new('ShaderNodeTexGradient');gr.gradient_type='QUADRATIC_SPHERE';l.new(ge.outputs[0],mp.inputs[0]);l.new(mp.outputs[0],gr.inputs[0]);b.inputs['Emission Color'].default_value=(*halo,1);l.new(mate(n,l,'MULTIPLY',gr.outputs[1],fh),b.inputs['Emission Strength'])
    area((-7*esc,-7*esc,10*esc),(0,0,1),ck,clave*esc*esc,4*esc);area((9*esc,-5*esc,5*esc),(0,0,1),(.7,.8,1),relleno*esc*esc,6*esc);area((3*esc,11*esc,8*esc),(0,0,1),cc,contra*esc*esc,5*esc);return sc
def torno(nm,pf,mat,n=40):
    v=[(r*math.cos(a),r*math.sin(a),z) for r,z in pf for a in [2*math.pi*k/n for k in range(n)]];f=[(i*n+k,i*n+(k+1)%n,(i+1)*n+(k+1)%n,(i+1)*n+k) for i in range(len(pf)-1) for k in range(n)]
    return malla(nm,v,f,mat,suave=True)
MM={}
def muneco(p,c=GRI,e=1,rz=0,mat=None):
    """muñeco de madera lacada, sin cara"""
    k=str(c)+str(id(mat) if mat else '')
    if k not in MM:
        cu=[(.001,0),(.27,0),(.30,.02),(.31,.06),(.30,.14),(.265,.32),(.215,.48),(.165,.58),(.13,.63),(.12,.655)];ca=[(.235*math.sin(a),.84-.235*math.cos(a)) for a in np.linspace(.55,math.pi-.004,18)]
        o=torno('m',cu+ca,mat or laca(c));MM[k]=o.data;bpy.data.objects.remove(o)
    o=bpy.data.objects.new('m',MM[k]);bpy.context.scene.collection.objects.link(o);o.location=p;o.scale=(e,)*3;o.rotation_euler=(0,0,rz);return o
def caja(p,d,mat,bis=.03,seg=3,nm='c'):
    bpy.ops.mesh.primitive_cube_add(size=1,location=p);o=bpy.context.object;o.name=nm;o.scale=d;bpy.ops.object.transform_apply(location=False,scale=True);o.data.materials.append(mat)
    if bis:
        b=o.modifiers.new('b','BEVEL');b.width=bis;b.segments=seg;b.limit_method='NONE';bpy.ops.object.shade_smooth()
        for g in o.data.polygons:g.use_smooth=True
        o.modifiers.new('n','WEIGHTED_NORMAL')
    return o
FU=[None]
def texto(s,p,tam,mat,rx=90,rz=0,al='CENTER',gr=.05,cur=None):
    FU[0]=FU[0] or bpy.data.fonts.load(S+'/barlow.ttf');c=bpy.data.curves.new('t','FONT');c.body=s;c.font=FU[0];c.size=tam;c.align_x=al;c.extrude=gr;c.bevel_depth=tam*.012;c.bevel_resolution=2;c.materials.append(mat);o=bpy.data.objects.new('t',c);bpy.context.scene.collection.objects.link(o);o.location=p;o.rotation_euler=(math.radians(rx),0,math.radians(rz));return o
def emis_tex(ruta,f=1.0,uvn=None,nm='pant'):
    x,n,l,b=mt(nm,(0,0,0),.18);t=n.new('ShaderNodeTexImage');t.image=bpy.data.images.load(ruta,check_existing=True);l.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=f;return x,n,l,b,t
def pantalla(p,w,img,cel=None,rx=0,rz=0,f=1.2,marco=NEG,g=.07):
    """pantalla de 16:9 de pie: marco + imagen (cel = casilla del mosaico 25x20)"""
    h=w*9/16;e=bpy.data.objects.new('p',None);bpy.context.scene.collection.objects.link(e);c=caja((0,0,0),(w+.12*w,g,h+.12*w),laca(marco,.3),.03*w);c.parent=e
    x,n,l,b,t=emis_tex(img,f)
    a=(0,0,1,1) if cel is None else (cel%25/25,1-(cel//25+1)/20,(cel%25+1)/25,1-(cel//25)/20)
    q=malla('i',[(-w/2,-g/2-.004,-h/2),(w/2,-g/2-.004,-h/2),(w/2,-g/2-.004,h/2),(-w/2,-g/2-.004,h/2)],[(0,1,2,3)],x,[(a[0],a[1]),(a[2],a[1]),(a[2],a[3]),(a[0],a[3])]);q.parent=e;e.location=p;e.rotation_euler=(math.radians(rx),0,math.radians(rz));e['m']=x.name;return e
def camara(f,fs=4.0):
    d=bpy.context.scene.camera.data;d.clip_start=.02
    def u(t):
        p,q,le=f(t)[:3];x=f(t);o=bpy.context.scene.camera;o.location=p;o.rotation_euler=((Vector(q)-Vector(p)).to_track_quat('-Z','Y')@Matrix.Rotation(x[3] if len(x)>3 else 0,3,'Z').to_quaternion()).to_euler();d.lens=le
        if fs:d.dof.use_dof=True;d.dof.aperture_fstop=fs;d.dof.focus_distance=(Vector(x[4] if len(x)>4 else q)-Vector(p)).length
    CADA.append(u)
def modelo(nm,p,e=1,rz=0):
    a=set(bpy.data.objects);bpy.ops.import_scene.gltf(filepath=f'{PH}/{nm}/{nm}.gltf');N=[o for o in bpy.data.objects if o not in a];q=bpy.data.objects.new(nm,None);bpy.context.scene.collection.objects.link(q)
    for o in N:
        if o.parent is None:o.parent=q
    q.location=p;q.scale=(e,)*3;q.rotation_euler=(0,0,rz);return q,N
# ---------- muro de pantallas ----------
def muro(luz,camf,fs=0,n=500,expo=.2,oro=()):
    """luz(t,i,col,fil,d)->brillo de cada pantalla; d = distancia al centro"""
    sc=plato((.02,.03,.055),(.02,.024,.032),.16,60,30,60,pared=30,fh=0);sc.view_settings.exposure=expo;C_,F_=25,20;w,h,sp=1.6,.9,.10;v=[];f=[];uv=[];pos=[]
    for i in range(500):
        c,q=i%25,i//25;x=(c-12)*(w+sp);a=x/24;X=24*math.sin(a);Y=6+24*(1-math.cos(a))*-1;z=.75+(19-q)*(h+sp);pos.append((c,q,X,Y,z,math.hypot(x,(q-9.5)*1.0)))
        k=len(v)
        for sx,sz in((-1,-1),(1,-1),(1,1),(-1,1)):v.append((X+sx*w/2*math.cos(a),Y-sx*w/2*math.sin(a),z+sz*h/2))
        f.append((k,k+1,k+2,k+3));u=(c/25,1-(q+1)/20);uv+=[u,(u[0]+.04,u[1]),(u[0]+.04,u[1]+.05),(u[0],u[1]+.05)]
    x,n_,l,b,t=emis_tex(S+'/atlas.jpg',1);b.inputs['Base Color'].default_value=(.012,.013,.016,1);uvn=n_.new('ShaderNodeUVMap');at=n_.new('ShaderNodeAttribute');at.attribute_name='tono';o=malla('muro',v,f,x,uv,col=[0]*500);l.new(mate(n_,l,'MULTIPLY',at.outputs[2],1.0),b.inputs['Emission Strength'])
    if oro:
        # las elegidas se vuelven doradas
        a2=o.data.attributes.new('oro','FLOAT','FACE');a2.data.foreach_set('value',np.array([1.0 if i in oro else 0 for i in range(500)],np.float32));a3=n_.new('ShaderNodeAttribute');a3.attribute_name='oro';mx=n_.new('ShaderNodeMix');mx.data_type='RGBA';l.new(mate(n_,l,'MULTIPLY',a3.outputs[2],.80),mx.inputs[0]);l.new(t.outputs[0],mx.inputs[6]);mx.inputs[7].default_value=(1,.42,.02,1);l.new(mx.outputs[2],b.inputs['Emission Color'])
    def u(t):o.data.attributes['tono'].data.foreach_set('value',np.array([luz(t,i,*pos[i][:2],pos[i][5]) if i<n else 0 for i in range(500)],np.float32));o.data.update_tag()
    CADA.append(u);camara(camf,fs);return pos
azar=[R.random() for _ in range(500)]
def p_muro():muro(lambda t,i,c,q,d:(1.5*ss(t,d*.055,d*.055+.25)+2.2*math.exp(-max(0,t-d*.055)*6)*(t>d*.055))*(.8+.4*azar[i]),lambda t:(lambda k:((mix(-3.5,1,k),mix(-3.2,-24,k),mix(6,9.0,k)),(mix(-1.5,0,k),6,mix(8.2,9.6,k)),mix(26,30,k)))(1-(1-cl(t/5))**2.4))
def p_muroq():
    def luz(t,i,c,q,d):k=int(t/.25);r=random.Random(k).randrange(500);return .16+.10*azar[i]+2.4*(i==r)+1.1*(i==random.Random(k-1).randrange(500))
    muro(luz,lambda t:((mix(-9,-3,t/8),-13,mix(5,8,t/8)),(mix(-1,1,t/8),6,mix(9,10,t/8)),32))
DOS=(187,336)
def p_dos():muro(lambda t,i,c,q,d:((1.0+.5*ss(t,6.5,6.6)) if i in DOS else 1.3*(.8+.4*azar[i])*(1-.965*ss(t,6.55+d*.008,6.62+d*.008)))*ss(t,i*.0085,i*.0085+.08),lambda t:(lambda k,z:((mix(0,.6,k),mix(-25,-20,k)+4*z,9.6),(0,6,9.6),mix(30,33,k)))(t/8.5,ss(t,6.5,7.1)),n=445,oro=DOS)
def p_resto():muro(lambda t,i,c,q,d:1.4 if i in DOS else (1.6*(.8+.4*azar[i])*ss(t,6.7+azar[(i*7)%500]*2.0,6.9+azar[(i*7)%500]*2.0)+.045),lambda t:((mix(3,-1,t/9.5),mix(-15,-24,ss(t,2,9.5)),mix(8.2,9.6,t/9.5)),(0,6,9.6),31),n=445,oro=DOS)
def p_apaga():muro(lambda t,i,c,q,d:1.4*(.8+.4*azar[i])*(1-ss(t,3.0+c*.09,3.08+c*.09)),lambda t:((mix(-5,-3,t/8),mix(-18,-21,t/8),7),(0,6,9.4),31))
# ---------- columnas ----------
VI=[26,10,6.5,4.6,3.6,2.9,2.4,2.0,1.7,1.45,1.25,1.1,.98,.86,.75,.65,.56,.48,.40,.32,.25]
def fila(camf,t0=.0,seg=.05,suelta=0):
    sc=plato((.03,.05,.10),(.05,.06,.085),.22,1500,420,1100,esc=1.3,pared=30);sc.view_settings.exposure=.15;g=laca((.30,.33,.40),.3);am=laca(AMA,.25);az=laca((.04,.32,.85),.25)
    for i,h in enumerate(VI):
        h*=.62;o=caja((i*1.5,0,h/2),(1.05,1.05,h),am if i==0 else az if i==10 else g,.06);z0=h/2
        pt=pantalla((i*1.5,0,h+.42),1.0,S+'/atlas.jpg',(i*37+3)%500,f=1.5,g=.06)
        def u(t,o=o,pt=pt,h=h,i=i):k=rebote(t,t0+(20-i)*seg,.6) if t0>=0 else 1;o.scale=(1,1,max(.001,k));o.location.z=h/2*max(.001,k);pt.location.z=h*k+.42;pt.scale=(max(.001,min(1,k*1.2)),)*3
        CADA.append(u)
    camara(camf,3.2)
def p_filaa():fila(lambda t:(lambda k:((mix(9.5,5.4,k),mix(-7.5,-22,k),mix(1.2,5.4,k)),(mix(8,4.6,k),0,mix(1.0,7.7,k)),mix(32,28,k)))(ss(t,.1,3.2)),0,.03)
def p_filab():fila(lambda t:(lambda k,z:((mix(3,15,k),mix(-17,-8.5,k)+1.6*z,mix(7,2.2,k)),(mix(3.5,15,k),0,mix(7,.95,k)),mix(27,40,k)))(ss(t,.4,3.3),ss(t,3.4,8.8)),-1)
def p_segundo():
    fila(lambda t:(lambda k:((mix(-2.5,1.2,k),mix(-20,-15,k),mix(8,5,k)),(mix(0,1.4,k),0,mix(9,4.8,k)),mix(30,34,k)))(ss(t,.5,6)),-1)
def duelo(ha,hb,ca,cb,ta=.4,tb=2.4,dolls=True,ancho=1.5):
    """dos columnas que suben una tras otra, cada una con su muñeco encima"""
    sc=plato((.035,.055,.11),(.05,.06,.085),.22,1100,330,900);sc.view_settings.exposure=.15
    for x,h,c,t0 in((-1.75,ha,ca,ta),(1.75,hb,cb,tb)):
        o=caja((x,0,h/2),(ancho,ancho,h),laca(c,.25),.07);caja((x,0,.03),(ancho+.35,ancho+.35,.06),laca((.10,.11,.14),.3),.025);m=muneco((x,0,h),BLA if c!=GRI else BLA,.95)
        def u(t,o=o,m=m,h=h,t0=t0,x=x):k=max(.004,rebote(t,t0,.9));o.scale=(1,1,k);o.location.z=h/2*k+.05;m.location.z=h*k+.06+max(0,.5*math.sin(math.pi*cl((t-t0-.45)/.5)));m.rotation_euler=(0,.05*math.sin(t*1.7+x),0)
        CADA.append(u)
    M=max(ha,hb);camara(lambda t:(lambda k:((mix(-3.2,2.6,k),mix(-10.5,-9.4,k),mix(1.7,M*.62+.9,k)),(0,0,M*.50+.35),32))(ss(t,0,7.5)),4)
P.update(relato=lambda:duelo(1.25,4.0,(.30,.33,.40),AMA,.6,6.0),semana=lambda:duelo(.52,4.2,(.55,.10,.06),AMA,1.6,4.6),mes=lambda:duelo(4.0,1.82,AMA,(.55,.10,.06),2.6,4.4),onda=lambda:duelo(4.2,1.51,AMA,AZU,.6,4.2),conia=lambda:duelo(2.55,3.86,AZU,AMA,1.8,5.0))
# ---------- muñecos ----------
def p_foco():
    """un grupo iluminado y, al apartarse la cámara, miles en la sombra"""
    sc=plato((.012,.018,.035),(.03,.035,.05),.4,0.1,25,140,pared=70,fh=.12);sc.view_settings.exposure=.5;d=bpy.data.lights.new('f','SPOT');d.energy=5200;d.spot_size=math.radians(27);d.spot_blend=.25;d.shadow_soft_size=.4;d.color=(1,.85,.62);o=bpy.data.objects.new('f',d);sc.collection.objects.link(o);o.location=(0,0,15)
    q=random.Random(3);cs=[(.62,.60,.56),GRI,(.30,.32,.36)];muneco((0,0,0),AMA)
    for i in range(-26,27):
        for j in range(-8,46):
            if (i,j)!=(0,0):muneco((i*.92+q.uniform(-.16,.16),j*.92+q.uniform(-.16,.16),0),cs[q.randrange(3)],q.uniform(.9,1.06),q.uniform(0,6))
    camara(lambda t:(lambda k:((mix(.8,-2,k),mix(-4.2,-17,k),mix(1.5,8.5,k)),(0,mix(0,4,k),mix(.6,.2,k)),mix(38,28,k)))(ss(t,2.6,9)),2.8)
def p_diez(oro=1):
    """nueve pasan de largo y una se para"""
    sc=plato((.035,.055,.11),(.05,.06,.085),.24,1000,300,900);sc.view_settings.exposure=.15;pantalla((0,1.9,1.25),3.0,S+'/c1.jpg',f=1.5);caja((0,1.95,.12),(.5,.4,.24),laca(NEG))
    for i in range(10):
        el=i==5;m=muneco((0,0,0),AMA if el else (.42,.44,.50),1)
        def u(t,m=m,i=i,el=el):
            x=-9.5+i*1.15+(t-.0)*2.0;y=-.5+.35*math.sin(i*2.3)
            if el:x=min(x,0) if x<0 else 0
            pas=abs(math.sin((t*2+i*.37)*4.2));mu=not(el and x>=0);m.location=(x,y+(.35*ss(t,2.1,2.7) if el else 0),.10*pas*mu);m.rotation_euler=(0,(.07*math.sin((t*2+i*.37)*4.2) if mu else 0),0);m.location.z+=.28*math.sin(math.pi*cl((t-2.3)/.4)) if el else 0
        CADA.append(u)
    camara(lambda t:((mix(-2.2,1.4,t/9),mix(-8.2,-6.4,ss(t,1,8)),mix(2.0,1.6,t/9)),(0,.4,1.05),36),4)
def p_cobran():
    sc=plato((.03,.05,.10),(.05,.06,.085),.24,1000,300,900);sc.view_settings.exposure=.15;mo=laca((1,.60,.10),.2);mo.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    for i in range(10):
        x=(i-4.5)*.95;y=.25*(i%2);si=i in(2,5,8);m=muneco((x,y,0),AMA if si else (.36,.38,.44))
        if si:
            for k in range(7):
                bpy.ops.mesh.primitive_cylinder_add(radius=.25,depth=.07,vertices=40);o=bpy.context.object;o.data.materials.append(mo);b=o.modifiers.new('b','BEVEL');b.width=.012;b.segments=2;R_=random.Random(k+i)
                def u(t,o=o,x=x,y=y,k=k,i=i,dx=R_.uniform(-.03,.03)):o.location=(x+dx,y-.72,.04+k*.075+cae(t,2.6+i*.16+k*.13,6))
                CADA.append(u)
    camara(lambda t:((mix(-3.5,3,t/11.5),mix(-9.5,-8.0,t/11.5),2.3),(0,-.1,.62),36),4)
def p_cola():
    """cola larga ante una puerta; en la otra, nadie"""
    sc=plato((.035,.055,.11),(.05,.06,.085),.24,1100,330,900,pared=16);sc.view_settings.exposure=.2
    for x,c,f in((-3.2,(1,.25,.12),2.5),(3.2,(1,.62,.12),5)):
        caja((x,5.0,1.6),(2.3,.35,3.2),laca((.16,.18,.23)),.05);caja((x,4.80,1.35),(1.35,.06,2.5),brilla(c,f),.02);caja((x,4.6,.06),(2.0,1.0,.12),laca((.16,.18,.23)),.03)
    q=random.Random(5)
    for k in range(26):
        fx=-3.2+(.5*math.sin(k*.45) if k<13 else 0);m=muneco((fx,3.7-k*.62,0),[(.42,.44,.5),(.6,.58,.54),(.26,.28,.33)][q.randrange(3)],q.uniform(.94,1.04))
        CADA.append(lambda t,m=m,k=k:(setattr(m.location,'z',.05*abs(math.sin(t*3+k*1.3))),setattr(m.rotation_euler,'y',.05*math.sin(t*3+k*1.3))))
    y=muneco((-1.7,-3.4,0),AMA)
    def u(t):k=ss(t,5.6,11.0);v=0<k<1;y.location=(mix(-1.7,3.2,min(1,k*1.25)),mix(-3.4,3.5,k),.12*abs(math.sin(t*8))*v);y.rotation_euler=(0,.08*math.sin(t*8)*v,0)
    CADA.append(u);camara(lambda t:(lambda k:((mix(-7.0,2.2,k),mix(-9.5,-9.0,k),mix(2.2,3.6,k)),(mix(-2.6,1.6,k),mix(0,1.6,k),1.0),30))(ss(t,3.6,12)),4)
def p_patio():
    """671 personas de pie"""
    sc=plato((.10,.13,.20),(.30,.19,.12),.5,5200,1200,2600,esc=2.0,pared=26);sc.view_settings.exposure=-.1;cs=[(.65,.62,.58),(.42,.44,.5),(.55,.12,.08),(.05,.25,.6),(.75,.45,.05)];q=random.Random(2);bl=laca((.75,.75,.72),.5)
    for a,b in(((0,9,.012),(20,.12,.02)),((0,-9,.012),(20,.12,.02)),((-10,0,.012),(.12,18,.02)),((10,0,.012),(.12,18,.02)),((0,0,.012),(.12,18,.02))):caja(a,b,bl,0)
    for i in range(671):x=(i%31-15)*.60;y=(i//31-10.5)*.76;muneco((x+q.uniform(-.1,.1),y+q.uniform(-.1,.1),.01),cs[q.choice([0,0,1,1,2,3,4])],q.uniform(.85,1.05))
    camara(lambda t:(lambda k:((mix(-7.5,-3,k),mix(-9.6,-19,k),mix(1.0,14,k)),(mix(-6,0,k),mix(-6,0,k),.6),mix(32,30,k)))(ss(t,0,4.4)),5)
def p_huye():
    """uno que saluda y otro que se va"""
    sc=plato((.035,.055,.11),(.05,.06,.085),.24,1000,300,900);sc.view_settings.exposure=.15;a=muneco((-1.6,0,0),AZU,1.15);b=muneco((1.4,0,0),AMA,1.15)
    def u(t):
        a.location.z=.22*abs(math.sin(t*5))*(3.0<t<8.4);a.rotation_euler=(0,.10*math.sin(t*10)*(3<t<8.4),0);k=max(0,t-6.9);b.location.x=1.4+k*k*1.6;b.location.z=.13*abs(math.sin(t*9))*(k>0);b.rotation_euler=(0,.12*(k>0)+.06*math.sin(t*1.7),0)
    CADA.append(u);camara(lambda t:((mix(-1.0,1.0,t/10),mix(-7.4,-6.6,t/10),1.5),(0,0,1.35),38),4)
# ---------- objetos ----------
def p_explota():
    sc=plato((.05,.04,.09),(.05,.05,.075),.2,700,260,900,cc=(1,.35,.2),halo=(.42,.06,.30));sc.view_settings.exposure=.15;E=[];q=random.Random(9)
    for i in range(-5,6):
        for j in range(0,4):
            if (i,j)!=(0,0):e=pantalla((i*1.75+(j%2)*.8,j*1.7,.52),1.35,S+'/atlas.jpg',(i*41+j*97)%500,f=.55);E.append((e,e.location.copy(),q.uniform(-1,1)))
    h=pantalla((0,-.4,.6),1.7,S+'/c1.jpg',f=1.6,marco=AMA);d=bpy.data.lights.new('b','POINT');d.color=(1,.6,.25);d.shadow_soft_size=.3;L_=bpy.data.objects.new('b',d);sc.collection.objects.link(L_);L_.location=(0,.9,.7);T0=float(os.environ.get('T0',2.6));ch=[]
    am=brilla((1,.55,.12),14)
    for i in range(90):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=q.uniform(.02,.07));o=bpy.context.object;o.data.materials.append(am);a,v,z=q.uniform(0,6.28),q.uniform(1.5,6.5),q.uniform(2,7.5);ch.append((o,a,v,z))
    def u(t):
        k=max(0,t-T0);s=.06*ss(t,T0-1.2,T0)*(k==0);h.location=(s*math.sin(t*70),-.4-1.5*ss(t,T0,T0+.8),.6+s*math.sin(t*53)+2.0*rebote(t,T0,.9)+.06*math.sin(t*2));g=1+1.25*rebote(t,T0,.7);h.scale=(g,g,g);h.rotation_euler=(math.radians(-4),0,.09*math.sin(t*1.2)*(k>0));d.energy=20*ss(t,T0-1.2,T0)+(2600*math.exp(-k*3.2)+260 if k>0 else 0)
        for e,p,w in E:
            r=math.hypot(p.x,p.y+.4);f=max(0,k-r*.05);amp=4.2/(1+r);e.location=(p.x+p.x/max(r,.1)*amp*(1-math.exp(-f*3)),p.y+amp*.7*(1-math.exp(-f*3)),max(.42,p.z+amp*3.2*f-4.9*f*f) if f>0 else p.z);e.rotation_euler=(-min(1.35,f*3.4)*(1 if amp>.7 else .3),0,w*min(1,f)*.8)
        for o,a,v,z in ch:o.location=(v*math.cos(a)*k*.75,-.4+v*math.sin(a)*k*.75,max(.03,.8+z*k-4.9*k*k)) if k>0 else (0,0,-3)
    CADA.append(u);camara(lambda t:((mix(-2.2,2.0,t/7),mix(-7.0,-9.2,ss(t,T0-.1,T0+.5)),mix(1.3,2.0,t/7)),(0,-.6,mix(.8,2.2,ss(t,T0-.05,T0+.45))),34),4)
def p_reloj():
    EJ=float(os.environ.get('EJ',1));RZ=float(os.environ.get('RZ',.25))
    sc=plato((.06,.035,.03),(.05,.045,.05),.2,420,120,520,ck=(1,.72,.45),esc=.6,pared=22,halo=(.50,.10,.03));sc.view_settings.exposure=.1;q,N=modelo('alarm_clock_01',(0,0,0),13)
    for m_ in {m for o in N if o.type=='MESH' for m in o.data.materials if 'glass' in m.name.lower()}:
        b=m_.node_tree.nodes['Principled BSDF']
        for k_ in b.inputs['Alpha'].links:m_.node_tree.links.remove(k_)
        b.inputs['Alpha'].default_value=.06
    area((.3,-6,2.2),(0,0,1.0),(1,.9,.75),90,1.5)
    # despertador que tiembla
    def u(t):v=.5+.5*math.sin(t*3.2);v=0;q.location=(.012*math.sin(t*95)*v,.01*math.sin(t*80)*v,.012*abs(math.sin(t*70))*v);q.rotation_euler=(0,.035*math.sin(t*88)*v,RZ)
    CADA.append(u)
    for o in N:
        if 'second' in o.name or 'minute' in o.name:
            o.rotation_mode='XYZ';e0=o.rotation_euler.copy();CADA.append(lambda t,o=o,e0=e0,w=(1.0 if 'second' in o.name else .10):setattr(o,'rotation_euler',(e0.x,e0.y+EJ*w*t,e0.z)))
    bpy.context.view_layer.update();z=max((o.matrix_world@Vector(c)).z for o in N if o.type=='MESH' for c in o.bound_box);print('ALTO',z);camara(lambda t:((mix(-1.6,-.5,t/6),mix(-5.4,-4.8,t/7),mix(1.2,1.0,t/6)),(.0,0,z*.5),46),2.4)
def p_aplasta():
    sc=plato((.035,.045,.09),(.05,.06,.085),.24,1000,300,900);sc.view_settings.exposure=.15;bl=laca((.72,.72,.70),.3);ro=laca((.80,.07,.04),.22);a=caja((0,0,.6),(3.4,.9,1.2),laca((.12,.20,.36)),.08);ta=texto('4.000 h',(0,-.47,.28),.95,bl);b=caja((0,0,0),(5.4,1.5,2.0),laca((.10,.10,.13)),.1);tb=texto('8.000 h',(0,-.78,0),1.55,ro);m=muneco((-3.7,-.3,0),AMA,1.1);T0=2.1
    def u(t):
        k=cl(1-(t-T0)*9,.10,1) if t>T0 else 1;a.scale=(1+(1-k)*.35,1+(1-k)*.35,k);a.location.z=.6*k;ta.scale=(1,k,1);ta.location.z=.28*k;ta.location.y=-.47-(1-k)*.17;z=1.2*k+(max(0,cae(t,T0+.10,9)) if t<T0+.10 else cae(t,T0+.10,3)*.5);b.location.z=z+1.0;tb.location.z=z+.42
        s=max(0,t-T0-.08);m.location=(-3.7-.6*(1-math.exp(-s*4)),-.3,max(0,2.6*s-6*s*s) if s<.44 else 0);m.rotation_euler=(0,-.25*math.exp(-s*3)*(s>0)*math.sin(s*14),0)
    CADA.append(u);camara(lambda t:(lambda j:((mix(-2.2,1.6,t/7)+j,mix(-9.2,-8.2,t/7),1.7+j),(-.3,0,1.45+j),34))(.07*math.sin(t*75)*math.exp(-max(0,t-T0)*6)*(t>T0)),4)
def p_monedas():
    sc=plato((.03,.06,.06),(.04,.06,.06),.22,1000,300,900,cc=(.4,.9,.8),halo=(.02,.34,.26));sc.view_settings.exposure=.1;mo=laca((1,.60,.10),.2);mo.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1;q=random.Random(1)
    for x,n,t0 in((-1.7,8,3.4),(1.7,42,6.6)):
        muneco((x+1.0*(-1 if x<0 else 1),-.2,0),(.45,.47,.52) if x<0 else AMA,1.05)
        for k in range(n):
            bpy.ops.mesh.primitive_cylinder_add(radius=.52,depth=.085,vertices=56);o=bpy.context.object;o.data.materials.append(mo);b=o.modifiers.new('b','BEVEL');b.width=.016;b.segments=2
            def u(t,o=o,x=x,k=k,t0=t0,n=n,dx=q.uniform(-.045,.045),dy=q.uniform(-.045,.045)):o.location=(x+dx,dy,.045+k*.09+cae(t,t0+k*(.16 if n<9 else .05),7))
            CADA.append(u)
    camara(lambda t:(lambda k:((mix(-3.6,1.4,k),mix(-7.2,-9.0,k),mix(1.4,2.9,k)),(mix(-1.3,.2,k),0,mix(.7,1.9,k)),36))(ss(t,3.5,10.5)),3.2)
def p_balanza():
    T2=3.7
    sc=plato((.035,.055,.11),(.05,.06,.085),.24,1000,300,900);sc.view_settings.exposure=.15;me=laca((.85,.58,.25),.22);me.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1;torno('b',[(.001,0),(1.0,0),(1.05,.06),(.95,.16),(.25,.26),(.12,.4),(.10,3.0),(.16,3.1),(.10,3.22),(.001,3.3)],me);b=caja((0,0,3.05),(5.0,.12,.14),me,.04);PL=[]
    for s,c in((-1,(.05,.30,.80)),(1,AMA)):
        pl=torno('pl',[(.001,0),(.7,.02),(1.05,.16),(1.08,.20),(1.03,.20),(.68,.06),(.001,.05)],me);cu=caja((0,0,0),(1.0,1.0,1.0),laca(c,.25),.08);tx=texto('1.500',(0,0,0),.46,laca((.9,.9,.88)));hi=[caja((0,0,0),(.02,.02,1),me,0) for _ in range(3)];PL.append((s,pl,cu,tx,hi))
    def u(t):
        a=(.26*math.exp(-max(0,t-1.0)*1.1)*math.cos((t-1.0)*3.4) if t>1.0 else .26);
        a=-.26*(1-math.exp(-max(0,t-.8)*3)) if t<T2 else -.26*math.exp(-(t-T2)*1.9)*math.cos((t-T2)*4.6)
        b.rotation_euler=(0,a,0)
        for s,pl,cu,tx,hi in PL:
            x=s*2.4*math.cos(a);z=3.05-s*2.4*math.sin(a);pz=z-2.0;pl.location=(x,0,pz);h=cae(t,.7,5) if s<0 else (cae(t,T2,5) if t>T2-.4 else 6);cu.location=(x,0,pz+.56+h);tx.location=(x,-.55,pz+.42+h)
            for j,o in enumerate(hi):
                w=j*2.094+.5;p0=Vector((x+1.0*math.cos(w),1.0*math.sin(w),pz+.18));p1=Vector((x,0,z));o.location=(p0+p1)/2;o.scale=(1,1,(p1-p0).length);o.rotation_euler=(p1-p0).to_track_quat('Z','Y').to_euler()
    CADA.append(u);camara(lambda t:((mix(-2.0,1.8,t/6),mix(-9.6,-8.4,t/6),1.9),(0,0,1.75),34),4)
def p_fabrica():
    """cinta que saca vídeos idénticos"""
    sc=plato((.04,.05,.08),(.05,.055,.07),.3,1100,300,900,cc=(1,.45,.25),halo=(.45,.10,.04));sc.view_settings.exposure=.15;g=laca((.10,.11,.13),.45);me=laca((.45,.47,.5),.3);me.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1;caja((0,0,.75),(30,1.5,.14),g,.03);[caja((x,y,.35),(.12,.12,.7),me,.01) for x in range(-14,15,2) for y in(-.6,.6)];[caja((0,y,.86),(30,.08,.16),me,.02) for y in(-.8,.8)]
    caja((-3.6,.2,2.0),(2.2,2.2,2.6),laca((.70,.08,.05),.28),.10);caja((-2.46,0,1.35),(.06,1.5,1.0),brilla((1,.5,.15),3),0);pi=caja((-3.6,0,4.0),(.8,.8,1.6),me,.05);F=[pantalla((0,0,0),1.3,S+'/c1.jpg',f=1.2,rx=-12) for _ in range(12)];ty=[]
    for x in range(-15,16):ty.append(caja((x,0,.826),(.05,1.4,.012),me,0))
    V=2.2
    def u(t):
        for i,e in enumerate(F):e.location=(-5.0+(i*2.2+t*V)%26.4,0,1.36)
        for i,o in enumerate(ty):o.location.x=-15+(i+t*V)%31
        pi.location.z=3.75+.45*abs(math.sin(t*math.pi*V/2.2))
    CADA.append(u);camara(lambda t:((mix(3.4,.6,t/9),mix(-7.2,-8.4,t/9),mix(1.9,2.7,t/9)),(mix(.6,-.6,t/9),0,1.45),32),4)
def movil(camf,vel,fs=2.8):
    """móvil de pie con una lista de vídeos que se desliza"""
    sc=plato((.035,.045,.09),(.04,.05,.075),.18,800,260,1000,cc=(.5,.4,1),halo=(.20,.08,.55));sc.view_settings.exposure=.15;w,h=1.95,4.1;bpy.ops.mesh.primitive_cube_add(size=1);o=bpy.context.object;o.scale=(w+.16,.17,h+.16);bpy.ops.object.transform_apply(scale=True);x=laca((.05,.055,.065),.22);x.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8;o.data.materials.append(x);b=o.modifiers.new('b','BEVEL');b.width=.07;b.segments=4;e=bpy.data.objects.new('mo',None);sc.collection.objects.link(e);o.parent=e
    x,n,l,b,t=emis_tex(S+'/lista_movil.jpg',1.15);t.extension='REPEAT';uv=n.new('ShaderNodeUVMap');mp=n.new('ShaderNodeMapping');l.new(uv.outputs[0],mp.inputs[0]);l.new(mp.outputs[0],t.inputs[0]);al=.5*(h/w)*(1080/1080)*(1080/5760)*2;q=malla('i',[(-w/2,-.09,-h/2),(w/2,-.09,-h/2),(w/2,-.09,h/2),(-w/2,-.09,h/2)],[(0,1,2,3)],x,[(0,1-h/w*1080/5760),(1,1-h/w*1080/5760),(1,1),(0,1)]);q.parent=e;m=muneco((-2.2,-.6,0),AMA,1.25)
    def u(t):mp.inputs['Location'].default_value[1]=-vel(t);e.location=(0,0,h/2+.10);e.rotation_euler=(math.radians(-5),0,.10*math.sin(t*.6));m.rotation_euler=(0,.05*math.sin(t*2),0)
    CADA.append(u);camara(camf,fs)
def pasos_dedo(t,cad=1.1,al=.115):n=int(t/cad);return (n+ss(t/cad-n,.45,.95))*al
def p_movil():movil(lambda t:((mix(-3.4,1.2,ss(t,0,9)),mix(-7.6,-6.6,ss(t,0,9)),2.1),(-.35,0,2.05),36),pasos_dedo)
def p_movilr():movil(lambda t:((mix(2.6,.4,ss(t,0,8)),mix(-6.0,-7.4,ss(t,0,8)),1.9),(-.3,0,2.0),34),lambda t:pasos_dedo(t,.45,.17)*(1-0*t))
def mesa(noche=1,amanece=None,cam_=None,pant='pant_calculo.jpg'):
    sc=plato((.02,.03,.06),(.03,.035,.05),.4,0.5,.5,.5,fh=0);sc.view_settings.exposure=.35;caja((0,-1,-.10),(18,10.5,.24),pbr_mad(),.05);x,n,l,b=mt('pared',(.10,.12,.17),.85);caja((0,4.6,4),(30,.2,12),x,0);q,N=modelo('classic_laptop',(0,.9,0),11,0);bpy.context.view_layer.update()
    for o in N:
        if o.name.startswith('classic_laptop_screen'):
            mm=o.data.materials[-1];n,l=mm.node_tree.nodes,mm.node_tree.links;b=n['Principled BSDF'];ti=n.new('ShaderNodeTexImage');ti.image=bpy.data.images.load(S+'/pant.jpg');l.new(ti.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=1.6;uv=np.zeros(len(o.data.loops)*2);o.data.uv_layers[0].data.foreach_get('uv',uv);pm=[i for q in o.data.polygons if q.material_index==len(o.data.materials)-1 for i in q.loop_indices];print('LAP uv',uv.reshape(-1,2)[pm].min(0),uv.reshape(-1,2)[pm].max(0))
        if o.type=='MESH':print('LAP',o.name,[tuple(round(v,2) for v in (o.matrix_world@Vector(c))) for c in (o.bound_box[0],o.bound_box[6])],[m.name for m in o.data.materials])
    li,NL=modelo('desk_lamp_arm_01',(-5.0,2.0,0),9,.6);lb,_=modelo('book_encyclopedia_set_01',(5.6,1.9,0),11,-.3);y=muneco((2.5,-3.0,0),AMA,1.5)
    la=bpy.data.lights.new('l','SPOT');la.energy=900;la.color=(1,.72,.42);la.spot_size=2.2;la.spot_blend=.8;la.shadow_soft_size=.25;lo_=bpy.data.objects.new('l',la);sc.collection.objects.link(lo_);lo_.location=(-3.3,-.2,4.6);lo_.rotation_euler=(Vector((0,0,0))-Vector((-3.3,-.2,4.6))).to_track_quat('-Z','Y').to_euler()
    ve=area((9,-3,6),(0,0,1),(.30,.48,1),420,3);am=area((9,-2,5.5),(0,0,1),(1,.62,.34),0,3);w=sc.world.node_tree.nodes['Background']
    def u(t):
        k=amanece(t) if amanece else 0;ve.data.energy=mix(420,250,k);am.data.energy=3200*k;w.inputs[1].default_value=mix(.5,2.6,k);la.energy=mix(900,350,k);du=(1-ss(t,1.6,3.0)) if amanece else 1;y.rotation_euler=(0,mix(math.pi/2,0,du)*1,.3) if amanece else (0,.04*math.sin(t*1.5),.3);y.location=(2.5,-3.0,mix(.30*1.5,0,du)) if amanece else (2.5,-3.0,0)
        if amanece and k>.75:g=ss(t,amanece.fin,amanece.fin+.5);y.rotation_euler=(0,math.pi/2*(1-g),.3);y.location=(2.5,-3.0,.30*1.5*(1-g)+.5*math.sin(math.pi*g))
    CADA.append(u);camara(cam_ or (lambda t:((mix(-3.6,-.6,t/8),mix(-14.5,-12.2,t/8),mix(5.0,4.2,t/8)),(.4,0,2.0),36)),3.2);return N
def pbr_mad():
    x,n,l,b=mt('mad',(.12,.06,.03),.35);w=n.new('ShaderNodeTexWave');w.inputs['Scale'].default_value=.55;w.inputs['Distortion'].default_value=7;w.inputs['Detail'].default_value=4;w.inputs['Detail Scale'].default_value=1.6;tc=n.new('ShaderNodeTexCoord');mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(.25,1.6,1);l.new(tc.outputs['Object'],mp.inputs[0]);l.new(mp.outputs[0],w.inputs[0]);r=n.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.11,.05,.022,1);r.color_ramp.elements[1].color=(.20,.10,.045,1);l.new(w.outputs[0],r.inputs[0]);l.new(r.outputs[0],b.inputs['Base Color']);return x
def p_mesa():mesa()
def p_noche():
    f=lambda t:ss(t,3.4,8.8);f.fin=9.4;mesa(amanece=f,cam_=lambda t:((mix(-4.2,2.8,t/13),mix(-14.6,-12.6,t/13),mix(4.8,4.0,t/13)),(.6,0,2.0),36))
# ---------- casa de pueblo (caso real recreado con muñecos) ----------
def rugoso(nm,c,c2,esc=3,r=.85,bump=.35):
    x,n,l,b=mt(nm,c,r);tc=n.new('ShaderNodeTexCoord');v=n.new('ShaderNodeTexVoronoi');v.inputs['Scale'].default_value=esc;no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=esc*2.3;no.inputs['Detail'].default_value=5;l.new(tc.outputs['Object'],v.inputs['Vector']);l.new(tc.outputs['Object'],no.inputs['Vector']);r_=n.new('ShaderNodeValToRGB');r_.color_ramp.elements[0].color=(*c,1);r_.color_ramp.elements[1].color=(*c2,1);l.new(no.outputs[0],r_.inputs[0]);l.new(r_.outputs[0],b.inputs['Base Color']);bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=bump;bu.inputs['Distance'].default_value=.06;l.new(mate(n,l,'ADD',v.outputs[0],no.outputs[0]),bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal']);return x
def punto(p,c,w,r=.12):
    d=bpy.data.lights.new('p','POINT');d.energy=w;d.color=c;d.shadow_soft_size=r;o=bpy.data.objects.new('p',d);bpy.context.scene.collection.objects.link(o);o.location=p;return o
def ventana(x,y,z,w=1.5,h=1.5,nieve=70):
    ma=laca((.10,.055,.03),.5);pa=brilla((.03,.12,.50),.75);caja((x,y,z),(w,.04,h),pa,0)
    for q in((x-w/2,z,.10,h+.1),(x+w/2,z,.10,h+.1),(x,z,.07,h)):caja((q[0],y-.10,q[1]),(q[2],.12,q[3]),ma,.02)
    for q in(z-h/2,z+h/2,z):caja((x,y-.10,q),(w+.1,.12,.08),ma,.02)
    bl=brilla((.8,.9,1),2.2);q=random.Random(4)
    for i in range(nieve):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1,radius=q.uniform(.008,.02));o=bpy.context.object;o.data.materials.append(bl);a,b0,v=q.uniform(-.47,.47)*w,q.uniform(0,1),q.uniform(.10,.24)
        CADA.append(lambda t,o=o,a=a,b0=b0,v=v:setattr(o,'location',(x+a+.05*math.sin(t+b0*9),y-.04,z+h/2-((b0*h+t*v*1.6)%h))))
    a=area((x,y-.3,z),(x-1.5,y-4,z-1.6),(.35,.55,1),60,1.2);return a
def vaca(p,e=1,rz=0,c=(.42,.13,.05),fase=0):
    q=bpy.data.objects.new('vaca',None);bpy.context.scene.collection.objects.link(q);m=laca(c,.4);cl_=laca((.82,.72,.58),.4);neg=laca((.02,.02,.02),.3);cu=laca((.75,.68,.52),.3);N=[]
    def ad(o,pa=q):o.parent=pa;return o
    ad(caja((0,0,.80),(1.35,.66,.68),m,.27,6));ad(caja((.10,0,.98),(.5,.675,.34),cl_,.15,5))
    for x in(-.45,.45):
        for y in(-.2,.2):ad(caja((x,y,.26),(.17,.17,.52),m,.06));ad(caja((x,y,.05),(.19,.19,.10),neg,.03))
    ca=bpy.data.objects.new('cab',None);bpy.context.scene.collection.objects.link(ca);ca.parent=q;ca.location=(.72,0,1.12)
    ad(caja((.14,0,0),(.46,.40,.40),m,.15,5),ca);ad(caja((.36,0,-.09),(.24,.34,.26),cl_,.10,5),ca)
    for s in(-1,1):
        ad(caja((.47,s*.08,-.07),(.03,.05,.05),neg,.015),ca);ad(caja((.29,s*.19,.07),(.05,.04,.07),neg,.018),ca);ad(caja((0,s*.30,.06),(.10,.24,.13),m,.05),ca)
        bpy.ops.mesh.primitive_cone_add(radius1=.065,radius2=.012,depth=.30,vertices=20);o=bpy.context.object;o.data.materials.append(cu);o.location=(.06,s*.17,.28);o.rotation_euler=(-s*.55,.1,0);bpy.ops.object.shade_smooth();ad(o,ca)
    q.location=p;q.scale=(e,)*3;q.rotation_euler=(0,0,rz)
    CADA.append(lambda t:setattr(ca,'rotation_euler',(.05*math.sin(t*1.1+fase),.10+.09*math.sin(t*1.7+fase),.22*math.sin(t*.7+fase*2))));return q
def manta(X,E,p0,ax,no,w):
    """manta de rayas echada sobre los muñecos tumbados"""
    nx,ns=130,46;v=[];f=[];uv=[];R_=np.random.RandomState(3)
    base=lambda x:max([0]+[e*math.exp(-((x-a)/(.44*e))**4) for a,e in zip(X,E)])
    for j in range(ns+1):
        k=j/ns
        for i in range(nx+1):
            x=mix(-w/2,w/2,i/nx);b=base(x);on=.016*math.sin(x*9+k*9)+.010*math.sin(x*23-k*7);s1=.50*max(.55,b)
            if k>.38:s=(k-.38)/.62*s1;h=.33*b*(1-.28*(s/s1))+.07+on;q=Vector((x,0,0))+p0+ax*s+no*h
            else:g=1-k/.38;q0=Vector((x,0,0))+p0+no*(.33*b+.07+on);q=Vector((x,mix(q0.y,-1.25,g**.40)+.04*math.sin(x*7),mix(q0.z,1.80+.03*math.sin(x*5),g**2.6)))
            v.append(tuple(q));uv.append((i/nx,k))
    f=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ns) for i in range(nx)]
    x,n,l,b=mt('manta',(.3,.05,.03),.95);tc=n.new('ShaderNodeUVMap');se=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs[0],se.inputs[0]);fr=mate(n,l,'FRACT',mate(n,l,'MULTIPLY',se.outputs[0],7.0));cr=n.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT';el=cr.color_ramp.elements
    P_=[(0,(.36,.03,.02)),(.30,(.62,.50,.33)),(.38,(.05,.05,.06)),(.52,(.75,.40,.06)),(.60,(.05,.05,.06)),(.74,(.62,.50,.33)),(.82,(.12,.18,.24))]
    el[0].position,el[0].color=0,(*P_[0][1],1);el[1].position,el[1].color=P_[1][0],(*P_[1][1],1)
    for a,c in P_[2:]:e=el.new(a);e.color=(*c,1)
    l.new(fr,cr.inputs[0]);l.new(cr.outputs[0],b.inputs['Base Color']);w_=n.new('ShaderNodeTexNoise');w_.inputs['Scale'].default_value=60;bu=n.new('ShaderNodeBump');bu.inputs['Strength'].default_value=.5;bu.inputs['Distance'].default_value=.02;l.new(w_.outputs[0],bu.inputs['Height']);l.new(bu.outputs[0],b.inputs['Normal']);return malla('manta',v,f,x,uv,suave=True)
PIEL,NOG=(.56,.27,.12),(.13,.07,.035)
def cuarto(exp=.35,mundo=(.012,.018,.035)):
    sc=ini(W,SPP,0);sc.cycles.use_animated_seed=True;w=bpy.data.worlds.new('w');sc.world=w;n,l=nodos(w);n['Background'].inputs[0].default_value=(*mundo,1);n['Background'].inputs[1].default_value=1;sc.view_settings.exposure=exp;return sc
def farol(p,e=1.0,w=170):
    q,N=modelo('wooden_lantern_01',(0,0,0),1);bpy.context.view_layer.update();B=[o.matrix_world@Vector(c) for o in N if o.type=='MESH' for c in o.bound_box];h=max(b.z for b in B)-min(b.z for b in B);k=.75*e/h;q.scale=(k,)*3;q.location=(p[0],p[1],p[2]-max(b.z for b in B)*k);bpy.ops.mesh.primitive_uv_sphere_add(radius=.07*e);o=bpy.context.object;o.location=(p[0],p[1],p[2]-.45*e);o.scale=(1,1,1.6);o.data.materials.append(brilla((1,.50,.12),30));l_=punto((p[0],p[1]-.30*e,p[2]-.42*e),(1,.55,.22),w,.10)
    caja((p[0],p[1],p[2]+.35),(.02,.02,.75),laca(NEG),0);CADA.append(lambda t:setattr(l_.data,'energy',w*(1+.10*math.sin(t*11)*math.sin(t*7.3))));return l_
def p_cama(cerca=0,cam_=None):
    """la familia dormida y, al bajar la cámara, las vacas"""
    sc=cuarto(.55);ma=rugoso('madera',(.10,.05,.025),(.22,.115,.05),2.2,.6,.25);pi=rugoso('pared',(.13,.095,.065),(.27,.20,.14),2.6,.9,.8);pa=rugoso('paja',(.42,.27,.08),(.70,.50,.18),9,.9,.9)
    caja((0,3.2,3),(16,.4,8),pi,0);caja((0,0,-.1),(16,8,.2),pa,0);[caja((x,.8,1.93),(1.22,3.6,.14),ma,.025) for x in np.arange(-4.96,5.1,1.24)];caja((0,-1.02,1.84),(10.5,.26,.34),ma,.04)
    for x in(-4.3,4.3):caja((x,-1.0,.85),(.32,.32,1.72),ma,.05)
    for x in(-3.4,0,3.4):caja((x,1.4,5.35),(.34,5,.36),ma,.05)
    q=random.Random(2)
    for i in range(420):
        a=q.random()<.35;p=(q.uniform(3.3,5.3)*q.choice((-1,1)) if a else q.uniform(-5.3,5.3),q.uniform(-1.2,1.6) if a else q.uniform(-2.6,2),2.03 if a else .02);o=caja((0,0,0),(q.uniform(.3,.6),.016,.012),pa,0);o.location=(p[0],p[1],p[2]+q.uniform(0,.05));o.rotation_euler=(q.uniform(-.2,.2),q.uniform(-.25,.25),q.uniform(0,3.1))
    X,E=[-2.55,-1.25,-.02,1.05,2.05],[1.22,1.12,.86,.78,.70];T=math.radians(50);ax=Vector((0,math.sin(T),math.cos(T)));no=Vector((0,-math.cos(T),math.sin(T)));y0=-.55;z0=2.22;C_=[PIEL,(.66,.38,.19),(.40,.18,.075),(.66,.38,.19),(.56,.27,.12)]
    caja((-.2,.15,2.10),(6.2,2.1,.22),laca((.55,.48,.36),.8),.10)
    for x,e,c in zip(X,E,C_):
        m=muneco((x,y0,z0),c,e);m.rotation_euler=(-T,0,0);a=caja((0,0,0),(1.0*e,.62*e,.30),laca((.72,.68,.60),.85),.14,6);k=Vector((x,y0,z0))+ax*(.93*e)-no*.32*e;a.location=k;a.rotation_euler=(math.pi/2-T-.15,0,0)
        CADA.append(lambda t,m=m,x=x,e=e:setattr(m,'scale',(e,e*(1+.02*math.sin(t*1.6+x)),e)))
    # boina del abuelo y pañuelo
    b=torno('boina',[(.001,.16),(.16,.155),(.30,.10),(.33,.04),(.27,0),(.22,-.02)],laca((.03,.03,.04),.8));k=Vector((X[0],y0,z0))+ax*1.00*E[0];b.location=k;b.scale=(1.05,)*3;b.rotation_euler=(-T+.12,.10,0)
    manta(X,E,Vector((0,y0,z0)),ax,no,6.3);ventana(3.95,2.95,3.75,1.7,1.7);farol((-3.95,.6,4.35),1.15,230)
    vaca((-2.0,.1,0),1.12,-.30,fase=.3);vaca((2.0,.2,0),1.12,math.pi+.35,(.55,.42,.30),1.7);vaca((.3,1.9,0),1.05,.2,(.10,.07,.06),3)
    punto((-.2,-1.6,1.45),(1,.55,.25),55,.35);punto((3.9,.2,1.5),(1,.5,.2),35,.3);area((1,-6,5.5),(0,0,2.4),(1,.75,.5),240,3.5)
    if cam_:camara(cam_,4)
    elif cerca:camara(lambda t:((mix(-1.6,1.2,t/9),-5.0,3.75),(mix(-.9,.7,t/9),.6,2.95),40),4)
    else:camara(lambda t:(lambda k,z:((mix(-1.0,.35,k)+.03*z,mix(-5.2,-8.9,k)+.10*z,mix(3.9,2.5,k)),(mix(-.5,0,k),.6,mix(3.05,2.0,k)),mix(36,39,k)))(ss(t,2.6,4.1),max(0,t-4)),4)
P['camac']=lambda:p_cama(1)
P['cuadra']=lambda:p_cama(cam_=lambda t:(lambda k:((mix(-.6,.2,k),mix(-5.4,-7.4,k),mix(1.1,2.3,k)),(mix(-1.3,-.4,k),.3,mix(1.0,2.35,k)),mix(34,38,k)))(ss(t,2.8,6.6)))
P['mini1']=lambda:p_cama(cam_=lambda t:((-.35,-7.6,1.9),(-.35,.2,2.42),38))
P['ventana']=lambda:p_cama(cam_=lambda t:(lambda k:((mix(3.5,1.2,k),mix(-.2,-4.2,k),mix(3.7,3.8,k)),(mix(3.95,.6,k),2.9*(1-k)+.6*k,mix(3.75,3.0,k)),mix(38,36,k)))(ss(t,1.8,6.0)))
def p_barreno():
    """el niño en el barreño, de espaldas al fuego"""
    sc=cuarto(.45);caja((0,3.4,3),(14,.4,8),rugoso('pared',(.07,.05,.04),(.16,.12,.09),2.6,.9,.8),0);caja((0,0,-.1),(14,9,.2),rugoso('suelo',(.10,.07,.05),(.19,.14,.10),1.5,.6,.3),0);me=laca((.42,.45,.48),.32);me.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    torno('tina',[(.001,.03),(1.25,.03),(1.55,.62),(1.60,1.02),(1.68,1.05),(1.66,1.10),(1.57,1.08),(1.50,.62),(1.22,.10),(.001,.10)],me,72);ag=laca((.10,.16,.18),.05);torno('agua',[(.001,.86),(1.545,.86)],ag,72);m=muneco((0,0,.50),PIEL,1.18);es=laca((.95,.96,.98),.3);q=random.Random(1)
    for i in range(46):
        a=q.uniform(0,6.28);r=q.uniform(.55,1.42);bpy.ops.mesh.primitive_uv_sphere_add(radius=q.uniform(.05,.13),segments=20,ring_count=12);o=bpy.context.object;o.data.materials.append(es);bpy.ops.object.shade_smooth();CADA.append(lambda t,o=o,a=a,r=r:setattr(o,'location',(r*math.cos(a+t*.05),r*math.sin(a+t*.05),.88+.02*math.sin(t*2+a*5))))
    fuego((0,2.5,.1),1.5,460);area((-3,-5,4),(0,0,.8),(.55,.68,1),110,3);CADA.append(lambda t:setattr(m,'rotation_euler',(0,.05*math.sin(t*1.8),0)));camara(lambda t:((mix(-1.0,.8,t/5),mix(-6.2,-5.4,t/5),2.35),(0,.2,1.0),38),3.2)
def fuego(p,e=1,w=300,troncos=True):
    x,y,z=p;q=random.Random(6);ma=rugoso('leña',(.05,.025,.015),(.12,.06,.03),5,.9,.8)
    if troncos:
        for i,(a,dy,dz) in enumerate(((.25,0,.12),(-.3,.15,.14),(.05,.05,.36))):
            bpy.ops.mesh.primitive_cylinder_add(radius=.13*e,depth=1.5*e,vertices=20);o=bpy.context.object;o.data.materials.append(ma);o.location=(x,y+dy*e,z+dz*e);o.rotation_euler=(math.pi/2,0,math.pi/2+a);bpy.ops.object.shade_smooth()
    # llama: planos con ruido que sube
    for k,(dy,wf,hf,se) in enumerate(((.10,2.3,1.75,0),(-.22,1.7,1.25,5.3))):
        m_,n,l,b=mt('llama');n.remove(b);uv=n.new('ShaderNodeUVMap');sp=n.new('ShaderNodeSeparateXYZ');l.new(uv.outputs[0],sp.inputs[0]);cb=n.new('ShaderNodeCombineXYZ');de=n.new('ShaderNodeValue');l.new(mate(n,l,'MULTIPLY',sp.outputs[0],3.6),cb.inputs[0]);l.new(mate(n,l,'SUBTRACT',mate(n,l,'MULTIPLY',sp.outputs[1],1.7),de.outputs[0]),cb.inputs[1]);cb.inputs[2].default_value=se;no=n.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=1.5;no.inputs['Detail'].default_value=3;l.new(cb.outputs[0],no.inputs['Vector'])
        an=mate(n,l,'POWER',mate(n,l,'ABSOLUTE',mate(n,l,'SUBTRACT',mate(n,l,'MULTIPLY',sp.outputs[0],2.0),1.0)),2.0);ma_=mate(n,l,'SUBTRACT',mate(n,l,'SUBTRACT',mate(n,l,'ADD',.62,mate(n,l,'MULTIPLY',mate(n,l,'SUBTRACT',no.outputs[0],.5),mate(n,l,'ADD',.9,mate(n,l,'MULTIPLY',sp.outputs[1],1.6)))),mate(n,l,'MULTIPLY',sp.outputs[1],.95)),mate(n,l,'MULTIPLY',an,.75))
        cr=n.new('ShaderNodeValToRGB');el=cr.color_ramp.elements;el[0].position=0;el[0].color=(.55,.05,.0,1);el[1].position=.62;el[1].color=(1,.62,.16,1);e2=el.new(.26);e2.color=(1,.24,.02,1);l.new(ma_,cr.inputs[0]);em=n.new('ShaderNodeEmission');l.new(cr.outputs[0],em.inputs[0]);l.new(mate(n,l,'ADD',.8,mate(n,l,'MULTIPLY',ma_,2.8)),em.inputs[1]);tr=n.new('ShaderNodeBsdfTransparent');mx=n.new('ShaderNodeMixShader');al=n.new('ShaderNodeMapRange');al.inputs['From Min'].default_value=.0;al.inputs['From Max'].default_value=.16;l.new(ma_,al.inputs[0]);l.new(al.outputs[0],mx.inputs[0]);l.new(tr.outputs[0],mx.inputs[1]);l.new(em.outputs[0],mx.inputs[2]);l.new(mx.outputs[0],[q_ for q_ in n if q_.type=='OUTPUT_MATERIAL'][0].inputs[0])
        a,h=wf*e/2,hf*e;malla('ll',[(x-a,y+dy*e,z+.12*e),(x+a,y+dy*e,z+.12*e),(x+a,y+dy*e,z+.12*e+h),(x-a,y+dy*e,z+.12*e+h)],[(0,1,2,3)],m_,[(0,0),(1,0),(1,1),(0,1)]);CADA.append(lambda t,de=de,k=k:setattr(de.outputs[0],'default_value',t*(1.5+.3*k)))
    l_=punto((x,y-.45*e,z+.75*e),(1,.42,.12),w,.3*e);CADA.append(lambda t:setattr(l_.data,'energy',w*(1+.12*math.sin(t*9)+.08*math.sin(t*15.1))));return l_
def p_navidad():
    """la mesa de Nochebuena"""
    sc=cuarto(.45);caja((0,3.2,3),(14,.4,8),rugoso('pared',(.12,.085,.06),(.24,.18,.12),2.6,.9,.8),0);caja((0,0,-.1),(14,9,.2),rugoso('suelo',(.10,.07,.05),(.19,.14,.10),1.5,.6,.3),0);ma=rugoso('madera',(.12,.06,.03),(.26,.14,.06),2.0,.5,.25);caja((0,0,1.02),(5.2,1.7,.13),ma,.03);[caja((x,y,.5),(.16,.16,1),ma,.03) for x in(-2.3,2.3) for y in(-.6,.6)]
    for i,(x,e,c) in enumerate(((-1.9,1.35,PIEL),(-.85,1.28,(.66,.38,.19)),(.12,1.08,(.40,.18,.075)),(1.0,1.0,(.66,.38,.19)),(1.85,1.08,PIEL))):
        m=muneco((x,1.25,.52 if e<1.2 else .35),c,e);CADA.append(lambda t,m=m,i=i:setattr(m,'rotation_euler',(0,.05*math.sin(t*2.2+i*1.4),0)))
    b=torno('boina',[(.001,.16),(.16,.155),(.30,.10),(.33,.04),(.27,0),(.22,-.02)],laca((.03,.03,.04),.8));b.location=(-1.9,1.25,.35+1.0*1.35);b.scale=(1.1,)*3;pan=rugoso('pan',(.30,.13,.04),(.62,.36,.14),5,.7,.5);o=torno('pan',[(.001,0),(.40,.02),(.46,.14),(.34,.30),(.15,.37),(.001,.38)],pan);o.location=(-1.35,-.15,1.08);ba=laca((.40,.10,.04),.25);o=torno('fuente',[(.001,0),(.55,.02),(.72,.18),(.76,.18),(.70,.06),(.58,-.01)],ba,56);o.location=(.55,-.1,1.09);[torno('v',[(.001,0),(.12,0),(.15,.28),(.13,.28),(.11,.04)],ba,28).__setattr__('location',(x,y,1.09)) for x,y in((-.55,.25),(1.75,.1),(-2.2,.2))];c=torno('vela',[(.07,0),(.07,.5),(.001,.52)],laca((.9,.85,.7),.5),20);c.location=(-.35,-.35,1.09);ll=torno('ll',[(.001,0),(.035,.05),(.03,.10),(.001,.22)],brilla((1,.55,.15),30),16);ll.location=(-.35,-.35,1.61);l_=punto((-.35,-.55,1.85),(1,.55,.22),130,.08);CADA.append(lambda t:setattr(l_.data,'energy',130*(1+.09*math.sin(t*12)*math.sin(t*5))))
    [setattr(muneco((0,0,0),(0,0,0)),'hide_render',True)];ventana(2.9,2.95,2.75,1.6,1.7);farol((-2.9,2.0,3.4),.9,90);area((-2,-6,4.5),(0,0,1.3),(1,.75,.5),120,3);camara(lambda t:((mix(-1.0,.9,t/5),mix(-6.4,-5.6,t/5),2.6),(0,.3,1.45),36),3.2)
def p_gloria():
    """la sala templada y, debajo, el humo caliente entre pilares"""
    sc=cuarto(.45);la=rugoso('ladrillo',(.24,.07,.035),(.42,.16,.08),3.2,.85,.6);pi=rugoso('pared',(.14,.10,.07),(.28,.21,.15),2.6,.9,.8);caja((0,2.3,3.2),(16,.4,8),pi,0);caja((0,0,-.1),(16,8,.2),rugoso('tierra',(.05,.03,.02),(.11,.07,.045),3,.95,.8),0);q=random.Random(3)
    bz,bn,bl,bb=mt('baldosa',(.40,.15,.07),.35);Z=1.55
    for i in range(14):
        for j in range(5):caja((-5.2+i*.8,-1.2+j*.8,Z),(.77,.77,.16),bz,.02)
    for i in range(9):
        for y in(-.75,.9):[caja((-4.6+i*1.15,y,.12+k*.235),(.36,.36,.215),la,.02) for k in range(6)]
    fuego((-4.2,-.2,.0),.80,520);LU=[punto((x,.0,.55),(1,.36,.08),0,.4) for x in(-1.8,.6,3.0)];hu=[];mh=brilla((1,.20,.02),1.1)
    for i in range(70):
        bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=q.uniform(.010,.026));o=bpy.context.object;o.data.materials.append(mh);a,y,z,v=q.random(),q.uniform(-.55,.7),q.uniform(.35,1.25),q.uniform(.7,1.3)
        CADA.append(lambda t,o=o,a=a,y=y,z=z,v=v:setattr(o,'location',(-3.6+((a*9+t*v)%9.0),y+.12*math.sin(t*2+a*20),z+.10*math.sin(t*1.6+a*31))))
    def u(t):
        for i,l_ in enumerate(LU):l_.data.energy=170*ss(t,1.8+i*1.1,3.2+i*1.1)*(1+.1*math.sin(t*8+i))
        bb.inputs['Emission Color'].default_value=(1,.22,.03,1);bb.inputs['Emission Strength'].default_value=.16*ss(t,3.5,7)
    CADA.append(u)
    for i,(x,e,c) in enumerate(((-1.7,1.35,PIEL),(-.5,1.25,(.66,.38,.19)),(.65,.95,(.40,.18,.075)),(1.55,.85,(.66,.38,.19)))):
        m=muneco((x,.45,Z+.08),c,e);CADA.append(lambda t,m=m,i=i,x=x:(setattr(m,'rotation_euler',(0,.07*math.sin(t*2+i),0)),setattr(m.location,'z',Z+.08+.10*abs(math.sin(t*3.2+i))*ss(t,5.5,6.2))))
    b=torno('boina',[(.001,.16),(.16,.155),(.30,.10),(.33,.04),(.27,0),(.22,-.02)],laca((.03,.03,.04),.8));CADA.append(lambda t:setattr(b,'location',(-1.7+.07*math.sin(t*2)*1.35,.45,Z+.08+1.35+.10*abs(math.sin(t*3.2))*ss(t,5.5,6.2))))
    ventana(3.4,2.05,3.7,1.7,1.7);farol((-3.4,1.2,4.5),1,150);area((1,-7,5.5),(0,0,2),(1,.78,.55),170,3.5);camara(lambda t:(lambda k,z:((mix(-.6,-2.8,k)+.13*z,mix(-6.0,-8.4,k)+.04*z,mix(3.6,1.9,k)),(mix(.2,-1.3,k)+.12*z,.2,mix(2.6,1.55,k)),36))(ss(t,1.6,3.4),max(0,t-3.2)),4)
def p_muela():
    """el barbero, las tenazas y el paciente que tiembla"""
    sc=cuarto(.45);caja((0,3.2,3),(16,.4,8),rugoso('pared',(.10,.13,.12),(.18,.22,.19),2.2,.9,.4),0);ma=rugoso('madera',(.12,.06,.03),(.26,.14,.06),2.0,.5,.25);caja((0,0,-.1),(16,9,.2),ma,0);si=laca((.35,.04,.03),.35);caja((0,.1,.55),(1.25,1.1,.20),si,.07);caja((0,.72,1.35),(1.2,.18,1.7),si,.08);[caja((x,.1,.24),(.12,.9,.46),ma,.03) for x in(-.5,.5)];pa=muneco((0,.18,.66),AMA,1.15);ay=muneco((-1.15,.25,0),(.05,.20,.50),1.6);ba=muneco((2.1,-.35,0),(.70,.66,.60),1.62);me=laca((.55,.57,.60),.22);me.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1;te=bpy.data.objects.new('te',None);sc.collection.objects.link(te)
    for s in(-1,1):
        for a,b_ in(((0,0,0),(-.55,s*.0,s*.16)),((0,0,0),(.85,0,s*.20))):
            v=Vector(b_)-Vector(a);bpy.ops.mesh.primitive_cylinder_add(radius=.05,depth=v.length,vertices=20);o=bpy.context.object;o.data.materials.append(me);o.parent=te;o.location=(Vector(a)+Vector(b_))/2;o.rotation_euler=v.to_track_quat('Z','Y').to_euler();bpy.ops.object.shade_smooth()
        o=caja((-.66,0,s*.10),(.24,.09,.10),me,.03);o.parent=te
    # poste de barbero
    x,n,l,b=mt('poste',(.8,.8,.8),.25);tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['Object'],sp.inputs[0]);an=mate(n,l,'ARCTAN2',sp.outputs[1],sp.outputs[0]);fa=n.new('ShaderNodeValue');u_=mate(n,l,'ADD',mate(n,l,'ADD',mate(n,l,'DIVIDE',an,2*math.pi),mate(n,l,'MULTIPLY',sp.outputs[2],1.1)),fa.outputs[0]);fr=mate(n,l,'FRACT',mate(n,l,'MULTIPLY',u_,1.0));cr=n.new('ShaderNodeValToRGB');cr.color_ramp.interpolation='CONSTANT';el=cr.color_ramp.elements;el[0].color=(.80,.78,.74,1);el[1].position=.25;el[1].color=(.70,.03,.02,1)
    for a,c in((.5,(.80,.78,.74)),(.75,(.03,.10,.45))):e=el.new(a);e.color=(*c,1)
    l.new(fr,cr.inputs[0]);l.new(cr.outputs[0],b.inputs['Base Color']);bpy.ops.mesh.primitive_cylinder_add(radius=.24,depth=2.2,vertices=48);o=bpy.context.object;o.data.materials.append(x);o.location=(-3.0,1.6,2.5);bpy.ops.object.shade_smooth();do=laca((.85,.55,.15),.2);do.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    for z in(1.35,3.65):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.32,segments=40,ring_count=20);o=bpy.context.object;o.data.materials.append(do);o.location=(-3.0,1.6,z);o.scale=(1,1,.7);bpy.ops.object.shade_smooth()
    def u(t):
        fa.outputs[0].default_value=-t*.35;j=.03*math.sin(t*46)*(.35+.65*ss(t,2,6));pa.location=(j,.18,.66);pa.rotation_euler=(0,.05*math.sin(t*39)*ss(t,1,5),0);k=ss(t,3.0,8.5);ba.location=(mix(2.9,2.15,k),-.1,.05*abs(math.sin(t*3)));ba.rotation_euler=(0,-.10*k,0);te.location=(mix(1.75,1.02,k),-.62,mix(1.30,1.50,k)+.04*math.sin(t*2.6));te.rotation_euler=(0,.22+.08*math.sin(t*2.1),0);ay.rotation_euler=(0,.20+.03*math.sin(t*3),0)
    CADA.append(u);farol((.6,.4,4.2),1.1,260);area((-4,-6,4),(0,0,1.3),(.55,.72,1),170,3);area((4,-5,5),(0,0,1.3),(1,.75,.5),150,3);camara(lambda t:(lambda k:((mix(-2.6,1.0,k),mix(-7.6,-5.2,k),mix(2.4,2.1,k)),(mix(-.4,.35,k),.2,mix(1.65,1.62,k)),36))(ss(t,0,11)),3.5)
def p_velasco():
    '''tres vídeos con la misma pregunta'''
    sc=plato((.035,.055,.11),(.05,.06,.085),.22,1200,360,950,esc=1.15,pared=28);sc.view_settings.exposure=.15
    for i,(h,c,t0,ce) in enumerate(((4.4,AMA,.4,133),(2.04,(.90,.28,.03),3.6,52),(1.53,(.70,.08,.04),6.6,318))):
        x=(i-1)*2.5;o=caja((x,0,h/2),(1.6,1.6,h),laca(c,.25),.07);e=pantalla((x,0,h+.62),1.75,S+'/atlas.jpg',ce,f=1.5,g=.06)
        def u(t,o=o,e=e,h=h,t0=t0):k=max(.004,rebote(t,t0,.9));o.scale=(1,1,k);o.location.z=h/2*k;e.location.z=h*k+.62;e.scale=(max(.001,min(1,k*1.3)),)*3
        CADA.append(u)
    camara(lambda t:((mix(-3.4,3.0,t/12),mix(-11.8,-11.0,t/12),mix(2.2,3.4,t/12)),(0,0,2.45),33),4)
def p_tres():
    """tres vídeos del mismo canal: la altura es el número de visitas"""
    sc=plato((.03,.05,.10),(.05,.06,.085),.22,1300,400,1000,esc=1.3,pared=30);sc.view_settings.exposure=.15
    for i,(h,c) in enumerate(((7.04,laca(AMA,.25)),(.67,laca((.04,.32,.85),.25)),(.078,laca((.70,.05,.03),.25)))):
        x=i*2.7;caja((x,0,h/2),(1.9,1.4,h),c,min(.06,h*.3));e=pantalla((x,0,h+.72),2.2,f'{S}/c{i+1}.jpg',f=1.35,g=.07)
    camara(lambda t:(lambda k,z:((mix(6.4,2.0,k),mix(-6.2,-15.5,k)+.12*z,mix(1.3,4.6,k)),(mix(4.4,2.3,k),0,mix(.95,4.5,k)),mix(34,32,k)))(ss(t,2.6,5.6),max(0,t-5.6)),4)
def p_miniA():
    """miniatura: el muñeco sin cara delante de la pantalla con su vídeo"""
    sc=plato((.05,.03,.10),(.06,.05,.09),.24,1300,420,1200,halo=(.42,.05,.34));sc.view_settings.exposure=.05
    pantalla((1.15,1.5,1.52),3.9,S+'/mini_cama.jpg',f=2.0,rz=0);ro=laca((.85,.02,.02),.2);bl=brilla((1,1,1),1.6);d=torno('boton',[(.001,.05),(.40,.05),(.44,.02),(.44,-.04),(.001,-.04)],ro,64);d.location=(1.15,1.28,1.30);d.rotation_euler=(math.pi/2,0,0);malla('tri',[(1.0,1.2,1.12),(1.0,1.2,1.48),(1.36,1.2,1.30)],[(0,2,1)],bl)
    muneco((-1.62,-.7,0),AMA,1.95);texto('?',(-1.50,-1.22,1.36),.92,laca((.02,.02,.03),.3),rz=12,gr=.03);area((-4,-5,3),(-1.6,-.7,1.3),(1,.9,.75),320,2)
    camara(lambda t:((-.15,-7.4,1.75),(-.05,.4,1.62),38),6)
def p_miniB():
    """miniatura: columnas que crecen con el muñeco sin cara arriba"""
    sc=plato((.03,.05,.12),(.05,.06,.09),.24,1300,420,1200,halo=(.05,.20,.85));sc.view_settings.exposure=.05;g=laca((.55,.60,.70),.3);r=laca((.85,.03,.02),.22)
    for i,h in enumerate((.12,.22,.42,.85,2.15)):caja((-2.5+i*1.12,0,h/2),(.92,.92,h),r if i==4 else g,.05)
    muneco((1.98,0,2.15),AMA,1.35);texto('?',(1.88,-.40,3.05),.66,laca((.02,.02,.03),.3),rz=-14,gr=.03);muneco((-2.5,0,.12),(.42,.44,.50),.75);area((-3,-6,5),(1.9,0,2.6),(1,.9,.75),380,2)
    camara(lambda t:((-.6,-9.2,1.7),(-.15,0,1.95),38),6)
def p_guru():
    """miniatura: el muñeco sin cara de gurú (gafas de sol y cadena de oro) junto a un portátil; la pantalla se rellena después"""
    from bpy_extras.object_utils import world_to_camera_view as wc
    sc=plato((.03,.02,.05),(.05,.04,.07),.24,700,300,900,halo=(.16,.05,.02));sc.view_settings.exposure=.05;q=random.Random(7)
    for o in bpy.data.objects:
        if o.type=='MESH':o.location.z-=1.5
    ma=rugoso('estante',(.05,.025,.015),(.12,.06,.03),2,.6,.3)
    for z in(.4,1.9,3.4):caja((0,6,z),(16,.7,.14),ma,.02)
    for i in range(60):
        z=(.47,1.97)[i%2];h=q.uniform(.6,1.15);caja((-7.6+i*.26,5.9,z+h/2),(.2,.5,h),laca(q.choice(((.35,.10,.04),(.10,.05,.20),(.30,.18,.05),(.05,.08,.16),(.20,.04,.06))),.5),.02)
    punto((-4.5,4.6,3.0),(1,.42,.12),420,.3);punto((4.6,4.4,2.6),(1,.40,.12),420,.3);punto((.5,4.6,.9),(.55,.2,1),300,.3)
    e=3.45;X=-2.28;Z=-.42;Y=-.5;AV=(1.0,.50,.012);m=muneco((X,Y,Z),AV,e);NE=laca((.004,.004,.006),.04);am=laca(AV,.28);oro=laca((1,.55,.09),.16);oro.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    H=(X,Y,Z+.84*e);R=.235*e
    for s in(-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=64,ring_count=32,location=(H[0]+s*.355+.06,H[1]-R*.86,H[2]+.02));o=bpy.context.object;o.scale=(.325,.13,.235);o.rotation_euler=(0,s*.06,s*.36);o.data.materials.append(NE);bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_torus_add(location=(H[0]+s*.355+.06,H[1]-R*.88,H[2]+.02),major_radius=1,minor_radius=.075,major_segments=64);o=bpy.context.object;o.scale=(.325,.235,.45);o.rotation_euler=(math.pi/2,s*.06,s*.36);o.data.materials.append(oro);bpy.ops.object.shade_smooth()
        # brazos detrás de la cabeza
        c=bpy.data.curves.new('br','CURVE');c.dimensions='3D';c.bevel_depth=.235;c.bevel_resolution=10;c.use_fill_caps=True;b=c.splines.new('BEZIER');b.bezier_points.add(2)
        for k,(x_,y_,z_,f) in enumerate(((s*.40,.10,1.62,.9),(s*1.46,-.02,2.18,1.05),(s*.52,.62,2.86,.8))):
            w=b.bezier_points[k];w.co=(X+x_,Y+y_,Z+z_);w.handle_left_type=w.handle_right_type='AUTO';w.radius=f
        o=bpy.data.objects.new('br',c);bpy.context.scene.collection.objects.link(o);c.materials.append(am)
    caja((H[0]+.06,H[1]-R*1.03,H[2]+.07),(.16,.06,.06),oro,.02)
    n_=30
    for i in range(n_):
        an=2*math.pi*i/n_;fr=(1-math.sin(an))/2;r=mix(.165,.238,fr)*e;P_=Vector((X+r*math.cos(an)*1.02,Y+r*math.sin(an)*1.04,Z+mix(.635,.475,fr**1.3)*e));an2=an+.02;fr2=(1-math.sin(an2))/2;r2=mix(.165,.238,fr2)*e;Q=Vector((X+r2*math.cos(an2)*1.02,Y+r2*math.sin(an2)*1.04,Z+mix(.635,.475,fr2**1.3)*e))
        bpy.ops.mesh.primitive_torus_add(location=P_,major_radius=.108,minor_radius=.042,major_segments=32,minor_segments=14);o=bpy.context.object;o.data.materials.append(oro);bpy.ops.object.shade_smooth();o.rotation_mode='QUATERNION';o.rotation_quaternion=(Q-P_).to_track_quat('X','Z')@Matrix.Rotation(math.pi/2*(i%2)+.5,3,'X').to_quaternion();o.scale=(1.35,1,1)
    gr=laca((.20,.20,.24),.3);gr.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8;w,h=4.26,2.48;cx,cz=1.58,1.02
    caja((cx,.42,cz),(w+.20,.09,h+.20),laca((.01,.01,.012),.2),.07,6);caja((cx,.37,cz),(w,.02,h),brilla((1,1,1),.9),0)
    caja((cx,-.55,cz-h/2-.20),(w+.5,1.9,.13),gr,.05,5)
    for f in range(4):
        for k in range(14):caja((cx-1.86+k*.286,.10-f*.24,cz-h/2-.125),(.24,.19,.03),laca((.02,.02,.03),.4),.02,2)
    area((-6,-1.5,3.5),(X,0,2),(1,.40,.12),420,2);area((.6,1.8,4.2),(X,0,2),(.75,.35,1),900,2);area((-3,-7,4.5),(X,0,2),(1,.97,.95),300,3)
    camara(lambda t:((0,-8,1.5),(0,.0,1.5),38,0,(0,-1.1,1.5)),2.2);[f(0) for f in CADA];bpy.context.view_layer.update()
    print('PANT',[(round(v.x*1280,1),round((1-v.y)*720,1)) for v in (wc(sc,sc.camera,Vector((cx+a*w/2,.36,cz+b*h/2))) for a,b in((-1,1),(1,-1)))],flush=True)
def p_seis():
    """miniatura: «6 PASOS» en 3D junto al portátil; la pantalla se rellena después"""
    from bpy_extras.object_utils import world_to_camera_view as wc
    sc=plato((.03,.02,.05),(.05,.04,.07),.24,700,300,900,halo=(.16,.05,.02));sc.view_settings.exposure=.05;q=random.Random(7)
    for o in bpy.data.objects:
        if o.type=='MESH':o.location.z-=1.5
    ma=rugoso('estante',(.05,.025,.015),(.12,.06,.03),2,.6,.3)
    for z in(.4,1.9,3.4):caja((0,6,z),(16,.7,.14),ma,.02)
    for i in range(60):
        z=(.47,1.97)[i%2];h=q.uniform(.6,1.15);caja((-7.6+i*.26,5.9,z+h/2),(.2,.5,h),laca(q.choice(((.35,.10,.04),(.10,.05,.20),(.30,.18,.05),(.05,.08,.16),(.20,.04,.06))),.5),.02)
    punto((-4.5,4.6,3.0),(1,.42,.12),420,.3);punto((4.6,4.4,2.6),(1,.40,.12),420,.3);punto((.5,4.6,.9),(.55,.2,1),300,.3)
    X=-2.22;AV=laca((1.0,.47,.005),.34);bl=laca((.92,.92,.92),.25);bl.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,1,1,1);bl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.22
    fu=bpy.data.fonts.load(S+'/poppins900.ttf')
    # cada texto se escala a su hueco: centro x, base z, ancho o alto
    for s,cx_,y_,z_,an_,al_,ma_,gr in(('6',-2.18,-.35,.80,0,2.62,AV,.20),('PASOS',-2.03,-.75,-.03,2.42,0,bl,.10)):
        o=texto(s,(0,y_,0),1,ma_,gr=gr,rz=0);o.data.font=fu;o.data.bevel_depth=.012;o.data.offset=-.006;o.data.space_character=1.05;o.data.bevel_resolution=4;o.data.resolution_u=24;bpy.context.view_layer.update();bb=[Vector(b) for b in o.bound_box];w0=max(b.x for b in bb)-min(b.x for b in bb);h0=max(b.y for b in bb)-min(b.y for b in bb);f=an_/w0 if an_ else al_/h0;o.scale=(f,f,1);o.rotation_euler=(math.radians(90),0,math.radians(5));mx_=(max(b.x for b in bb)+min(b.x for b in bb))/2;o.location=(cx_-mx_*f,y_,z_-min(b.y for b in bb)*f)
    gr=laca((.20,.20,.24),.3);gr.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8;w,h=4.26,2.48;cx,cz=1.58,1.02
    caja((cx,.42,cz),(w+.20,.09,h+.20),laca((.01,.01,.012),.2),.07,6);caja((cx,.37,cz),(w,.02,h),brilla((1,1,1),.9),0)
    caja((cx,-.55,cz-h/2-.20),(w+.5,1.9,.13),gr,.05,5)
    for f in range(4):
        for k in range(14):caja((cx-1.86+k*.286,.10-f*.24,cz-h/2-.125),(.24,.19,.03),laca((.02,.02,.03),.4),.02,2)
    area((-6,-1.5,3.5),(X,0,2),(1,.40,.12),420,2);area((.6,1.8,4.2),(X,0,2),(.75,.35,1),900,2);area((-3,-7,4.5),(X,0,2),(1,.97,.95),300,3)
    camara(lambda t:((0,-8,1.5),(0,.0,1.5),38,0,(0,-1.1,1.5)),2.2);[f(0) for f in CADA];bpy.context.view_layer.update()
    print('PANT',[(round(v.x*1280,1),round((1-v.y)*720,1)) for v in (wc(sc,sc.camera,Vector((cx+a*w/2,.36,cz+b*h/2))) for a,b in((-1,1),(1,-1)))],flush=True)
def guru_en(T,esc):
    """el gurú sin cara, colocado con los pies en T y a escala esc"""
    antes=set(bpy.data.objects)
    e=3.45;X=-2.28;Z=-.42;Y=-.5;AV=(1.0,.50,.012);m=muneco((X,Y,Z),AV,e);NE=laca((.004,.004,.006),.04);am=laca(AV,.28);oro=laca((1,.55,.09),.16);oro.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1
    H=(X,Y,Z+.84*e);R=.235*e
    for s in(-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=64,ring_count=32,location=(H[0]+s*.355+.06,H[1]-R*.86,H[2]+.02));o=bpy.context.object;o.scale=(.325,.13,.235);o.rotation_euler=(0,s*.06,s*.36);o.data.materials.append(NE);bpy.ops.object.shade_smooth()
        bpy.ops.mesh.primitive_torus_add(location=(H[0]+s*.355+.06,H[1]-R*.88,H[2]+.02),major_radius=1,minor_radius=.075,major_segments=64);o=bpy.context.object;o.scale=(.325,.235,.45);o.rotation_euler=(math.pi/2,s*.06,s*.36);o.data.materials.append(oro);bpy.ops.object.shade_smooth()
        # brazos detrás de la cabeza
        c=bpy.data.curves.new('br','CURVE');c.dimensions='3D';c.bevel_depth=.235;c.bevel_resolution=10;c.use_fill_caps=True;b=c.splines.new('BEZIER');b.bezier_points.add(2)
        for k,(x_,y_,z_,f) in enumerate(((s*.40,.10,1.62,.9),(s*1.46,-.02,2.18,1.05),(s*.52,.62,2.86,.8))):
            w=b.bezier_points[k];w.co=(X+x_,Y+y_,Z+z_);w.handle_left_type=w.handle_right_type='AUTO';w.radius=f
        o=bpy.data.objects.new('br',c);bpy.context.scene.collection.objects.link(o);c.materials.append(am)
    caja((H[0]+.06,H[1]-R*1.03,H[2]+.07),(.16,.06,.06),oro,.02)
    n_=30
    for i in range(n_):
        an=2*math.pi*i/n_;fr=(1-math.sin(an))/2;r=mix(.165,.238,fr)*e;P_=Vector((X+r*math.cos(an)*1.02,Y+r*math.sin(an)*1.04,Z+mix(.635,.475,fr**1.3)*e));an2=an+.02;fr2=(1-math.sin(an2))/2;r2=mix(.165,.238,fr2)*e;Q=Vector((X+r2*math.cos(an2)*1.02,Y+r2*math.sin(an2)*1.04,Z+mix(.635,.475,fr2**1.3)*e))
        bpy.ops.mesh.primitive_torus_add(location=P_,major_radius=.108,minor_radius=.042,major_segments=32,minor_segments=14);o=bpy.context.object;o.data.materials.append(oro);bpy.ops.object.shade_smooth();o.rotation_mode='QUATERNION';o.rotation_quaternion=(Q-P_).to_track_quat('X','Z')@Matrix.Rotation(math.pi/2*(i%2)+.5,3,'X').to_quaternion();o.scale=(1.35,1,1)
    em=bpy.data.objects.new('guru',None);bpy.context.scene.collection.objects.link(em);em.scale=(esc,)*3;em.location=Vector(T)-Vector((X,Y,Z))*esc
    for o in set(bpy.data.objects)-antes-{em}:o.parent=em
def tubo(ps,mat,r):
    """tubo suave por varios puntos (x,y,z,grosor)"""
    c=bpy.data.curves.new('tb','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=10;c.resolution_u=24;c.use_fill_caps=True;b=c.splines.new('BEZIER');b.bezier_points.add(len(ps)-1)
    for w,(x,y,z,f) in zip(b.bezier_points,ps):w.co=(x,y,z);w.handle_left_type=w.handle_right_type='AUTO';w.radius=f
    c.materials.append(mat);o=bpy.data.objects.new('tb',c);bpy.context.scene.collection.objects.link(o);return o
def bola(p,e,mat):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=48,ring_count=24,location=p);o=bpy.context.object;o.scale=e if isinstance(e,tuple) else (e,)*3;o.data.materials.append(mat);bpy.ops.object.shade_smooth();return o
def gurutele(T,esc=1,rz=0):
    """personaje del canal: gurú que medita flotando, con una tele antigua por cabeza"""
    antes=set(bpy.data.objects);am=laca((1,.48,.008),.24);tu=laca((.90,.045,.008),.42);piel=laca((1,.48,.008),.30);NE=laca((.004,.008,.022),.16);oro=laca((1,.55,.09),.18);oro.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=1;luz=brilla((.03,.95,.10),1.15)
    torno('torso',[(.001,.05),(.70,.06),(.86,.22),(.84,.50),(.70,1.0),(.58,1.45),(.44,1.74),(.25,1.88),(.001,1.9)],tu,64)
    for s in(-1,1):
        tubo([(s*.42,.05,.36,1.05),(s*1.42,-.42,.34,1.0),(s*.55,-1.02,.26,.82),(-s*.28,-.98,.30,.62)],tu,.35);bola((-s*.52,-1.0,.36),(.27,.20,.17),piel)
        tubo([(s*.42,0,1.55,1.0),(s*1.08,-.06,1.12,.92),(s*1.30,-.66,.83,.85)],tu,.25);bola((s*.44,0,1.53),.262,tu);bola((s*1.33,-.83,.83),(.19,.20,.16),piel)
        bpy.ops.mesh.primitive_torus_add(location=(s*1.36,-1.02,.98),rotation=(math.radians(70),0,s*.35),major_radius=.13,minor_radius=.055,major_segments=40,minor_segments=16);bpy.context.object.data.materials.append(piel);bpy.ops.object.shade_smooth()
        for k in(0,1,2):tubo([(s*(1.42+k*.09),-.88,.90,1),(s*(1.47+k*.11),-1.02,1.06,.95),(s*(1.50+k*.13),-1.04,1.24-k*.04,.9)],piel,.062);bola((s*(1.50+k*.13),-1.04,1.24-k*.04),.056,piel)
    # collar de cuentas
    for k in range(30):
        a=2*math.pi*k/30;f=(1-math.sin(a))/2;r=mix(.42,.74,f);bola((r*math.cos(a),r*math.sin(a)*1.02-.02,mix(1.80,1.16,f**1.35)),.092,oro)
    bola((0,-.86,1.02),.15,oro)
    # tele
    z=2.80;caja((0,-.05,z),(2.55,1.35,1.86),am,.34,10);
    # marco dorado y cristal abombado con esquinas redondas
    def sq(a,w,h,e=.34):c_,s_=math.cos(a),math.sin(a);return w*math.copysign(abs(c_)**e,c_),h*math.copysign(abs(s_)**e,s_)
    def lamina(w,h,y0,ab,mat,nr=14,na=96):
        v=[(-.24,y0-ab,z)];f=[]
        for i in range(1,nr+1):
            for k in range(na):x_,z_=sq(2*math.pi*k/na,w*i/nr,h*i/nr);v.append((-.24+x_,y0-ab*(1-(i/nr)**2.4),z+z_))
        for k in range(na):v.append((v[1+(nr-1)*na+k][0],y0+.12,v[1+(nr-1)*na+k][2]))
        f=[(0,1+k,1+(k+1)%na) for k in range(na)];g=[(1+(i-1)*na+k,1+i*na+k,1+i*na+(k+1)%na,1+(i-1)*na+(k+1)%na) for i in range(1,nr+1) for k in range(na)]
        malla('lam',v,[(a,b,c,c) for a,b,c in f][:0]+g,mat,suave=True);malla('lamc',v[:1+na],f,mat,suave=True)
    lamina(.93,.76,-.735,.0,oro);lamina(.86,.69,-.765,.09,NE);bola((0,-.02,1.90),(.40,.36,.13),NE)
    for dz in(.42,-.02):
        bpy.ops.mesh.primitive_cylinder_add(radius=.135,depth=.16,vertices=48,location=(.93,-.76,z+dz),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.materials.append(oro);b=o.modifiers.new('b','BEVEL');b.width=.03;b.segments=4;bpy.ops.object.shade_smooth();caja((.93,-.85,z+dz+.05),(.03,.03,.13),NE,.01)
    for k in range(4):caja((.93,-.735,z-.34-k*.085),(.24,.03,.032),NE,.012)
    for s in(-1,1):tubo([(s*.10,.05,z+.88,1),(s*.36,.05,z+1.22,.9),(s*.62,.05,z+1.56,.8)],oro,.036);bola((s*.64,.05,z+1.59),.095,laca((.95,.10,.02),.25))
    bola((0,.05,z+.90),(.30,.26,.13),NE)
    # la flecha que sube en la pantalla
    P=[(-.84,-.36),(-.50,-.02),(-.26,-.22),(.10,.24)];y=-.90;c=bpy.data.curves.new('fl','CURVE');c.dimensions='3D';c.bevel_depth=.066;c.bevel_resolution=8;c.use_fill_caps=True;b=c.splines.new('POLY');b.points.add(3)
    for w,(x_,z_) in zip(b.points,P):w.co=(x_,y,z+z_,1)
    c.materials.append(luz);o=bpy.data.objects.new('fl',c);bpy.context.scene.collection.objects.link(o)
    for x_,z_ in P[:3]:bola((x_,y,z+z_),.066,luz)
    d=Vector((.36,.46)).normalized();q=Vector((-d.y,d.x));c0=Vector(P[-1]);pts=[c0+d*.27,c0+q*.20-d*.03,c0-q*.20-d*.03];malla("punta",[(v.x,y-.05,z+v.y) for v in pts],[(0,1,2)],luz)
    em=bpy.data.objects.new('gt',None);bpy.context.scene.collection.objects.link(em);em.scale=(esc,)*3;em.location=T;em.rotation_euler=(0,0,rz)
    for o in set(bpy.data.objects)-antes-{em}:o.parent=em
def p_perso():
    """prueba del personaje entero"""
    sc=plato((.02,.04,.10),(.03,.05,.10),.20,900,380,1100,halo=(.03,.20,.95));sc.view_settings.exposure=.05
    gurutele((0,0,.75));area((-4,-1.0,4),(0,0,2.5),(.25,.5,1),420,2);area((3.2,2,5),(0,0,2.5),(.35,.6,1),800,2);area((-1.6,-7,5),(0,0,2.5),(1,.97,.95),300,3)
    camara(lambda t:((0,-11,2.9),(0,0,2.75),66,0,(0,-.9,2.8)),16)
def p_logo():
    """foto de perfil cuadrada"""
    sc=plato((.02,.04,.10),(.03,.05,.10),.20,900,380,1100,halo=(.03,.20,.95));sc.render.resolution_y=sc.render.resolution_x;sc.view_settings.exposure=.05
    for o in bpy.data.objects:
        if o.type=='MESH':o.location.z-=2
    gurutele((0,0,0));area((-4,-1.0,3.6),(0,0,2.2),(.25,.5,1),420,2);area((3.2,2,4.6),(0,0,2.2),(.35,.6,1),900,2);area((-2.6,-7,6.5),(0,0,2.2),(1,.97,.95),330,2.4)
    camara(lambda t:((0,-11,2.66),(0,0,2.66),97,0,(0,-.9,2.4)),16)
def p_banner():
    """cabecera 16:9; lo importante va en la franja central"""
    sc=plato((.02,.04,.10),(.03,.05,.10),.20,900,380,1100,halo=(.03,.18,.85));sc.view_settings.exposure=.05
    gurutele((-1.68,-.2,1.05),.42,.10);CO=[(1,.50,.012),(.02,.62,.16),(.85,.03,.02),(.02,.30,.95),(.42,.08,.90),(1,.22,.01)]
    # aro de luz bajo el gurú: está flotando
    for r_,f in((.78,1.6),(1.05,.5)):
        bpy.ops.mesh.primitive_torus_add(location=(-1.68,-.2,.32),major_radius=r_,minor_radius=.016,major_segments=96);bpy.context.object.data.materials.append(brilla((.10,.55,1),f*2))
    punto((-1.68,-.2,.55),(.15,.5,1),50,.3)
    # la calle de teles: el público, sin cara también
    q=random.Random(5);gr=laca((.05,.09,.20),.3)
    for i in range(16):
        x=-5.4+(i%6)*.72+(i//6)*.3;y=2.2+(i//6)*1.1;h=q.uniform(.42,.58);caja((x,y,.31+h/2),(.62,.5,h),gr,.09,5);caja((x-.05,y-.26,.33+h/2),(.42,.04,h*.62),brilla(q.choice([(.05,.35,1),(.10,.75,1),(.03,.18,.8)]),q.uniform(.5,1.1)),.03,3)
    for i,c in enumerate(CO):h=.40+i*.36;caja((2.72+i*.32,.9,.3+h/2),(.29,.8,h),laca(c,.22),.03,5)
    area((-5,-1.5,3.5),(-1.7,0,1.9),(.25,.5,1),300,2);area((-.2,1.8,4.0),(-1.7,0,1.9),(.35,.6,1),500,2);area((-3,-7,4.5),(0,0,2),(1,.97,.95),380,3)
    for o in bpy.data.objects:
        if o.type=='MESH' and o.name.startswith('suelo'):o.location.z+=.30
    camara(lambda t:((0,-9.4,2.02),(0,.0,2.02),38,0,(0,-.4,2)),12)
def p_portatil():
    """miniatura: solo el portátil sobre fondo azul; las letras y la pantalla se ponen después"""
    from bpy_extras.object_utils import world_to_camera_view as wc
    sc=plato((.02,.04,.10),(.03,.05,.10),.20,900,380,1100,halo=(.03,.16,.75));sc.view_settings.exposure=.05;X=-2.2
    for o in bpy.data.objects:
        if o.type=='MESH':o.location.z-=1.5
    gr=laca((.20,.20,.24),.3);gr.node_tree.nodes['Principled BSDF'].inputs['Metallic'].default_value=.8;w,h=4.26,2.48;cx,cz=1.58,1.02
    caja((cx,.42,cz),(w+.20,.09,h+.20),laca((.01,.01,.012),.2),.07,6);caja((cx,.37,cz),(w,.02,h),brilla((1,1,1),.9),0)
    caja((cx,-.55,cz-h/2-.20),(w+.5,1.9,.13),gr,.05,5)
    for f in range(4):
        for k in range(14):caja((cx-1.86+k*.286,.10-f*.24,cz-h/2-.125),(.24,.19,.03),laca((.02,.02,.03),.4),.02,2)
    area((-6,-1.5,3.5),(X,0,2),(.35,.6,1),420,2);area((.6,1.8,4.2),(X,0,2),(.75,.35,1),900,2);area((-3,-7,4.5),(X,0,2),(1,.97,.95),300,3)
    camara(lambda t:((0,-8,1.5),(0,.0,1.5),38,0,(0,-1.1,1.5)),2.2);[f(0) for f in CADA];bpy.context.view_layer.update()
    print('PANT',[(round(v.x*1280,1),round((1-v.y)*720,1)) for v in (wc(sc,sc.camera,Vector((cx+a*w/2,.36,cz+b*h/2))) for a,b in((-1,1),(1,-1)))],flush=True)
def p_escalera():
    """miniatura: seis escalones numerados que suben hasta una pantalla; las letras se ponen después"""
    from bpy_extras.object_utils import world_to_camera_view as wc
    sc=plato((.02,.04,.10),(.03,.05,.10),.20,900,380,1100,halo=(.03,.16,.75));sc.view_settings.exposure=.05;bl=laca((.95,.95,.95),.3);bl.node_tree.nodes['Principled BSDF'].inputs['Emission Color'].default_value=(1,1,1,1);bl.node_tree.nodes['Principled BSDF'].inputs['Emission Strength'].default_value=.5
    CO=[(1,.50,.012),(.02,.62,.16),(.85,.03,.02),(.02,.30,.95),(.42,.08,.90),(1,.22,.01)];an=1.36
    for i,c in enumerate(CO):
        h=.86+i*.30;x=(i-2.5)*an;caja((x,.5,h/2-.6),(an-.05,2.2,h+1.2),laca(c,.22),.07,6);texto(str(i+1),(x,-.63,h-.72),.92,bl,gr=.03)
    x=2.5*an-.66;z0=.86+5*.30;w,h=3.02,1.72;cz=z0+.16+h/2;caja((x,.5,cz),(w+.16,.10,h+.16),laca((.01,.01,.012),.2),.06,6);caja((x,.44,cz),(w,.02,h),brilla((1,1,1),.9),0);caja((x+.3,.5,z0+.05),(.5,.3,.12),laca(NEG),.03)
    area((-5,-6,5),(1,0,1.5),(1,.95,.9),520,3);area((5,2.5,5),(1.5,.5,2),(.45,.6,1),700,2)
    camara(lambda t:((0,-9.4,2.02),(0,.0,2.02),38,0,(0,-.5,2.0)),7);[f(0) for f in CADA];bpy.context.view_layer.update()
    print('PANT',[(round(v.x*1280,1),round((1-v.y)*720,1)) for v in (wc(sc,sc.camera,Vector((x+a*w/2,.43,cz+b*h/2))) for a,b in((-1,1),(1,-1)))],flush=True)
P.update({k[2:]:v for k,v in list(globals().items()) if k.startswith('p_')})
if __name__=='__main__':
    import time;t=time.time();P[ID]();sc=bpy.context.scene;sc.cycles.diffuse_bounces=2;sc.render.threads_mode='FIXED';sc.render.threads=int(os.environ.get('HILOS',4));d=f'{OUT}/{ID}';os.makedirs(d,exist_ok=True);print('PREP',round(time.time()-t,1),flush=True);M=math.ceil(float(os.environ.get('DUR',5))*FPS)
    a,b=(map(int,os.environ['TROZO'].split('/')) if 'TROZO' in os.environ else (0,1))
    ks=[int(k) for k in KS.strip(',').split(',')] if ',' in KS else list(range(0,M+int(KS),int(KS)));ks=[k for k in ks if k>=float(os.environ.get('INI',0))*FPS][a::b]
    for k in ks:
        p=f'{d}/{k:05d}.jpg'
        if os.path.exists(p):continue
        t=time.time();sc.frame_set(k);[f(k/FPS) for f in CADA];sc.render.filepath=p+'.tmp.jpg';bpy.ops.render.render(write_still=True);os.replace(p+'.tmp.jpg',p);print('OK',ID,k,round(time.time()-t,1),flush=True)
