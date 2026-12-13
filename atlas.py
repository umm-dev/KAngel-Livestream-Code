from pose import *
from rig import makepatches
import os,sys,struct,time
types='mrhtlspgawdbkvyqfzo'
frames=32
def build(e,j):
 u=j/frames
 v=u*2*pi
 a=min(1,u*5,(1-u)*5);a=a*a*(3-2*a)
 i=types.index(e)
 def blink(c):
  return max(0,1-abs(j-c)/2)**.64
 eye=blink(18+i%9)
 ex={33:.26};ar={};zoom=0
 # tilt, turn, roll
 hx,hy,hz,roll,gaze=0,0,0,0,0
 if e=='r':hx,hy,hz,roll,gaze=-6,-12,-3,-2,-5;ex={9:.28,44:.4,33:.18}
 if e=='m':hx,hy,hz,roll,gaze=1,5,4,1,-2
 if e=='h':hx,hy,hz,roll,gaze=3,-2,-7,1,1;ex={33:.82,45:.8,8:.1};ar=gesture('R',a,.8*sin(3*v))
 if e=='t':hx,hy,hz,roll,gaze=-3,3,6,-2,-1;ex={33:.64,44:.7,42:.23,9:.17};zoom=5
 if e=='l':hx,hy,hz,roll,gaze=6,3,6,2,0;ex={33:.88,45:.8,1:.95};eye=0
 if e=='s':hx,hy,hz,roll,gaze=-9,8,2,-1,-1;ex={34:.28,44:1,39:.22,8:.36}
 if e=='p':hx,hy,hz,roll,gaze=5,-5,-5,3,-1;ex={9:.57,27:.61,50:.8}
 if e=='g':hx,hy,hz,roll,gaze=2,-7,4,-1,-3;ex={8:.64,39:.38,47:.8};zoom=8
 if e=='a':hx,hy,hz,roll,gaze=-5,-5,-4,2,0;ex={10:.22,46:.98,34:.52};ar=gesture('R',a,.3*sin(v*2),1)
 if e=='w':hx,hy,hz,roll,gaze=1,-1,8,-1,0;ex={2:.99,33:.98,42:.6,45:.45};eye=0;ar=gesture('L',a,.62+.19*sin(v*2),2)
 if e=='d':hx,hy,hz,roll,gaze=-3,-1,1,0,-3;ex={9:.75,44:.57,34:.5,48:.31}
 if e=='b':hx,hy,hz,roll,gaze=-4,8,-5,-2,5;ex={33:.61,44:.4,42:.91,9:.13}
 if e=='k':hx,hy,hz,roll,gaze=5,-7,-4,-1,1;ex={33:.87,45:.8,38:1};eye=0
 if e=='v':hx,hy,hz,roll,gaze=1,4,-6,-1,0;ex={33:.75,45:.35,37:1};eye=0;ar=gesture('R',a,.38+.2*sin(v*3),2)
 if e=='y':hx,hy,hz,roll,gaze=1,6,7,1,0;ex={33:.38,8:.24};ar=gesture('R',a,.2,3);ar.update(gesture('L',a,.2,3))
 if e=='q':hx,hy,hz,roll,gaze=-1,13,-4,1,6;ex={33:.21,44:.18,9:.08}
 if e=='f':hx,hy,hz,roll,gaze=2,-3,5,0,-1;ex={33:.64,45:.3,8:.15};ar=gesture('R',a,.8*sin(v*3));ar.update(gesture('L',a,-.76*sin(v*3)))
 if e=='z':hx,hy,hz,roll,gaze=1,1,2,3*sin(v*2),1;ex={33:.74,45:.7};ar=gesture('R',a,.5*sin(2*v));ar.update(gesture('L',a,.8*cos(2*v)));hz+=9*sin(v*2)
 if e=='o':hx,hy,hz,roll,gaze=6,3,2,-3,0;ex={1:.97,33:.69,42:.45};eye=0
 ex={k:b*a for k,b in ex.items()};ex[33]=ex.get(33,0)+.26*(1-a);ex[0]=eye
 if eye:ex[9]=0;ex[8]=0
 s=(1.35 if e!='l' else 3.3)
 ar0=gesture('R',0);ar0.update(gesture('L',0));ar0.update(ar)
 im=render(896,540,102+zoom*a,cy=-.7*s*sin(3*v)+(8 if e=='d' else 0)*a,head=(hx*a+s*sin(2*v),hy*a+1.6*sin(v),hz*a+1.4*sin(2*v)),body=(0,.75*sin(v),a*roll+.65*sin(v)),expr=ex,eyes=(a*(-3 if e=='r' else -hx*.45),a*gaze+1.3*sin(v*2)),hair=(2*sin(v)-a*hz*.5,-2*sin(v*2)-a*hz*.5),arm=ar0)
 pos,patch=makepatches(im)
 return im,pos,patch
if __name__=='__main__':
 os.makedirs('at',exist_ok=True)
 st=time.time()
 for j in ([13,0]+[n for n in range(1,32) if n!=13]):
  for e in types[int(sys.argv[1])::int(sys.argv[2])]:
   if os.path.exists('at/%s%02d'%(e,j)):continue
   im,pos,patch=build(e,j)
   with open('at/%s%02d'%(e,j),'wb') as f:
    f.write(struct.pack('ii',*pos));f.write(patch.tobytes());f.write(im.tobytes())
  print(j,round(time.time()-st,2),flush=True)
