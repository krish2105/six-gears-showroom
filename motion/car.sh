#!/bin/zsh
# renders the car for every scene, each in its own Blender; pictures that exist are kept, so it can be started again
cd "$(dirname "$0")/.."
all=("$@"); [ $# = 0 ] && all=(TOP EIGHT PARTS PAINT SPIN BACK)
for g in $all; do for try in 1 2 3; do PCT=${PCT:-100} SPP=${SPP:-30} "${BLENDER:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup -P motion/car.py -- $g 2>&1 | grep --line-buffered "DONE\|FRAME\|Error\|FLAT\|line [0-9]*, in" | sed -l 's/\/.*frames\///' > motion/log-$g.log; tail -1 motion/log-$g.log; grep -q DONE motion/log-$g.log && break; done; done
