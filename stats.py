import numpy as np,sys
from scipy.io.wavfile import read
def stats(path):
 sr,x=read(path)
 x=x.astype('f')[::sr//8000]/32768
 s=np.lib.stride_tricks.sliding_window_view(x,320)[::80];rms=np.sqrt((s**2).mean(1))
 ac=np.fft.irfft(abs(np.fft.rfft(s*np.hanning(320),n=640))**2)
 ac=ac[:,:86]/(ac[:,:1]+1e-10)
 lag=np.arange(86);ac*=np.exp(3*(lag/320)**2)
 sel=(rms>.025)&(ac[:,13:].max(1)>.52)
 f0=8000/(ac[sel,13:].argmax(1)+13)
 print(path,'secs',len(x)/8000,'speech',round(sel.mean(),2),'Hz',np.percentile(f0,[10,25,50,75,90]).round(1))
for s in sys.argv[1:]:stats(s)
