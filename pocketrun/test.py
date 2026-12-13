import time,sys
from pocket_tts_onnx import PocketTTSOnnx
t=time.time();m=PocketTTSOnnx(models_dir='pocketrun/onnx',device='cpu',lsd_steps=3,temperature=.6)
print('ready',time.time()-t,flush=True)
a=m.generate('Hello, can you hear me?',voice='ref.wav')
m.save_audio(a,'pocket-clone-test.wav');print('done',len(a)/m.sample_rate,time.time()-t,flush=True)
