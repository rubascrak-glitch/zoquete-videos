#!/bin/bash
# Renderiza la prueba (5 planos) y la monta con la cancion.  uso: prueba.sh <carpeta de trabajo> <cancion> <salida.mp4> [ancho] [muestras]
S=$1; V=$(cd "$(dirname "$0")"; pwd); W=${4:-960}; M=${5:-14}; mkdir -p $S/f $S/c; PY=$S/v/bin/python
for e in patio2:58 conduce:45 noche:70 patio:55 lateral:24; do n=${e%:*}; k=${e#*:}; [ -f $S/f/${n}_$(printf %04d $((k-1))).png ] || $PY $V/escenas.py $n $S/f/$n $k 0 $((k-1)) $W $M >$S/f/$n.log 2>&1; echo "$n listo $(date +%T)"; done
$PY $V/color.py $S/c $S/f/*.png
i=0; rm -f $S/c/m_*.png; for e in noche:70 patio:55 lateral:24 patio2:58 conduce:45; do n=${e%:*}; k=${e#*:}; for ((j=0;j<k;j++)); do ln -sf $S/c/${n}_$(printf %04d $j).png $S/c/m_$(printf %05d $i).png; i=$((i+1)); done; done
ffmpeg -v error -y -framerate 24 -i $S/c/m_%05d.png -ss 14.42 -t 10.5 -i "$2" -vf "scale=1920:1080:flags=lanczos,unsharp=5:5:.4" -c:v libx264 -crf 16 -preset slow -pix_fmt yuv420p -af "afade=t=in:d=.15,afade=t=out:st=10:d=.5" -c:a aac -b:a 256k -shortest -movflags +faststart "$3" && echo LISTO
