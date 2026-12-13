from ui import *
def window(w,h,title):
 im=Image.new("RGBA",(w+5,h+5));d=ImageDraw.Draw(im)
 rect(d,5,5,w,h,'#3c235c9f');bevel(d,0,0,w,h,'#fff2fa')
 grad(im,(5,5,w-10,30),'#9566cd','#ea83bc',False,36)
 txt(d,13,19,title,20,'px','#fff')
 bevel(d,w-31,8,23,23,'#ffd2e2')
 txt(d,w-20,18,'×',17,'sym',ink,'mm',1,ink)
 return im,d
@lru_cache(None)
def card(head,top,bot,kind):
 im,d=window(300,171,head)
 if kind=='duck':
  q=Image.new('RGBA',(22,18));duck(ImageDraw.Draw(q),2,0);q=q.resize((53,44),0)
  im.paste(q,(95,46),q);im.paste(ImageOps.mirror(q),(150,46),ImageOps.mirror(q))
 elif kind=='mail':
  rect(d,124,51,51,33,'#ffb1d8',ink,2);d.polygon([(125,53),(173,53),(150,73)],ink);d.polygon([(128,53),(170,53),(150,70)],'#ffe5f5');heart(d,144,65,'#fa4291')
 elif kind=='file':
  rect(d,132,44,33,44,'#fff',ink,2)
  for y in (54,60,66,72):rect(d,138,y,20,2,'#9d75c4')
  rect(d,156,69,18,14,pink,ink,2);d.arc((159,60,171,77),180,360,ink,2)
 else:
  for j in range(3):heart(d,103+36*j,57,pink if j<int(kind) else '#d6c5e1',2)
 txt(d,150,108,top,21,'body',ink,'mm')
 txt(d,150,141,bot,17,'body','#815097','mm')
 return asset(im)
@lru_cache(None)
def poll(step):
 im,d=window(309,231,'Live poll' if step<12 else 'Poll closed')
 txt(d,17,58,'What should I send?',20,'body')
 a=(0 if step==0 else 40 if step<3 else 24 if step<7 else 19 if step<10 else 17)
 b=(0 if step==0 else 19 if step<3 else 13 if step<7 else 10 if step<10 else 8)
 for j,(m,num) in enumerate(zip(['Hey, long time','Tomorrow = today?','Duck sticker'],[a,b,100-a-b if step else 0])):
  y=81+47*j;rect(d,15,y,278,39,'#eaddff')
  if num:rect(d,15,y,round(278*num/100),39,'#ffb5db' if j==2 else '#bbdfff')
  txt(d,23,y+19,m,17)
  txt(d,284,y+19,str(num)+'%',17,'mono',ink,'rm')
  if j==2:duck(d,150,y+11)
 return asset(im)
