# portada.sh NN modo y L1 L2 [color]: escena -> color -> texto -> S/n/pNN.jpg
S=/tmp/claude-0/s/748933060679/scratchpad;cd /home/user/zoquete;N=$S/n/$1
python3 ../taller-tmp/mini$1.py; rm -rf $N; LIMPIO=1 timeout 60 node taller/render3d.js shorts/$1-mini hoja $N 0,1,2 2>&1 | grep -i error | cut -c1-300
timeout 40 python3 -W ignore taller/color_portada2.py $N/f_000.00.jpg $N/f_001.00.jpg $S/n/c$1.png $2 .5 .4
PLANO=1 INC=-3 TOPE=${T:-215} timeout 25 node taller/portada.js $S/n/p$1.png $S/n/c$1.png 0 $3 ${6:-#FFE100} "$4" "$5" 1 540 960
ffmpeg -v error -y -i $S/n/p$1.png -q:v 2 $S/n/p$1.jpg; ls -l $S/n/p$1.jpg | cut -c20-60
