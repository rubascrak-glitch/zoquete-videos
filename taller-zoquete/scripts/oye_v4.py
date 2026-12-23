import sys
import sherpa_onnx as s,subprocess,numpy as np,json,re,difflib,unicodedata
from concurrent.futures import ThreadPoolExecutor as P
W='/tmp/claude-0/s/748933060679/scratchpad/voz/wh/sherpa-onnx-whisper-small/small-'
n=lambda x:re.sub('[^a-z]','',unicodedata.normalize('NFD',x.lower()))
def f(e):
    R=s.OfflineRecognizer.from_whisper(encoder=W+'encoder.int8.onnx',decoder=W+'decoder.int8.onnx',tokens=W+'tokens.txt',language='es',task='transcribe',num_threads=1)
    b='/home/user/zoquete/shorts/'+e;a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{b}/zoquete-{e}-v4.mp4','-ar','16000','-ac','1','-f','f32le','-'],capture_output=True).stdout,dtype=np.float32);L=json.load(open(b+'/tiempos.json'))['lines'];o=[]
    for i in range(0,len(L),2):
        q=L[i:i+2];y=a[int(max(0,q[0]['t0']-.1)*16000):int((q[-1]['t1']+.1)*16000)];st=R.create_stream();st.set_option('max_tokens_per_second','14');st.accept_waveform(16000,np.pad(y,(1600,6000)));R.decode_stream(st)
        k=difflib.SequenceMatcher(None,n(' '.join(x['text'] for x in q)),n(st.result.text),False).ratio();o.append((k,i,st.result.text))
    return e,sum(k for k,_,_ in o)/len(o),[x for x in o if x[0]<.88]
with P(4) as x:
    for r in x.map(f,sys.argv[1:]):print(r)
