import json,urllib.request as u,hashlib
a=next(f for f in json.load(open('release'))['assets'] if f['name']=='qwen_tts-linux-x86_64')
print(a['size'],a['digest'],flush=True)
b=u.urlopen(a['browser_download_url'],timeout=50).read()
assert 'sha256:'+hashlib.sha256(b).hexdigest()==a['digest']
open('qwen_tts','wb').write(b)
