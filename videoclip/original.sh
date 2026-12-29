#!/bin/bash
# Videoclip calcado del original, reanudable.  uso: original.sh <trabajo> <cancion> <salida.mp4> [ancho] [muestras]
export TRABAJO=$1; PY=$1/v/bin/python; cd "$(dirname "$0")"; $PY original.py lista ${4:-640} ${5:-6} | xargs -P 3 -L 1 $PY original.py toma > $1/v2.log 2>&1; echo "planos listos $(date +%T)"; $PY original.py monta "$2" "$3"
