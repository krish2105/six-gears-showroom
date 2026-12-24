#!/bin/zsh
# renders the shots one after the other, each in its own Blender; pictures that exist are kept, so it can be started again:  OUT=full PCT=100 SPP=48 ./all.sh [step] SHOT SHOT …   (FILE=ad/hire.py OUT=hire for the shots of the second reel)
cd "$(dirname "$0")/.."; st=$1; shift
for g in "$@"; do for try in 1 2 3; do "${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup -P ${FILE:-ad/film.py} -- $g $st 2>&1 | grep --line-buffered "DONE\|Error\|FLAT\|line [0-9]*, in" | sed -l 's/\/Users.*frames\///' | tee ad/frames/log-$$.log; grep -q DONE ad/frames/log-$$.log && break; done; done; rm -f ad/frames/log-$$.log
