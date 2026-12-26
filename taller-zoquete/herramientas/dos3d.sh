# dos3d.sh <ep> <fotogramas IG> <fotogramas YT del final> <corte>: versiones de Instagram y YouTube, codificando solo una vez la parte común
set -e; cd /home/user/zoquete; e=$1; I=$2; Y=$3; C=$4; W=/home/user/taller-tmp/dos_$e; mkdir -p $W; N=$(ls $I | wc -l)
X="-c:v libx264 -preset fast -crf 20 -maxrate 9M -bufsize 14M -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -framerate 30 -i $I/%05d.jpg -frames:v $C $X $W/a.mp4
ffmpeg -v error -y -framerate 30 -start_number $C -i $I/%05d.jpg $X $W/ig.mp4
ffmpeg -v error -y -framerate 30 -start_number $C -i $Y/%05d.jpg $X $W/yt.mp4
ffmpeg -v error -y -i shorts/$e/mezcla.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000,alimiter=limit=0.78:level=false" -c:a aac -b:a 256k $W/a.m4a
for k in ig yt; do printf "file a.mp4\nfile $k.mp4\n" > $W/$k.txt; ffmpeg -v error -y -f concat -i $W/$k.txt -i $W/a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart $W/final-$k.mp4; done; ls -la $W/final-*; echo FIN
