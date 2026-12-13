from score import *
from chat import events
tm,lip=json.load(open('timing.json'))
def T(i):return tm[i][0]
def E(i):return tm[i][1]
rng=np.random.default_rng(55);random.seed(777)
pi=np.pi;sin=np.sin
def hz(n):return 440*2**((n-69)/12)
@lru_cache(1800)
def voice(inst,mid,ms):
 f=hz(mid);d=ms/1000;t=np.arange(sample(d),dtype='f')/S;w=2*pi*f*t;release=.042;at=.005
 if inst=='ep':
  a=sin(w+.86*sin(2*w)*np.exp(-10*t))+.22*sin(2.003*w)+.075*sin(w*3.996)
  a*=np.exp(-2.8*t);release=.125
 elif inst=='chime':
  a=(sin(w)+.24*sin(w*2.01)+.12*sin(w*3.02))*np.exp(-5*t)
 elif inst=='square':
  a=(sin(w)+.3*sin(3*w)+.13*sin(5*w)+.07*sin(7*w))*np.exp(-2.7*t)
  release=.03
 elif inst=='bass':
  a=(sin(w)+.32*sin(2*w)+.13*sin(w*3))*np.exp(-2.2*t)
  at=.009
 elif inst=='pad':
  a=(sin(w)+sin(w*.997)+sin(w*2.002)*.24)*.52;at=.25;release=.35
 elif inst=='hat':
  a=signal.sosfilt(signal.butter(2,7200,'high',fs=S,output='sos'),rng.normal(size=len(w)))*np.exp(-48*t);at=.001
 elif inst=='kick':
  a=sin(2*pi*(53*t+2.05*(1-np.exp(-42*t))))*np.exp(-13*t);at=.0009
 elif inst=='snare':
  a=(signal.sosfilt(signal.butter(1,[700,6850],btype='bandpass',fs=S,output='sos'),rng.normal(size=len(w)))*.57+sin(t*1160)*.5)*np.exp(-20*t);at=.001
 elif inst=='click':
  a=(sin(w)+.4*rng.normal(size=len(w)))*np.exp(-92*t);at=.0011
 elif inst=='pluck':
  a=sin(w+sin(w*2)*np.exp(-14*t)*.79)*np.exp(-6*t)+.17*sin(2.02*w)*np.exp(-14*t)
 elif inst=='pop':
  a=sin(w*(1-.17*np.exp(-t*9)))*np.exp(-11*t)
 else:raise ValueError(inst)
 a*=np.minimum(1,t/at)*np.minimum(1,np.maximum(0,d-t)/release)
 return a.astype('f')
def add(a,t,ins,n,d,g,pan=0):
 q=voice(ins,n,int(d*1000));i=sample(t);f=min(len(a)-i,len(q))
 if f<1:return
 a[i:i+f,0]+=q[:f]*(g*(1-.44*pan));a[i:i+f,1]+=q[:f]*(g*(1+.44*pan))
