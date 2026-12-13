import numpy as np,subprocess
for n in ['0','-1']:
 a=np.frombuffer(subprocess.check_output(('ffmpeg -loglevel error -i radio'+n+'.mp3 -ar 8000 -f f32le -').split()),'f').reshape(-1,2)
 m=a.mean(1);d=(a[:,0]-a[:,1])/2
 def db(a):return 10*np.log10((a[:len(a)//80000*80000].reshape(-1,50,1600)**2).mean(2)+1e-10)
 y=db(m);x=db(d)
 print(n,len(x));print([(i*10,round(float(x[i].mean())),round(float(y[i].max())),round(float(y[i].min()))) for i in list(range(12))+list(np.argsort(x.mean(1))[:10])])
