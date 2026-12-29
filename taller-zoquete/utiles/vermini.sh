S=/tmp/claude-0/s/748933060679/scratchpad; cd /home/user/zoquete; mkdir -p $S/n; L=${@:-34 35 36 37 38}
for k in $L; do rm -rf $S/n/$k; (LIMPIO=1 timeout 90 node taller/render3d.js shorts/$k-mini hoja $S/n/$k 0,1,2 2>&1 | grep -i error | cut -c1-300) & done; wait
a=""; f=""; i=0; for k in $L; do a="$a -i $S/n/$k/f_000.00.jpg"; f="$f[$i]scale=360:640[v$i];"; i=$((i+1)); done; m=""; for ((j=0;j<i;j++)); do m="$m[v$j]"; done
[ $i -gt 1 ] && ffmpeg -v error -y $a -filter_complex "$f${m}hstack=$i" -frames:v 1 $S/n/hoja.png || ffmpeg -v error -y $a -vf scale=540:-1 $S/n/hoja.png; ls $S/n/*/
