"""Subtítulos incrustados: frases cortas con cifras en número y tiempos ajustados a las pausas reales de la voz.
Uso: python captions.py S salida.json [salida.srt]"""
import sys,json,re,numpy as np
from scipy.io import wavfile
S,out=sys.argv[1:3];MAX=25
NUM=[('mil seiscientos setenta','1.670'),('mil doscientos setenta','1.270'),('cinco mil quinientos','5.500'),('cuarenta mil','40.000'),('treinta y nueve mil','39.000'),('diez mil','10.000'),('mil novecientos noventa y nueve','1999'),('dos mil diez','2010'),('seiscientos veinte millones','620 millones'),('doscientos cuarenta','240'),('quinientos','500'),('veintiún','21'),('veintidós','22'),('setenta kilos','70 kilos'),('cuarenta grados','40 grados'),('kilómetros por hora','km/h')]
import os
if 'NUMS' in os.environ:NUM=[tuple(x) for x in json.load(open(os.environ['NUMS']))]  # cifras de cada vídeo
sr,v=wavfile.read(S+'/out/voz.wav');v=v.astype('f4');v=v[:,0] if v.ndim>1 else v;h=int(sr*.01);n=len(v)//h;e=np.sqrt((v[:n*h].reshape(n,h)**2).mean(1));e/=np.percentile(e,95);calla=e<.06
pausas=[];i=0
while i<n:
    if calla[i]:
        j=i
        while j<n and calla[j]:j+=1
        if j-i>=7:pausas.append((i*.01,j*.01))
        i=j
    else:i+=1
FLOJAS=set('el la los las un una unos unas de del al a en y o que con por para sin se te me mi tu su lo le más muy casi es no si donde como hasta solo cada nos mil esa ese esas esos esta este sus tus ha qué toda sobre han hay hacia alguien alrededor porque quien va van'.split())
def fichas(f):
    # (texto en pantalla, peso hablado)
    for a,b in sorted(NUM,key=lambda q:-len(q[0])):f=re.sub(r'(?i)\b'+a+r'\b',lambda m:'\x01'+b.replace(' ','\x02')+'\x03'+str(len(a))+'\x04',f)
    r=[]
    for w in f.split():
        m=re.search('\x01(.*)\x03(\\d+)\x04(.*)',w)
        t,p=((w[:w.index('\x01')]+m[1].replace('\x02',' ')+m[3],int(m[2])) if m else (w,len(w)));r.append((t,p+1+(7 if t[-1] in'.?!' else 3.5 if t[-1]==',' else 0)))
    return r
def parte(F):
    n=len(F);INF=1e9;best=[(0,None)]+[(INF,None)]*n
    for j in range(1,n+1):
        for i in range(j):
            t=' '.join(x[0] for x in F[i:j])
            if len(t)>MAX and j-i>1:continue
            if any(x[0][-1] in '.?!' for x in F[i:j-1]):continue
            fin=F[j-1][0];c=3+(MAX-len(t))**2*.010+(0 if fin[-1] in'.?!,' else 15 if j<n and re.sub(r'\W','',fin.lower()) in FLOJAS else 1.6)+(6 if j-i==1 and n>2 and fin[-1] not in '.?!' else 0)
            if j<n and re.match(r'^\d',fin):c+=6
            if best[i][0]+c<best[j][0]:best[j]=(best[i][0]+c,i)
    r=[];j=n
    while j:i=best[j][1];r.append((i,j));j=i
    return r[::-1]
C=[]
for p in json.load(open(S+'/out/linea.json'))['planos']:
    for f,(a,d) in zip(p['frases'],p['lin']):
        F=fichas(f);G=parte(F);W=np.array([sum(x[1] for x in F[i:j]) for i,j in G],float);W[-1]-=7*(F[-1][0][-1] in '.?!');a0=p['t0']+a;T=np.concatenate([[0],np.cumsum(W)/W.sum()*d])+a0
        ini=list(T[:-1]);fin=list(T[1:])
        for k in range(1,len(G)):
            if F[G[k][0]-1][0][-1] in '.?!,':
                q=[z for z in pausas if a0+.1<z[0]<a0+d-.05 and abs((z[0]+z[1])/2-T[k])<.55 and z[0]>ini[k-1]+.25]
                if q:z=min(q,key=lambda z:abs((z[0]+z[1])/2-T[k])-(z[1]-z[0])*.8);fin[k-1]=z[0]+.06;ini[k]=z[1]-.04
        for (i,j),x,y in zip(G,ini,fin):C.append([round(float(x),3),round(float(max(y,x+.25)),3),' '.join(w[0] for w in F[i:j])])
for k in range(len(C)-1):
    # se mantiene hasta la siguiente si el hueco es corto, para que no parpadee
    g=C[k+1][0]-C[k][1]
    C[k][1]=C[k+1][0] if g<.35 else C[k][1]+.25
# un subtítulo demasiado breve no se lee: se le da tiempo quitándoselo a los vecinos
for k in range(len(C)):
    q=.42-(C[k][1]-C[k][0])
    if q>0:
        a=min(q,max(0,(C[k-1][1]-C[k-1][0]-.5) if k else 0));C[k][0]-=a
        if k:C[k-1][1]=min(C[k-1][1],C[k][0])
        if q-a>0 and k+1<len(C):C[k][1]+=q-a;C[k+1][0]=max(C[k+1][0],C[k][1])
C=[[round(a,3),round(b,3),x] for a,b,x in C]
json.dump(C,open(out,'w'),ensure_ascii=False,indent=0)
if len(sys.argv)>3:
    ts=lambda t:'%02d:%02d:%02d,%03d'%(t//3600,t%3600//60,t%60,round(t%1*1000)%1000)
    open(sys.argv[3],'w').write('\n'.join(f'{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n' for i,(a,b,t) in enumerate(C)))
d=[b-a for a,b,_ in C];print(len(C),'subtítulos; duración mín/mediana/máx',min(d),round(float(np.median(d)),2),max(d),'| más largo',max(len(t) for *_,t in C),'| solapes',sum(C[k][1]>C[k+1][0]+1e-6 for k in range(len(C)-1)))
