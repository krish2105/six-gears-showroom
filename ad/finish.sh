#!/bin/zsh
# finish.sh PYTHON [folder]    sound, cut, cover, and copies under 30 MB for the phone -> ad/out/      PART=0-150 tries only a piece
# T=out/hire NAME=hire COVER=22 GAIN=.62 finish.sh PYTHON    the same for "This is not an ad" (hire_sound.py, hire_cut.py)
cd "$(dirname "$0")"; P=$1; F=${2:-full}; T=${T:-out}; N=${NAME:-film}; X=${NAME:+${NAME}_}; C=${NAME:+$NAME-}cover; mkdir -p $T; GAIN=${GAIN:-.8} $P ${X}sound.py $T/music.wav > $T/sound.txt & GAIN=1 $P ${X}sound.py $T/plain.wav nomusic >> $T/sound.txt & wait
# the loudest hits stay under full scale, also after AAC packing, so nothing crackles on a phone
for w in music:.68 plain:.80; do ffmpeg -y -loglevel error -i $T/${w%:*}.wav -af "aresample=192000,alimiter=limit=${w#*:}:attack=2:release=60:level=false,aresample=48000" -c:a pcm_s16le $T/l.wav && mv $T/l.wav $T/${w%:*}.wav; done
CRF=${CRF:-15} $P ${X}cut.py $T/$N.mp4 $T/music.wav $F || exit 1
A=${${PART:-0-900}%-*}; ffmpeg -y -loglevel error -i $T/$N.mp4 -ss $((A / 30.)) -i $T/plain.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -shortest -movflags +faststart $T/$N-no-music.mp4
# dark skies and black studio: aq-mode 3 spends its bits there, so no steps and blocks in the shadows, also after Instagram has packed it again
V=(-c:v libx264 -preset slower -b:v 7540k -maxrate 14000k -bufsize 16000k -pix_fmt yuv420p -profile:v high -level 4.2 -g 30 -bf 2 -aq-mode 3 -aq-strength .9 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -passlogfile $T/two)
ffmpeg -y -loglevel error -i $T/$N.mp4 $V -pass 1 -an -f null /dev/null && ffmpeg -y -loglevel error -i $T/$N.mp4 $V -pass 2 -c:a copy -movflags +faststart $T/$N-phone.mp4
ffmpeg -y -loglevel error -i $T/$N-phone.mp4 -i $T/$N-no-music.mp4 -map 0:v -map 1:a -c copy -movflags +faststart $T/$N-no-music-phone.mp4; rm -f $T/two-0.log*
$P ${X}cut.py $T/$C.png ${COVER:-772} $F && ffmpeg -y -loglevel error -i $T/$C.png -q:v 2 $T/$C.jpg; ls -la $T | awk '{print $5, $9}'
