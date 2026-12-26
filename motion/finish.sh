#!/bin/zsh
# finish.sh PYTHON    cleans the car pictures, draws all 900 frames in six parts at the same time, joins them, adds the sound, makes the cover and copies under 30 MB for the phone -> motion/out/
cd "$(dirname "$0")"; P=$1; T=out; mkdir -p $T/parts; $P clean.py TOP EIGHT PARTS PAINT SPIN BACK || exit 1
# a repeatable seam: every part starts with a key picture, so the parts join without a new round of packing
for i in 0 1 2 3 4 5; do CRF=${CRF:-15} PRESET=medium node shoot.mjs film $T/parts/$i.mp4 1 ${SUB:-24} $((i * 150)) $((i * 150 + 150)) & done; wait
for i in 0 1 2 3 4 5; do echo "file 'parts/$i.mp4'"; done > $T/parts.txt; ffmpeg -y -loglevel error -f concat -safe 0 -i $T/parts.txt -c copy $T/picture.mp4 || exit 1
# the loudest hits stay under full scale, also after AAC packing, so nothing crackles on a phone
for w in music:.5:.74 plain:.95:.80; do a=(${(s/:/)w}); GAIN=${a[2]} $P sound.py $T/${a[1]}.wav $([ ${a[1]} = plain ] && echo nomusic) > /dev/null 2>&1; ffmpeg -y -loglevel error -i $T/${a[1]}.wav -af "aresample=192000,alimiter=limit=${a[3]}:attack=2:release=60:level=false,aresample=48000" -c:a pcm_s16le $T/l.wav && mv $T/l.wav $T/${a[1]}.wav; done
join() { ffmpeg -y -loglevel error -i $1 -i $T/$2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -t 30 -movflags +faststart $T/$3.mp4 }
join $T/picture.mp4 music six-gears; join $T/picture.mp4 plain six-gears-no-music
V=(-c:v libx264 -preset slow -b:v 7300k -maxrate 14000k -bufsize 16000k -pix_fmt yuv420p -profile:v high -level 4.2 -g 30 -bf 2 -aq-mode 3 -aq-strength .9 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -passlogfile $T/two)
ffmpeg -y -loglevel error -i $T/picture.mp4 $V -pass 1 -an -f null /dev/null && ffmpeg -y -loglevel error -i $T/picture.mp4 $V -pass 2 -an $T/small.mp4; join $T/small.mp4 music six-gears-phone; join $T/small.mp4 plain six-gears-no-music-phone
rm -f $T/two-0.log* $T/small.mp4; ls -l $T/*.mp4 | awk '{printf "%.1f MB  %s\n", $5 / 1e6, $9}'
