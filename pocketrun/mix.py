import os,sys,json,subprocess,numpy as np
from scipy.io import wavfile
sr=24000
tm=json.load(open('timing.json'))[0]
mix=wavfile.read('mix2.wav')[1].astype('f')/32768
old=np.load('performed.npy');bed=np.arctanh(np.clip(mix/.91,-.999,.999))/1.38-old[:,None]*1.03
new=np.zeros(len(old),'f')
for i,(start,end) in enumerate(tm):
 rate,a=wavfile.read('pocket-lines/%03d.wav'%i);a=a.astype('f')/32768
 limit=(tm[i+1][0]-.12 if i<194 else 1180)-start
 if len(a)>limit*sr:
  speed=len(a)/(limit*sr);filters=[]
  while speed>2:filters.append('atempo=2');speed/=2
  filters.append('atempo=%.8f'%speed)
  a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','24000','-ac','1','-i','pipe:0','-af',','.join(filters),'-f','f32le','pipe:1'],input=a.tobytes(),stdout=subprocess.PIPE,check=True).stdout,'f')
 a=a[:int(limit*sr)];v=np.sqrt((a*a).mean()+1e-9);a=np.tanh(a*(.12/v))*0.8
 n=round(start*sr);new[n:n+len(a)]=a
for k in range(0,len(new),240000):bed[k:k+240000]=np.tanh((bed[k:k+240000]+new[k:k+240000,None])*1.38)*.91
wavfile.write('pocket-english.wav',sr,(bed*32767).clip(-32767,32767).astype('i2'))
