#!/bin/zsh
# ./go.sh "parts" out.png samples view   rebuilds the named parts side by side, then renders
cd "$(dirname "$0")"; B=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}; L=${TMPDIR:-/tmp}
for p in ${=1}; do ($B -b --factory-startup -P model/build.py -- part $p > $L/b-$p.log 2>&1; grep "^BUILT\|Error\|line [0-9]*, in" $L/b-$p.log | tail -4 | sed "s/^/$p: /") & done; wait
for p in ${=1}; do grep -q "^BUILT" $L/b-$p.log || { echo "STOPPED: $p did not build"; exit 1 }; done
if [ -n "$2" ]; then $B -b --factory-startup -P model/build.py -- show renders/$2 ${3:-32} ${4:-photo} ${5} > $L/show-$2.log 2>&1; grep "DONE\|Error\|line [0-9]*, in" $L/show-$2.log | tail -4; fi
