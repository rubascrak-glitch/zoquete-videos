"""Personaje 3D estilizado con esqueleto (rig), dedos, parpadeo y boca. Mira hacia -Y."""
from lib import *
from mathutils import Matrix, Euler
from skimage.measure import marching_cubes
from scipy.ndimage import gaussian_filter
def sm(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def cut(a,b,k): return -sm(-a,b,k)
def ell(p,c,r): q=(p-np.array(c,np.float32))/np.array(r,np.float32); l=np.linalg.norm(q,axis=-1); g=np.linalg.norm(q/np.array(r,np.float32),axis=-1); return l*(l-1)/np.maximum(g,1e-6)
def sph(p,c,r): return np.linalg.norm(p-np.array(c,np.float32),axis=-1)-r
def cap(p,a,b,r1,r2=None):
    a,b=np.array(a,np.float32),np.array(b,np.float32); r2=r1 if r2 is None else r2; t=np.clip(((p-a)@(b-a))/((b-a)@(b-a)),0,1); return np.linalg.norm(p-a-t[...,None]*(b-a),axis=-1)-(r1+(r2-r1)*t)
def sdf(fn,lo,hi,h):
    ax=[np.arange(l,u+h,h,dtype=np.float32) for l,u in zip(lo,hi)]; v,f,_,_=marching_cubes(fn(np.stack(np.meshgrid(*ax,indexing='ij'),-1)),0,spacing=(h,)*3); return v+np.array(lo),f[:,::-1]
ss=lambda a,b,x: (lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
HK=1.12; HO=np.array((0,-.004,1.462+.175*1.12))
def hw(p): return np.asarray(p,float)*HK+HO                      # cabeza local -> mundo
EY=np.array((.0680,-.1225,.0100)); ER_=np.array((.0590,.0480,.0730))
def zlip(x): return -.0960+.0330*(np.abs(x)/.088)**2
def cabeza0(p):                                                 # volumen exterior sin boca
    p=p.copy(); p[...,0]=np.abs(p[...,0])
    d=ell(p,(0,.006,.028),(.184,.168,.165)); d=sm(d,ell(p,(.078,-.040,-.082),(.098,.108,.080)),.07); d=sm(d,ell(p,(0,-.045,-.105),(.115,.105,.070)),.06)
    d=sm(d,ell(p,(0,-.176,-.024),(.0125,.0150,.0095)),.010)
    e=ell(p,(.190,.020,-.022),(.026,.044,.054)); e=cut(e,ell(p,(.207,.006,-.020),(.016,.026,.036)),.010); e=sm(e,cap(p,(.198,-.004,-.036),(.194,.004,-.018),.007),.008); return sm(d,e,.014)
def cabeza(p):
    d=cabeza0(p); q=p.copy(); q[...,0]=np.abs(q[...,0]); X,Y_,Z_=q[...,0],q[...,1],q[...,2]
    d=cut(d,ell(q,EY,ER_*1.012),.006); sl=np.maximum(np.maximum(np.abs(Z_-zlip(X))-.0021,X-.088),Y_+.06); cav=np.maximum(ell(q,(0,-.070,-.100),(.088,.078,.040)),d+.010); return np.maximum(d,-np.minimum(sl,cav))
# ---- esqueleto (metros, pose A)
def bones():
    B={'cadera':((0,.01,.90),(0,.01,1.00),None),'columna':((0,.01,1.00),(0,.012,1.16),'cadera'),'pecho':((0,.012,1.16),(0,.015,1.36),'columna'),'cuello':((0,.022,1.36),(0,.015,1.455),'pecho'),'cabeza':((0,.015,1.455),(0,.015,1.74),'cuello')}
    for s,n in((1,'L'),(-1,'R')):
        sh,el,wr=np.array((s*.160,.022,1.335)),np.array((s*.292,.032,1.105)),np.array((s*.392,-.004,.885)); u=(wr-el)/np.linalg.norm(wr-el); w=np.array((0,-1.,0)); w-=u*(w@u); w/=np.linalg.norm(w); nn=np.cross(u,w)*s
        B['clav'+n]=((s*.03,.02,1.345),tuple(sh),'pecho'); B['brazo'+n]=(tuple(sh),tuple(el),'clav'+n); B['antebrazo'+n]=(tuple(el),tuple(wr),'brazo'+n); B['mano'+n]=(tuple(wr),tuple(wr+u*.085),'antebrazo'+n)
        for i,(ww,L1,L2) in enumerate(((.030,.040,.036),(.010,.045,.040),(-.010,.041,.037),(-.028,.032,.029))):
            a=wr+u*(.088-.004*abs(i-1))+w*ww; b=a+u*L1+nn*.004; c=b+u*L2+nn*.010; B[f'dedo{i}a{n}']=(tuple(a),tuple(b),'mano'+n); B[f'dedo{i}b{n}']=(tuple(b),tuple(c),f'dedo{i}a{n}')
        a=wr+u*.028+w*.026+nn*.008; b=a+u*.036+w*.022+nn*.006; c=b+u*.032+w*.008; B['pulgara'+n]=(tuple(a),tuple(b),'mano'+n); B['pulgarb'+n]=(tuple(b),tuple(c),'pulgara'+n)
        B['muslo'+n]=((s*.085,.01,.88),(s*.108,.002,.49),'cadera'); B['espinilla'+n]=((s*.108,.002,.49),(s*.125,.030,.095),'muslo'+n); B['pie'+n]=((s*.125,.030,.095),(s*.135,-.12,.03),'espinilla'+n)
    return B
BN=bones(); RAD={'cadera':.13,'columna':.13,'pecho':.13,'cuello':.05,'cabeza':.09,'brazo':.05,'antebrazo':.04,'clav':.05,'muslo':.07,'espinilla':.05,'pie':.03,'mano':.02}
def skin_to(o,arm,names,V,pw=5):
    D=np.stack([np.maximum(cap(V.astype(np.float32),BN[n][0],BN[n][1],0)-next((r for k,r in RAD.items() if n.startswith(k)),.008)*.55,.004) for n in names],1); W=D**-pw; W/=W.sum(1,keepdims=True)
    W[W<.02]=0; W/=W.sum(1,keepdims=True)
    for j,n in enumerate(names):
        g=o.vertex_groups.new(name=n); q=np.round(W[:,j]*50).astype(int)
        for k in np.unique(q[q>0]): g.add(np.where(q==k)[0].tolist(),float(k/50),'REPLACE')
    m=o.modifiers.new('rig','ARMATURE'); m.object=arm; o.parent=arm; return o
def attr(o,name,c):
    a=o.data.color_attributes.new(name,'FLOAT_COLOR','POINT'); q=np.ones((len(c),4),np.float32); q[:,:3]=c; a.data.foreach_set('color',q.ravel())
def nodes(m): N=m.node_tree.nodes; return N,m.node_tree.links,next(n for n in N if n.type=='BSDF_PRINCIPLED')
def bump(m,layers,use=None):
    N,L,b=nodes(m); t=N.new('ShaderNodeTexCoord'); prev=None
    for sc,di,stg,det,typ in layers:
        n=N.new('ShaderNodeTexVoronoi' if typ=='v' else 'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=sc
        if typ!='v': n.inputs['Detail'].default_value=det
        if typ=='d': n.inputs['Distortion'].default_value=1.5
        L.new(t.outputs['Object'],n.inputs['Vector']); u=N.new('ShaderNodeBump'); u.inputs['Distance'].default_value=di; u.inputs['Strength'].default_value=stg; L.new(n.outputs[0],u.inputs['Height'])
        if prev: L.new(prev.outputs[0],u.inputs['Normal'])
        prev=u
    L.new(prev.outputs[0],b.inputs['Normal']); return m
def vcol(m,name='Col'):
    N,L,b=nodes(m); a=N.new('ShaderNodeVertexColor'); a.layer_name=name; L.new(a.outputs[0],b.inputs['Base Color']); return m
def strands(name,S_,r,m,taper=.75,res=1):
    c=bpy.data.curves.new(name,'CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=res; c.materials.append(m)
    for pts in S_:
        s=c.splines.new('POLY'); n=len(pts); s.points.add(n-1); a=np.ones((n,4),np.float32); a[:,:3]=pts; s.points.foreach_set('co',a.ravel()); s.points.foreach_set('radius',(1-taper*np.linspace(0,1,n)**2).astype(np.float32)); s.use_smooth=True
    o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o); return o
def fix(o,arm,bone):
    b=arm.data.bones[bone]; o.parent=arm; o.parent_type='BONE'; o.parent_bone=bone; o.matrix_parent_inverse=(b.matrix_local@Matrix.Translation((0,b.length,0))).inverted(); return o
def character(hoodie=(.88,.50,.006)):
    global DATOS
    ad=bpy.data.armatures.new('Esqueleto'); arm=bpy.data.objects.new('Esqueleto',ad); bpy.context.scene.collection.objects.link(arm); bpy.context.view_layer.objects.active=arm; bpy.ops.object.mode_set(mode='EDIT')
    for n,(a,b,p) in BN.items(): e=ad.edit_bones.new(n); e.head=a; e.tail=b; e.parent=ad.edit_bones[p] if p else None
    bpy.ops.object.mode_set(mode='OBJECT'); arm.hide_render=True
    skin=bump(vcol(mat('Piel',rough=.46,Subsurface_Weight=.30,Subsurface_Scale=.010,Specular_IOR_Level=.45)),[(1500,.0004,.25,2,'n'),(900,.0004,.22,0,'v')]); hair=mat('Pelo',(.013,.008,.006),.34,Specular_IOR_Level=.6)
    yel=bump(mat('Sudadera',hoodie,.88,Sheen_Weight=.4),[(11,.012,.40,3,'d'),(34,.0045,.35,3,'d'),(420,.0016,.55,1,'v'),(1300,.0006,.4,2,'n')]); blk=bump(mat('Pantalon',(.010,.020,.075),.85,Sheen_Weight=.3),[(10,.012,.45,3,'d'),(900,.0008,.5,2,'n')])
    white=mat('Zapatilla',(.78,.78,.76),.42); grey=mat('Suela',(.55,.56,.57),.6); tee=mat('Camiseta',(.75,.75,.74),.9); sil=mat('Plata',(.88,.89,.92),.10,1); teeth=mat('Dientes',(.80,.78,.72),.25,coat=.5); mouth=mat('Boca',(.10,.015,.015),.5)
    # ---- cabeza de la mascota
    rng=np.random.default_rng(1); mixc=lambda b,c,w: b*(1-w[:,None])+np.array(c)*w[:,None]
    v,f=sdf(cabeza,(-.245,-.225,-.225),(.245,.20,.215),.0034); x,y,z=v.T; ax=np.abs(x); g=lambda c,r: np.exp(-(((np.stack([ax,y,z],1)-c)/r)**2).sum(1)); PIEL=(.80,.46,.31)
    base=np.tile(PIEL,(len(v),1)); base=mixc(base,(.82,.24,.17),.50*g((.125,-.10,-.060),(.045,.08,.034))+.40*g((0,-.19,-.022),(.022,.03,.018))+.5*g((.20,.02,-.02),(.03,.05,.05))); base=mixc(base,(.55,.25,.17),.35*g((EY[0],-.13,-.062),(.05,.06,.012)))
    zl=zlip(ax); inn=((y>-.158+.30*np.maximum(ax-.05,0))&(y<.02)&(ax<.093)&(z<zl+.030)&(z>-.170)&(sph(v.astype(np.float32),(0,0,0),0)<.185)); dep=cabeza0(v.astype(np.float32)); inn=dep<-.0045; base=mixc(base,(.13,.010,.012),inn.astype(float)); base=mixc(base,(.50,.17,.14),.55*np.exp(-((z-zl)/.0045)**2)*ss(.098,.085,ax)*(y<-.08)*(~inn))
    H=mesh('Cabeza',hw(v),f,[skin]); attr(H,'Col',base); H.shape_key_add(name='Basis')
    def key(n,dv): k=H.shape_key_add(name=n); k.value=0; k.data.foreach_set('co',hw(v+dv).astype(np.float32).ravel())
    A=.070*np.clip(1-(ax/.0905)**2,0,1)**.55; fr_=ss(.075,-.05,y); low=ss(.0007,-.0007,z-zl); fall=.42+.58*ss(-.185,-.105,z); bj=.020*ss(.175,.05,ax)*ss(-.060,-.135,z); dn=low*fr_*np.maximum(A*fall*ss(-.215,-.17,z),bj*ss(-.215,-.17,z)); u_=(1-low)*fr_*.010*np.clip(1-(ax/.0905)**2,0,1)*np.exp(-((z-zl)/.022)**2)
    key('abrir',np.stack([0*x,.012*dn/.07,u_-dn],1)); m_=np.exp(-((ax/.105)**2+((z-zl)/.045)**2))*(y<-.02); key('o',np.stack([-.45*x*m_,-.014*m_*ss(.08,.02,ax),0*z],1)); key('serio',np.stack([-.18*x*m_,0*y,-.045*(ax/.088)**2*m_*(ax<.12)],1))
    fix(H,arm,'cabeza'); nv,nf=sdf(lambda q: cap(q,(0,.02,1.34),(0,.005,1.52),.060,.064),(-.09,-.09,1.26),(.09,.11,1.60),.006); nk=mesh('Cuello',nv,nf,[skin]); attr(nk,'Col',np.tile(PIEL,(len(nv),1))); fix(nk,arm,'cuello')
    # ojos: brillantes, casi negros con reflejos verde y amarillo
    em=mat('Ojo',rough=.05,coat=1); N,L,b=nodes(em); t=N.new('ShaderNodeTexCoord'); sx=N.new('ShaderNodeSeparateXYZ'); L.new(t.outputs['Object'],sx.inputs[0]); mira=N.new('ShaderNodeCombineXYZ'); mira.name='Mirada'
    def blob(cx,cz,rx,rz,soft):
        c=N.new('ShaderNodeCombineXYZ'); L.new(sx.outputs[0],c.inputs[0]); L.new(sx.outputs[2],c.inputs[1]); s1=N.new('ShaderNodeVectorMath'); s1.operation='SUBTRACT'; L.new(c.outputs[0],s1.inputs[0]); L.new(mira.outputs[0],s1.inputs[1]); s2=N.new('ShaderNodeVectorMath'); s2.operation='SUBTRACT'; L.new(s1.outputs[0],s2.inputs[0]); s2.inputs[1].default_value=(cx,cz,0); d=N.new('ShaderNodeVectorMath'); d.operation='DIVIDE'; L.new(s2.outputs[0],d.inputs[0]); d.inputs[1].default_value=(rx,rz,1); d.name='Pupila' if soft==.07 else d.name; l=N.new('ShaderNodeVectorMath'); l.operation='LENGTH'; L.new(d.outputs[0],l.inputs[0]); r=N.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs['From Min'].default_value=1+soft; r.inputs['From Max'].default_value=1-soft; L.new(l.outputs['Value'],r.inputs['Value']); return r.outputs[0]
    prev=None
    for col,bl in (((.012,.010,.004),blob(0,0,.0345,.0455,.05)),((.085,.068,.017),blob(0,0,.0312,.0418,.13)),((.030,.034,.010),blob(0,.004,.0262,.0350,.30)),((.0008,.0008,.0008),blob(0,.002,.0188,.0262,.07)),((.24,.62,.010),blob(.0088,-.0255,.0125,.0098,.25)),((.80,.72,.010),blob(-.0125,-.0225,.0072,.0062,.25)),((1,1,1),blob(-.0080,.0215,.0115,.0125,.12))):
        q=N.new('ShaderNodeMix'); q.data_type='RGBA'; L.new(bl,q.inputs[0]); q.inputs[7].default_value=(*col,1)
        if prev: L.new(prev.outputs[2],q.inputs[6])
        else: q.inputs[6].default_value=(.90,.89,.87,1)
        prev=q
    L.new(prev.outputs[2],b.inputs['Base Color']); L.new(prev.outputs[2],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=.10
    vt=N.new('ShaderNodeTexNoise'); vt.inputs['Scale'].default_value=11; vt.inputs['Detail'].default_value=3; an=N.new('ShaderNodeMath'); an.operation='ARCTAN2'; L.new(sx.outputs[0],an.inputs[0]); L.new(sx.outputs[2],an.inputs[1]); vc=N.new('ShaderNodeCombineXYZ'); L.new(an.outputs[0],vc.inputs[0]); L.new(vc.outputs[0],vt.inputs['Vector']); iris=[n for n in N if n.type=='MIX' and abs(n.inputs[7].default_value[0]-.085)<1e-4][0]; vr=N.new('ShaderNodeMix'); vr.data_type='RGBA'; vr.inputs[6].default_value=(.040,.034,.010,1); vr.inputs[7].default_value=(.190,.150,.035,1); L.new(vt.outputs[0],vr.inputs[0]); L.new(vr.outputs[2],iris.inputs[7])
    esk=mat('Parpado',PIEL,.5,Subsurface_Weight=.3,Subsurface_Scale=.012); lash=mat('Pestana',(.006,.004,.003),.45)
    for s in(-1,1):
        bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=48,radius=1); o=bpy.context.object; o.name='Ojo'; bpy.ops.object.shade_smooth(); o.data.transform(Matrix.Diagonal((ER_[0]*HK,ER_[1]*HK,ER_[2]*HK,1))); o.data.materials.append(em); o.location=hw((s*EY[0],EY[1],EY[2])); fix(o,arm,'cabeza')
        ang=np.linspace(math.radians(-22),math.radians(205),60); pr=[]
        for a in ang:
            q=np.array((s*(EY[0]+.0535*math.cos(a)),0,EY[2]+.0660*math.sin(a))); Y_=np.linspace(-.24,0,481); G_=np.stack([np.full(481,q[0]),Y_,np.full(481,q[2])],-1).astype(np.float32); dd=np.minimum(cabeza(G_),ell(G_,(s*EY[0],EY[1],EY[2]),ER_)); q[1]=Y_[np.argmax(dd<0)]+.0005; pr.append(q)
        rr=np.sin(np.linspace(0,np.pi,60))**.6*(.0068+.0018*np.cos(ang)); tb=tube('Linea',[hw(q) for q in pr],HK,lash); 
        for sp,r_ in zip(tb.data.splines[0].points,rr): sp.radius=max(r_,.0004)
        fix(tb,arm,'cabeza')
        lv=[];lo_=[];lf=[]; U=np.linspace(-1,1,33); T=np.linspace(0,1,17)
        for u in U:
            for t_ in T:
                h_=math.sqrt(max(1-u*u,0))
                for li,k_ in((lo_,.02),(lv,1.0)):
                    zz=.0700*h_*(1-2*t_*k_); xx=.0555*u; yy=-ER_[1]*math.sqrt(max(1-(xx/ER_[0])**2-(zz/ER_[2])**2,0))*1.04-.0035; li.append(hw((s*(EY[0]+xx),EY[1]+yy,EY[2]+zz)))
        for i_ in range(32):
            for j_ in range(16): a_=i_*17+j_; lf.append((a_,a_+17,a_+18,a_+1))
        o=mesh('Parpado',lo_,lf,[esk]); o.shape_key_add(name='Basis'); k_=o.shape_key_add(name='parpadeo'); k_.value=0; k_.data.foreach_set('co',np.array(lv,np.float32).ravel()); fix(o,arm,'cabeza')
    # dientes y lengua
    tv=[];tf=[]; n_=60
    for i_ in range(n_):
        u=-1+2*i_/(n_-1); X=u*.080; zz=float(zlip(np.abs(X)))+.004; Y_=-.148+.62*X*X/.08*.10+.9*max(abs(X)-.045,0)*.8; hh=(.0175+.0018*abs(math.sin(u*14)))*(1-.55*abs(u)**3)
        for a_,b_ in((-.0015,.010),(-.003,-hh*.5),(-.001,-hh),(.007,-hh),(.010,.010)): tv.append(hw((X,Y_+a_,zz+b_)))
    for i_ in range(n_-1):
        for j_ in range(5): a_=i_*5+j_; b_=i_*5+(j_+1)%5; tf.append((a_,a_+5,b_+5,b_))
    fix(mesh('Dientes',tv,tf,[teeth]),arm,'cabeza')
    lg=mat('Lengua',(.72,.115,.12),.28,coat=.4,Subsurface_Weight=.3,Subsurface_Scale=.01); lv,lf=sdf(lambda p: cut(ell(p,(.010,-.085,-.128),(.052,.058,.024)),cap(p,(.010,-.15,-.100),(.010,-.05,-.098),.006),.012),(-.06,-.16,-.165),(.08,.0,-.09),.003); o=mesh('Lengua',hw(lv),lf,[lg]); o.shape_key_add(name='Basis'); k_=o.shape_key_add(name='abrir'); k_.value=0; k_.data.foreach_set('co',hw(lv+[0,-.004,-.030]).astype(np.float32).ravel()); fix(o,arm,'cabeza')
    # pelo castano mechon a mechon
    hm=bpy.data.materials.new('PeloCastano'); hm.use_nodes=True; N,L=hm.node_tree.nodes,hm.node_tree.links; out=next(n for n in N if n.type=='OUTPUT_MATERIAL'); hb=N.new('ShaderNodeBsdfHairPrincipled'); hb.parametrization='COLOR'; hb.inputs['Color'].default_value=(.105,.036,.013,1); hb.inputs['Roughness'].default_value=.26; hb.inputs['Radial Roughness'].default_value=.45; [i_.__setattr__('default_value',.4) for i_ in hb.inputs if i_.name in('Random Color','Random','Random Roughness') and i_.type=='VALUE' and i_.name!='Random']; L.new(hb.outputs[0],out.inputs['Surface'])
    HC=np.array((0,.010,.028)); HR=np.array((.196,.180,.176)); M_=14; Pn=np.linspace(0,1,M_); allp=[]; lid=[]; nl=[0]; cro=np.array((.18,.42,.89)); cro/=np.linalg.norm(cro)
    def edge(ph): a=abs(ph); return np.interp(a,(0,.55,.80,.98,1.12,1.30,1.75,1.95,2.3,3.15),(.094,.090,.060,-.030,-.020,.045,.045,-.075,-.105,-.115))
    def lock(ph,ze,lay,nst,wid,flip=0):
        y0=-math.cos(ph)*HR[1]; x0=math.sin(ph)*HR[0]; q=math.sqrt(max(1-((ze-HC[2])/HR[2])**2,.05)); tgt=np.array((x0*q,y0*q,ze-HC[2]))/HR; tgt/=np.linalg.norm(tgt); om=math.acos(np.clip(cro@tgt,-1,1)); sd=np.cross(cro,tgt); sd/=np.linalg.norm(sd); nl[0]+=1
        for _ in range(nst):
            lid.append(nl[0]-1)
            a,b_=rng.normal()*wid,rng.random(); cl=(1-Pn**2.2*.93); d=(np.sin((1-Pn)*om)[:,None]*cro+np.sin(Pn*om)[:,None]*tgt)/math.sin(om); d=d+(sd*a)[None]*(np.minimum(Pn*3,1)*cl)[:,None]; d/=np.linalg.norm(d,axis=1,keepdims=True)
            th=1.0+(.030+.055*lay+.040*b_)*np.sin(np.pi*np.minimum(Pn*.86+.10,1))**.7+.02*lay+flip*Pn**5; e_=min(1,rng.uniform(.93,1.0)); allp.append(hw(HC+d*HR*th[:,None]))
    for lay in range(4):
        n_=(46,42,38,30)[lay]
        for i_ in range(n_):
            ph=-math.pi+2*math.pi*(i_+.5*(lay%2)+rng.uniform(-.2,.2))/n_; zz=edge(ph)+rng.uniform(-.016,.010)+.012*lay; lock(ph-.10,zz,lay/3,150,.085,rng.uniform(0,.05))
    for ph,ze,fl in((-1.5,.06,.34),(-1.25,.03,.28),(1.35,.075,.22),(2.9,.12,.22),(-.95,-.01,.16),(.92,-.02,.14)): lock(ph,ze,1.1,120,.05,fl)
    hc=bpy.data.hair_curves.new('Pelo'); hc.add_curves([M_]*len(allp)); hc.attributes['position'].data.foreach_set('vector',np.concatenate(allp).astype(np.float32).ravel()); ra=hc.attributes.get('radius') or hc.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',np.tile((.00085*(1-.8*Pn**3)).astype(np.float32),len(allp))); hc.materials.append(hm); o=bpy.data.objects.new('Pelo',hc); bpy.context.scene.collection.objects.link(o); fix(o,arm,'cabeza'); PELO=(np.concatenate(allp).astype(np.float32),np.array(lid))
    cu=mat('CueroPelo',(.050,.018,.007),.7)
    def capa(p): 
        ph=np.abs(np.arctan2(p[...,0],-p[...,1])); return np.maximum(ell(p,HC,HR*.985),(edge(ph)+.024)-p[...,2])
    cv,cf=sdf(capa,(-.21,-.19,-.14),(.21,.20,.215),.005); fix(mesh('BasePelo',hw(cv),cf,[cu]),arm,'cabeza')
    # cejas con raya
    for s in(-1,1):
        br=[]
        for i_ in range(420):
            u=rng.random()
            if s==1 and abs(u-.66)<.045: continue
            X=.028+.072*u; Z=.0905+.0135*math.sin(u*2.6)-.004*u+rng.uniform(-1,1)*.0048*(1-.6*u); q=np.linspace(0,1,5); xs_=X+q*.013*(1-.3*u); 
            if s==1 and X<.028+.072*.615: xs_=np.minimum(xs_,.028+.072*.618)
            zs_=Z+q*.004*(1-2.2*u); Y_=np.linspace(-.22,0,221); G_=np.stack([np.repeat(xs_,221),np.tile(Y_,5),np.repeat(zs_,221)],-1).astype(np.float32); dd=cabeza(G_).reshape(5,221); br.append(hw(np.stack([s*xs_,Y_[np.argmax(dd<0,axis=1)]-.0016-.002*np.sin(q*2.6),zs_],1)))
        fix(strands('Ceja',br,.0010,hair),arm,'cabeza')
    # ---- sudadera
    A_=lambda n:(BN[n][0],BN[n][1])
    def hood(p):
        s_=p[...,0]; q=p.copy(); q[...,0]=np.abs(q[...,0]); X,Y_,Z_=q[...,0],q[...,1],q[...,2]
        d=cap(q,(0,.012,1.00),(0,.018,1.24),.138,.150); d=sm(d,ell(q,(0,.015,1.20),(.185,.128,.15)),.05); d=sm(d,cap(q,(0,.022,1.335),(.150,.024,1.330),.066,.066),.07); d=np.maximum(d,-(Z_-.945))
        (a0,b0),(a1,b1)=A_('brazoL'),A_('antebrazoL'); fo=.0045*np.sin(Z_*105+X*55+1.5*np.sin(Y_*40+s_*9))*ss(.18,.27,X)+.003*np.sin(Z_*210-Y_*70)*np.exp(-((X-.292)/.05)**2)
        ar=sm(cap(q,a0,b0,.069,.060),cap(q,b0,np.array(b1)*.96+np.array(a1)*.04,.060,.050),.03); d=sm(d,ar,.030)+fo
        d+=(.0055*np.sin(Z_*78+2.2*np.sin(s_*11+1)+Y_*14)+.003*np.sin(Z_*140+s_*30))*ss(1.13,.99,Z_)*(X<.2)
        d=d+.0042*np.sin((X*.55+Z_)*120+2*np.sin(s_*17))*np.exp(-((X-.150)/.045)**2-((Z_-1.235)/.070)**2)+.0022*np.sin(Z_*165+3*np.sin(s_*13+Y_*9))*ss(1.10,1.0,Z_)*(X<.19)
        an=np.arctan2(X,-(Y_-.015)); Rr=np.hypot(X,(Y_-.015)*.95); wv=.006*np.sin(an*5+1)+.004*np.sin(p[...,0]*60+3)
        for zc,rc,rt in((1.392,.088,.0185),(1.420,.083,.0165)): d=sm(d,np.hypot(Rr-rc,Z_-zc-wv)-rt,.010)
        return np.maximum(d,-np.maximum(cap(p,(0,.018,1.31),(0,.012,1.60),.068,.075),1.30-Z_))
    v,f=sdf(hood,(-.46,-.20,.93),(.46,.21,1.47),.0043); o=mesh('Sudadera',v,f,[yel]); skin_to(o,arm,['cadera','columna','pecho','clavL','clavR','brazoL','brazoR','antebrazoL','antebrazoR'],v,5)
    def rib(name,ce,ax_u,ax_v,ax_w,ru,rv,hh,m,bn,nr=70):
        n=nr*8; v=[]; f=[]; pr=((-hh,-.004),(-hh*.96,.001),(0,.004),(hh*.96,.001),(hh,-.008),(hh*.9,-.012))
        for i in range(n):
            a=2*math.pi*i/n; rb=.0013*math.sin(a*nr)
            for h_,o_ in pr: v.append(np.array(ce)+ax_w*h_+ax_u*math.cos(a)*(ru+o_+rb)+ax_v*math.sin(a)*(rv+o_+rb))
        k=len(pr)
        for i in range(n):
            for j in range(k-1): a,b=i*k+j,((i+1)%n)*k+j; f.append((a,b,b+1,a+1))
        o=mesh(name,v,f,[m]); return skin_to(o,arm,bn,np.array(v),6)
    I=np.eye(3); rib('Cintura',(0,.012,.935),I[0],I[1],I[2],.150,.132,.032,yel,['cadera','columna'],110)
    for s,n in((1,'L'),(-1,'R')):
        a,b=map(np.array,A_('antebrazo'+n)); w=(b-a)/np.linalg.norm(b-a); u=np.cross(w,(0,1,0)); u/=np.linalg.norm(u); rib('Puno',b-w*.012,u,np.cross(w,u),w,.040,.042,.027,yel,['antebrazo'+n],44)
        bs=['mano'+n,'antebrazo'+n]+[k for k in BN if (k.startswith('dedo') or k.startswith('pulgar')) and k.endswith(n)]; wr=np.array(BN['mano'+n][0]); pu=(np.array(BN['mano'+n][1])-wr)/.085; iw=np.array(BN['dedo0a'+n][0])-np.array(BN['dedo3a'+n][0]); iw/=np.linalg.norm(iw)
        def hand(p):
            d=cap(p,wr-pu*.035,wr+pu*.01,.0235,.022)
            for i in range(4): e_=np.array(BN[f'dedo{i}a{n}'][0]); d=sm(d,cap(p,wr+pu*.012+iw*(.012-.008*i),e_-pu*.006,.0140,.0120),.012)

            for i in range(4):
                a,b,_=BN[f'dedo{i}a{n}']; c=BN[f'dedo{i}b{n}'][1]; r_=.0094-.0009*(i==3)
                d=sm(d,sm(cap(p,a,b,r_,r_*.95),cap(p,b,c,r_*.95,r_*.80),.004),.0045)
            a,b,_=BN['pulgara'+n]; c=BN['pulgarb'+n][1]; return sm(d,sm(cap(p,a,b,.0130,.0108),cap(p,b,c,.0105,.0088),.004),.012)
        pts=np.array([q_ for k in bs if k[:3]!='ant' for q_ in BN[k][:2]]); v,f=sdf(hand,pts.min(0)-.045,pts.max(0)+.03,.0021); o=mesh('Mano',v,f,[skin]); kn=np.exp(-(np.min([np.linalg.norm(v-np.array(BN[k][0]),axis=1) for k in bs if k.startswith('dedo')],0)/.011)**2); attr(o,'Col',mixc(np.tile(PIEL,(len(v),1)),(.80,.30,.20),.40*kn)); skin_to(o,arm,bs,v,6)
    def ysw(xs_,zs_,off=.0): 
        Y_=np.linspace(-.30,.05,701); xs_,zs_=np.atleast_1d(xs_),np.atleast_1d(zs_); G_=np.stack([np.repeat(xs_,701),np.tile(Y_,len(xs_)),np.repeat(zs_,701)],-1).astype(np.float32); return Y_[np.argmax(hood(G_).reshape(len(xs_),701)<0,axis=1)]-off
    # cara de pixeles del jersey
    px=mat('Vinilo',(.006,.006,.007),.22,coat=.8); tb=['cadera','columna','pecho']
    for cx,cz,w_,h_ in((-.058,1.232,.052,.066),(.058,1.232,.052,.066),(0,1.166,.050,.046),(-.047,1.118,.056,.060),(.047,1.118,.056,.060)):
        n_=18; e_=np.linspace(-1,1,n_); X_,Z__=np.meshgrid(e_,e_,indexing='ij'); k_=1-.10*np.clip(np.abs(X_*Z__)-.55,0,1)/.45; xs_=cx+X_*k_*w_/2; zs_=cz+Z__*k_*h_/2; bd=np.maximum(np.abs(X_),np.abs(Z__)); ys_=ysw(xs_.ravel(),zs_.ravel()).reshape(n_,n_)-.0035*(1-bd**14)+.002*(bd>.99)
        vv=np.stack([xs_,ys_,zs_],-1).reshape(-1,3); ff=[(i_*n_+j_,(i_+1)*n_+j_,(i_+1)*n_+j_+1,i_*n_+j_+1) for i_ in range(n_-1) for j_ in range(n_-1)]; skin_to(mesh('Pixel',vv,ff,[px]),arm,tb,vv,5)
    # ---- joyas: cadena cubana, cadena de brillantes, colgante R, reloj, pulsera, anillos y pendientes
    JOY={}
    def anota(o,P_,B_,idv): JOY[o.name+'|P']=np.asarray(P_,float); JOY[o.name+'|B']=np.asarray(B_,float); JOY[o.name+'|I']=np.asarray(idv); return o
    dia=mat('Diamante',(.93,.96,1),.03,1,Emission_Strength=.0); oro=mat('OroBlanco',(.86,.86,.88),.14,1); import bmesh
    def join(name,parts,m,smooth=False):
        V_=[];F_=[]; b0=0
        for a_,b_ in parts: V_.append(a_); F_+= [tuple(q+b0 for q in f_) for f_ in b_]; b0+=len(a_)
        return mesh(name,np.concatenate(V_),F_,[m],smooth=smooth)
    bm=bmesh.new(); bmesh.ops.create_icosphere(bm,subdivisions=1,radius=1); GV=np.array([q.co[:] for q in bm.verts]); GF=[[q.index for q in f_.verts] for f_ in bm.faces]; bm.free()
    gem=lambda c,r: (GV@np.array(Euler(rng.uniform(0,6,3)).to_matrix()).T*r+np.asarray(c),GF)
    def path(half,low,hi,pw,n,off):
        a_=np.linspace(-1,1,600); xs_=half*np.sign(a_)*np.abs(a_)**.9; zs_=low+(hi-low)*np.abs(a_)**pw; P_=np.stack([xs_,ysw(xs_,zs_,off),zs_],1); P_[:,1]=gaussian_filter(P_[:,1],8); L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P_,axis=0),axis=1))]; t_=np.linspace(0,L_[-1],n); return np.stack([np.interp(t_,L_,P_[:,k]) for k in range(3)],1)
    def cubana(P_,R_,r_):
        L_=[];G_=[];BS=[]
        for i_,p_ in enumerate(P_):
            tn=Vector(P_[min(i_+1,len(P_)-1)]-P_[max(i_-1,0)]).normalized(); nr=Vector((p_[0]*3,-1,.15)).normalized(); bi=tn.cross(nr).normalized(); nr=bi.cross(tn); B_=np.array((tn,bi,nr)); BS.append(B_); n1,n2=28,10; vv=[];ff=[]
            for a_ in range(n1):
                t_=2*math.pi*a_/n1; c_=np.array((1.32*math.cos(t_)*R_+.35*math.sin(t_)*R_,.92*math.sin(t_)*R_,.28*R_*math.sin(t_)*1.0)); e_=np.array((math.cos(t_),math.sin(t_),0))
                for b_ in range(n2): s_=2*math.pi*b_/n2; vv.append(p_+(c_+e_*math.cos(s_)*r_+np.array((0,0,1))*math.sin(s_)*r_*.85)@B_)
                G_.append(gem(p_+(c_+np.array((0,0,.62*r_)))@B_,r_*.62))
            for a_ in range(n1):
                for b_ in range(n2): ff.append((a_*n2+b_,((a_+1)%n1)*n2+b_,((a_+1)%n1)*n2+(b_+1)%n2,a_*n2+(b_+1)%n2))
            L_.append((np.array(vv),ff))
        anota(fix(join('Cubana',L_,oro,True),arm,'pecho'),P_,BS,np.repeat(np.arange(len(P_)),280)); anota(fix(join('CubanaBrillantes',G_,dia),arm,'pecho'),P_,BS,np.repeat(np.arange(len(P_)),28*len(GV)))
    cubana(path(.112,1.262,1.405,1.9,44,.0085),.0080,.0033)
    P1=path(.102,1.300,1.405,2.1,92,.006); anota(fix(join('Tenis',[gem(p_,.0040) for p_ in P1],dia),arm,'pecho'),P1,[np.eye(3)]*len(P1),np.repeat(np.arange(len(P1)),len(GV)))
    P2=path(.122,1.148,1.400,1.6,58,.0110); cubana(P2,.0056,.0023)
    c_=P2[29]; bpy.ops.object.text_add(); o=bpy.context.object; o.data.body='R'; o.data.align_x='CENTER'; o.data.align_y='CENTER'; o.data.size=.098; o.data.extrude=.0055; o.data.bevel_depth=.0022; o.data.offset=.0035; bpy.ops.object.convert(target='MESH'); o.data.materials.clear(); o.data.materials.append(oro); o.name='Colgante'; loc=np.array((0,ysw(0,c_[2]-.045)[0]-.021,c_[2]-.047)); 
    bpy.context.view_layer.update(); GG=[]
    for X_ in np.arange(-.05,.05,.0052):
        for Z_ in np.arange(-.05,.05,.0052):
            h_,l_,nn_,_=o.ray_cast((X_,Z_,.1),(0,0,-1))
            if h_ and nn_.z>.9: GG.append(gem(loc+np.array((X_,-l_.z-.0004,Z_)),.0027))
    o.data.transform(Matrix.Translation(loc)@Matrix.Rotation(math.pi/2,4,'X')); fix(o,arm,'pecho'); JOY['colg']=np.array([o.name]); o=fix(join('ColganteBrillantes',GG,dia),arm,'pecho'); JOY['colg']=np.array([JOY['colg'][0],o.name]); JOY['colgP']=P2; JOY['colgL']=loc
    for s in(-1,1): fix(join('Pendiente',[gem(hw((s*.200,-.008,-.066)),.0095)]+[gem(hw((s*.200,-.008,-.066))+.0098*np.array((.2*s*0,math.cos(a_),math.sin(a_))),.0032) for a_ in np.linspace(0,2*np.pi,11)[:-1]],dia),arm,'cabeza')
    for n in 'LR':
        a_,b_=map(np.array,A_('antebrazo'+n)); w_=(b_-a_)/np.linalg.norm(b_-a_); u_=np.cross(w_,(0,1,0)); u_/=np.linalg.norm(u_); k_=np.cross(w_,u_); ce=b_-w_*(.020 if n=='L' else .012); rg=.0465; M3=Matrix(np.array((u_,k_,w_)).T.tolist()).to_4x4(); M3.translation=ce
        sg=1 if u_[0]*(1 if n=='L' else -1)>0 else -1; tg=np.linspace(0,2*np.pi,57)[:-1]; out_=u_*sg
        if n=='L':       # reloj con esfera y bisel de brillantes
            G_=[gem(ce+(rg+.003)*(u_*math.cos(t_)+k_*math.sin(t_))+w_*d_,.0030) for t_ in tg for d_ in(-.0075,-.0025,.0025,.0075)]; c0=ce+out_*(rg+.007)
            for r_,h_,m_ in((.0200,.0100,oro),(.0165,.0112,mat('Esfera',(.02,.05,.16),.12,.6,1))):
                bpy.ops.mesh.primitive_cylinder_add(vertices=48,radius=r_,depth=h_); q=bpy.context.object; q.name='Reloj'; q.rotation_euler=Vector(out_).to_track_quat('Z','Y').to_euler(); q.location=c0; q.data.materials.append(m_); fix(q,arm,'antebrazoL')
            G_+=[gem(c0+out_*.0052+.0183*(k_*math.cos(t_)+w_*math.sin(t_)),.0022) for t_ in np.linspace(0,2*np.pi,33)[:-1]]; fix(join('RelojBrillantes',G_,dia),arm,'antebrazoL')
        else: fix(join('Pulsera',[gem(ce+(rg+.003)*(u_*math.cos(t_)+k_*math.sin(t_))+w_*d_,.0036) for t_ in np.linspace(0,2*np.pi,48)[:-1] for d_ in(-.006,0,.006)],dia),arm,'antebrazoR')
        for i_ in((0,2) if n=='L' else (1,3)):
            a_,b_=map(np.array,BN[f'dedo{i_}a{n}'][:2]); w2=(b_-a_)/np.linalg.norm(b_-a_); u2=np.cross(w2,(0,1,0)); u2/=np.linalg.norm(u2); k2=np.cross(w2,u2); c2=a_+w2*.024; fix(join('Anillo',[gem(c2+.0108*(u2*math.cos(t_)+k2*math.sin(t_))+w2*d_,.0021) for t_ in np.linspace(0,2*np.pi,21)[:-1] for d_ in(-.0025,.0015)],dia),arm,f'dedo{i_}a{n}')
    # ---- pantalon y zapatillas
    def legs(p):
        q=p.copy(); q[...,0]=np.abs(q[...,0]); Z_=p[...,2]; d=ell(q,(0,.015,.905),(.148,.122,.105)); d=sm(d,cap(q,(.082,.012,.85),(.108,.002,.49),.086,.069),.03); d=sm(d,cap(q,(.108,.002,.49),(.124,.028,.125),.069,.050),.03)
        d+=.0045*np.sin(Z_*62+p[...,0]*35+2.2*np.sin(p[...,1]*26+p[...,0]*8))*(.35+.65*np.exp(-((Z_-.49)/.09)**2)+.9*ss(.32,.14,Z_)); d+=.003*np.sin(Z_*120-p[...,1]*50)*np.exp(-((Z_-.82)/.06)**2); return np.maximum(d,-(Z_-.115))
    v,f=sdf(legs,(-.22,-.16,.10),(.22,.18,.985),.0052); o=mesh('Pantalon',v,f,[blk]); skin_to(o,arm,['cadera','musloL','musloR','espinillaL','espinillaR'],v,6)
    for s,n in((1,'L'),(-1,'R')):
        rib('Tobillo',(s*.1245,.028,.112),I[0],I[1],I[2],.044,.046,.022,blk,['espinilla'+n],40); c=s*.133
        def up(p): 
            d=sm(ell(p,(c,-.070,.052),(.044,.092,.038)),ell(p,(c-s*.004,.030,.070),(.040,.062,.058)),.045); d=sm(d,cap(p,(c-s*.004,-.010,.085),(c-s*.006,.012,.118),.040,.038),.02); d=cut(d,cap(p,(c-s*.006,.018,.110),(c-s*.006,.022,.17),.030,.036),.006); return np.maximum(d,.022-p[...,2])
        def so(p):
            q=p.copy(); q[...,2]=.03; d=sm(ell(q,(c,-.068,.03),(.050,.106,.09)),ell(q,(c-s*.004,.032,.03),(.046,.075,.09)),.05); return np.maximum(d,np.abs(p[...,2]-.0165)-.0165+.002*np.sin(p[...,1]*260)*(p[...,2]<.008))
        v,f=sdf(up,(c-.07,-.19,.01),(c+.07,.12,.16),.0030); mesh_=mesh('Zapatilla',v,f,[white]); fix(mesh_,arm,'pie'+n); v,f=sdf(so,(c-.075,-.20,-.006),(c+.075,.125,.045),.0032); fix(mesh('Suela',v,f,[grey]),arm,'pie'+n)
        for j in range(5):
            yy=-.095+j*.018; pts=[]
            for u_ in np.linspace(-1,1,12):
                Zg=np.linspace(.17,.02,151); g__=up(np.stack([np.full(151,c+u_*.024),np.full(151,yy+.004*u_*(-1)**j),Zg],-1).astype(np.float32)); pts.append((c+u_*.024,yy+.004*u_*(-1)**j,Zg[np.argmax(g__<0)]+.0015))
            fix(tube('Cordones',pts,.0026,grey),arm,'pie'+n)
    gx=[np.arange(a_,b_,.008,dtype=np.float32) for a_,b_ in((-.26,.26),(-.30,.10),(1.00,1.50))]; JOY.update(D=hood(np.stack(np.meshgrid(*gx,indexing='ij'),-1)),O=np.array((-.26,-.30,1.00)),pelo=PELO[0],pelo_id=PELO[1],HO=HO); DATOS=JOY; return arm
