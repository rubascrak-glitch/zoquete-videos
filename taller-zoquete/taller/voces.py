# Voces: varias tomas por frase, verificadas con un reconocedor. python3 voces.py <dir_modelos> <episodio>
import sys,os,re,json,difflib,unicodedata,importlib.util as iu,numpy as np,soundfile as sf,librosa,sherpa_onnx as s
from concurrent.futures import ProcessPoolExecutor as P
V,DIR=sys.argv[1],sys.argv[2]
sp=iu.spec_from_file_location('g',DIR+'/guion.py');G=iu.module_from_spec(sp);sp.loader.exec_module(G)
M=V+'/st/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/';W=V+'/wh/sherpa-onnx-whisper-small/small-'
SID={'N':5,'Z':7};VEL={'N':[1.26,1.3,1.34,1.22],'Z':[1.16,1.1,1.22,1.05]}
AGU=getattr(G,'AGUDO',{})   # semitonos: voz mas aguda y joven sin perder calidad (se graba mas lento y se remuestrea)
SID.update(getattr(G,'SID',{}));VEL.update(getattr(G,'VEL',{}))
NUM={'2':'dos','4':'cuatro','5':'cinco','6':'seis','7':'siete','9':'nueve','3':'tres','10':'diez','20':'veinte','50':'cincuenta','90':'noventa','100':'cien','200':'doscientos','1000':'mil','1.000':'mil','10000':'diez mil','50000':'cincuenta mil','50.000':'cincuenta mil','41':'cuarenta y uno','40':'cuarenta','600':'seiscientas','132':'ciento treinta y dos','2000':'dos mil','2.000':'dos mil','8':'ocho','1':'uno','1895':'mil ochocientos noventa y cinco','1979':'mil novecientos setenta y nueve','1420':'mil cuatrocientos veinte'}
def norm(x):
    x=re.sub(r'\d[\d.]*',lambda m:NUM.get(m[0].strip('.'),m[0]),x);x=x.lower().replace('ñ','ny');x=re.sub('[^a-z]','',unicodedata.normalize('NFD',x))
    for q,w in(('qu(?=[ei])','k'),('c(?=[ei])','s'),('z','s'),('ch','x'),('c','k'),('v','b'),('h',''),('ll','y'),('g(?=[ei])','j'),('gu(?=[ei])','g')):x=re.sub(q,w,x)   # se compara como suena, no como se escribe
    return x
DICE=getattr(G,'DICE',{})   # palabras que la voz lee mal: se le escriben como suenan (el subtitulo no cambia)
def dicho(x):
    for a,b in DICE.items():x=re.sub(r'(?<!\w)'+re.escape(a)+r'(?!\w)',b,x)
    return x
def palabras(x):return [q for q in (norm(w) for w in re.sub(r'\d[\d.]*',lambda m:NUM.get(m[0].strip('.'),m[0]),x).split()) if q]
def peor(a,b):                                                  # la palabra peor dicha de la frase
    A,Q=palabras(a),palabras(b);m=(1,'')
    for i,w in enumerate(A):
        v=Q[max(0,i-3):i+4] or [''];v=v+[x+y for x,y in zip(v,v[1:])];z=max(difflib.SequenceMatcher(None,w,q,False).ratio() for q in v)
        if z<m[0]:m=(z,w)
    return m
def ini():
    global T,R
    T=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=M+'duration_predictor.int8.onnx',text_encoder=M+'text_encoder.int8.onnx',vector_estimator=M+'vector_estimator.int8.onnx',vocoder=M+'vocoder.int8.onnx',tts_json=M+'tts.json',unicode_indexer=M+'unicode_indexer.bin',voice_style=M+'voice.bin'),num_threads=1)))
    R=s.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='es',task='transcribe',num_threads=1)
def oye(y):
    st=R.create_stream();st.set_option('max_tokens_per_second','14');st.accept_waveform(16000,np.pad(y,(3200,8000)));R.decode_stream(st);return st.result.text
def linea(z):
    i,(q,tx,*_)=z;B=None;BAJA=getattr(G,'TONO',{}).get(q,92 if q in 'ZQ' else 100)
    for k in range(getattr(G,'TOMAS',len(VEL[q]))):
        v=VEL[q][k%len(VEL[q])];g=s.GenerationConfig();g.sid=SID[q];g.num_steps=14 if k<4 else 22;K=2**(AGU.get(q,0)/12);g.speed=v*getattr(G,'VOZ',1)/K;g.extra['lang']='es'
        a=T.generate(dicho(tx),g);r=a.sample_rate;a=np.array(a.samples,dtype=np.float32);a=librosa.resample(a,orig_sr=int(r*K),target_sr=r) if K!=1 else a;y=librosa.resample(a,orig_sr=int(r*BAJA/100),target_sr=16000)
        t=oye(y);ok=difflib.SequenceMatcher(None,norm(tx),norm(t),False).ratio();pe,pw=peor(tx,t);f,vv,_=librosa.pyin(y,fmin=65,fmax=560,sr=16000);f=f[vv]
        ex=12*np.log2(np.percentile(f,90)/np.percentile(f,10)) if len(f)>5 else 0;pt=ok*30+pe*12+min(ex,14)*.35   # manda que se entienda; luego, la expresion
        if B is None or pt>B[0]:B=(pt,ok,ex,a,r,t,k+1,pe,pw)
        if k>=2 and B[1]>.985 and B[7]>.95:break
    sf.write(f'{DIR}/voz/{i:02d}.wav',B[3],B[4],subtype='FLOAT');return f'{i} {q} {B[1]:.2f} peor {B[7]:.2f} {B[8]} exp {B[2]:.0f} toma {B[6]} | {B[5]}'
if __name__=='__main__':
    os.makedirs(DIR+'/voz',exist_ok=True)
    with P(4,initializer=ini) as e:
        Q=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [i for i,x in enumerate(G.L) if x[0]!='H']
        for x in e.map(linea,[(i,G.L[i]) for i in Q]):print(x,flush=True)
