#!/bin/bash
# Renderiza lo que falte y monta por tramos, reutilizando los ya montados.  uso: final.sh <trabajo> <cancion> <salida.mp4> corte0 corte1 ...
export TRABAJO=$1; S=$1; M=$2; O=$3; shift 3; cd "$(dirname "$0")"; PY=$S/v/bin/python
$PY original.py lista 640 6 | xargs -P 3 -L 1 $PY original.py toma > $S/v2.log 2>&1; echo "planos listos $(date +%T)"
./tramos.sh $S "$M" "$O" "$@"
