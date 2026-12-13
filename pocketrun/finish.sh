set -e
until [ "$(find pocket-lines -name '*.wav' | wc -l)" -eq 195 ]; do sleep 5; done
OPENBLAS_NUM_THREADS=1 python pocketrun/mix.py
ffmpeg -v error -y -i film.mp4 -i pocket-english.wav -i KAngel-English.srt -f ffmetadata -i chapters.txt -map 0:v -map 1:a -map 2:s -map_chapters 3 -c:v copy -c:a aac -b:a 96k -c:s mov_text -metadata:s:a:0 language=eng -metadata comment='Unofficial fan animation with synthetic voice' -movflags +faststart KAngel-English-Clone.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name -of compact KAngel-English-Clone.mp4
