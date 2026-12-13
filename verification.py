from video import *
print('messages',len(ev),'chapters',len(chap),len(tm))
for s in ls:
 try:k=caption(s[4])
 except:print(s);raise
test=Image.new('RGB',(1280,480))
for l,i in enumerate([4,42,55]):
 for k in range(8):
  t=tm[i][0]+.1*k+1.21
  scene(t);test.paste(snap().crop((416,243,576,403)),(k*160,l*160))
print([(tm[i],lips[i]) for i in [4,42,55]])
test.save('vis.png')
