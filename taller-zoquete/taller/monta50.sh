D=/home/user/taller-tmp;S=/tmp/claude-0/s/748933060679/scratchpad;cd /home/user/zoquete
ANCHO=1 node taller/render3d.js shorts/50-episodio1 $D/fr50 0 99999 4 > $D/r50.log 2>&1
tail -1 $D/r50.log; N=$(ls $D/fr50 | wc -l); echo fotogramas $N; [ $N -ge 9500 ] || exit 1
ffmpeg -v error -y -i shorts/50-episodio1/mezcla.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.78:level=false" $S/a50.wav
C="-c:v libx264 -preset medium -b:v 2250k -maxrate 6M -bufsize 12M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
cd $S; ffmpeg -v error -y -framerate 30 -i $D/fr50/%05d.jpg $C -pass 1 -an -f null - && ffmpeg -v error -y -framerate 30 -i $D/fr50/%05d.jpg -i $S/a50.wav $C -pass 2 -c:a aac -b:a 192k -shortest -movflags +faststart $D/ep1.mp4
ls -l $D/ep1.mp4; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $D/ep1.mp4; ffmpeg -hide_banner -i $D/ep1.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"
for k in 0 1 2 3; do ffmpeg -v error -y -ss $((k*80)) -t 80 -i $D/ep1.mp4 -vf "fps=1/2,scale=300:-1,tile=8x5" -frames:v 1 $S/ep1_$k.png; done; echo MONTADO
