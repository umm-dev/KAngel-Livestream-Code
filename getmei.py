import urllib.request as u
for s in ['normal','happy','bashful','angry','sad']:
 try:
  a=u.urlopen('https://raw.githubusercontent.com/MMDAgent/MMDAgent-Example/master/Voice/mei/mei_'+s+'.htsvoice',timeout=10).read()
  print(len(a));open('mei_'+s+'.htsvoice','wb').write(a)
 except Exception as e: print(str(e)[:70])
