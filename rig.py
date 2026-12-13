from ctypes import CDLL,c_int as I,c_void_p as P,c_float as F
from math import sin,cos,pi
from PIL import Image
import numpy as np,pickle
V,B,W,mat,bones,par,pt,morph,textures=pickle.load(open('pm.pkl','rb'))
tex=np.full((1,1,4),255,'uint8')
lib=CDLL('./anim.so')
lib.mats.argtypes=[I,I,I,P];lib.draw.argtypes=[I,I,P,I,P,P,P,P,I,P,F,F,F,F,F]
faces=[]
for m,(group,ti,flags,diff,amb,name) in enumerate(mat):
 t=tex if ti<0 else textures[ti]
 lib.mats(m,t.shape[1],t.shape[0],t.ctypes.data)
 if m in (12,13,14,19,23,24,25,27,28,29):continue
 faces.append(np.column_stack((group,np.full(len(group),m,'i'))))
faces=np.concatenate(faces);idx,iv=np.unique(faces[:,:3],return_inverse=True)
faces[:,:3]=iv.reshape(-1,3)
V,B,W=[np.ascontiguousarray(t[idx]) for t in (V,B,W)]
mi=np.full(idx.max()+100000,-1,int);mi[idx]=np.arange(len(idx));M={}
for m,f in enumerate(morph):
 if f is None:continue
 use=(mi[f['idx']]>=0)&(np.abs(f['xyz']).max(1)>.00001);M[m]=(mi[f['idx'][use]],f['xyz'][use])
def rot(x=0,y=0,z=0):
 x*=pi/180;y*=pi/180;z*=pi/180
 a,b,c,d,e,f=cos(x),sin(x),cos(y),sin(y),cos(z),sin(z)
 return np.array([[c*e,b*d*e-a*f,a*d*e+b*f],[c*f,b*d*f+a*e,a*d*f-b*e],[-d,b*c,a*c]])
ident=np.eye(3)
def render(w=896,h=536,scale=99,cx=0,cy=0,head=(0,0,0),body=(0,0,0),eyes=(0,0),expr={},hair=(0,0),arm=None,light=1):
 vv=V.copy()
 for m,val in expr.items():
  if val>.0001 and m in M:
   idx,mv=M[m];vv[idx,:3]+=mv*val
 mods={5:rot(*body),8:rot(*head),113:rot(*eyes),115:rot(*eyes),12:rot(0,-7,40),50:rot(0,7,-40),405:rot(0,0,hair[0]),420:rot(0,0,hair[1])}
 if arm:mods.update(arm)
 mt=np.zeros((441,3,4),'f');mt[:,:,:3]=ident
 for j in range(1,441):
  p=par[j];mt[j]=mt[p]
  if j in mods:
   R=mt[p,:,:3];r=R@mods[j];mt[j,:,:3]=r;mt[j,:,3]+=(R-r)@pt[j]
 buf=np.zeros((h,w,4),'uint8')
 lib.draw(w,h,buf.ctypes.data,len(vv),vv.ctypes.data,B.ctypes.data,W.ctypes.data,mt.ctypes.data,len(faces),faces.ctypes.data,scale,w/2+cx,h*.47+cy,light,expr.get(42,0))
 render.ctx=mt,scale,w/2+cx,h*.47+cy,expr,light
 return Image.fromarray(buf)
if __name__=='__main__':
 import time
 s=time.perf_counter()
 for i in range(30):
  im=render(head=(2,5,-6),expr={14:.6,33:.5})
 print((time.perf_counter()-s)/30)
 im.save('a.png')

fm=faces[faces[:,3]<3].copy()
sub,iv=np.unique(fm[:,:3],return_inverse=True)
fm[:,:3]=iv.reshape(-1,3)
sm=np.full(len(V),-1);sm[sub]=np.arange(len(sub));morph2={}
for k,(ix,vec) in M.items():
 use=sm[ix]>=0
 morph2[k]=(sm[ix[use]],vec[use])
sv,sb,sw=V[sub],B[sub],W[sub]
def makepatches(im):
 mt,scale,xx,yy,expr,light=render.ctx
 v=mt[8]@np.array([0,16.47,-.936,1])
 sc=scale/(1+.018*v[2]);x0=round(xx+sc*v[0])-36;y0=round(yy+sc*(16.7-v[1]))-25
 patches=[]
 for e in [{15:.48,33:.13},{14:.77},{18:.8},{17:.78,33:.15},{16:.69}]:
  vv=sv.copy()
  for m,val in list(expr.items())+list(e.items()):
   if val>.0001 and m in morph2:
    idx,mv=morph2[m];vv[idx,:3]+=mv*val
  buf=np.zeros((50,72,4),'uint8')
  lib.draw(72,50,buf.ctypes.data,len(vv),vv.ctypes.data,sb.ctypes.data,sw.ctypes.data,mt.ctypes.data,len(fm),fm.ctypes.data,scale,xx-x0,yy-y0,light,0)
  patches.append(buf[3:-3,3:-3,:].copy())
 return (x0+3,y0+3),np.stack(patches)