@lru_cache(45)
def tune(step,play):
 im,d=window(270,151,'WAV player')
 txt(d,15,55,'LOOP_06.WAV',16,'mono')
 txt(d,251,55,'0:0%d'%min(6,step//5),16,'mono',ink,'rm')
 rect(d,15,73,240,43,'#513769')
 for k in range(47):
  m=int(5+14*abs(sin(k*9.1)*cos(k*1.2+.41*step)))
  rect(d,18+5*k,94-m,3,2*m,'#ffb2dc' if k/47<step/30 else '#8ed8ff')
 txt(d,16,130,'PLAYING' if play else 'PAUSED',14,'silk',ink)
 rect(d,115,128,138,6,'#dccbec');rect(d,115,128,round(138*step/30)+1,6,'#ff72af')
 return asset(im)
@lru_cache(None)
def draft(stage):
 im,d=window(353,229,'DRAFT_001.TXT')
 rect(d,11,42,330,173,'#fffcff','#c2a3cc',2)
 txt(d,23,62,'23:59    /    one year ago',15,'mono','#77578e')
 text=[[],['If you search for my name','tomorrow and nothing','comes up...'],['Where will you all meet?'],['And if it’s okay, could you','save me a seat too?']][stage]
 for no,s in enumerate(text):txt(d,23,94+no*26,s,20)
 rect(d,23,100+len(text)*26,10,3,'#d94791')
 return asset(im)
@lru_cache(None)
def paint(n):
 im,d=window(367,267,'paint.exe')
 im.paste(Image.open('bench%d.png'%n).resize((343,206),0),(12,45))
 rect(d,10,43,347,210,None,ink,2)
 return asset(im)
@lru_cache(None)
def backdrop(which):
 im=Image.open('bench%d.png'%(6 if which in (3,4,5) else 0)).resize((896,540),0).convert('RGBA')
 d=ImageDraw.Draw(im)
 if which in [0,1,2,4,5]:
  box=Image.new('RGBA',im.size,(52,31,86,65));im=Image.alpha_composite(im,box);d=ImageDraw.Draw(im)
 if which in (0,1):
  b=badge().resize((152,92),0);im.paste(b,(372,93),b)
  txt(d,448,219,'KAngel',83,'px','#fff2fc','mm',5,'#633a8c')
  txt(d,448,290,'Internet Lost & Found',40,'px','#ffdaec','mm',4,'#603478')
  txt(d,448,355,'STARTING SOON' if which==0 else 'WELCOME BACK',23,'silk','#fffad8','mm',2,'#532e77')
 elif which==2:
  im=Image.open('room.png').convert('RGBA');d=ImageDraw.Draw(im)
  m,k=window(348,160,'KAngel.exe')
  txt(k,174,77,'Water break',34,'px',ink,'mm')
  txt(k,174,123,'MIC ON',20,'silk','#b22167','mm')
  k.ellipse((104,117,116,129),'#ed4484')
  im.paste(m,(269,188),m)
 elif which==4:
  txt(d,448,133,'See you tomorrow!',56,'px','#fff6ff','mm',4,'#442962')
  txt(d,448,192,'またあした',28,'jp','#ffe5a9','mm',3,'#442962')
 elif which==5:
  m,k=window(612,282,'Credits.txt')
  for i,(s,z,f) in enumerate([('Internet Lost & Found',34,'px'),('Unofficial fan animation   /   Synthetic voice',21,'body'),('KAngel model and physics by FiXEll',21,'body'),('TDA, WYKP, Papergame, iRon012, Illusion, FiXEll',19,'body'),('Japanese speech   /   Kokoro-82M',19,'body'),('Thank you for watching!',24,'px')]):txt(k,306,[69,108,147,176,208,247][i],s,z,f,ink,'mm')
  im.paste(m,(142,119),m)
 return asset(im)
@lru_cache(None)
def waiting(i):
 im=Image.new('RGB',(318,14),'#442965');d=ImageDraw.Draw(im)
 for j in range(26):rect(d,4+j*12,3,10,8,'#fbb4d6' if j<i else '#896da8')
 return asset(im)
def pane(i,t,tm):
 def start(k):return tm[k][0]
 def end(k):return tm[k][1]
 c=card
 if 9<=i<=11:return c('New session','Lost items','0 of 3 returned','0')
 if 15<=i<=19 or 26<=i<=28:return c('Desktop','DRAFT_001.TXT','Locked until 3 returns','file')
 if 29<=i<=33:return c('Inbox   /   01','Sea Salt','Last seen at 2:13 AM','mail')
 if 43<=i<=54:return poll(max(0,min(12,int((t-start(46))*12/(start(52)-start(46))))))
 if 57==i and t<end(i)+.48:return c('Item returned!','Tomorrow','1 of 3 returned','1')
 if 58<=i<=70 or (i==57 and t>end(57)+.58) or i in [85,156]:
  play=next((t-s for s in [end(57)+.7,end(65)+.6,start(69)+.25,end(156)+.27] if 0<t-s<6),None)
  return tune(30 if play==None else int(play*5),play!=None)
 if 78<=i<=83:return c('New reply','Barley Tea','Calling my sister...','mail')
 if i==86:return c('Item returned!','The missing title','2 of 3 returned','2')
 if 100<=i<=106:return c('Inbox   /   03','Front Row','Is my seat still there?','mail')
 if 121<=i<=124:return c('Front Row','Dinner tonight','Beef stew over rice','mail')
 if i==126:return c('Item returned!','Your seat','3 of 3 returned','3')
 if i in [127,128,129]:return c('Desktop','DRAFT_001.TXT','Ready to open','3')
 if 130<=i<=138:return draft(0 if i<136 else 1 if i==136 else 2)
 if i in [161,162]:return c('New reply','Sea Salt','Two new messages','mail')
 if 163<=i<=165:return c('Sea Salt','2:13 AM    /    2:13 AM','Delivered','duck')
 if 148<=i<=179:return paint(0 if i<151 else 1 if i<154 else 2 if i<155 else 3 if i<157 else 4 if i<166 else 5 if i<171 else 6)
 if 180<=i<=183:return draft(3 if i>=182 else 0)
 return None
