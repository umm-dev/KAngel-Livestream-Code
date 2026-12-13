from art import *
import ctypes as ct,numpy as np,struct
from data import ls,chap
I=ct.c_int;P=ct.c_void_p;F=ct.c_float
lib=ct.CDLL('./native.so')
lib.init.argtypes=[ct.c_char_p,I,I,F,ct.c_char_p];lib.put.argtypes=[I,I,I,I,P,I]
lib.sprite.argtypes=[I,I,I,I,I,I,P];lib.capture.argtypes=[P]
def put(im,x=0,y=0,a=0):
 w,h,dat=im;lib.put(int(x),int(y),w,h,dat,a)
def asset(im):return im.width,im.height,im.convert('RGBA').tobytes()
def snap():
 buf=np.empty((720,1280,4),'uint8');lib.capture(buf.ctypes.data)
 return Image.fromarray(buf).convert('RGB')
@lru_cache(620)
def atlas(e,n):
 return np.memmap('at/%s%02d'%(e,n),mode='r',dtype='uint8')
def sprite(e,n,m,shift=0,dy=0,z=1024):
 lib.sprite(20,58,shift,dy,z,m,atlas(e,n).ctypes.data)
ink='#443067';lil='#e0d4ff';cream='#fffaff';blush='#ffd8ed';blue='#76ddff';pink='#ff8fc8';cream2='#fff1f8';deep='#302755'
def bevel(d,x,y,w,h,fill,sh='#9a7eac',hi='#fffaff',edge=ink,k=2):
 rect(d,x,y,w,h,fill,edge,k)
 for j in range(k,k*2):
  line(d,x+j,y+j,x+w-1-j,y+j,hi);line(d,x+j,y+j,x+j,y+h-1-j,hi)
  line(d,x+j,y+h-1-j,x+w-1-j,y+h-1-j,sh);line(d,x+w-1-j,y+j,x+w-1-j,y+h-1-j,sh)
def label(d,x,y,s,c,bg,siz=15):
 w=round(width(s,siz,'silk'))+16
 rect(d,x,y,w,25,bg);txt(d,x+8,y+12,s,siz,'silk',c);return w
def badge():
 im=Image.new('RGBA',(38,23));logo(ImageDraw.Draw(im),19,12)
 return im.resize((76,46),0)