def pose(arm,P_,fr=None):
    """P_: hueso -> (rx,ry,rz) en grados respecto a los ejes del personaje; 'pos' desplaza la cadera."""
    for n,a in P_.items():
        if n=='pos': b=arm.pose.bones['cadera']; b.location=b.bone.matrix_local.to_3x3().inverted()@Vector(a); b.keyframe_insert('location',frame=fr) if fr is not None else 0; continue
        b=arm.pose.bones[n]; r=b.bone.matrix_local.to_3x3(); b.rotation_mode='QUATERNION'; b.rotation_quaternion=(r.inverted()@Euler([math.radians(q) for q in a],'XYZ').to_matrix()@r).to_quaternion()
        if fr is not None: b.keyframe_insert('rotation_quaternion',frame=fr)
def pose_m(arm,P_,fr=None):
    """Como pose(), pero con matrices 3x3 en ejes del personaje (captura de movimiento)."""
    for n,a in P_.items():
        if n=='pos': pose(arm,{'pos':tuple(a)},fr); continue
        b=arm.pose.bones[n]; r=b.bone.matrix_local.to_3x3(); b.rotation_mode='QUATERNION'; q=(r.inverted()@Matrix(np.asarray(a).tolist())@r).to_quaternion()
        if fr: q.make_compatible(b.rotation_quaternion)
        b.rotation_quaternion=q
        if fr is not None: b.keyframe_insert('rotation_quaternion',frame=fr)
