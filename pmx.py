import zipfile,glob,io,struct,os,pickle
from PIL import Image
import numpy as np
z=zipfile.ZipFile(glob.glob('upload/*')[0],metadata_encoding='gbk')
f=io.BytesIO(z.read(next(n for n in z.namelist() if n.endswith('超天酱.Pmx'))));r=f.read
print(r(9));e,a,v,t,m,b,h,j=r(8)
def i(k=4):return int.from_bytes(r(k),'little',signed=True)
def s():return r(i()).decode('utf8' if e else 'utf-16-le')
def vec(n=3):return struct.unpack('<%df'%n,r(4*n))
print([s() for _ in range(4)])
N=i();print(N)
V=[];B=[];W=[]
for _ in range(N):
 V.append(vec(8));r(a*16);k=i(1);bn=[i(b) for _ in range([1,2,4,2,4][k])]
 if k==0:w=[1]
 if k in (1,3):
  w=[vec(1)[0]]; w.append(1-w[0])
  if k==3:r(36)
 if k in (2,4):w=list(vec(4))
 B.append([max(0,k) for k in bn]+[0]*(4-len(bn)));W.append(w+[0]*(4-len(w)));r(4)
V=np.array(V,'f');B=np.array(B,'i');W=np.array(W,'f')
F=np.frombuffer(r(i()*v),'u%d'%v).astype('i').reshape(-1,3)
files=[s() for _ in range(i())];textures=[]
for n,p in enumerate(files):
 q=next(q for q in z.namelist() if q.lower().endswith('/'+p.lower().replace(chr(92),'/')))
 im=Image.open(io.BytesIO(z.read(q))).convert('RGBA')
 print(n,p,im.size,im.getextrema()[3])
 im.thumbnail((1024,1024),Image.Resampling.LANCZOS);textures.append(np.asarray(im))
mat=[];offset=0
for idx in range(i()):
 name=s();en=s();diff=vec(4);spec=vec(4);amb=vec();flags=i(1);ed=vec(5);ti=i(t);sph=i(t);sm=i(1);r(1 if i(1) else t);s();lim=i()//3
 group=F[offset:offset+lim];offset+=lim
 pos=V[group.flatten(),:3];mat.append((group,ti,flags,diff,amb,name))
 print(idx,name,lim,ti,flags,np.round(diff,2),pos.min(0).round(1),pos.max(0).round(1))
bones=[];par=[];pt=[]
for a0 in range(i()):
 bones.append(s());s();pt.append(vec());par.append(i(b));i();g=i(2);r(b if g&1 else 12)
 if g&768:r(b+4)
 if g&1024:r(12)
 if g&2048:r(24)
 if g&8192:r(4)
 if g&32:
  r(b+8)
  for _ in range(i()):r(b);r(24 if i(1) else 0)
 print(a0,bones[-1],par[-1],np.round(pt[-1],2))
morph=[]
for _ in range(i()):
 name=s();s();i(1);k=i(1);n=i();body=r(n*([h+4,v+12,b+28]+[v+16]*5+[m+113,h+4,j+25])[k])
 print('m',len(morph),name,k,n)
 morph.append(np.frombuffer(body,[('idx','u%d'%v),('xyz','3f')]).copy() if k==1 else None)
pickle.dump((V,B,W,mat,bones,np.array(par),np.array(pt),morph,textures),open('pm.pkl','wb'),protocol=5)
