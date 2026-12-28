#!/bin/bash
# Videoclip entero, reanudable.  uso: completo.sh <trabajo> <cancion> <salida.mp4> [ancho] [muestras]
S=$1; V=$(cd "$(dirname "$0")"; pwd); PY=$S/v/bin/python; mkdir -p $S/v1; cd $V
while pgrep -f "prueba.sh $S" >/dev/null; do sleep 5; done
$PY plan.py $S trabajos ${4:-640} ${5:-6} > $S/trabajos.txt
head -11 $S/trabajos.txt | xargs -P 3 -L 1 $PY escenas.py toma > $S/v1.log 2>&1; echo "recursos listos $(date +%T)"
tail -n +12 $S/trabajos.txt | xargs -P 3 -L 1 $PY escenas.py toma >> $S/v1.log 2>&1; echo "canto listo $(date +%T)"
$PY plan.py $S monta "$2" "$3"
