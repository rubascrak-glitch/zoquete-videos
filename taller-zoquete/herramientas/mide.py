import librosa,numpy as np,sys,glob
from concurrent.futures import ProcessPoolExecutor as P
def f(p):
    y,r=librosa.load(p,sr=22050,duration=75);b=librosa.feature.tempo(y=y,sr=r)[0];rm=librosa.feature.rms(y=y,hop_length=r)[0]
    return f"{p.split('/')[-1][:48]:50} bpm {b:.0f} brillo {librosa.feature.spectral_centroid(y=y,sr=r).mean():.0f} ataques/s {len(librosa.onset.onset_detect(y=y,sr=r))/(len(y)/r):.1f} dB/5s "+' '.join(f'{20*np.log10(rm[i:i+5].mean()+1e-6):.0f}' for i in range(0,len(rm)-4,5))
if __name__=='__main__':
    with P(4) as e:print('\n'.join(e.map(f,sorted(glob.glob(sys.argv[1]+'/*.mp3')))))
