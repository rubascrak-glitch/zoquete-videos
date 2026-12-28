"""Transcribe la voz (wav2vec2 espanol) y alinea la letra: segundo de inicio y fin de cada palabra."""
import sys,re,json,torch,torchaudio,soundfile as sf,torchaudio.functional as F
torch.set_num_threads(4); B=torchaudio.pipelines.VOXPOPULI_ASR_BASE_10K_ES; m=B.get_model().eval(); L=B.get_labels(); x,sr=sf.read(sys.argv[1]); x=F.resample(torch.tensor(x,dtype=torch.float32),sr,16000); E=[]; C,O=20*16000,2*16000; i=0
with torch.no_grad():
    while i<len(x):
        a=max(0,i-O); c=x[a:i+C+O]; e=torch.log_softmax(m((c[None]-c.mean())/(c.std()+1e-5))[0][0],-1); r=len(c)/len(e); s=round((i-a)/r); E.append(e[s:s+round(min(C,len(x)-i)/r)]); i+=C
E=torch.cat(E); fps=len(E)/(len(x)/16000); seg=int(5*fps)
for k in range(0,len(E),seg):
    q=torch.unique_consecutive(E[k:k+seg].argmax(-1)); print(round(k/fps),''.join(L[j] for j in q if j!=0).replace('|',' '))
W=[(n,w) for n,l in enumerate(open(sys.argv[2])) for w in re.sub(r'[^a-záéíóúñü ]','',l.lower()).split()]; T=[];own=[]
for k,(n,w) in enumerate(W):
    for c in w:
        c=c if c in L else {'á':'a','é':'e','í':'i','ó':'o','ú':'u','ü':'u'}.get(c,'n')
        T.append(L.index(c)); own.append(k)
    T.append(L.index('|')); own.append(-1)
al,sc=F.forced_align(E[None],torch.tensor([T]),blank=0); sp=F.merge_tokens(al[0],sc[0].exp()); R={}
for s,k in zip(sp,own):
    if k>=0: d=R.setdefault(k,[s.start/fps,0,[],[]]); d[1]=s.end/fps; d[2].append(s.score); d[3].append([L[s.token],round(s.start/fps,3),round(s.end/fps,3)])
O_=[dict(linea=W[k][0],palabra=W[k][1],ini=round(v[0],2),fin=round(v[1],2),conf=round(sum(v[2])/len(v[2]),2),letras=v[3]) for k,v in sorted(R.items())]; json.dump(O_,open(sys.argv[3],'w'),ensure_ascii=False)
ls=[l.strip() for l in open(sys.argv[2])]
for n,l in enumerate(ls):
    q=[o for o in O_ if o['linea']==n]
    if q: print(f"{q[0]['ini']:7.2f} {q[-1]['fin']:7.2f} conf {sum(o['conf'] for o in q)/len(q):.2f}  {l}")