def mano(n,g):
    s=1 if n=='L' else -1; t={'relax':(18,)*4,'punta':(4,82,86,88),'puno':(80,84,86,88),'abierta':(-4,-2,2,4),'cuernos':(4,85,85,4)}[g]; wr=np.array(BN['mano'+n][0]); u=np.array(BN['mano'+n][1])-wr; u/=np.linalg.norm(u); w=np.array((0,-1.,0)); w-=u*(w@u); w/=np.linalg.norm(w); out={}
    for i,a in enumerate(t):
        for q,k in((a*.9,'a'),(a*1.05,'b')): out[f'dedo{i}{k}{n}']=tuple(math.degrees(e) for e in Matrix.Rotation(math.radians(q)*(s),3,Vector(w)).to_euler('XYZ'))
    return out
def cara(**k):
    fr=k.pop('fr',None)
    for a,b in k.items():
        for o in bpy.data.objects:
            if o.type=='MESH' and o.data.shape_keys and a in o.data.shape_keys.key_blocks:
                q=o.data.shape_keys.key_blocks[a]; q.value=b
                if fr is not None: q.keyframe_insert('value',frame=fr)
def mirar(x,z,dilat=1,fr=None):
    """Rig de ojos: x,z en [-1,1] mueven iris y pupila; dilat abre o cierra la pupila."""
    N=next(m for m in bpy.data.materials if m.name.startswith('Ojo') and m.node_tree.nodes.get('Mirada')).node_tree.nodes; m,p=N['Mirada'],N['Pupila']; vals=((m.inputs[0],np.clip(x,-1,1)*.0145),(m.inputs[1],np.clip(z,-1,1)*.0130))
    for i,v in vals:
        i.default_value=float(v)
        if fr is not None: i.keyframe_insert('default_value',frame=fr)
    p.inputs[1].default_value=(.0188*dilat,.0262*dilat,1)
    if fr is not None: p.inputs[1].keyframe_insert('default_value',frame=fr)
