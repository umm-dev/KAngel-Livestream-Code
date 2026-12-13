import numpy as np,json,os,sys
from scipy.io.wavfile import write
from scipy.ndimage import gaussian_filter1d
from data import ls
S=24000
def extractpitch(x):
 x=x[::3]
 s=np.lib.stride_tricks.sliding_window_view(np.pad(x,(160,160)),320)[::80]
 rms=np.sqrt((s*s).mean(1));f=np.fft.rfft(s*np.hanning(320),n=512)
 ac=np.fft.irfft(abs(f)**2)[:,:60]
 ac/=ac[:,:1]+1e-12;ac*=np.exp(4*(np.arange(60)/320)**2)
 pitch=8000/(ac[:,14:].argmax(1)+14);k=(ac[:,14:].max(1)>.48)&(rms>.026)
 if k.sum()<2:return np.zeros_like(rms),rms
 t=np.arange(len(rms));p=np.log2(pitch);md=np.median(p[k])
 curve=np.clip(np.interp(t,t[k],p[k])-md,-.44,.44)
 return gaussian_filter1d(curve,3.9),rms
def act(a,i):
 e=ls[i][2];en=ls[i][4];x=len(a)
 p,rms=extractpitch(a)
 t=np.linspace(0,1,len(rms))
 gain={'a':.33,'h':.47,'g':.52,'l':.43,'w':.48,'p':.33,'m':.29,'d':.26,'t':.27,'r':.32,'s':.26,'b':.3}.get(e,.36)
 speed=1.0+gain*p+.045*np.sin(11.5*t+1.5*i)+.024*np.sin(22*t+.7*i)
 if e in 'ahlgw':speed+=.04*np.exp(-((t-.091)/.08)**2)
 if en.endswith('?') or '？' in ls[i][3][-3:]:
  speed+=.165*np.exp(-((t-.949)/.071)**2)
 if i in [3,4,9,52,57,86,114,126,191,193]:speed+=.16*np.exp(-((t-.90)/.08)**2)
 if i in [6,22,40,43,70,86,90,164,182,188]:speed-=.06*np.exp(-((t-.38)/.13)**2)
 speed=gaussian_filter1d(speed,1.0)
 extra=.033 if e in 'ahlgw' else .012 if e in 'dtsb' else .023
 # keep lip timing within one frame and recover small differences over quiet syllables
 spans=np.linspace(0,x,len(rms))
 d=np.diff(spans)
 sp=speed[:-1]
 length=0;dst=[0]
 for j,v in enumerate(sp):
  goal=spans[j]/(1+extra*.44)
  corr=np.clip((length-goal)/8200,-.117,.117)
  length+=d[j]/np.clip(v+extra+corr,.843,1.24)
  dst.append(length)
 scale=min(1,x/dst[-1])
 idx=np.interp(np.arange(min(x,int(length))),np.array(dst)*scale,spans)
 y=np.interp(idx,np.arange(x),a)
 y=np.pad(y,(0,x-len(y)))
 y[-320:]*=np.linspace(1,0,320)
 return y
if __name__=='__main__':
 tm=json.load(open('timing.json'))[0]
 vox=np.load('vox.npy')
 for i,(start,end) in enumerate(tm):
  s1,s2=round(start*S),round(end*S);a=vox[s1:s2];a[:]=act(a,i)
  if i==5:write('new.wav',24000,vox[14*S:38*S])
  if i%20==0:print(i,flush=True)
 np.save('performed.npy',vox)
