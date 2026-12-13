import sys,os,time,numpy as np
from scipy.io.wavfile import write
sys.path.insert(0,os.getcwd())
from data import ls
from pocket_tts_onnx import PocketTTSOnnx
start,step=int(sys.argv[1]),int(sys.argv[2]);os.makedirs('pocket-lines',exist_ok=True)
m=PocketTTSOnnx(models_dir='pocketrun/onnx',device='cpu',lsd_steps=3,temperature=.6)
m.prepare_voice_state('ref.wav')
for i in range(start,len(ls),step):
 p='pocket-lines/%03d.wav'%i
 if os.path.exists(p):continue
 t=time.time();a=m.generate(ls[i][4],voice='ref.wav');write(p,m.sample_rate,(np.clip(a,-1,1)*32767).astype('int16'))
 print(i,round(len(a)/m.sample_rate,1),round(time.time()-t,1),flush=True)
