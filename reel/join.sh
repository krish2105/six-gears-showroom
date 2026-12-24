#!/bin/zsh
# ./join.sh reel|story      pictures + sound -> <name>.mp4, 1080 x 1920, 30 a second, H.264 + AAC: what Instagram asks for
set -e; cd "$(dirname "$0")"; n=$1; I=$(ffmpeg -hide_banner -i frames/$n.wav -af ebur128 -f null - 2>&1 | grep "I: " | tail -1 | sed -E 's/.*I: +(-?[0-9.]+).*/\1/'); G=$(( -16.0 - I ))
ffmpeg -y -v error -framerate 30 -i frames/cut-$n/%04d.jpg -i frames/$n.wav -vf "scale=1080:1920:out_color_matrix=bt709:out_range=tv,format=yuv420p" -af "volume=${G}dB,alimiter=limit=.80:level=false,aresample=48000" -c:v libx264 -preset slow -crf 16 -maxrate 22M -bufsize 40M -profile:v high -level 4.2 -g 30 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -c:a aac -b:a 256k -movflags +faststart -shortest topline-$n.mp4
echo "$n: sound was $I LUFS, now -16"; ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration -show_entries format=size,bit_rate -of compact topline-$n.mp4
