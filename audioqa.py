import av,json,numpy as np
a=av.open('KAngel-Internet-Lost-and-Found.mp4')
t=json.load(open('timing.json'))[0]
arr=[];lost=0;end=0
for fr in a.decode(audio=0):
 if fr.pts!=end:lost+=1
 arr.append(fr.to_ndarray()[0])
 end=fr.pts+fr.samples
sr=fr.sample_rate
z=np.concatenate(arr)
rms=[float(np.sqrt(np.mean(z[round(s*sr):round(e*sr)]**2))) for s,e in t]
print('rate',sr,'gaps',lost,'decoded samples',len(z),'range',np.max(np.abs(z)),'cue number',len(t),'cue rms min',min(rms),'median',np.median(rms),'max',max(rms))
