from PIL import Image,ImageDraw,ImageFont,ImageOps
from functools import lru_cache
from math import *
import random,os
base='/usr/share/fonts/truetype/artifacts/'
F={'px':'pixel.ttf','silk':'silk.ttf','body':base+'nunito/Nunito_700Bold.ttf','reg':base+'nunito/Nunito_400Regular.ttf','mono':base+'dm-mono/DMMono_400Regular.ttf','jp':'/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc','sym':'/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'}
@lru_cache(None)
def font(f,z):
 ft=ImageFont.truetype(F[f],z)
 if f=='px':ft.set_variation_by_axes([690])
 return ft
def txt(d,x,y,s,z=20,f='body',co='#42335e',anc='lm',sw=0,sc=None):
 d.text((round(x),round(y)),s,co,font=font(f,z),anchor=anc,stroke_width=sw,stroke_fill=sc)
def width(s,z,f='body'):return font(f,z).getlength(s)
def wrap(s,z,mx,f='body'):
 l=['']
 for word in s.split():
  ss=(l[-1]+' '+word).strip()
  if width(ss,z,f)>mx and l[-1]:l.append(word)
  else:l[-1]=ss
 return l
def rect(d,x,y,w,h,c,b=None,t=1):d.rectangle((x,y,x+w-1,y+h-1),fill=c,outline=b,width=t)
def line(d,x,y,X,Y,c,t=1):d.line((x,y,X,Y),fill=c,width=t)
def star(d,x,y,c,r=3):
 line(d,x-r,y,x+r,y,c);line(d,x,y-r,x,y+r,c)
 if r>=3:rect(d,x-1,y-1,3,3,c)
 if r>=5:rect(d,x-1,y-2,3,5,c);rect(d,x-2,y-1,5,3,c)
def heart(d,x,y,c,s=1):
 for i,(a,b) in enumerate([(1,4),(0,5),(0,5),(0,11),(1,10),(2,9),(3,8),(4,7),(5,6)]):
  rect(d,x+a*s,y+i*s,(b-a)*s,s,c)
  if i<3:rect(d,x+(11-b)*s,y+i*s,(b-a)*s,s,c)
def wing(d,x,y,L=1,c='#fff9ff',sh='#ddcffa'):
 pts=[(0,0),(3,-2),(6,-2),(11,-5),(11,-2),(9,0),(10,0),(10,2),(7,4),(4,4),(6,5),(5,6),(2,6),(0,4)]
 for dy,col in [(1,sh),(0,c)]:d.polygon([(x+a*L,y+b+dy) for a,b in pts],col)
def logo(d,x,y):
 wing(d,x-5,y,-1);wing(d,x+5,y,1)
 heart(d,x-5,y-3,'#bc447c');heart(d,x-5,y-4,'#ff83b1')
 rect(d,x-3,y-3,2,1,'#fff');d.ellipse((x-5,y-9,x+5,y-7),outline='#ffe87b')
def duck(d,x,y):
 c='#ffda71';b='#79486d'
 for t in [0,1]:
  z=b if not t else c
  d.ellipse((x+2+t,y+t,x+12-t,y+10-t),z);d.ellipse((x+t,y+7+t,x+18-t,y+16-t),z)
  rect(d,x+15+t,y+6+t,5-2*t,7-2*t,z)
 rect(d,x-1,y+5,5,3,'#f9985e');rect(d,x+5,y+3,2,2,b);rect(d,x+7,y+11,7,2,'#efa861')
def grad(im,area,co,co2,vert=True,steps=90):
 d=ImageDraw.Draw(im);x,y,w,h=area
 c=bytes.fromhex(co[1:]);c2=bytes.fromhex(co2[1:])
 for i in range(steps):
  a=i/steps;b=(i+1)/steps;col=tuple(round(l*(1-a)+k*a) for l,k in zip(c,c2))
  if vert:d.rectangle((x,y+int(h*a),x+w-1,y+int(h*b)-1),col)
  else:d.rectangle((x+int(w*a),y,x+int(w*b)-1,y+h-1),col)
