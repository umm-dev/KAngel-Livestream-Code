from rig import *
import time
for scale in [1,68,112]:
 s=time.time();c=time.process_time()
 for j in range(5):
  im=render(832,512,scale)
 print(scale, (time.time()-s)/5,(time.process_time()-c)/5)
