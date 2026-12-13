import pyopenjtalk as j,time
print(j.__version__,flush=True)
t=time.time();s='インターネットの皆さん、こんばんは。今日もみんな、ちゃんと聞こえてる？';print(j.g2p(s),flush=True);print(time.time()-t)
x,sr=j.tts(s);print(len(x),sr,time.time()-t)
