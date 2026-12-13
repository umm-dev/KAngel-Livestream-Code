import av,sys,re,os,time
from fractions import Fraction as Q
def poc(p):
 b=bytes(p);j=0
 while True:
  j=b.index(b'\0\0\1',j)+3
  kind=b[j]&31
  if kind in (1,5):break
  j+=1
 bits=''.join(f'{a:08b}' for a in b[j+1:j+15].replace(b'\x00\x00\x03',b'\x00\x00'));ptr=0
 def ue():
  nonlocal ptr
  n=bits.index('1',ptr)-ptr;ptr+=n*2+1;return int(bits[ptr-n-1:ptr],2)-1
 assert ue()==0
 ue();assert ue()==0;ptr+=4
 if kind==5:ue()
 return int(bits[ptr:ptr+6],2)
def build(dst,files):
 i=0;allp=set();start=0
 with av.open(dst,'w') as out:
  for f in files:
   with av.open(f,format='h264') as c:
    st=c.streams.video[0]
    if i==0:
     video=out.add_stream_from_template(st);video.time_base=Q(1,10)
    for p in c.demux(st):
     if not p.size:continue
     if p.is_keyframe:start=i
     c0=poc(p);assert c0%2==0
     pts=i+((c0//2-(i-start)+16)%32-16)
     assert -2<=pts-i<=4 and pts not in allp,(i,start,pts)
     allp.add(pts);p.stream=video;p.time_base=Q(1,10);p.pts=pts;p.dts=i-2;p.duration=1;out.mux(p);i+=1
    print('muxed',f,i,flush=True)
  assert allp==set(range(i))
 return i
if __name__=='__main__':
 if len(sys.argv)>1:build('tempo.mp4',['test.264'])
 else:assert build('film.mp4',['frames/%d.264'%n for n in range(4)])==12000
