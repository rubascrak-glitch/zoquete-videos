import json,subprocess,glob,numpy as np
S='/tmp/claude-0/s/748933060679/scratchpad/mus/';SR=44100;E='/home/user/zoquete/shorts/50-episodio1/'
T=json.load(open(E+'tiempos.json'));L=T['lines'];C=json.load(open(E+'claves.json'));t0=lambda k:L[C.index(k)]['t0'];t1=lambda k:L[C.index(k)]['t1']
g=lambda p:glob.glob(S+p)[0]
# (inicio, fin, pista, segundo de entrada, nivel)
P=[('n1','n7','e_nightshift.mp3',0,.7),('t1','p1','*Balkan*',0,1.1),('p1','p8','*Bouncy*',0,1),('p8','m1','mist.mp3',0,.9),('m1','m7','kwela.mp3',0,1),('m7','m13','e_suspense.mp3',0,.9),('m14','m15','*Balkan*',20,1.1),('m15','s1','bounce.mp3',0,.9),
('s1','i3','e_jazz.mp3',0,.9),('i3','k1','e_ghost.mp3',0,.9),('k1','k5','e_mystery.mp3',0,.9),('k5','k10','*Grappa*',0,.8),('k10','k15','*Mad_H*',0,1),('k15','k17','*flutes*',0,.9),('k20','b1','clappy.mp3',0,.9),('b1','b4','e_murky.mp3',0,.9),('b4','b8','e_basement.mp3',0,1),
('b8','b13','*Grappa*',20,.85),('b13','b18','e_sad.mp3',0,.9),('b18','f3','e_daydreams.mp3',0,1),('f4','z1','e_ominous.mp3',0,1),('z1','z4','e_nightshift.mp3',20,.7),('z4','z6','e_nightshift.mp3',30,.6),('z6','z9','*Bouncy*',30,1.05)]
N=int((T['D']+1)*SR);o=np.zeros((N,2),np.float32)
for a,b,p,ss,lv in P:
    i,j=int((t0(a)-.1)*SR),int((t0(b)-.05)*SR)
    if b=='z9':j=int((t1('z8')+7.6)*SR)
    if b=='n7':j=int((t0('n7')+.55)*SR)
    i=max(0,i);n=j-i;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-stream_loop','-1','-ss',str(ss),'-i',g(p),'-t',str(n/SR+3),'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)
    if ss==0:x=x[min(int(2*SR),int(np.argmax(np.abs(x).max(1)>.03))):]
    x=x[:n]/np.sqrt((x[:n]**2).mean())*.12*lv;f=np.ones(len(x));k=int(.08*SR);f[:k]=np.linspace(0,1,k);k=int(.35*SR);f[-k:]*=np.linspace(1,0,k);o[i:i+len(x)]+=(x*f[:,None]).astype(np.float32)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-b:a','256k','/home/user/zoquete/taller/musica/50-episodio1.mp3'],input=np.clip(o,-1,1).tobytes(),check=True);print('cama',round(N/SR,1),'s')
