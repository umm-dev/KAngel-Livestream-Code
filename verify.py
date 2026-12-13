from PIL import Image,ImageDraw
import av,numpy as np,os,sys,json
name=sys.argv[1]
i=av.open(name)
v=i.streams.video[0];a=i.streams.audio[0]
expected=49 if 'Preview' in name else 1200
assert v.frames==expected*10 and v.duration*v.time_base==expected
assert abs(a.duration*a.time_base-expected)<.1
print(name,v.frames,a.duration*a.time_base)
v.thread_count=2
tlist=[.1,10,22,39,48.8] if expected==49 else [1,15,34,172,299.7,300.2,398,550,599.6,600.1,730,795,899.8,900.1,949,1047,1055,1175,1192,1199.7]
sheet=Image.new('RGB',(320*4,180*((len(tlist)+3)//4)))
for p,t in enumerate(tlist):
 i.seek(int(t/v.time_base),stream=v)
 for fr in i.decode(v):
  if float(fr.pts*v.time_base)+.001>=t:break
 assert abs(t-float(fr.pts*v.time_base))<.11
 f=fr.to_image().resize((320,180))
 assert np.asarray(f).std()>25
 sheet.paste(f,(p%4*320,p//4*180))
sheet.save(name+'.jpg',quality=92)
print('checked frames',len(tlist))
i.close()
