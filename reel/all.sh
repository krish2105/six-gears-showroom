#!/bin/zsh
# renders the sets one after the other (never two at once: the graphics memory runs out), and starts a set again if the scene was lost
cd "$(dirname "$0")"; typeset -A N=(show 300 road 240 tunnel 480 hero 240 desk 1260)
sets=("$@"); [ $#sets -eq 0 ] && sets=(show road tunnel hero); for s in $sets; do for try in {1..25}; do
  [ "$(ls frames/$s 2>/dev/null | wc -l)" -ge $N[$s] ] && break; if [ $s = desk ]; then ./run.sh laptop; else ./run.sh $s; fi; sleep 4
done; echo "$s $(ls frames/$s | wc -l) of $N[$s] pictures, starts: $try"; done
