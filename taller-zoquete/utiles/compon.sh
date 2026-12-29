S=/tmp/claude-0/s/748933060679/scratchpad/n; cd /home/user/zoquete
f(){ python3 taller/color_portada2.py $S/$1/f_000.00.jpg $S/$1/f_001.00.jpg $S/c$1.png $2 $3 $4; }
f 34 tarde .55 .38 & f 35 puerta .55 .36 & f 36 dia .6 .4 & wait; f 37 noche .48 .38 & f 38 dia .5 .4 & wait
ffmpeg -v error -y -i $S/c34.png -i $S/c35.png -i $S/c36.png -i $S/c37.png -i $S/c38.png -filter_complex "[0]scale=360:-1[a];[1]scale=360:-1[b];[2]scale=360:-1[c];[3]scale=360:-1[d];[4]scale=360:-1[e];[a][b][c][d][e]hstack=5" -frames:v 1 $S/chapa.png
