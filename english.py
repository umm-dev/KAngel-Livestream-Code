import json,subprocess,tempfile,os,numpy as np
from scipy.io import wavfile
from data import ls
tm=json.load(open('timing.json'))[0]
sr=24000
mix=wavfile.read('mix2.wav')[1].astype('f')/32768
old=np.load('performed.npy')
bed=(np.arctanh(np.clip(mix/0.91,-.999,.999))/1.38-old[:,None]*1.03)
new=np.zeros(len(old),'f')
for i,(_,_,_,_,line,_) in enumerate(ls):
 with tempfile.NamedTemporaryFile(mode='w',suffix='.txt') as f:
  f.write(line);f.flush()
  raw=subprocess.check_output(['ffmpeg','-v','error','-f','lavfi','-i',f"flite=textfile={f.name}:voice=slt",' -t'.strip(),'30','-ar','24000','-ac','1','-f','f32le','-'])
 a=np.frombuffer(raw,'f');start=round(tm[i][0]*sr);available=((tm[i+1][0]-.20) if i<194 else 1180)-tm[i][0]
 if len(a)>available*sr:
  p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','pipe:0','-filter:a',f'atempo={min(2,len(a)/(available*sr))}','-f','f32le','pipe:1'],input=a.tobytes(),stdout=subprocess.PIPE,check=True)
  a=np.frombuffer(p.stdout,'f')
 a=a[:int(available*sr)];new[start:start+len(a)]=a*.7
 if i%20==0:print(i,flush=True)
for k in range(0,len(new),240000):bed[k:k+240000]=np.tanh((bed[k:k+240000]+new[k:k+240000,None])*1.38)*.91
wavfile.write('english.wav',sr,(bed*32767).clip(-32767,32767).astype('i2'))