def screen():
 im=Image.new('RGB',(1280,720),'#dcbaf9');d=ImageDraw.Draw(im)
 for y in range(0,720,12):
  for x in range((y//12%2)*12,1280,24):rect(d,x,y,12,12,'#ffd7f3')
 rect(d,11,11,1264,705,ink)
 bevel(d,6,6,1266,706,'#e7daff','#9175b9','#fffaff',ink,3)
 grad(im,(13,13,1252,38),'#905acd','#f38bc1',False,80)
 b=badge();im.paste(b,(10,9),b)
 txt(d,84,32,'KAngel',28,'px','#fffaff','lm',1,'#8243af')
 txt(d,184,32,'/',24,'px','#f8ccff');txt(d,207,32,'Internet Lost & Found',26,'px','#fffaff')
 for j,c in enumerate(['_','□','×']):
  x=1154+j*36;bevel(d,x,17,32,30,'#dfd4ff' if j<2 else '#ffd7f1')
  txt(d,x+16,31,c,21,'sym',ink,'mm',1,ink)
 rect(d,17,55,902,546,deep);im.paste(Image.open('room.png'),(20,58))
 bevel(d,928,55,334,546,'#fff7fc','#b099ca','#fff')
 rect(d,932,59,326,41,'#ffd4eb')
 line(d,932,100,1257,100,ink,2)
 rect(d,945,71,21,15,'#fffefe',ink,2)
 d.polygon([(951,83),(951,90),(959,84)],ink)
 for k in range(3):rect(d,949+k*5,77,3,3,'#ef589e')
 txt(d,977,79,'Live chat',25,'px',ink)
 for i in range(3):rect(d,1235,69+i*7,4,4,ink)
 rect(d,934,551,322,44,'#fff3fc')
 rect(d,941,557,276,32,'#eee2f6','#a98cc2',2)
 txt(d,950,572,'Send a message...',17,'reg','#806697')
 bevel(d,1221,557,30,32,'#ffb9de')
 d.polygon([(1230,565),(1243,573),(1230,581),(1233,573)],'#735092')
 bevel(d,17,608,1245,94,'#39305e','#785091','#fbe3ff',ink,2)
 rect(d,22,613,1235,84,'#33294e')
 line(d,194,626,194,684,'#866798',2)
 heart(d,41,639,'#ff8dc5',2)
 txt(d,71,646,'KAngel',26,'px','#ffb9e4')
 txt(d,43,672,'超てんちゃん',15,'jp','#b7deff')
 for x in [1223,1234,1245]:d.polygon([(x,674),(x+6,678),(x,682)],'#d2c2ff')
 return asset(im)
@lru_cache(16)
def caption(s):
 im=Image.new('RGB',(1004,80),'#33294e');d=ImageDraw.Draw(im);z=32
 while True:
  ll=wrap(s,z,988)
  if len(ll)<=2 or z==22:break
  z-=1
 if len(ll)==2:
  words=s.split()
  split=min([p for p in range(1,len(words)) if max(width(' '.join(words[:p]),z),width(' '.join(words[p:]),z))<1000],key=lambda k:abs(k-len(words)/2)-(2 if words[k-1][-1] in '?!.,' else 0),default=0)
  if split:ll=[' '.join(words[:split]),' '.join(words[split:])]
 for q,ss in enumerate(ll):txt(d,502,38+(q-(len(ll)-1)/2)*37,ss,z,'body','#fffaff','mm')
 return asset(im)
@lru_cache(25)
def clock(sec):
 im=Image.new('RGB',(283,30),'#88569c');d=ImageDraw.Draw(im)
 rect(d,0,0,76,30,'#c9266b');d.ellipse((9,10,18,19),'#fff')
 txt(d,25,14,'LIVE',17,'silk','#fff')
 rect(d,76,0,207,30,'#5b427c')
 txt(d,85,14,'%02d:%02d:%02d'%(sec//3600,sec//60%60,sec%60),18,'mono','#fff')
 # little eye
 d.polygon([(182,15),(190,9),(198,9),(206,15),(198,21),(190,21)],'#e5ccff')
 d.ellipse((190,11,198,19),'#775693');rect(d,192,12,2,2,'#fff')
 val=int(1117+8906*(1-exp(-sec/85))+3.45*sec+249*sin(sec*.04)+69*sin(sec*.49))
 txt(d,277,14,f'{val:,}',16,'mono','#fff','rm')
 return asset(im)
@lru_cache(None)
def tag(c):
 s=chap[c-1][1];z=21
 im=Image.new('RGBA',(round(width(s,z,'px'))+54,36),'#4c376a');d=ImageDraw.Draw(im)
 rect(d,2,2,im.width-4,32,'#fbebff');star(d,18,18,'#ff70b2',8);star(d,18,18,'#ff70b2',4)
 txt(d,35,17,s,z,'px',ink)
 return asset(im)
names=['moth','ramune','sleeper','miku39','tinyrain','qwerty','kiki','cat.exe','CtrlZ','lemon','dove','Mocha','404','soda','yuzu','gloom','lowbat','drop','seafoam','dotzip','mimi','Orbit','jelly','momo','cookie','BYTE','luna','Rin','bug','shiro','boba','nini','snail','citrus']
cols=['#a73580','#6246ae','#27779d','#c4356b','#936327','#574ba7']
@lru_cache(180)
def row(name,msg,paid=False):
 z=18;cw=312;lines=wrap(msg,z,cw-13)
 h=28+len(lines)*22+(7 if paid else 2)
 bg='#ffd3e4' if paid else '#fff7fc'
 im=Image.new('RGB',(cw,h),bg);d=ImageDraw.Draw(im)
 k=sum(name.encode());co=cols[k%len(cols)]
 if paid:rect(d,0,0,cw,h,None,'#ee8ab2',2)
 if k%4==0:star(d,12,13,co,7)
 elif k%4==1:heart(d,6,9,co)
 elif k%4==2:
  d.polygon([(6,17),(6,6),(10,10),(14,10),(18,6),(18,17)],co);rect(d,8,13,2,2,'white');rect(d,14,13,2,2,'white')
 else:rect(d,6,8,12,12,None,co,3)
 txt(d,25,13,name,16,'body',co)
 if paid:txt(d,cw-9,13,'¥1,000',16,'mono','#ae2859','rm')
 for i,l in enumerate(lines):txt(d,7,36+22*i,l,z,'body','#48355b')
 return asset(im)
def chatbox(msgs):
 im=Image.new('RGB',(322,448),'#fff7fc');d=ImageDraw.Draw(im);y=445
 for n,msg,paid in reversed(msgs):
  w,h,buf=row(n,msg,paid);y-=h
  if y<0:break
  im.paste(Image.frombytes('RGBA',(w,h),buf),(5,y));y-=4
 return asset(im)
if __name__=='__main__':
 import time
 s=screen();msgs=[('boba','omg i made it',False),('mimi','first time!',False),('404','THERE SHE IS',False),('milktea','i missed this room so much',False),('soda','you look so cute today',True),('qwerty','the bangs are straight',False),('moth','hii angel <3',False),('bug','BLESS',False)]
 cc=chatbox(msgs);ti=tag(1);ca=caption(ls[5][4]);st=time.time()
 assert lib.init(b'test.264',10,2,19,b'veryfast')
 for j in range(90):
  put(s);sprite('h',j%32, j%6);put(clock(j//10),863,17);put(ti,35,73);put(cc,934,103);put(ca,210,615)
  if j==15:snap().save('shot.png')
  lib.emit()
 lib.done()
 print('time',time.time()-st)
