import urllib.request as u,concurrent.futures as c,os,sys,shutil
d=sys.argv[1]
def get(f):
 url='https://huggingface.co/Qwen/Qwen3-TTS-12Hz-'+d+'-Base/resolve/main/'+f
 target=d+'/'+f;os.makedirs(os.path.dirname(target),exist_ok=True)
 if os.path.exists(target):return
 for i in range(3):
  try:
   with u.urlopen(url,timeout=90) as r, open(target+'.part','wb') as h:
    shutil.copyfileobj(r,h,1024*1024)
    if r.headers.get('content-length'):assert int(r.headers['content-length'])==h.tell()
   os.rename(target+'.part',target); print(f,os.stat(target).st_size,flush=True);return
  except Exception as e: print(f,str(e)[:150],flush=True)
with c.ThreadPoolExecutor(7) as ex:list(ex.map(get,"model.safetensors speech_tokenizer/model.safetensors config.json generation_config.json tokenizer_config.json preprocessor_config.json vocab.json merges.txt speech_tokenizer/config.json speech_tokenizer/configuration.json speech_tokenizer/preprocessor_config.json".split()))
