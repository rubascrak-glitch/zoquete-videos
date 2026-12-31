# Mezcla: voz/*.wav + musica/<ep>.mp3 + sfx/ (kit CC0) -> mezcla.wav y tiempos.json.  python3 mezcla.py <episodio>
import sys,re,json,glob,os,subprocess,importlib.util as iu,numpy as np,soundfile as sf,librosa
from scipy.signal import butter,sosfilt,resample_poly
from scipy.ndimage import uniform_filter1d as U
DIR=sys.argv[1].rstrip('/');EP=os.path.basename(DIR);H=os.path.dirname(os.path.abspath(__file__));SR=48000;NE=int(EP[:2])
sp=iu.spec_from_file_location('g',DIR+'/guion.py');G=iu.module_from_spec(sp);sp.loader.exec_module(G);L=G.L
rng=np.random.default_rng(NE)
VELOZ,AIRE=getattr(G,'VELOZ',1.06),getattr(G,'AIRE',.5)                                          # voz algo mas rapida y la mitad de silencio entre frases
def veloz(a):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af',f'atempo={VELOZ}','-f','f32le','-'],input=a.astype(np.float32).tobytes(),capture_output=True,check=True).stdout,np.float32).astype(float)
def filt(x,f,ty):return sosfilt(butter(2,f,ty,fs=SR,output='sos'),x)
def pausas(a,mx=.13):
    a=a.astype(float);e=U(abs(a),720);on=e>.012*max(1,abs(a).max()/.5);i=np.flatnonzero(on);a=a[max(0,i[0]-400):i[-1]+1600];on=on[max(0,i[0]-400):i[-1]+1600]
    ed=np.flatnonzero(np.diff(np.r_[0,(~on).astype(int),0]));o=[];p=0;R=[];n=0;K=int(mx*SR)
    for x,y in zip(ed[::2],ed[1::2]):
        if x<2000 or y>len(a)-3000 or y-x<SR*.045:continue
        if y-x>K:
            c=x+K//2;d=y-K//2;s=a[p:c].copy();s[-200:]*=np.linspace(1,0,200);o.append(s);n+=len(s);R.append((n-K//2,n+K//2));p=d
        else:R.append((n+x-p,n+y-p))
    o.append(a[p:]);return np.concatenate(o),R
t=0;tl=[];V=[]
for i,(who,tx,_,gap,*cap) in enumerate(L):
    if who=='H':                                                # «hus hus hus»
        sys.path.insert(0,H);import hus
        w=tx.split();a,T0=hus.tira(len(w),seed=i,dur=getattr(G,'HUS',{}).get(i));d=getattr(G,'HUS',{}).get(i) or len(a)/SR
        tl.append(dict(who=who,text=tx,t0=round(t,3),t1=round(t+d,3),end=round(t+d+gap,3),words=[dict(w=x,t=round(t+T0[j],3)) for j,x in enumerate(w)]));V.append((t,a*1.15));t+=d+gap;continue
    a,r=sf.read(f'{DIR}/voz/{i:02d}.wav');a=librosa.resample(a,orig_sr=r,target_sr=SR)
    if who in 'ZQ':a=resample_poly(a,100,92)                      # Zoquete: mas grave y grande
    if who in getattr(G,'TONO',{}):a=librosa.effects.time_stretch(resample_poly(a,100,G.TONO[who]).astype(np.float32),rate=100/G.TONO[who]) if G.TONO[who]!=100 else a
    a=veloz(a);gap=gap*AIRE if i<len(L)-1 else .3
    a,ru=pausas(a,getattr(G,'PAUSA',.08 if who=='N' else .1))
    a=filt(a,85,'high');a=a+.35*filt(a,[2600,6500],'band')       # presencia
    if who in 'ZQ':a=a+.25*filt(a,[110,260],'band')
    rm=np.sqrt(np.maximum(0,U(a**2,960)))+1e-5;ref=np.sqrt((a[abs(a)>.02]**2).mean());a=a*np.clip((rm/ref),.25,4)**-.35
    a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.15;a=np.tanh(a*1.4)/1.4
    if who in getattr(G,'CORO',{}):                             # muchas gargantas
        b=a.copy()
        for k in range(G.CORO[who]):
            z=librosa.effects.pitch_shift(a.astype(np.float32),sr=SR,n_steps=[-3,2.5,4.5,-5,1.2,6][k%6]);o0=int((.012+.016*k)*SR);b[o0:]+=.5*z[:len(b)-o0]
        a=b/np.sqrt((b[abs(b)>.02]**2).mean())*.17;a=np.tanh(a*1.3)/1.3
    d=len(a)/SR;w=tx.split();c=np.array([len(re.sub(r'\W','',x))+1.6+(1.5 if re.search(r'[.,:!?]$',x) else 0) for x in w],float);e=np.concatenate([[0],np.cumsum(c)/c.sum()*d])
    pw=[j for j,x in enumerate(w[:-1]) if re.search(r'[.,:!?]$',x)]
    if pw and ru:                                              # casa cada signo con la pausa real mas cercana
        cut=[(0,0,0)];last=0
        for j in pw:
            z=[(abs((p+q)/2/SR-e[j+1]),p/SR,q/SR) for p,q in ru if p/SR>last+.08]
            if z and min(z)[0]<.45:_,p,q=min(z);cut.append((j+1,p,q));last=q
        cut.append((len(w),d,d))
        for A,B in zip(cut,cut[1:]):
            c2=c[A[0]:B[0]];e[A[0]:B[0]]=A[2]+np.r_[0,np.cumsum(c2)[:-1]]/c2.sum()*(B[1]-A[2])
    tl.append(dict(who=who,text=tx,t0=round(t,3),t1=round(t+d,3),end=round(t+d+gap,3),words=[dict(w=x,t=round(t+e[j],3)) for j,x in enumerate(cap[0].split() if cap else w)]))
    V.append((t,a));t+=d+gap
