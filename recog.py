import numpy as np,subprocess
import sys,os
from faster_whisper import WhisperModel
model=WhisperModel("wh",device="cpu",compute_type="int8",cpu_threads=4)
for n in sys.argv[1:]:
 print(n,flush=True)
 for s in model.transcribe(np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',n,'-ar','16000','-ac','1','-f','f32le','-']),'f'),language='ja',beam_size=2,condition_on_previous_text=False,word_timestamps=True)[0]:print(round(s.start,2),round(s.end,2),s.text,flush=True)
