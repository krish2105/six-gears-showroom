#!/bin/zsh
# site3d/make.sh [PART...]    the 3D car from its parts to the files the page loads: rebuild the named parts in Blender (at the same time), export, repair, light, pack
cd "$(dirname "$0")"; T=${TMPDIR:-/tmp}; B=${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}; PY=${PY:-python3}
for p in $@; do (cd ../model; $B -b -P build.py -- part $p > $T/part-$p.log 2>&1) & done; wait
for p in $@; do grep -qE "^BUILT $p" $T/part-$p.log || { echo "$p failed"; grep -vE "^$|Blender quit" $T/part-$p.log | tail -5; exit 1; }; done
../reel/run.sh ../site3d/export && $PY repair.py | head -1 && node ao.mjs 512 | tail -1 && node pack.mjs $PACK | grep -v prune
