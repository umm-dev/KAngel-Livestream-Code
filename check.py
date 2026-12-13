import zipfile,glob,io,struct
from PIL import Image
z=zipfile.ZipFile(glob.glob('upload/*')[0],metadata_encoding='gbk')
print(z.testzip())
for n in z.namelist():
 if n.endswith('.txt'):
  a=z.read(n)
  print(a.decode('utf8' if a.startswith(b'\xef') else 'gbk',errors='replace'))
 if n.endswith('2.png') and n.count('/')==2:
  im=Image.open(io.BytesIO(z.read(n)));im.thumbnail((500,400));im.save('preview.png')
 if not n.lower().endswith('pmx'):continue
 print(n)
 f=io.BytesIO(z.read(n));r=f.read
 print(r(9));e,a,v,t,m,b,h,j=r(8)
 def i(k=4):return int.from_bytes(r(k),'little',signed=True)
 def s():return r(i()).decode('utf8' if e else 'utf-16-le')
 print([s() for _ in range(4)])
 N=i();print(N)
 for _ in range(N):
  r(32+a*16);r([b,b*2+4,b*4+16,b*2+40,b*4+16][i(1)]+4)
 r(i()*v)
 files=[s() for _ in range(i())];print('missing',[p for p in files if not any(q.lower().endswith('/'+p.lower().replace(chr(92),'/')) for q in z.namelist())])
 for _ in range(i()):
  s();s();r(65+t*2+1);r(1 if i(1) else t);s();i()
 bones=[]
 for _ in range(i()):
  bones.append(s());s();r(16+b);g=i(2);r(b if g&1 else 12)
  if g&768:r(b+4)
  if g&1024:r(12)
  if g&2048:r(24)
  if g&8192:r(4)
  if g&32:
   r(b+8)
   for _ in range(i()):r(b);r(24 if i(1) else 0)
 print(len(bones),bones[:35])
 morph=[]
 for _ in range(i()):
  morph.append(s());s();i(1);k=i(1);r(i()*([h+4,v+12,b+28]+[v+16]*5+[m+113,h+4,j+25])[k])
 print(len(morph),morph)
