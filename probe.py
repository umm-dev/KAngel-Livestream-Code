import concurrent.futures as c, urllib.request
def fetch(u):
 try:
  a=urllib.request.urlopen(u,timeout=18);print(u,a.status,a.headers.get('content-length'),a.read(100),flush=True)
 except Exception as e:print(u,str(e)[:200])
with c.ThreadPoolExecutor(10) as ex:list(ex.map(fetch, ['https://www.youtube.com/watch?v=OpOGfbtx_EY','https://huggingface.co/api/models/Qwen/Qwen3-TTS-12Hz-1.7B-Base','https://huggingface.co/api/models/cstr/qwen3-tts-0.6b-base-GGUF','https://github.com/HaujetZhao/Qwen3-TTS-GGUF','https://huggingface.co/hexgrad/Kokoro-82M/resolve/main/kokoro-v1_0.pth','https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/onnx/model_quantized.onnx','https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/resolve/main/voices/jf_alpha.bin','https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-Base/resolve/main/model.safetensors']))
