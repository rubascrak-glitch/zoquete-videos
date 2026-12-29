"""Plan de montaje de toda la cancion y montador (rellena con planos de recurso lo que falte por renderizar)."""
import sys,os,json,glob,subprocess,numpy as np
S=sys.argv[1]; FPS=24; FIN=172.3; T0,NEG=.209,60/129.2
VETO=[(6.5,10.8),(18.2,20.0),(41.5,44.5),(53.6,57.9),(61.2,63.3),(66.2,68.1),(95.3,102.8),(116.9,118.9),(123.9,128.7),(147.2,152.6)]   # aqui la mascota no canta: solo coche y circuito
POOL={'apertura':0,'lona':0,'rueda':0,'lateral':0,'persecucion':0,'pasa':0,'delante':0,'noche':0,'garaje':0,'garaje1':1,'joyas':0}; LP=72
MO=[20.66,157.32,28.08,131.99,153.03,144.36,34.24,162.95,32.95,24.95,120.86,146.2]
def plan():
    c=[float(x) for x in open(S+'/cortes.txt').read().split()]; W=json.load(open(S+'/letra.json')); L={}
    for w in W: a=L.setdefault(w['linea'],[w['ini'],w['fin']]); a[1]=w['fin']
    snap=lambda t: T0+round((t-T0)/(NEG/2))*NEG/2; C=[0]
    for t in sorted({round(snap(x),3) for x in c if x<FIN-1.2}):
        while t-C[-1]>2.5: C.append(round(snap(C[-1]+min(2.3,(t-C[-1])/2+.1)),3))
        if t-C[-1]>=1.3: C.append(t)
    while FIN-C[-1]>2.6: C.append(round(snap(C[-1]+2.3),3))
    C.append(FIN); f=[round(t*FPS) for t in C]; out=[]; racha=0; ip=0; ic=0; uso={k:0 for k in POOL}; cic=['patio2:0','pista_canta:0','conduce:0','patio:0','patio2:1','parabrisas:0','cenital:0','patio2:2','pista_canta:1','patio:1','conduce:0','patio2:3','patio:2']
    ini=['apertura','apertura','garaje','lona','garaje1']; orden=['lateral','rueda','noche','persecucion','lona','delante','garaje1','pasa','joyas','garaje']
    for i,(a,b) in enumerate(zip(f[:-1],f[1:])):
        t,u=a/FPS,b/FPS; veto=any(t<y and u>x for x,y in VETO); voz=sum(max(0,min(u,y)-max(t,x)) for x,y in L.values())/(u-t)
        if t>9 and not veto and voz>.5 and racha<2 and u<158:
            e,v=cic[ic%len(cic)].split(':'); out.append(dict(i=i,a=a,b=b,escena=e,var=int(v),ref=MO[ic%len(MO)],ts=t,clip=f'c{i:03d}')); ic+=1; racha+=1
        else:
            racha=0
            if i<len(ini): k=ini[i]
            else:
                while True:
                    k=orden[ip%len(orden)]; ip+=1
                    if not(veto and k=='joyas'): break
            if u>FIN-5: k='apertura'
            n=b-a; d=[0,LP-n][uso[k]%2] if n<LP else 0; uso[k]+=1
            if k=='pasa': d=max(0,min(LP-n,44-int(n*.5)))      # que el coche cruce en mitad del plano
            out.append(dict(i=i,a=a,b=b,clip='p_'+k,off=d))
    return out
def trabajos(P):
    J=[(k.rstrip('1'),f'p_{k}',LP,13.0,0,v,1) for k,v in POOL.items()]; return J+[(p['escena'],p['clip'],p['b']-p['a'],p['ts'],p['ref'],p['var'],0) for p in P if 'escena' in p]
def rotulo(txt,sub,h=720):
    from PIL import Image,ImageDraw,ImageFont
    fs=[x for x in subprocess.run(['fc-list',':bold','file'],capture_output=True,text=True).stdout.replace(': ','').split('\n') if x]; pr=[x for x in fs if any(q in x for q in('LiberationSans-BoldItalic','DejaVuSans-BoldOblique','Bold'))]; pr.sort(key=lambda x:('Mono' in x or 'mono' in x,'BoldItalic' not in x and 'BoldOblique' not in x)); im=Image.new('RGBA',(1280,h)); d=ImageDraw.Draw(im); pr=[x for q in('InterDisplay-BoldItalic','Inter-BoldItalic','LiberationSans-BoldItalic') for x in fs if q in x]+pr; f=ImageFont.truetype(pr[0],118); g=ImageFont.truetype(pr[0],26); w=d.textlength(txt,font=f); t=Image.new('RGBA',(int(w)+20,150)); ImageDraw.Draw(t).text((10,5),txt,font=f,fill='white'); t=t.resize((int(t.width*1.25),105)); im.alpha_composite(t,((1280-t.width)//2,int(h*.40))); d.text(((1280-d.textlength(sub,font=g))/2,int(h*.40)+125),sub,font=g,fill='white'); return np.asarray(im).astype(float)
def monta(P,song,out,dirs):
    from skimage.io import imread; from skimage.transform import resize; from color import grade
    import re; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1280x720','-r','24','-i','-','-i',song,'-t',str(FIN),'-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','256k','-movflags','+faststart',out],stdin=subprocess.PIPE)
    ex=lambda c,k: next((f'{d}/{c}_{k:04d}.png' for d in dirs if os.path.exists(f'{d}/{c}_{k:04d}.png')),None); cache={}; falta=0; ti=rotulo('DAYTONA','RUBAS EL MEJOR'); hay=[k for k in POOL if ex('p_'+k,LP-1)]
    def lee(f):
        if f not in cache:
            if len(cache)>900: cache.pop(next(iter(cache)))
            im=grade(imread(f),len(cache)); from PIL import Image; cache[f]=np.asarray(Image.fromarray(im).resize((1280,720),Image.LANCZOS))
        return cache[f]
    n=0
    for p in P:
        N=p['b']-p['a']; c,o=p['clip'],p.get('off',0)
        if not ex(c,o+N-1): falta+=1; c='p_'+hay[p['i']%len(hay)]; o=max(0,min(LP-N,(p['i']*7)%20))
        for k in range(N):
            im=lee(ex(c,min(o+k,LP-1) if c[0]=='p' else k)).astype(float); t=n/FPS; a=max(0,min(1,(t-1.2)/.5,(4.4-t)/.4)) if t<5 else max(0,min(1,(t-(FIN-3.6))/.6)) if t>FIN-3.6 else 0
            if a: im=im*(1-.55*a); im=im*(1-ti[...,3:]/255*a)+ti[...,:3]*ti[...,3:]/255*a
            im=im*min(1,t/.8,(FIN-t)/1.2); ff.stdin.write(np.clip(im,0,255).astype(np.uint8).tobytes()); n+=1
    ff.stdin.close(); ff.wait(); print('montado',n,'fotogramas; tomas pendientes',falta)
if __name__=='__main__':
    P=plan(); m=sys.argv[2]
    if m=='resumen': J=trabajos(P); print(len(P),'planos',sum('escena' in p for p in P),'cantando',sum(j[2] for j in J),'fotogramas'); [print(round(p['a']/24,2),p['b']-p['a'],p.get('escena',p['clip'])) for p in P[:40]]
    if m=='trabajos': [print(e,f'{S}/v1/{c}',n,round(t,3),r,v,q,sys.argv[3],sys.argv[4]) for e,c,n,t,r,v,q in trabajos(P)]
    if m=='monta': sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); monta(P,sys.argv[3],sys.argv[4],[S+'/v1'])
