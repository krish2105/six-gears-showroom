#!/bin/zsh
# ./cmp.sh PHOTO.jpg VIEW SAMPLES OUT.jpg     render one crop and set it beside the same crop of the photo
cd "$(dirname "$0")"; ./go.sh "" cmp-$$.png $3 $2 >/dev/null; ffmpeg -v error -y -i $1 -i renders/cmp-$$.png -filter_complex "[0]scale=1280:720[a];[1]scale=1280:720[b];[a][b]vstack" -q:v 3 $4; rm renders/cmp-$$.png
