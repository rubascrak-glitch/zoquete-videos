# hj.sh <ep> <salida.png> t1,t2,...  (una sola página, carpeta propia)
S=/tmp/claude-0/s/748933060679/scratchpad; cd /home/user/zoquete; d=$S/hj_$(basename $2 .png); rm -rf $d
SUSCR=1 timeout 56 node taller/render3d.js shorts/$1 hoja $d $3 2>&1 | grep -iE "error" | cut -c1-300
n=$(ls $d | wc -l); ffmpeg -v error -y -pattern_type glob -i "$d/f_*.jpg" -vf "scale=330:-1,tile=${C:-7}x$(( (n+${C:-7}-1)/${C:-7} ))" -frames:v 1 $2; echo $n