D=t;N=int(D*SR)+SR;v=np.zeros(N);s=np.zeros(N)
for a0,a in V:i=int(a0*SR);v[i:i+len(a)]+=a
# --- efectos
J={x['id']:x for x in json.load(open(H+'/sfx/sounds.json'))['sounds']} if os.path.exists(H+'/sfx/sounds.json') else {}
F={os.path.basename(p)[:-4]:p for p in glob.glob(H+'/sfx/**/*.wav',recursive=True)};C={}
def kit(n):
    if n not in C:
        a,_=sf.read(F[n]);a=a.mean(1) if a.ndim>1 else a;C[n]=(a/abs(a).max(),J[n]['sync']['at'])
    return C[n]
tt=lambda d:np.arange(int(d*SR))/SR
def viento():x=tt(1.4);return filt(rng.standard_normal(len(x)),[250,1100],'band')*np.sin(np.pi*x/1.4)*(1+.4*np.sin(9*x))
def grillo():x=tt(.5);return np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*24*x)>.1)*np.sin(np.pi*x/.5)
def campana():x=tt(1.8);return sum(g*np.sin(2*np.pi*620*k*x)*np.exp(-x*d) for k,g,d in[(.5,.5,2),(1,1,2.6),(1.19,.6,3.4),(1.5,.5,4),(2,.6,5),(2.74,.35,7),(3.76,.2,10)])/2.6*np.minimum(1,x/.002)
def beee():x=tt(.75);f=430*(1-.12*x/.75)*(1+.035*np.sin(2*np.pi*11*x));w=np.sin(np.cumsum(2*np.pi*f/SR));p=np.cumsum(f/SR)%1*2-1;return filt(p,[700,3400],'band')*(.62+.38*np.sin(2*np.pi*11*x))*np.minimum(1,x/.05)*np.minimum(1,(.75-x)/.15)*1.3
def ronq():
    x=tt(2.3);a=np.zeros(len(x));k=x<1.25;am=1-.85*(np.sin(2*np.pi*(24+5*np.sin(2.2*x))*x)>.0);n=rng.standard_normal(len(x))
    a+=filt(np.cumsum(n)*0+n,[90,620],'band')*am*np.sin(np.pi*np.clip(x/1.25,0,1))**.7*k*3.2+np.sin(2*np.pi*78*x)*am*.35*np.sin(np.pi*np.clip(x/1.25,0,1))*k
    y=np.clip((x-1.4)/.85,0,1);a+=filt(n,[900,2600],'band')*np.sin(np.pi*y)*.35+np.sin(np.cumsum(2*np.pi*(1500-700*y)/SR))*np.sin(np.pi*y)*.16;return a/abs(a).max()
