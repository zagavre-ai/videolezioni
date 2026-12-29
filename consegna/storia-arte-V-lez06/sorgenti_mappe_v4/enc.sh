#!/bin/bash
# uso: enc.sh M1 frames
cd /home/user/work/a6v4/src; export NODE_PATH=$(npm root -g) OMP_THREAD_LIMIT=1
M=$1; N=$2
nice node render4.js frames $PWD/map4_$M.html - 30 $N | nice ffmpeg -y -v warning -f image2pipe -framerate 30 -c:v mjpeg -i - -c:v libx264 -preset veryfast -crf 21 -bf 0 -refs 1 -x264-params keyint=60:colorprim=undef:transfer=undef:colormatrix=undef -vf setsar=0 -pix_fmt yuv420p -r 30 -threads 2 -frames:v $N -movflags +faststart /home/user/work/a6v4/${M}_video.mp4
echo done $M
