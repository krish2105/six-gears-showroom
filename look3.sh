#!/bin/zsh
# ./look3.sh samples "name|view" ...   several pictures of the assembled car, one after another
s=$1; shift; for v in "$@"; do ./go.sh "" ${v%%|*}.png $s "${v#*|}" 2>&1 | tail -1; done
