from panels import *
from chat import events
import json,bisect,sys,time
tm,lips=json.load(open('timing.json'));ev=events(tm);chat_times=[t for t,_ in ev];ch=[r for _,r in ev]
sx=[t0 for t0,t1 in tm];ends=[t1 for t0,t1 in tm];FPS=10
@lru_cache(6)
def chats(n):return chatbox(ch[max(0,n-11):n])
@lru_cache(6)
def heartpic(c):
 im=Image.new('RGBA',(30,26));d=ImageDraw.Draw(im)
 heart(d,5,6,'#684578',2);heart(d,4,4,c,2)
 rect(d,8,7,4,3,'#fff');return asset(im)
@lru_cache(16)
def spark(n):
 im=Image.new('RGBA',(28,28));d=ImageDraw.Draw(im)
 star(d,14,14,'#fff5c4',n);star(d,14,14,'#fff',n//2)
 return asset(im)
@lru_cache(None)
def base():return screen()
def scene(t):
 i=max(0,bisect.bisect_right(sx,t+.06)-1);c,no,e,j,en,msg=ls[i]
 put(base());put(clock(int(t)),863,17);put(chats(bisect.bisect_right(chat_times,t)),934,103)
 cap=''
 before=sx[i];after=ends[i];nxt=sx[i+1] if i+1<len(tm) else 1180.6
 if t>=before-.08 and t<=min(nxt-.08,max(after+.42,before+len(en)/15)):cap=en
 if t<12.7 or ends[113]+.5<t<sx[114]-.25:
  op=t<12.7;put(backdrop(0 if op else 1),20,58);put(waiting(round(26*t/12.7) if op else min(26,round(26*(t-ends[113])/(sx[114]-ends[113])))),309,449)
  cap='[ Starting soon ]' if op else '[ Back to the beginning! ]'
 elif t>1179.9:
  put(backdrop(4 if t<1186 or t>=1196.6 else 5),20,58);cap='[ The stream has ended. ]'
 elif ends[89]+.28<t<sx[94]-.47:
  put(backdrop(2),20,58)
 else:
  pic=pane(i,t,tm)
  if i==173 and t>after+.3:
   pic=None;put(backdrop(3),20,58);cap=''
  span=max(.001,nxt-before)
  u=min(1,max(0,(t-before)/span))
  m=lips[i][int((t-before)*10)] if 0<=t-before<after-before and int((t-before)*10)<len(lips[i]) else 0
  e={1:'g',3:'f',4:'w',9:'v',13:'k',20:'p',23:'g',27:'a',33:'t',41:'l',42:'y',46:'w',47:'g',52:'v',55:'t',56:'w',64:'y',69:'z',71:'d',74:'p',80:'d',83:'b',86:'v',87:'h',94:'r',98:'b',99:'y',105:'s',111:'p',114:'f',119:'g',123:'o',124:'t',125:'m',140:'l',146:'q',157:'q',165:'v',172:'h',173:'w',176:'d',183:'b',190:'y',191:'f',192:'o',193:'k',194:'w'}.get(i,e)
  if i in (57,65,156) and t>after:
   u=(t-after)/(nxt-after);e='z' if i!=57 else 'g'
  if i==173 and t>after:
   u=(t-after)/(nxt-after);e='v' if u<.5 else 'w'
  splits=1 if span<=4.8 else 2 if span<8.8 else 3
  if i==173:splits=2
  if i in [69,57,65,156]:splits=2
  if splits>1 and u>=1/splits and i not in (69,173,57,65,156):
   e={'r':('m','q','t'),'h':('v','m','p'),'l':('h','o','m'),'s':('s','d','t'),'g':('r','y','d'),'a':('d','p','r'),'w':('m','k','h'),'p':('m','q','p'),'b':('o','q','t'),'t':('b','m','t'),'m':('r','q','m')}.get(e,(e,'m','q'))[(i+int(u*splits))%3]
  cyc=(u*splits)%1;num=round(min(31,cyc*32))
  amt=sin(pi*cyc)**2
  z=1024;shift=0;dy=int(3+2.5*sin(t*2.4))
  if pic:shift=30;z=1088
  if i in [1,2,18,23,27,34,41,47,48,64,80,95,96,97,120,123,138,140,145,160,176,185,189,194] and (not pic or i in [47,48,138]):
   z=int(1135+amt*86);dy=12
  if i==173 and t>after+.3:
   # leave the bench in frame
   shift=244;z=1024
  if i!=173 or t<=after+7.8: sprite(e,num,m,shift,dy,z)
  if not(i==173 and t>after+.3):put(tag(c),34,72)
  if pic:
   y=585-pic[1];put(pic,35,y,1)
  if not (i==173 and t>after+.3):
   for ix in range(3):
    ut=(t/(5.4+.63*ix)+ix*.327)%1
    if ut<.81:
     hue=['#ff7fbd','#8de7ff','#fff0a4'][(i+ix)%3]
     put(heartpic(hue),865-ix*17+11*sin(8*ut+ix*3),562-int(ut*300),1)
   for k,(xx,yy) in enumerate(((120,185),(759,125),(767,365),(257,275))):
    n=round((sin(2.5*t+2*k)+.26)*7)
    if n>2 and (not pic or xx>400 or yy<230):put(spark(n),xx,yy,1)
 if cap:put(caption(cap),210,615)
if __name__=='__main__':
 if len(sys.argv)==1:
  sh=Image.new('RGB',(1280,360*5))
  for n,t in enumerate([5,sx[4]+1.3,sx[46]+12,ends[65]+3,sx[92]+1,sx[121]+1,sx[136]+1,sx[165]+1,ends[173]+3,1190]):
   scene(t);p=snap();sh.paste(p.resize((640,360)),(n%2*640,n//2*360))
  sh.save('screen.jpg',quality=91)
 else:
  a,b=map(int,sys.argv[1:3]);dst=sys.argv[3]
  assert lib.init(dst.encode(),FPS,int(sys.argv[4]),float(sys.argv[5]),b'veryfast')
  st=time.time()
  for f in range(a,b):
   scene(f/FPS);lib.emit()
   if (f-a+1)%100==0:print(f+1,round(time.time()-st,1),flush=True)
  lib.done()
  print('finished',b,time.time()-st,flush=True)