def _pd(dur,f0,f1,wob,ruid,sd):
    r=np.random.default_rng(sd);x=tt(dur);n=len(x);f=np.interp(x,[0,dur*.25,dur*.7,dur],[f0,f1,f1*.85,f0*.6])*(1+wob*U(r.standard_normal(n),2400)*18);p=np.cumsum(f/SR);k=p%1
    a=np.exp(-k*5.5)*np.sin(2*np.pi*k*2.2);z=1+.55*np.sign(np.sin(2*np.pi*np.cumsum((9+7*U(r.standard_normal(n),9000)*40)/SR)))*(x>dur*.35)
    a=a*z+ruid*filt(r.standard_normal(n),[300,1800],'band')*np.exp(-k*4);a=filt(a,[90,2600],'band');a=a*np.minimum(1,x/.012)*np.clip((dur-x)/.12,0,1);a=np.tanh(a*2.2);return a/abs(a).max()
def pedo():return _pd(.95,150,92,.5,.35,3)
def pedito():return _pd(.42,240,175,.6,.3,8)
def pedazo():return _pd(1.7,120,62,.7,.55,11)
def gong2():
    x=tt(1.6);a=np.zeros(len(x))
    for o in(0,.22,.44):
        i=int(o*SR);y=x[:len(x)-i];a[i:]+=sum(g*np.sin(2*np.pi*h*y)*np.exp(-y*d) for h,g,d in[(988,1,3),(1482,.6,4),(2470,.5,6),(3310,.3,9)])*np.minimum(1,y/.001)
    return a/abs(a).max()
def mu():
    x=tt(1.3);f=np.interp(x,[0,.25,.9,1.3],[120,165,150,105])*(1+.012*np.sin(2*np.pi*5.5*x));p=np.cumsum(f/SR)%1*2-1;a=filt(p,[140,900],'band')+.6*filt(p,[300,520],'band');return a/abs(a).max()*np.minimum(1,x/.12)*np.clip((1.3-x)/.3,0,1)
SY=dict(pedo=pedo,pedito=pedito,pedazo=pedazo,gong2=gong2,mu=mu,ronq=ronq,beee=beee,wind=viento,crick=grillo,dong=campana)
M=dict(pop='pop-small-in pop-medium-bubble pop-medium-in pop-small-bubble pop-large-in pop-large-bubble',whoosh='whoosh-fast-medium swish-hard zip-in-medium whoosh-fast-hard swipe-fast-firm swish-medium zip-in-hard',
 thud='impact-heavy-firm impact-deep-hard impact-heavy-hard boom-hit-medium impact-deep-firm',boing='move-spring move-bounce notification-failure-wobble transform-stretch',ding='tone-ding-high notification-success-pluck tone-ding-mid shimmer-short-bright notification-success-bubble',
 tromb='notification-failure-fall notification-failure-deflate',crack='impact-medium-hard click-snap-firm',scratch='mechanical-ratchet-heavy zip-out-hard',splash='props-splash',freeze='shimmer-medium-sparkle',hit='impact-medium-firm',
 magic='shimmer-medium-bright appear-materialise notification-success-sparkle shimmer-short-sparkle',clac='mechanical-latch-heavy mechanical-lock-light',bonk='foley-wood-touch',rise='transform-grow transform-inflate transform-fill',drill='mechanical-ratchet-light')
