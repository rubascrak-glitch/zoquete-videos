import numpy as np, soundfile as sf, json, re, sys
from scipy.signal import resample_poly, butter, sosfilt
from kokoro_onnx import Kokoro
T=sys.argv[1]; SR=24000*2
k=Kokoro(T+'/kokoro-v1.0.onnx',T+'/voices-v1.0.bin'); rng=np.random.default_rng(7)
import importlib.util as iu
sp_=iu.spec_from_file_location('g',sys.argv[2]+'/guion.py');GG=iu.module_from_spec(sp_);sp_.loader.exec_module(GG);L=GG.L;DIR=sys.argv[2]
def trim(a):
    i=np.where(abs(a)>.012)[0];return a[max(0,i[0]-300):i[-1]+900]
t=.0;tl=[];V=[]
for who,tx,sp,gap,*cap in L:
    if who=='N': a,_=k.create(tx,voice='em_alex',speed=sp,lang='es-419');a=trim(a);a=resample_poly(a,2,1)
    else:
        a,_=k.create(tx,voice='em_santa',speed=sp*1.12,lang='es-419');a=trim(a);a=resample_poly(a,9,4) # mas grave
    a=a/np.sqrt((a[abs(a)>.02]**2).mean())*.14;a=np.tanh(a*1.5)/1.5
    d=len(a)/SR;w=tx.split();c=np.array([len(re.sub(r'\W','',x))+1.6+(2.5 if re.search(r'[.,:!?]$',x) else 0) for x in w],float);e=np.concatenate([[0],np.cumsum(c)/c.sum()*d])
    pw=[i for i,x in enumerate(w[:-1]) if re.search(r'[.,:!?]$',x)]
    en=np.convolve(abs(a),np.ones(960)/960,'same')<.012;ed=np.flatnonzero(np.diff(np.r_[0,en.astype(int),0]));ru=[(p,r) for p,r in zip(ed[::2],ed[1::2]) if p>2000 and r<len(a)-2000 and r-p>SR*.04]
    if pw and len(ru)>=len(pw):
        ru=sorted(sorted(ru,key=lambda z:z[0]-z[1])[:len(pw)]);cut=[(0,0)]+[(p/SR,r/SR) for p,r in ru]+[(d,d)];ix=[0]+[p+1 for p in pw]+[len(w)]
        for g in range(len(ix)-1):
            c2=c[ix[g]:ix[g+1]].copy();c2[-1]=max(1,c2[-1]-2.5);z0,z1=cut[g][1],cut[g+1][0]
            e[ix[g]:ix[g+1]]=z0+np.concatenate([[0],np.cumsum(c2)[:-1]])/c2.sum()*(z1-z0)
    elif pw:print('sin pausas claras',tx)
    tl.append(dict(who=who,text=tx,t0=round(t,3),t1=round(t+d,3),end=round(t+d+gap,3),words=[dict(w=x,t=round(t+e[i],3)) for i,x in enumerate(cap[0].split() if cap else w)]))
    V.append((t,a));t+=d+gap
D=t;N=int(D*SR)+SR;v=np.zeros(N);m=np.zeros(N);s=np.zeros(N)
for a0,a in V:i=int(a0*SR);v[i:i+len(a)]+=a
env=lambda n,d:np.exp(-np.arange(n)/SR/d)
tt=lambda d:np.arange(int(d*SR))/SR
def put(b,at,x,g=1):
    i=int(max(0,at)*SR);x=x[:max(0,len(b)-i)];b[i:i+len(x)]+=x*g
def filt(x,f,ty):return sosfilt(butter(2,f,ty,fs=SR,output='sos'),x)
noise=lambda d:rng.standard_normal(int(d*SR))
swp=lambda f0,f1,d:np.sin(2*np.pi*np.cumsum(np.linspace(f0,f1,int(d*SR)))/SR)
# --- efectos (sintetizados)
def pop(f=500):return swp(f,f*2.1,.07)*env(int(.07*SR),.025)
def whoosh(d=.32):
    x=noise(d);n=len(x);o=np.zeros(n);B=8
    for j in range(B):
        q=slice(j*n//B,(j+1)*n//B);f=400+2800*np.sin(np.pi*(j+.5)/B);o[q]=filt(x,[f*.6,f*1.5],'band')[q]
    return o*np.sin(np.pi*np.arange(n)/n)**1.5
def thud():
    n=int(.35*SR);return swp(130,38,.35)*env(n,.1)+.4*filt(noise(.35),700,'low')*env(n,.03)
def boing(d=.5):
    x=tt(d);return np.sin(2*np.pi*(190*x+14*np.sin(2*np.pi*11*x)*np.exp(-x*5)))*np.exp(-x*6)
def ding(f=1320,d=.7):
    x=tt(d);return (np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*2.76*x)*np.exp(-x*9)+.6*np.sin(2*np.pi*f*1.5*x))*np.exp(-x*6)
def drill(d):
    x=tt(d);f=95+25*np.sin(2*np.pi*3*x);y=np.sign(np.sin(2*np.pi*np.cumsum(f)/SR))*.4+.3*filt(noise(d),[1500,4500],'band');return filt(y,3500,'low')*np.minimum(1,np.minimum(x*12,(d-x)*8))
def crick():
    x=tt(.5);return np.sin(2*np.pi*4300*x)*(np.sin(2*np.pi*24*x)>0.1)*np.sin(np.pi*x/.5)
