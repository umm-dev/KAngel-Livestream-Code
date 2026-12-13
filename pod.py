import urllib.request as u,xml.etree.ElementTree as et,json
rss=json.load(open('1890136604.json'))['results'][0]['feedUrl']
a=u.urlopen(rss,timeout=25).read();open('pod.xml','wb').write(a)
l=et.fromstring(a).findall('.//item')
for i,t in enumerate(l): print(i,t.findtext('title'),flush=True)
for n in [0,-1]:
 url=l[n].find('enclosure').attrib['url']
 print(url[:140],flush=True)
 with u.urlopen(url,timeout=40) as r:open('radio%d.mp3'%n,'wb').write(r.read())
