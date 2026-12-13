source ./env; while [ ! -s 0.6B/model.safetensors ];do sleep 2;done
TTS=./qwen_tts; if test -x qsrc/qwen_tts; then TTS=qsrc/qwen_tts;fi
echo $TTS; date
time $TTS -d 0.6B --ref-audio ref.wav --save-voice ref.qvoice -l Japanese -j 5 --quant-mixed-cpu -t 'こんばんは。みんな、ちゃんと聞こえてる？' --seed 44 -m 95 -o out.wav
date