def tromb():
    o=[]
    for f,d in((311,.17),(294,.17),(277,.17),(233,.55)):
        x=tt(d);ff=f*(1+.02*np.sin(2*np.pi*6*x)*(d>.3));p=2*np.pi*np.cumsum(ff)/SR;o.append(sum(np.sin(p*h)/h for h in range(1,7))*np.minimum(1,x*40)*np.minimum(1,(d-x)*18))
    return np.concatenate(o)*.5
def crack():
    o=np.zeros(int(.35*SR))
    for z in(0,.05,.09,.17,.24):put(o,z,noise(.03)*env(int(.03*SR),.006))
    return o
def rise(d):return swp(220,900,d)*np.linspace(.1,1,int(d*SR))**1.5
def scratch():return filt(noise(.28),[600,3000],'band')*abs(np.sin(2*np.pi*7*tt(.28)))
def q(i,w=None):
    if w is None:return tl[i]['t0']
    if w=='fin':return tl[i]['t1']
    return next(x['t'] for x in tl[i]['words'] if w in x['w'].lower())
for i,x in enumerate(tl):
    if x['who']=='Z':put(s,x['t0']-.16,whoosh(.26),.45);put(s,x['t0']-.01,pop(380),.35)
    elif i:put(s,x['t0']-.14,whoosh(.24),.3)
def splash():return filt(noise(.5),[700,5000],'band')*np.exp(-tt(.5)*7)
def freeze():return sum(np.pad(ding(f0,.5)*.4,(int(z*SR),int((.4-z)*SR))) for f0,z in((2093,0),(2637,.07),(3136,.14),(4186,.21)))
def wind(d=1.2):return filt(noise(d),[300,1200],'band')*np.sin(np.pi*np.linspace(0,1,int(d*SR)))
def hit():return np.concatenate([noise(.004),np.zeros(100)])if 0 else thud()*.7+np.pad(filt(noise(.05),[1200,5000],'band')*env(int(.05*SR),.01),(0,int(.35*SR)-int(.05*SR)))
def magic():return sum(np.pad(ding(f0,.4)*.35,(int(z*SR),int((.4-z)*SR))) for f0,z in((1047,0),(1319,.06),(1568,.12),(2093,.18)))
def clac():return hit()*.6+np.pad(hit()*.5,(0,0))
def bonk():return swp(620,240,.35)*env(int(.35*SR),.07)+.5*thud()
FX=dict(clac=clac,bonk=bonk,pop=pop,whoosh=whoosh,thud=thud,boing=boing,ding=ding,crick=crick,tromb=tromb,crack=crack,scratch=scratch,splash=splash,freeze=freeze,wind=wind,hit=hit,magic=magic,rise=lambda:rise(.7),drill=lambda:drill(.7))
for c in GG.SFX:
    n,i,w,off,gain=c[:5]
    for r in range(c[5] if len(c)>5 else 1):put(s,q(i,w)+off+r*(c[6] if len(c)>6 else 0),FX[n](),gain)
# --- musica original, 138 ppm
bpm=GG.BPM;b=60/bpm;ROOT=GG.ROOT
f=lambda n:440*2**((n-69)/12)
def pluck(n,d=.22):x=tt(d);return (np.sin(2*np.pi*f(n)*x)+.45*np.sin(4*np.pi*f(n)*x)+.2*np.sin(6*np.pi*f(n)*x))*np.exp(-x*16)
def bass(n,d=.2):x=tt(d);return np.tanh(2.2*np.sin(2*np.pi*f(n)*x))*np.exp(-x*8)
def kick():return swp(150,42,.2)*env(int(.2*SR),.06)
def clap():return filt(noise(.14),[900,3800],'band')*env(int(.14*SR),.035)
def hat():return filt(noise(.05),7000,'high')*env(int(.05*SR),.012)
MEL=GG.MEL
quiet=[(q(*x)+dx,q(*y)+dy) for x,dx,y,dy in GG.CALLA]
n=0
while n*b/2<D:
    a0=n*b/2;bar=(n//8)%4;st=n%8
    if not any(x<=a0<y for x,y in quiet):
        if st%2==0:put(m,a0,kick(),.55)
        if st in(2,6):put(m,a0,clap(),.4)
        put(m,a0,hat(),.18);put(m,a0,bass(ROOT[bar]-12+(12 if st%2 else 0)),.26)
        z=MEL[bar][st]
        if z:put(m,a0,pluck(z),.2)
        if st in(3,7):put(m,a0,pluck(ROOT[bar]+24),.1);put(m,a0,pluck(ROOT[bar]+31),.1)
    elif st==0:put(m,a0,pluck(ROOT[bar]+12,.4),.12)
    n+=1
e=np.convolve(abs(v),np.ones(4800)/4800,'same');duck=1-.55*np.clip(e/.05,0,1)
pan=np.roll(m,int(.011*SR))
mixL=v*1.55+m*.42*duck+s*.62;mixR=v*1.55+(m*.7+pan*.3)*.42*duck+s*.62
out=np.stack([mixL,mixR],1)[:int(D*SR)];out=np.tanh(out*1.1);out/=abs(out).max()/.95
sf.write(DIR+'/mezcla.wav',out,SR);json.dump(dict(D=D,lines=tl),open(DIR+'/tiempos.json','w'),ensure_ascii=False,indent=1)
print('duracion',round(D,2));[print(i,x['who'],x['t0'],x['t1'],x['text']) for i,x in enumerate(tl)]
r=lambda x:20*np.log10(np.sqrt((x**2).mean()));print('voz',r(v*1.55),'musica',r(m*.42*duck),'sfx',r(s*.62))
