#!/bin/zsh
# some pictures of some shots, one Blender per shot, one after the other:  ./test.sh OUT PCT SPP step SHOT SHOT …
cd "$(dirname "$0")/.."; export OUT=$1 PCT=$2 SPP=$3 AGAIN=1; st=$4; shift 4
for g in "$@"; do "${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup -P ad/film.py -- $g $st 2>&1 | grep "DONE\|FRAME\|Error\|FLAT\|line [0-9]*, in" | sed 's/\/Users.*frames\///'; done
