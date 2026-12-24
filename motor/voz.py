"""voz.txt -> voz.wav + linea.json (tiempos de cada plano y frase) + subtítulos.srt
uso: python3 motor/voz.py videos/XX carpeta_modelo_piper carpeta_salida"""
import sys,json,glob,os,re
import numpy as np, soundfile as sf, sherpa_onnx
vid,mod,out=sys.argv[1:4]; os.makedirs(out,exist_ok=True)
onnx=glob.glob(mod+'/*.onnx')[0]
c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(vits=sherpa_onnx.OfflineTtsVitsModelConfig(
  model=onnx,tokens=mod+'/tokens.txt',data_dir=mod+'/espeak-ng-data',noise_scale=0.6,noise_scale_w=0.7,length_scale=1.0),num_threads=4),max_num_sentences=1)
tts=sherpa_onnx.OfflineTts(c)
shots=[]
for l in open(vid+'/voz.txt',encoding='utf8'):
    l=l.strip()
    if not l: continue
    if l[0]=='#':
        _,n,p=l.split(); shots.append(dict(id=n,pausa=float(p),frases=[]))
    else: shots[-1]['frases'].append(l)
SR=None; buf=[]; t=0.0; srt=[]
def sil(s):
    global t; buf.append(np.zeros(int(s*SR),np.float32)); t+=int(s*SR)/SR
for i,s in enumerate(shots):
    s['t0']=t; s['lin']=[]
    for k,f in enumerate(s['frases']):
        a=tts.generate(f,sid=0,speed=0.85)
        if SR is None: SR=a.sample_rate; s['t0']=0; sil(0.35)
        x=np.array(a.samples,np.float32)
        ok=np.where(np.abs(x)>0.012)[0]; x=x[max(0,ok[0]-int(.03*SR)):ok[-1]+int(.09*SR)]
        s['lin'].append([round(t-s['t0'],3),round(len(x)/SR,3)]); srt.append((t,t+len(x)/SR,f))
        buf.append(x); t+=len(x)/SR
        if k<len(s['frases'])-1: sil(0.5)
    sil(s['pausa']*1.5); s['dur']=t-s['t0']
v=np.concatenate(buf); v=v/np.abs(v).max()*0.9; sf.write(out+'/voz.wav',v,SR)
h=SR//24; n=len(v)//h; env=np.sqrt((v[:n*h].reshape(n,h)**2).mean(1)); env=np.clip(env/np.percentile(env,95),0,1)
json.dump(dict(total=t,planos=shots,env=[round(float(e),2) for e in env]),open(out+'/linea.json','w'),ensure_ascii=False)
def ts(x): return '%02d:%02d:%02d,%03d'%(x//3600,x//60%60,x%60,x*1000%1000)
with open(vid+'/subtitulos.srt','w',encoding='utf8') as o:
    n=1
    for a,b,f in srt:
        w=f.split(); cs=[];cur=''
        for p in w:
            if len(cur)+len(p)>74: cs.append(cur);cur=''
            cur=(cur+' '+p).strip()
        cs.append(cur); L=sum(map(len,cs)); u=a
        for q in cs:
            e=u+(b-a)*len(q)/L; o.write(f'{n}\n{ts(u)} --> {ts(e)}\n{q}\n\n'); n+=1; u=e
print('total %.1f s = %d:%02d'%(t,t//60,t%60), 'palabras',sum(len(f.split()) for s in shots for f in s['frases']),'planos',len(shots))
for s in shots: print(s['id'],round(s['t0'],1),round(s['dur'],1),end=' | ')
