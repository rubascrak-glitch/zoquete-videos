# monta.sh <ep> [paginas]: dibuja, monta y comprueba
D=/home/user/taller-tmp;S=/tmp/claude-0/s/748933060679/scratchpad;cd /home/user/zoquete;E=$1;F=$D/f_$E
SUSCR=1 node taller/render3d.js shorts/$E prueba; mkdir -p $F
SUSCR=1 node taller/render3d.js shorts/$E $F 0 99999 ${2:-3} > $D/r_$E.log 2>&1
ls $F | wc -l
ffmpeg -v error -y -framerate 30 -i $F/%05d.jpg -i shorts/$E/mezcla.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.78:level=false" -c:v libx264 -preset fast -crf 20 -maxrate 9M -bufsize 14M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart $D/$E.mp4
ls -l $D/$E.mp4; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $D/$E.mp4; ffmpeg -hide_banner -i $D/$E.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"
ffmpeg -v error -y -i $D/$E.mp4 -vf "fps=1.5,scale=250:-1,tile=11x7" -frames:v 1 $S/w/$E.png; python3 $D/oye3d.py shorts/$E/mezcla.wav shorts/$E/tiempos.json; echo LISTO $E