M={k:x.split() for k,x in M.items()};cnt={k:NE+j for j,k in enumerate(M)}
def pon(n,at,g):
    if n in SY:a,y=SY[n](),0
    elif n in F:a,y=kit(n)
    else:
        q=M[n][cnt[n]%len(M[n])];cnt[n]+=1;a,y=kit(q)
        if n=='bonk':b,yb=kit('impact-light-hard');z=np.zeros(max(len(a),len(b))+SR//4);z[:len(a)]+=a;o=int((y-yb)*SR);o=max(0,o);z[o:o+len(b)]+=.6*b;a=z
    i=int((at-y)*SR)
    if i<0:a=a[-i:];i=0
    a=a[:max(0,N-i)];s[i:i+len(a)]+=a*g
def q(i,w=None):
    if w is None:return tl[i]['t0']
    if w=='fin':return tl[i]['t1']
    if isinstance(w,int):return tl[i]['words'][w]['t']
    return next(x['t'] for x in tl[i]['words'] if w in x['w'].lower())
for i,x in enumerate(tl):
    if x['who']=='Z' and not hasattr(G,'SINWH'):pon('whoosh',x['t0'],.4);pon('foley-wood-touch',x['t0']+.05,.4)
    elif i and not hasattr(G,'SINWH'):pon('whoosh',x['t0'],.26)
for c in G.SFX:
    n,i,w,off,g=c[:5]
    for r in range(c[5] if len(c)>5 else 1):pon(n,q(i,w)+off+r*(c[6] if len(c)>6 else 0),g)
if hasattr(G,'CTA'):                                          # cierre y aviso a mitad de video
    k=len(tl)-1;tl[k]['cta']=1;sus='sígueme' if any('sígueme' in x['w'].lower() for x in tl[k]['words']) else 'suscr';pon('click-snap-firm',q(k,'like'),.8);pon('pop-medium-bubble',q(k,'like')+.03,.6);pon('click-snap-firm',q(k,sus)+.05,.8);pon('notification-success-ding-ding',q(k,sus)+.12,.4)
    pon('impact-heavy-firm',.06,.6);pon('bass-sub-drop-short',.08,.5);[pon('boom-hit-soft',x['t0'],.4) for x in tl[2::3]]                        # golpe inicial
    c=[x for x in tl[2:-2] if x['who']=='N' and x['t1']-x['t0']>2] or sorted([x for x in tl[2:-2] if x['who']=='N'],key=lambda x:x['t0']-x['t1'])[:3];aviso=min(c,key=lambda x:abs(x['t0']-.42*D))['t0']+.15
    if hasattr(G,'AVISO'):aviso=tl[G.AVISO]['t0']+.15 if G.AVISO>=0 else -1
    if aviso>0:pon('swish-soft',aviso,.35);pon('click-snap-firm',aviso+.75,.45);pon('click-snap-firm',aviso+1.3,.45);pon('tone-ding-high',aviso+1.35,.2)
# --- musica
m,_=librosa.load(f'{H}/musica/{EP}.mp3',sr=SR,offset=getattr(G,'DESDE',0),duration=D+1);m=np.pad(m,(0,max(0,N-len(m))))[:N]
lv=np.sqrt(np.maximum(0,U(m**2,SR)))+1e-3;m=m/np.maximum(lv,.03)*.1;m=m-.45*filt(m,[900,3200],'band') # hueco para la voz
g=np.ones(N)
for x,dx,y,dy in G.CALLA:g[int((q(*x)+dx)*SR):int((q(*y)+dy)*SR)]=.12
CL=getattr(G,'CLARA',0);e=U(abs(v),7200);s*=1-.4*CL*U(np.clip(e/.05,0,1),2400);g*=1-(.72 if CL else .5)*np.clip(e/.05,0,1);g=U(g,2400);m*=g   # CLARA=1: la voz manda
pan=np.roll(m,int(.012*SR));v*=1.5;s*=.8;m*=.8
o=np.stack([v+m+s,v+.75*m+.25*pan+s],1)[:int(D*SR)];o=np.tanh(o*1.1);o/=abs(o).max()/.95;o[-960:]*=np.linspace(1,0,960)[:,None]
sf.write(DIR+'/mezcla.wav',o,SR);bo=[float(np.sqrt((v[int(k*SR/30):int((k+1)*SR/30)+1]**2).mean())) for k in range(int(D*30)+2)];mb=np.percentile(bo,93);bo=[round(min(1,x/mb),2) for x in bo]
json.dump(dict(D=D,aviso=locals().get('aviso',-1),boca=bo,lines=tl),open(DIR+'/tiempos.json','w'),ensure_ascii=False,indent=1)
r=lambda x:round(20*np.log10(np.sqrt((x**2).mean())),1);print(EP,'dur',round(D,2),'voz',r(v),'musica',r(m),'sfx',r(s));
if '-v' in sys.argv:[print(i,x['who'],x['t0'],x['t1'],' '.join(f"{y['w']}@{y['t']-x['t0']:.2f}" for y in x['words'])) for i,x in enumerate(tl)]