def sky(im,x,y,w,h,seed=22):
 d=ImageDraw.Draw(im);rnd=random.Random(seed)
 grad(im,(x,y,w,h),'#423879','#e39bd5',True,24)
 for i in range(w//2):
  X=rnd.randrange(x+1,x+w-2);Y=rnd.randrange(y+2,y+int(h*.68))
  star(d,X,Y,rnd.choice(['#fffbe5','#a396dc','#fdd2fa','#91d5ff']),rnd.choice([0,0,1,0,0,2]))
 for i,col in enumerate(['#8a76be','#655497','#463f7e']):
  xx=x
  while xx<x+w:
   ww=rnd.randrange(5,16);Y=y+h-rnd.randrange(h//7,h//3)+i*h//18
   if rnd.random()<.4:line(d,xx+3,Y-6,xx+3,Y,col)
   rect(d,xx,Y,ww,y+h-Y,col)
   for X in range(xx+1,xx+ww-1,3):
    for yy in range(Y+2,y+h-2,4):
     if rnd.random()<.5:rect(d,X,yy,1,2,rnd.choice(['#ffc7e7','#ffe7a8','#92c8ec','#b598df']))
   xx+=ww
def room():
 rnd=random.Random(24)
 im=Image.new('RGB',(448,270),'#aa88c4');d=ImageDraw.Draw(im)
 grad(im,(0,0,448,270),'#9a77b7','#ebacd6',True,26)
 for x in range(0,448,9):rect(d,x,0,4,182,'#b08dc3')
 for x in range(0,448,18):
  for y in range(0,160,18):star(d,x+4,y+5,'#d5a8da',2)
 deep='#4b3f78';dark='#62528c';md='#846196';ll='#eed8f8';white='#fff3fd';p='#f9aaca';bl='#97ddf7'
 rect(d,8,0,177,187,md,deep,2);sky(im,12,0,169,178)
 d.ellipse((48,29,78,59),'#ffeca5');d.ellipse((55,25,81,51),'#625396')
 for y in [26,87,89,177]:rect(d,9,y,172,4,deep);rect(d,9,y,172,2,'#be9ad8')
 rect(d,100,0,5,181,deep);rect(d,101,0,2,180,'#b695d6')
 for x,y,r in [(38,66,3),(78,73,2),(116,37,3),(30,99,2),(82,108,3),(130,102,3)]:star(d,x,y,'#fff5b2',r)
 for x,s in [(0,1),(188,-1)]:
  for a in range(0,30):
   co=['#956998','#be84b3','#eaa9cc','#f9c9e4','#c88abb','#d686b5'][a//5]
   d.line([(x+int(s*(a*(.28+.77*(1-sin(y*.016)))+5)),y) for y in range(190)],co,2)
  rect(d,x if s>0 else x-15,102,16,5,'#f6b0cf',deep)
 rect(d,0,179,192,8,deep);rect(d,1,180,190,3,ll);rect(d,0,188,192,35,'#7d589b')
 # wall snapshots
 for x,y,w,h,co in [(202,30,64,94,p),(292,27,33,39,ll),(334,46,28,32,bl),(393,23,36,44,p)]:
  rect(d,x+2,y+2,w,h,md);rect(d,x,y,w,h,ll);rect(d,x+3,y+3,w-6,h-10,co);heart(d,x+w//2-6,y+h//2-6,white);rect(d,x+w//2-6,y-2,12,5,'#ffe19e')
 # light garland
 for a in [0,142,285]:
  pts=[(a+i,int(3+22*sin(i*pi/144))) for i in range(145)];d.line(pts,deep)
  for x,y in pts[8::16]:
   line(d,x,y,x,y+4,dark);d.ellipse((x-2,y+3,x+2,y+7),rnd.choice([bl,'#ffea95',white,'#ff8eb9']))
 # wall shelf and treasures
 for y in [108,167]:
  rect(d,314,y,134,7,deep);rect(d,314,y,134,3,'#f8c2ec')
  for x in [327,429]:rect(d,x,y+6,4,8,dark)
 for x in list(range(322,361,6))+list(range(415,443,6)):
  h=rnd.randrange(18,33);rect(d,x,108-h,6,h,rnd.choice([ll,p,'#a5ddfb','#efc6b3']),deep)
  rect(d,x+1,111-h,4,2,white);line(d,x+1,104,x+4,104,md)
 def bunny(x,y,co):
  for xx in [x-7,x+6]:
   d.ellipse((xx-4,y-23,xx+4,y+1),co,deep);d.ellipse((xx-2,y-19,xx+2,y-5),p)
  d.ellipse((x-10,y+5,x+10,y+22),co,deep)
  d.ellipse((x-15,y-8,x+15,y+13),co,deep)
  for xx in [x-6,x+5]:rect(d,xx,y+1,2,3,deep);rect(d,xx-1,y+5,4,2,'#f4a5cb')
  line(d,x-1,y+4,x+1,y+4,deep);heart(d,x-5,y+11,'#e880b6')
  for xx in [x-10,x+9]:d.ellipse((xx-5,y+15,xx+4,y+22),co,deep)
 bunny(386,85,'#f6e9ff')
 # compact stereo
 rect(d,370,135,60,32,md,deep,2);rect(d,371,136,58,27,ll,deep)
 for x in [382,417]:
  d.ellipse((x-9,141,x+9,159),dark,deep);d.ellipse((x-5,145,x+5,155),md);d.ellipse((x-2,148,x+2,152),ll)
 rect(d,393,142,13,6,deep);rect(d,395,144,9,2,bl)
 for j in range(3):rect(d,394+j*4,154,3,3,p,md)
 # strings and charms
 for x,y in [(20,52),(151,67),(303,67),(430,41)]:
  line(d,x,0,x,y,'#fff4df');star(d,x,y,'#ffdf87',6);star(d,x,y,white,3)
 # bed, quilt and pillows
 rect(d,0,208,448,62,'#835b92',deep)
 d.rounded_rectangle((32,182,397,253),20,'#f6c1eb',deep,2)
 d.rounded_rectangle((293,174,421,234),14,ll,deep,2);d.rounded_rectangle((300,181,414,227),10,'#ffdaee','#be85c3',2)
 d.rounded_rectangle((0,216,465,310),14,'#c690c4',deep,2)
 for x in range(0,448,13):rect(d,x,221,4,49,'#df9ece')
 for y in [227,240,253,266]:rect(d,0,y,448,4,'#deaad5')
 bunny(406,213,'#fdf1de')
 # desk, little computer
 rect(d,0,250,134,20,md,deep);rect(d,0,251,132,4,'#ffd5ed')
 rect(d,25,239,38,11,ll,deep);d.rounded_rectangle((6,191,79,243),5,p,deep,2);d.rounded_rectangle((11,195,74,233),5,'#fee2eb',md,1)
 d.rounded_rectangle((15,198,70,230),4,'#615898',deep,2)
 logo(d,42,215)
 for x in range(15,33,3):line(d,x,236,x,239,md)
 rect(d,64,236,6,3,bl)
 # pen cup
 for i in range(6):line(d,92+i*3,239,87+5*i,rnd.randint(198,215),[deep,p,ll,bl][i%4],2)
 rect(d,89,224,22,26,bl,deep);rect(d,91,226,18,2,white);heart(d,95,233,white)
 # foreground chair
 d.rounded_rectangle((141,80,306,305),43,'#9885c6',deep,2)
 d.rounded_rectangle((148,85,299,294),35,'#f7d9ee',md,2)
 d.rounded_rectangle((158,87,289,298),29,'#a283b7',deep,2)
 return im.resize((896,540),0)
def bench(stage=9):
 im=Image.new('RGB',(224,135));sky(im,0,0,224,116)
 d=ImageDraw.Draw(im);k='#413564';r=random.Random(29)
 rect(d,0,115,224,20,'#595085',k);rect(d,0,116,224,2,'#bcabe2')
 for i in range(30):rect(d,r.randrange(221),r.randrange(119,135),r.randrange(3,11),1,'#8070a2')
 d.ellipse((23,14,45,36),'#fff2bc');d.ellipse((30,11,48,30),'#64569d')
 if stage>=1:
  for x in [64,130]:rect(d,x,79,6,37,k)
  for y in [74,83,96]:
   rect(d,56 if y<90 else 51,y,88 if y<90 else 98,9,k)
   rect(d,58 if y<90 else 53,y+1,84 if y<90 else 94,6,'#8cd3ef' if stage>=2 else '#dfbfd2')
   rect(d,58 if y<90 else 53,y+1,84 if y<90 else 94,2,'#e0fdff')
 if stage>=2:
  rect(d,155,41,5,76,k);rect(d,157,42,2,72,'#faadd2');rect(d,151,112,13,4,k)
  d.polygon([(145,43),(169,43),(157,30)],k);d.polygon([(148,42),(166,42),(157,34)],'#ffb0dc');rect(d,149,43,17,17,'#ffdf83',k,2);rect(d,153,47,9,9,'#ffffcd')
  for a in range(13):star(d,r.randrange(212),r.randrange(9,77),'#fff3c4',r.randrange(1,4))
 if stage>=3:
  rect(d,169,63,39,53,'#e88ab8',k,2);rect(d,171,65,35,49,'#ffcdea');rect(d,173,69,31,22,'#916699',k)
  for x in range(175,201,7):
   for y in [71,81]:rect(d,x,y,5,8,'#f9f9ff');rect(d,x,y+2,5,3,'#7bb6f3')
  rect(d,178,103,20,6,k);rect(d,196,94,7,4,'#e471ad')
 if stage>=4:duck(d,71,105)
 if stage>=5:duck(d,95,105)
 if stage>=6:
  rect(d,63,32,76,27,'#fff1f4',k,2)
  txt(d,101,44,'またあした',13,'jp',k,'mm')
  line(d,74,59,74,73,k,2);line(d,129,59,129,73,k,2)
 return im
if __name__=='__main__':
 room().save('room.png')
 for n in range(7):bench(n).save('bench%d.png'%n)
