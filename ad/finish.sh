#!/bin/zsh
# finish.sh PYTHON [folder]    sound, cut, cover, and copies under 30 MB for the phone -> ad/out/      PART=0-150 tries only a piece
cd "$(dirname "$0")"; P=$1; F=${2:-full}; T=${T:-out}; mkdir -p $T; GAIN=.8 $P sound.py $T/music.wav > $T/sound.txt & $P sound.py $T/plain.wav nomusic >> $T/sound.txt & wait
# the loudest hits stay under full scale, also after AAC packing, so nothing crackles on a phone
for w in music:.68 plain:.80; do ffmpeg -y -loglevel error -i $T/${w%:*}.wav -af "aresample=192000,alimiter=limit=${w#*:}:attack=2:release=60:level=false,aresample=48000" -c:a pcm_s16le $T/l.wav && mv $T/l.wav $T/${w%:*}.wav; done
CRF=${CRF:-15} $P cut.py $T/film.mp4 $T/music.wav $F || exit 1
A=${${PART:-0-900}%-*}; ffmpeg -y -loglevel error -i $T/film.mp4 -ss $((A / 30.)) -i $T/plain.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $T/film-no-music.mp4
# dark skies and black studio: aq-mode 3 spends its bits there, so no steps and blocks in the shadows, also after Instagram has packed it again
V=(-c:v libx264 -preset slower -b:v 7600k -maxrate 14000k -bufsize 16000k -pix_fmt yuv420p -profile:v high -level 4.2 -g 30 -bf 2 -aq-mode 3 -aq-strength .9 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -passlogfile $T/two)
ffmpeg -y -loglevel error -i $T/film.mp4 $V -pass 1 -an -f null /dev/null && ffmpeg -y -loglevel error -i $T/film.mp4 $V -pass 2 -c:a aac -b:a 192k -ar 48000 -movflags +faststart $T/film-phone.mp4
ffmpeg -y -loglevel error -i $T/film-phone.mp4 -i $T/film-no-music.mp4 -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart $T/film-no-music-phone.mp4; rm -f $T/two-0.log*
$P cut.py $T/cover.png 772 $F && ffmpeg -y -loglevel error -i $T/cover.png -q:v 2 $T/cover.jpg; ls -la $T | awk '{print $5, $9}'
