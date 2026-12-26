# Voces: varias tomas por frase, verificadas con un reconocedor. python3 voces.py <dir_modelos> <episodio>
import sys,os,re,json,difflib,unicodedata,importlib.util as iu,numpy as np,soundfile as sf,librosa,sherpa_onnx as s
from concurrent.futures import ProcessPoolExecutor as P
V,DIR=sys.argv[1],sys.argv[2]
sp=iu.spec_from_file_location('g',DIR+'/guion.py');G=iu.module_from_spec(sp);sp.loader.exec_module(G)
M=V+'/st/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/';W=V+'/wh/sherpa-onnx-whisper-small/small-'
SID={'N':5,'Z':7};VEL={'N':[1.26,1.3,1.34,1.22],'Z':[1.16,1.1,1.22,1.05]}
AGU=getattr(G,'AGUDO',{})   # semitonos: voz mas aguda y joven sin perder calidad (se graba mas lento y se remuestrea)
SID.update(getattr(G,'SID',{}));VEL.update(getattr(G,'VEL',{}))
NUM={'41':'cuarenta y uno','40':'cuarenta','600':'seiscientas','132':'ciento treinta y dos','2000':'dos mil','2.000':'dos mil','8':'ocho','1':'uno','1895':'mil ochocientos noventa y cinco','1979':'mil novecientos setenta y nueve','1420':'mil cuatrocientos veinte'}
def norm(x):
    x=re.sub(r'\d[\d.]*',lambda m:NUM.get(m[0].strip('.'),m[0]),x);x=unicodedata.normalize('NFD',x.lower());return re.sub('[^a-z]','',x)
def ini():
    global T,R
    T=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=M+'duration_predictor.int8.onnx',text_encoder=M+'text_encoder.int8.onnx',vector_estimator=M+'vector_estimator.int8.onnx',vocoder=M+'vocoder.int8.onnx',tts_json=M+'tts.json',unicode_indexer=M+'unicode_indexer.bin',voice_style=M+'voice.bin'),num_threads=1)))
    R=s.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='es',task='transcribe',num_threads=1)
def linea(z):
    i,(q,tx,*_)=z;B=None
    for k,v in enumerate(VEL[q]):
        g=s.GenerationConfig();g.sid=SID[q];g.num_steps=14;K=2**(AGU.get(q,0)/12);g.speed=v*getattr(G,'VOZ',1)/K;g.extra['lang']='es'
        a=T.generate(tx,g);r=a.sample_rate;a=np.array(a.samples,dtype=np.float32);a=librosa.resample(a,orig_sr=int(r*K),target_sr=r) if K!=1 else a;y=librosa.resample(a,orig_sr=r,target_sr=16000)
        st=R.create_stream();st.set_option('max_tokens_per_second','14');st.accept_waveform(16000,np.pad(y,(3200,8000)));R.decode_stream(st);t=st.result.text
        ok=difflib.SequenceMatcher(None,norm(tx),norm(t),False).ratio();f,vv,_=librosa.pyin(y,fmin=65,fmax=420,sr=16000);f=f[vv]
        ex=12*np.log2(np.percentile(f,90)/np.percentile(f,10)) if len(f)>5 else 0;pt=min(ok,.97)*30+min(ex,14)*.35
        if B is None or pt>B[0]:B=(pt,ok,ex,a,r,t,k+1)
        if k>=2 and B[1]>.93:break
    sf.write(f'{DIR}/voz/{i:02d}.wav',B[3],B[4],subtype='FLOAT');return f'{i} {q} {B[1]:.2f} exp {B[2]:.0f} toma {B[6]} | {B[5]}'
if __name__=='__main__':
    os.makedirs(DIR+'/voz',exist_ok=True)
    with P(4,initializer=ini) as e:
        Q=[int(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else [i for i,x in enumerate(G.L) if x[0]!='H']
        for x in e.map(linea,[(i,G.L[i]) for i in Q]):print(x,flush=True)
