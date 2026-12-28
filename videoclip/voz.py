"""Sincronia de labios: formas de boca por letra (alineacion de la letra) moduladas por la energia de la voz."""
import sys,json,numpy as np,soundfile as sf
from scipy.ndimage import gaussian_filter1d as g
S=sys.argv[1]; x,sr=sf.read(S+'/voz44.wav'); T=np.arange(0,len(x)/sr,1/24); h=sr//100; e=np.sqrt(np.array([np.mean(x[i:i+h*2]**2) for i in range(0,len(x)-h*2,h)])); t=np.arange(len(e))/100+.01; e=g(e,1.6); r=np.percentile(e[e>np.percentile(e,50)],70); env=np.clip(np.interp(T,t,e)/r,0,1.25)
F={'a':(1,.0),'á':(1,.0),'e':(.68,.0),'é':(.7,.0),'i':(.38,.0),'í':(.4,.0),'o':(.66,.85),'ó':(.7,.85),'u':(.34,1),'ú':(.36,1),'m':(0,.1),'b':(.02,.1),'p':(0,.1),'v':(.08,0),'f':(.08,0),'l':(.36,0),'r':(.30,.2),'j':(.42,0),'g':(.36,.1),'h':(.4,0)}
A=np.full(len(T),np.nan); O=A.copy(); P=[]; W=json.load(open(S+'/letra.json')); conf={}
for w in W: conf.setdefault(w['linea'],[]).append(w['conf'])
for w in W:
    if np.mean(conf[w['linea']])<.2: continue
    q=[(l[1]+.01,)+F.get(l[0],(.26,0)) for l in w['letras']]; P+= [(q[0][0]-.09,.05,0)]+q+[(max(w['fin'],q[-1][0])+.14,.05,0)]
P=np.array(sorted(P)); fa,fo=np.interp(T,P[:,0],P[:,1]),np.interp(T,P[:,0],P[:,2]); d=np.min(np.abs(T[:,None]-P[None,:,0]),1); k=np.clip((.5-d)/.2,0,1)
ab=k*np.clip(fa*(.35+.75*np.clip(env*1.5,0,1)),0,1)*(env>.05)+(1-k)*.8*np.clip(env,0,1); v=dict(np.load(S+'/voz.npz')); v.update(abrir=np.clip(g(ab,.55)*1.1,0,1),o=g(k*fo,.7)); np.savez(S+'/voz.npz',**v); print(v['abrir'][495:545].round(1))
