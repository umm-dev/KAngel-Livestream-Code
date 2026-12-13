set -e
until [ "$(grep -l '^finished' frames/*.log|wc -l)" = 4 ]; do
 if grep -q -E "Error|Traceback" frames/*.log; then tail -n 10 frames/*.log; exit 1;fi
 sleep 2
done
date
python remux.py
date
ffprobe -loglevel error -show_entries 'stream=width,height,avg_frame_rate,nb_frames,start_time,duration,codec_name' -of json film.mp4
until test -s audio2.m4a && ffprobe -v quiet -show_entries format=duration -of default=nw=1 audio2.m4a | grep -q 'duration=1200'; do sleep 3;done
date
ffmpeg -loglevel error -y -i film.mp4 -i audio2.m4a -i KAngel-English.srt -i KAngel-Japanese.srt -f ffmetadata -i chapters.txt -map 0:v -map 1:a -map 2:s -map 3:s -map_metadata 4 -map_chapters 4 -metadata:s:a:0 language=jpn -metadata:s:s:0 language=eng -metadata:s:s:0 handler_name="English" -metadata:s:s:1 language=jpn -metadata:s:s:1 handler_name="Japanese" -disposition:s:0 0 -disposition:s:1 0 -c:v copy -c:a copy -c:s mov_text -movflags +faststart KAngel-Internet-Lost-and-Found.mp4
date
ffprobe -v error -show_entries 'format=duration,size:stream=codec_name,duration,nb_frames,avg_frame_rate,start_time,width,height:stream_tags=language:chapter=start_time,end_time' -of json KAngel-Internet-Lost-and-Found.mp4 >check.json
cat check.json
