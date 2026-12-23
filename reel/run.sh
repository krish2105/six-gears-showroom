#!/bin/zsh
# reel/run.sh SCRIPT ARGS...    runs one set in Blender from this folder and prints only what matters
cd "$(dirname "$0")"; n=${1%.py}; shift; L=${TMPDIR:-/tmp}/six-gears-${n:t}.log
${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender} -b --factory-startup -P $n.py -- "$@" > $L 2>&1; grep "DONE\|FAIR\|points\|changed\|mirrored\|Error\|line [0-9]*, in" $L | tail -8
