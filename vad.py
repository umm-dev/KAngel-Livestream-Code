import numpy as np,glob,wave
from data import *
files=sorted(glob.glob('vo/*.wav'));L=np.array([wave.open(f).getnframes()/24000 for f in files])
print(len(files),sum(L),[i for i in range(195) if 'vo/%03d.wav'%i not in files][:10])
for f,len0 in zip(files,L):
 i=int(f[3:6]);j,e=ls[i][3:5]
 if len0>7.1 or len0<1.5 or len(e)>23*len0:print(i,round(len0,1),j,e)
