import numpy as np,os,sys,json,time,re,concurrent.futures as cf
from misaki.ja import JAG2P
from scipy.io.wavfile import write
import onnxruntime as ort
g=JAG2P()
vocab=json.load(open('kcon.json'))['vocab']
voices=[np.fromfile('ko/voices/jf_'+name+'.bin','f').reshape(-1,256) for name in ('tebukuro','alpha','nezumi','gongitsune')]
def init():
 global s
 p=ort.SessionOptions();p.intra_op_num_threads=1;p.inter_op_num_threads=1
 p.add_session_config_entry("session.intra_op.allow_spinning","0")
 s=ort.InferenceSession("ko/onnx/model_quantized.onnx",sess_options=p,providers=['CPUExecutionProvider'])
def go(job):
 i,emo,ja=job
 path='vo/%03d'%i
 if os.path.isfile(path+'.wav'):return
 start=time.time()
 raw=ja.replace('超絶最かわてんしちゃん','ちょうぜつさいかわてんしちゃん').replace('超てんちゃん','ちょうてんちゃん').replace('ぽまえら','ぽまえら').replace('何で','なんで').replace('草生える','くさはえる').replace('一番','いちばん').replace('二番','にばん').replace('三番','さんばん').replace('「','').replace('」','').replace('明日','あした').replace('私','わたし').replace('初見','しょけん').replace('二羽','にわ').replace('一羽','いちわ').replace('五合','ごごう').replace('半目','はんめ')
 ph=g(raw)[0]
 ids=[vocab[c] for c in ph if c in vocab]
 assert 1<len(ids)<480,ja
 k=len(ids)
 speed={'r':.97,'h':1.02,'g':1.065,'l':1.04,'t':.91,'s':.905,'b':.94,'a':1.06,'d':.96,'w':1,'p':.99}.get(emo,.99)
 mix=np.array([.50,.18,.28,.04]) if emo in 'hlgwap' else np.array([.54,.24,.19,.03])
 sty=sum(w*v[k-1:k] for w,v in zip(mix,voices)).astype('f')
 vals=[np.array([[0]+ids+[0]],'int64'),sty,np.array([speed],'f')]
 a=s.run(None,dict(zip([f.name for f in s.get_inputs()],vals)))[0].ravel()
 ind=np.where(abs(a)>.008)[0]
 if len(ind): a=a[max(0,ind[0]-1400):ind[-1]+1600]
 open(path+'.txt','w').write(ph)
 write(path+'.wav',24000,(a*28000).clip(-32767,32767).astype('i2'))
 print(i,round(len(a)/24000,2),round(time.time()-start,2),ph,flush=True)
if __name__=='__main__':
 os.makedirs('vo',exist_ok=True)
 lines=[r.strip().split('|') for r in open('show.txt') if r.strip() and r[0]!='#']
 jobs=[(i,r[0],r[1]) for i,r in enumerate(lines) if i>=int(sys.argv[1])]
 import multiprocessing
 with cf.ProcessPoolExecutor(int(sys.argv[2]),initializer=init,mp_context=multiprocessing.get_context('fork')) as pool:list(pool.map(go,jobs))
