import av
from fractions import Fraction
f=av.open('film.mp4');s=f.streams.video[0]
with av.open('opening.mp4','w') as out:
 stream=out.add_stream_from_template(s);stream.time_base=Fraction(1,10)
 for i,p in enumerate(f.demux(s)):
  if i<140:continue
  if i==630:break
  if i==140:assert p.is_keyframe and p.pts*s.time_base==14
  p.pts-=int(14/s.time_base);p.dts-=int(14/s.time_base);p.stream=stream;out.mux(p)