def music(no,bpm):
 b=60/bpm;size=sample(b*4*16);a=np.zeros((size+2*S,2),'f')
 cords=[(43,[59,62,66,69]),(45,[57,61,64,71]),(42,[57,61,64,69]),(47,[57,62,66,73]),(40,[55,59,62,66]),(45,[55,59,61,64]),(38,[54,57,61,64]),(50,[57,62,66,73])]
 order=[[0,1,2,3,4,5,6,7],[3,2,0,1,4,2,0,5],[6,2,3,4,0,1,6,5],[0,2,4,5,3,1,0,5]][no%4]
 shift=[0,-2,3,0,0,-2,0,3][no]
 r=random.Random(881+no)
 for k in range(16):
  root,notes=cords[order[k%8]];root+=shift;notes=[n+shift for n in notes]
  st=k*4*b
  for j,n in enumerate(notes):
   add(a,st+.012*j,'ep',n,1.96*b,.112,.58*(-1)**j)
   add(a,st+.008*j,'pad',n-12,4.25*b,.037,(-1)**j*.5)
   if no not in [3,5,7]:add(a,st+(2.5 if k%2==0 else 2.75)*b,'ep',n,.98*b,.071,(-1)**(j+1)*.64)
  for tick,n,d in [(0,root,1.45),(1.65,root+12,.34),(2,root,.88),(3.48,root+7,.49)]:
   if no in (3,5,7) and tick not in [0,2]:continue
   add(a,st+tick*b,'bass',n,d*b,.225 if tick==0 else .14)
  if no not in (3,5):
   for tt in ([0,2,2.75] if k%2==1 else [0,1.75,2]):add(a,st+b*tt,'kick',33,.35,.24)
   for tt in [1,3]:add(a,st+tt*b,'snare',70,.2,.143)
   for j in range(8):add(a,st+b*(j*.5+.045*(j%2)),'hat',72,.134,.043 if j%2 else .023,-.5 if j%2 else .35)
  if k%4==3 and no not in (3,5):
   for j in range(3):add(a,st+b*(3.23+.25*j),'click',68+j*4,.069,.07,.3*j)
  offset=(k//2+no)%4;motifs=[[0,2,3,2,1,2,0,1],[1,2,0,3,2,0,1,2],[2,0,1,2,3,1,3,2],[3,2,0,2,1,0,1,3]]
  for j,ix in enumerate(motifs[offset]):
   if no in (3,5,7) and j%2:continue
   if j in (2,6) and (k+no)%2:continue
   n=notes[ix]+12
   level=.041 if no!=0 else .068
   add(a,st+b*(.5*j+.03*(j%2)),('pluck' if no%2 else 'chime'),n,b*.93,level,.58*sin(j*.94))
  if k%4 in (0,1) and no not in (3,5):
   for j,idx in enumerate([0,1,3,2,1] if k%4==0 else [2,3,2,1,0]):
    tt=[.0,.76,1,2.54,3][j];n=notes[idx]+12
    add(a,st+b*tt,'square' if no in [0,2] else 'ep',n,b*[.63,.21,1.22,.38,.88][j],.084 if no else .125,.14)
    add(a,st+b*(tt+.75),'ep',n,.43*b,.027,-.66)
 a[:2*S]+=a[size:];a=a[:size];a[int(.182*S):,1]+=.105*a[:-int(.182*S),0]
 a=a/(np.sqrt((a*a).mean())+.00001)
 return a
def mix():
 musicbed=np.zeros((D,2),'f')
 for idx,(start,stop,key,bpm,g) in enumerate([(0,13.65,0,132,.065),(12.85,T(29)-.5,2,116,.022),(T(29)-1.6,T(43)-.1,3,94,.020),(T(43)-1.2,E(57)+.35,0,128,.021),(T(58)-1,T(87)-.15,1,111,.020),(T(87)-1,T(100)-1,4,102,.016),(T(100)-2,T(114)-.28,3,91,.021),(E(113)+.55,T(130),0,132,.019),(T(130)-2,T(141),5,83,.012),(T(141)-2,T(167)-.7,6,119,.022),(T(167)-2,T(180),7,97,.021),(T(180)-1,T(194)-.22,3,89,.021),(1180,1200,0,120,.06)]):
  src=music(key,bpm);x=sample(start);y=sample(stop)
  for k in range(x,y,len(src)):
   end=min(y,k+len(src));z=src[:end-k]*g
   if k==x:
    m=min(sample(.6 if not x else 1.48),len(z));z[:m]*=np.linspace(0,1,m,dtype='f')[:,None]
   if end==y:
    m=min(sample(2.6 if y==D else 1.35),len(z));z[-m:]*=np.linspace(1,0,m,dtype='f')[:,None]
   musicbed[k:end]+=z
  print(idx,round(start),round(stop),flush=True)
 # a little room between words
 vox=np.load('performed.npy');v=np.sqrt((vox.reshape(-1,1200)**2).mean(1))
 gain=np.interp(np.convolve(np.minimum(1,v/.028),np.ones(14)/14,'same'),[0,.7,1],[1.27,.87,.84]).astype('f')
 musicbed.reshape(-1,1200,2)[:]*=gain[:,None,None]
 a=musicbed
 def play(t,inst,notes,g=.074,pan=.1):
  for k,n in enumerate(notes):add(a,t+.093*k,inst,n,.46,g,pan*(-1)**k)
 # the ringtone, four bars in 3/4
 for j,st in enumerate([E(57)+.7,E(65)+.6,T(69)+.25,E(156)+.27]):
  vol=[.104,.117,.074,.081][j]
  a[sample(st):sample(st+6)]*=.16
  for q,n in enumerate([74,78,81,0,78,74,76,79,83,0,81,76,73,76,81,85,83,79,78,0,74,0,0,86]):
   if n:
    add(a,st+q*.25,'square',n,.205 if q!=18 else .39,vol,.16*sin(q))
    add(a,st+q*.25,'chime',n+12,.361,vol*.43,-.25)
  for q,n in enumerate([50,52,45,50]):
   for r in [0,.5,1]:add(a,st+q*1.5+r,'bass',n+(12 if r==.5 else 0),.38,.8*vol)
   add(a,st+q*1.5,'kick',50,.29,.081)
   add(a,st+q*1.5+1,'snare',50,.2,.045)
 # little windows and notification pings
 for i in [9,15,29,43,61,78,100,121,127,130,148,161,180]:
  play(T(i)-.15,'pop',[76,81],.083,.42)
 for i in [57,86,126,187]:play(E(i)-.15,'chime',[74,78,81,86],.094)
 for t,(_,_,paid) in events(tm):
  if paid:play(t,'chime',[86,90],.047,-.66)
 for i in [18,43,44,45,46,52,68,85,89,94,113,128,129,136,137,151,154,155,157,166,171,173,182]:
  add(a,T(i)+.08,'click',74,.077,.071,-.32)
 for i in [16,26,85,130,148,151,154,171]:
  for q in range(8):
   add(a,T(i)+.43+.103*q+random.uniform(0,.045),'click',random.randint(53,71),.103,.061,random.uniform(-.6,.6))
 for i in [T(52)-.42,E(113)+.7,12.7,1180.2]:play(i,'pluck',[69,74,78,81],.12)
 for n in range(6):add(a,E(91)+.09*n,'pop',random.randint(62,69),.11,.048,-.52)
 add(a,E(89)+.12,'click',58,.09,.114)
 play(E(173)+.45,'chime',[86,90,93],.064)
 play(T(194)-1.75,'ep',[69,76,78],.043)
 # soften peaks and put the voice up front
 for k in range(0,D,S*10):
  z=a[k:k+S*10]
  z*=.84;z+=vox[k:k+S*10,None]*1.03
  z[:]=np.tanh(z*1.38)*.91
 print('peak',np.max(abs(a)),'rms',np.sqrt((a**2).mean()),flush=True)
 write('mix2.wav',S,(a*32767).astype('i2'))
if __name__=='__main__':mix()
