import urllib.request as u,concurrent.futures as c,os,sys,shutil
d=sys.argv[1]
def get(f):
 url='https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/'+f
 target=d+'/'+f;os.makedirs(os.path.dirname(target),exist_ok=True)
 if os.path.exists(target):return
 for i in range(3):
  try:
   with u.urlopen(url,timeout=90) as r, open(target+'.part','wb') as h:
    shutil.copyfileobj(r,h,1024*1024)
    if r.headers.get('content-length'):assert int(r.headers['content-length'])==h.tell()
   os.rename(target+'.part',target); print(f,os.stat(target).st_size,flush=True);return
  except Exception as e: print(f,str(e)[:150],flush=True)
with c.ThreadPoolExecutor(7) as ex:list(ex.map(get,"config.json voices/jf_alpha.bin voices/jf_tebukuro.bin voices/jf_nezumi.bin voices/jf_gongitsune.bin onnx/model_quantized.onnx".split()))