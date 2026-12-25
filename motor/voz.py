"""voz.txt -> voz.wav + linea.json (tiempos de cada plano y frase) + subtítulos.srt
uso: python3 motor/voz.py videos/XX carpeta_modelo_supertonic carpeta_salida [linea_vieja.json plano,plano]
Los planos del final conservan los tiempos de linea_vieja (para no repetir imágenes ya calculadas).
VOZ y VEL se cambian por entorno. Cada frase se guarda en salida/frases: solo se regraban las que cambian."""
import sys,json,os,hashlib,subprocess
import numpy as np, soundfile as sf, sherpa_onnx
vid,mod,out=sys.argv[1:4]; mod+='/'; VOZ=int(os.environ.get('VOZ',5)); VEL=float(os.environ.get('VEL',1.12)); os.makedirs(out,exist_ok=True)
FIJOS={}
if len(sys.argv)>5: FIJOS={p['id']:p for p in json.load(open(sys.argv[4]))['planos'] if p['id'] in sys.argv[5].split(',')}
c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(
  duration_predictor=mod+'duration_predictor.int8.onnx',text_encoder=mod+'text_encoder.int8.onnx',vector_estimator=mod+'vector_estimator.int8.onnx',
  vocoder=mod+'vocoder.int8.onnx',tts_json=mod+'tts.json',unicode_indexer=mod+'unicode_indexer.bin',voice_style=mod+'voice.bin'),num_threads=int(os.environ.get('HILOS',1))))
tts=sherpa_onnx.OfflineTts(c)
shots=[]
for l in open(vid+'/voz.txt',encoding='utf8'):
    l=l.strip()
    if not l: continue
    if l[0]=='#':
        _,n,p=l.split(); shots.append(dict(id=n,pausa=float(p),frases=[]))
    else: shots[-1]['frases'].append(l)
SR=tts.sample_rate
os.makedirs(out+'/frases',exist_ok=True)
def di(f,vel=VEL):
    h=out+'/frases/'+hashlib.md5(f'{f}|{VOZ}|{vel:.3f}'.encode()).hexdigest()+'.npy'
    if os.path.exists(h): return np.load(h)
    g=sherpa_onnx.GenerationConfig(); g.sid=VOZ; g.speed=vel; g.num_steps=16; g.extra={'lang':'es'}
    x=np.array(tts.generate(f,g).samples,np.float32); ok=np.where(np.abs(x)>0.012)[0]
    x=x[max(0,ok[0]-int(.02*SR)):ok[-1]+int(.06*SR)]; np.save(h[:-4]+f'.{os.getpid()}.tmp.npy',x); os.replace(h[:-4]+f'.{os.getpid()}.tmp.npy',h); return x
if 'PARTE' in os.environ:
    n=int(os.environ['PARTE'])
    for f in [f for s in shots for f in s['frases']][n::4]: di(f)
    sys.exit()
for q in [subprocess.Popen([sys.executable]+sys.argv,env={**os.environ,'PARTE':str(n)}) for n in range(4)]: assert q.wait()==0
buf=[]; t=0.0; srt=[]
def sil(s):
    global t; buf.append(np.zeros(int(s*SR),np.float32)); t+=int(s*SR)/SR
for i,s in enumerate(shots):
    s['t0']=t; s['lin']=[]
    if i==0: sil(0.35)
    if s['id'] in FIJOS:
        v=FIJOS[s['id']]
        for k,f in enumerate(s['frases']):
            sil(max(0,s['t0']+v['lin'][k][0]-t)); x=di(f); tope=v['lin'][k][1]+.35
            if len(x)/SR>tope: x=di(f,VEL*len(x)/SR/tope)
            s['lin'].append([round(t-s['t0'],3),round(len(x)/SR,3)]); srt.append((t,t+len(x)/SR,f)); buf.append(x); t+=len(x)/SR
        sil(s['t0']+v['dur']-t); s['dur']=t-s['t0']; continue
    for k,f in enumerate(s['frases']):
        x=di(f)
        s['lin'].append([round(t-s['t0'],3),round(len(x)/SR,3)]); srt.append((t,t+len(x)/SR,f))
        buf.append(x); t+=len(x)/SR
        if k<len(s['frases'])-1: sil(0.24)
    sil(s['pausa']*.95); s['dur']=t-s['t0']
v=np.concatenate(buf); v=v/np.abs(v).max()*0.9; sf.write(out+'/voz_cruda.wav',v,SR)
# acabado: cuerpo limpio, presencia, eses controladas y volumen parejo
subprocess.run(['ffmpeg','-y','-loglevel','error','-i',out+'/voz_cruda.wav','-af','highpass=f=75,equalizer=f=220:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1.1:g=2.5,treble=g=2:f=9000,deesser=i=0.25,acompressor=threshold=-20dB:ratio=3.5:attack=6:release=90:makeup=3,alimiter=limit=0.89:level=false','-ar',str(SR),out+'/voz.wav'],check=True)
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
