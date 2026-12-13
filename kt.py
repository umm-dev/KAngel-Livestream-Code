import onnxruntime as ort,numpy as np,time
p=ort.SessionOptions();p.intra_op_num_threads=2;p.inter_op_num_threads=1
p.add_session_config_entry("session.intra_op.allow_spinning","0")
s=ort.InferenceSession("ko/onnx/model_quantized.onnx",sess_options=p,providers=['CPUExecutionProvider'])
print([(f.name,f.shape) for f in s.get_inputs()],flush=True)
sty=np.fromfile('ko/voices/jf_alpha.bin','f').reshape(-1,256)
t=time.perf_counter()
vals=[np.array([[0]+[32,43,50,20,114,34]*9+[0]],'int64'),sty[55:56],np.ones(1,'f')]
a=s.run(None,dict(zip([f.name for f in s.get_inputs()],vals)))
print(time.perf_counter()-t,a[0].shape,a[0].size/24000)
