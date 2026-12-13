import numpy as np,math,wave,random,os,json
from scipy.io.wavfile import read,write
from scipy import signal
from data import *
from functools import lru_cache
S=24000;D=S*1200;fps=10
def sample(t):return round(t*S)
def db(x):return 10**(x/20)
def load(i):
 return read('vo/%03d.wav'%i)[1].astype('f')/32768
def color():
 a=read('test.wav')[1].astype('f')/32768;ref=np.concatenate([a[sample(s):sample(e)] for s,e in [(1.9,5.35),(5.85,9.06),(22.97,27.05)]])
 synth=np.concatenate([load(i) for i in [0,1,3,5,9,10,14]])
 def envelope(w):
  f,p=signal.welch(w,S,nperseg=1024)
  lo=np.array([0,120,200,340,510,700,900,1250,1550,2000,2450,3100,4000,5000,6500,8500,10000,12000])
  m=10*np.log10([p[np.abs(f-freq)<max(110,freq*.18)].mean()+1e-12 for freq in lo]);return lo,m-m[3:12].mean()
 hz,a=envelope(ref);b=envelope(synth)[1];gain=np.clip((a-b)*.64,-4.5,4.5)
 gain[:2]=[-42,-10];gain[-2:]=[-3,-30]
 print('Profile',gain.round(2),flush=True)
 return signal.firwin2(161,hz,10**(gain/20),fs=S).astype('f')
def render_voice():
 eq=color();rng=np.random.default_rng(7236)
 lengths=[];lips=[];out=[]
 for i,(c,n,e,j,en,msg) in enumerate(ls):
  a=load(i);speed={'a':1.013,'d':.965,'r':.983,'s':.955,'b':.971,'t':.974,'w':1.026,'l':1.037,'p':1.01,'g':1.045,'h':1.018,'m':.99}.get(e,1.)+rng.normal(0,.008)
  speed-=.011
  if i in range(90,94):speed=.94
  if i in (105,135,136,137,182,194):speed=.938
  # alternate pitch and tempo at phrase endings
  L=len(a);tv=np.linspace(0,1,33);pace=speed*(1+.019*np.sin(tv*math.pi*2+i*1.41)+.013*np.sin(tv*math.pi*6+i/3))
  if '?' in en[-3:]:pace[-6:]+=np.linspace(0,.045,6)
  elif e in 'bdst':pace[-5:]-=np.linspace(0,.033,5)
  ks=np.cumsum(np.r_[0.,1/pace[:-1]])*L/32
  a=np.interp(np.interp(np.arange(int(ks[-1])),ks,tv*L),np.arange(L),a).astype('f')
  a=signal.fftconvolve(a,eq,'same')
  a*=.124/np.sqrt(np.mean(a*a)+1e-8)
  a=np.tanh(a*1.18)*.79
  if 90<=i<=93:
   a=signal.sosfilt(signal.butter(2,3100,fs=S,output='sos'),a).astype('f')
   a[1600:]+=.24*a[:-1600];a*=.75
  a[:350]*=np.linspace(0,1,350);a[-1000:]*=np.linspace(1,0,1000)
  out.append(a);lengths.append(len(a)/S)
  # infer vowel and mouth opening for each 100 ms, keep silent windows closed
  ph=open('vo/%03d.txt'%i).read()
  vowel=[{'a':2,'e':4,'i':1,'ɨ':1,'ɯ':5,'u':5,'o':3}.get(ch,0) for ch in ph];vowel=[v for v in vowel if v]
  blocks=np.pad(a,(0,(-len(a))%2400)).reshape(-1,2400);rms=np.sqrt(np.mean(blocks**2,axis=1))
  prog=np.cumsum(np.minimum(1,rms/.060));prog=(prog-.5)/max(prog[-1],.01)
  lip=[]
  for k,v in enumerate(rms):
   m=vowel[min(len(vowel)-1,max(0,int(prog[k]*len(vowel))))] if vowel else 2
   if v<.023:m=0
   elif v<.060 or (k>0 and v<rms[k-1]*.57):m=1
   elif v>.175 and m==1:m=4
   if k>1 and m and m==lip[-1]==lip[-2]:m=1 if m!=1 else 4
   lip.append(int(m))
  lips.append(lip)
 gaps=[];extra={12:1.1,15:1.6,19:1,24:1,29:1.6,34:1.5,43:1.4,47:2.0,52:1.3,58:6.75,66:6.9,69:1.3,70:4.5,75:1.7,87:1.3,90:2.5,94:2.5,106:1.6,114:4.9,120:1.8,121:1.5,128:1.4,136:2.4,138:1.6,151:1.7,154:1,157:3.6,162:1.2,164:1.4,170:1,174:10.6,180:1.6,182:2.0,184:1.7,193:.7,194:2.0}
 for i,(c,n,e,j,en,msg) in enumerate(ls):
  gap=.80+rng.uniform(-.22,.26)
  if n==1:gap+=.90
  if msg:gap+=.39
  if e in 'tsb':gap+=.25
  if i>0 and ls[i-1][2]=='r' and e=='r':gap=.46
  gaps.append(gap if i else 0.)
 mult=(1200-14-21-sum(lengths)-sum(extra.values()))/sum(gaps)
 print('voice seconds',sum(lengths),'gap factor',mult,flush=True)
 times=[];t=14
 for i,dur in enumerate(lengths):
  t+=gaps[i]*mult+extra.get(i,0);times.append([round(t,4),round(t+dur,4)]);t+=dur
 json.dump([times,lips],open('timing.json','w'))
 print('end',t,'chapters',[int(times[i][0]) for i,_,_ in chap],flush=True)
 def hms(t,sep=','):
  ms=int(round(t*1000));return '%02d:%02d:%02d%s%03d'%(ms//3600000,ms//60000%60,ms//1000%60,sep,ms%1000)
 with open('KAngel-English.srt','w') as f,open('KAngel-Japanese.srt','w') as jp,open('chapters.txt','w') as meta:
  meta.write(';FFMETADATA1\ntitle=KAngel | Internet Lost & Found\ncomment=Unofficial animated fan stream. Synthetic Japanese voice.\n')
  for i,(t,end) in enumerate(times):
   end=min(end+.35,times[i+1][0]-.065 if i<len(times)-1 else 1180)
   code=f'{i+1}\n{hms(t)} --> {hms(end)}\n';f.write(code+ls[i][4]+'\n\n');jp.write(code+ls[i][3]+'\n\n')
  tc=[(0,'Starting soon')]+[(round((times[i][0]-.5)*1000),name) for i,name,_ in chap]+[(1180000,'Good night'),(1200000,'')]
  for j in range(len(tc)-1):
   meta.write('[CHAPTER]\nTIMEBASE=1/1000\nSTART=%d\nEND=%d\ntitle=%s\n'%(tc[j][0],tc[j+1][0],tc[j][1]))
 vox=np.zeros(D,'f')
 for (start,end),a in zip(times,out):vox[sample(start):sample(start)+len(a)]=a
 np.save('vox.npy',vox)
if __name__=='__main__':render_voice()
