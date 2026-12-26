# control de voz en 4 procesos: python3 oye3d.py <mezcla.wav> <tiempos.json>
import sys,json,re,difflib,unicodedata,numpy as np,librosa,sherpa_onnx as s
from concurrent.futures import ProcessPoolExecutor as P
W='/home/user/taller-tmp/voz/wh/sherpa-onnx-whisper-small/small-';n=lambda x:re.sub('[^a-z]','',unicodedata.normalize('NFD',x.lower()))
def f(z):
    R=s.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='es',task='transcribe',num_threads=1);o=[]
    for i,t,y in z:
        st=R.create_stream();st.set_option('max_tokens_per_second','14');st.accept_waveform(16000,np.pad(y,(1600,6000)));R.decode_stream(st);o.append((i,difflib.SequenceMatcher(None,n(t),n(st.result.text),False).ratio(),st.result.text))
    return o
if __name__=='__main__':
    a,_=librosa.load(sys.argv[1],sr=16000);L=[(i,x['text'],a[int(max(0,x['t0']-.08)*16000):int((x['t1']+.12)*16000)]) for i,x in enumerate(json.load(open(sys.argv[2]))['lines']) if x['who']!='H']
    with P(4) as e:r=sorted(sum(e.map(f,[L[k::4] for k in range(4)]),[]))
    print('media',round(sum(x[1] for x in r)/len(r),3));[print(x) for x in r if x[1]<.88]
