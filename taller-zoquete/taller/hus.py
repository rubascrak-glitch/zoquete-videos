# Sonido «hus»: estrujon de barriga. Voces propias + soplido + goma + golpe, al ritmo ,25/,19 s.
import numpy as np,soundfile as sf,librosa,sys,os
from scipy.signal import butter,sosfilt
SR=48000
def filt(x,f,ty):return sosfilt(butter(2,f,ty,fs=SR,output='sos'),x)
def voces(V):   # «jus» con cinco voces; se guarda en sfx/hus/
    import sherpa_onnx as s
    M=V+'/st/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/';d=os.path.dirname(os.path.abspath(__file__))+'/hus';os.makedirs(d,exist_ok=True)
    T=s.OfflineTts(s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(duration_predictor=M+'duration_predictor.int8.onnx',text_encoder=M+'text_encoder.int8.onnx',vector_estimator=M+'vector_estimator.int8.onnx',vocoder=M+'vocoder.int8.onnx',tts_json=M+'tts.json',unicode_indexer=M+'unicode_indexer.bin',voice_style=M+'voice.bin'),num_threads=3)))
    for sid in (0,1,3,5,6,7,8,9):
        g=s.GenerationConfig();g.sid=sid;g.num_steps=14;g.speed=1.15;g.extra['lang']='es'
        a=T.generate('¡Jus! ¡Jus! ¡Jus!',g);y=librosa.resample(np.array(a.samples,dtype=np.float32),orig_sr=a.sample_rate,target_sr=SR);sf.write(f'{d}/{sid}.wav',y,SR,subtype='FLOAT')
        iv=librosa.effects.split(y,top_db=28,frame_length=1024,hop_length=128);f,v,_=librosa.pyin(y,fmin=65,fmax=420,sr=SR);print(sid,[(round(p/SR,2),round((q-p)/SR,2)) for p,q in iv],'tono',round(float(np.nanmedian(f[v]))) if v.any() else None)
def tiempos(n):   # 0, .25, .44, .69 ... y acelera un poco al final
    t=[0]
    for k in range(n-1):t.append(t[-1]+(.25 if k%2==0 else .19)*(1-.12*k/max(1,n-1)))
    return t
def tira(n,gente=5,seed=0):
    d=os.path.dirname(os.path.abspath(__file__))+'/hus';r=np.random.default_rng(seed);T=tiempos(n);N=int((T[-1]+.34)*SR);o=np.zeros(N+SR)
    S=[]
    for k in [5,7,0,8,3,9][:gente]:
        y,_=sf.read(f'{d}/{k}.wav');iv=librosa.effects.split(y,top_db=24,frame_length=1024,hop_length=128);iv=[(a,b) for a,b in iv if b-a>.12*SR];a,b=iv[-1];x=y[max(0,a-900):b]
        x=librosa.effects.time_stretch(x.astype(np.float32),rate=max(1,len(x)/SR/.21));x=x[:int(.24*SR)];x=x-.72*filt(x,4300,'high');x=x*np.minimum(1,np.minimum(np.arange(len(x))/150,(len(x)-np.arange(len(x)))/1500));S.append(x/np.sqrt((x**2).mean()))
    for i,t in enumerate(T):
        a=1 if i%2==0 else .82;q=int(t*SR)
        for x in S:
            j=q+int(r.uniform(0,.014)*SR);o[j:j+len(x)]+=a*.05*x*r.uniform(.8,1.1)
        z=np.arange(int(.2*SR))/SR;w=r.standard_normal(len(z))                       # soplido: h-u-s
        h=filt(w,[450,2600],'band')*np.exp(-((z-.05)/.04)**2)*1.5+filt(w,[3000,6200],'band')*np.exp(-((z-.13)/.032)**2)*.35
        f=(820 if i%2==0 else 700)*(1+.55*z/.2);g=np.sin(2*np.pi*np.cumsum(f)/SR+1.5*np.sin(2*np.pi*38*z))*np.exp(-((z-.07)/.045)**2)*.055   # goma
        b=np.sin(2*np.pi*np.cumsum(120*np.exp(-z*14)+48)/SR)*np.exp(-z*22)*.34          # golpe de barriga
        o[q:q+len(z)]+=a*(h*.42+g+b)
    o=o[:N];o=o-.5*filt(o,4800,'high');o=np.tanh(o*1.5)/1.5;return o/np.sqrt((o[abs(o)>.02]**2).mean())*.15,T
if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='prueba':x,T=tira(9);sf.write(sys.argv[2],x,SR);print(len(x)/SR,np.round(T,2))
    else:voces(sys.argv[1])
