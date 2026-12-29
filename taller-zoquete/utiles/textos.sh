S=/tmp/claude-0/s/748933060679/scratchpad/n; cd /home/user/zoquete
t(){ DIA="$1" PLANO=1 INC=${6:--3} TOPE=${7:-215} node taller/portada.js $S/t$2.png $S/c$2.png 0 $3 '#FFE100' "$4" "$5" 1 540 960; }
t 'DÍA 3' 34 1690 '¿TE LLEVA' 'A TI?' & t 'DÍA 4' 35 1720 '¿ENTRAS?' '' -3 & t 'DÍA 5' 36 1690 '¿QUIÉN ES' 'EL FALSO?' & wait; t 'DÍA 6' 38 1740 'NO LO' 'DESPIERTES' -3 185 & t 'DÍA 7' 37 1690 'NO HAY' '2027' & wait
ffmpeg -v error -y -i $S/t34.png -i $S/t35.png -i $S/t36.png -i $S/t38.png -i $S/t37.png -filter_complex "[0]scale=360:-1[a];[1]scale=360:-1[b];[2]scale=360:-1[c];[3]scale=360:-1[d];[4]scale=360:-1[e];[a][b][c][d][e]hstack=5" -frames:v 1 $S/thoja.png
