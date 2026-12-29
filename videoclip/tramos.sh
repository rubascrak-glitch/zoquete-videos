#!/bin/bash
# Monta tramos mudos en paralelo y los une con la cancion.  uso: tramos.sh <trabajo> <cancion> <salida.mp4> corte0 corte1 ...
export TRABAJO=$1; S=$1; M=$2; O=$3; shift 3; cd "$(dirname "$0")"; mkdir -p $S/tr; L=$S/tr/lista_$$.txt; : > $L; a=$1; shift
U=${!#}; for b in "$@"; do f=$S/tr/t_${a}_$b.mp4; echo "file '$f'" >> $L; [ -f $f ] || echo "$f $b $a"; a=$b; done | xargs -r -P 2 -L 1 sh -c '"$0" original.py monta - "$1.p.mp4" $2 $3 && mv "$1.p.mp4" "$1"' $S/v/bin/python
ffmpeg -v error -y -f concat -safe 0 -i $L -i "$M" -t $(python3 -c "print($U/24)") -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -movflags +faststart $O && ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of csv=p=0 $O
