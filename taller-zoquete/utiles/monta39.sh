D=/home/user/taller-tmp;S=/tmp/claude-0/s/748933060679/scratchpad;cd /home/user/zoquete
while pgrep -f "[r]ender3d.js shorts/39-dia7" >/dev/null; do sleep 1; done
ffmpeg -v error -y -framerate 30 -i $D/fr39/%05d.jpg -i shorts/39-dia7/mezcla.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.78:level=false" -c:v libx264 -preset fast -crf 20 -maxrate 9M -bufsize 14M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -shortest -movflags +faststart $D/dia7.mp4
ls -l $D/dia7.mp4; ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $D/dia7.mp4; ffmpeg -hide_banner -i $D/dia7.mp4 -af ebur128=peak=true -vn -f null - 2>&1 | tail -12 | grep -E "I:|Peak:"
ffmpeg -v error -y -i $D/dia7.mp4 -vf "fps=1.2,scale=235:-1,tile=12x5" -frames:v 1 $S/dia7hoja.png; python3 $D/oye3d.py shorts/39-dia7/mezcla.wav shorts/39-dia7/tiempos.json; echo LISTO39
