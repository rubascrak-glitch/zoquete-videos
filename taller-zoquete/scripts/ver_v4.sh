S=/tmp/claude-0/s/748933060679/scratchpad;e=$1;f=/home/user/zoquete/shorts/$e/zoquete-$e-v4.mp4
echo "$e $(ffprobe -v error -show_entries stream=width,height,r_frame_rate:format=duration,size -of csv=p=0 $f | tr '\n' ' ') $(ffmpeg -hide_banner -i $f -af loudnorm=print_format=summary -f null - 2>&1 | grep -E 'Input (Int|True)' | tr '\n' ' ')"
ffmpeg -v error -y -i $f -vf "fps=1.7,scale=170:-1,tile=11x5" -frames:v 1 $S/F_$e.png