def dedos(n,ang,sep=0,pul=0):
    """Rig de dedos: angulo por dedo (indice..menique) repartido en dos falanges, separacion y pulgar."""
    s=1 if n=='L' else -1; wr=np.array(BN['mano'+n][0]); u=np.array(BN['mano'+n][1])-wr; u/=np.linalg.norm(u); w=np.array((0,-1.,0)); w-=u*(w@u); w/=np.linalg.norm(w); nn=np.cross(u,w); out={}; e=lambda M: tuple(math.degrees(q) for q in M.to_euler('XYZ'))
    for i,a in enumerate(ang):
        A1=Matrix.Rotation(math.radians(a*.9)*s,3,Vector(w)); A2=Matrix.Rotation(math.radians(a*1.05)*s,3,Vector(w)); out[f'dedo{i}a{n}']=e(Matrix.Rotation(math.radians(sep*(1.5-i))*s,3,Vector(nn))@A1); out[f'dedo{i}b{n}']=e(A2)
    P1=Matrix.Rotation(math.radians(pul*.55)*s,3,Vector(w)); P2=Matrix.Rotation(math.radians(pul)*s,3,Vector(w)); out['pulgara'+n]=e(P1); out['pulgarb'+n]=e(P2); return out
MANOS={'relax':((16,20,24,28),1,12),'punta':((4,82,86,88),0,40),'puno':((80,84,86,88),0,46),'abierta':((-4,-2,2,4),7,-8),'cuernos':((4,85,85,4),3,40)}
RAP={'brazoR':(-38,-8,20),'antebrazoR':(-78,0,42),'manoR':(0,0,15),'brazoL':(-14,22,0),'antebrazoL':(-38,0,-24),'pecho':(2,0,7),'cabeza':(4,4,-9),'cuello':(2,0,-3),'cadera':(0,2,-4),'musloL':(-3,-3,0),'musloR':(2,4,0)}
if __name__=='__main__':
    import sys
    S,q=sys.argv[1],sys.argv[2]; reset(); world(A+'/h/qwantani_sunset_puresky.hdr',rot=2.6,strength=.55); plane('Suelo',30,30,pbr('hangar_concrete_floor',.4)); c=character(); area((-1.4,-2.0,2.4),(0,0,1.5),1.0,55,(1,.95,.9)); area((1.8,1.2,2.2),(0,0,1.5),.7,70,(.55,.78,1)); area((1.6,-2,1.6),(0,0,1.5),1.5,14,(.8,.9,1))
    rest={'brazoL':(0,24,0),'brazoR':(0,-24,0),**mano('L','relax'),**mano('R','relax')}
    if q=='guardar': bpy.data.objects.remove(bpy.data.objects['Suelo']); [bpy.data.objects.remove(o) for o in list(bpy.data.objects) if o.type=='LIGHT']; bpy.ops.wm.save_as_mainfile(filepath=S+'/mascota.blend'); np.savez(S+'/mascota.npz',**DATOS)
    if q=='cara': pose(c,rest); cara(abrir=.8); camera((.34,-1.75,1.66),(0,0,1.56),62); render(S+'/pj_cara.png',720,720,40,.1)
    if q=='cuerpo': pose(c,rest); camera((1.0,-4.2,1.25),(0,0,.92),58); render(S+'/pj_cuerpo.png',480,720,32,.1)
    if q=='ojos': pose(c,rest); cara(abrir=.25); mirar(.8,.2,.8); camera((.10,-1.1,1.70),(0,0,1.665),70); render(S+'/pj_ojos.png',720,405,32,.1)
    if q=='rap': pose(c,{**RAP,**mano('L','relax'),**mano('R','abierta')}); cara(abrir=.85,o=.1); camera((-.6,-2.6,1.5),(0,0,1.36),50); render(S+'/pj_rap.png',720,720,32,.1)
