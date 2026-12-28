"""Separa la voz de la musica (Hybrid Demucs) por trozos con fundido."""
import sys,torch,torchaudio,soundfile as sf,numpy as np
torch.set_num_threads(4); b=torchaudio.pipelines.HDEMUCS_HIGH_MUSDB_PLUS; m=b.get_model().eval(); x,sr=sf.read(sys.argv[1]); x=torch.tensor(x.T,dtype=torch.float32); mu,sd=x.mean(),x.std(); y=(x-mu)/sd; C,O=10*sr,sr; out=torch.zeros_like(y); w=torch.zeros(y.shape[1]); i=0
with torch.no_grad():
    while i<y.shape[1]:
        c=y[:,i:i+C]; v=m(c[None])[0][m.sources.index('vocals')]; n=c.shape[1]; f=torch.ones(n); r=torch.linspace(.01,1,min(O,n)); f[:len(r)]*=r; f[-len(r):]*=r.flip(0); out[:,i:i+n]+=v[...,:n]*f; w[i:i+n]+=f; i+=C-O
sf.write(sys.argv[2],(out/w*sd).mean(0).numpy(),sr); print('voz ok')
