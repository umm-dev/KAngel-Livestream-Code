export OPENBLAS_NUM_THREADS=1
mkdir -p frames
for i in 0 1 2 3; do
 python video.py $((i*3000)) $(((i+1)*3000)) frames/$i.264 2 21.5 >frames/$i.log 2>&1 &
done
wait
for i in 0 1 2 3; do tail -2 frames/$i.log;done
