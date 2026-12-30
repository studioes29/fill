# enc.sh <dossier d'images> <sortie.mp4> : vidéo au format Instagram, avec une piste muette
ffmpeg -v error -y -framerate 30 -i $1/%04d.jpg -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -profile:v high -crf 17 -maxrate 18M -bufsize 30M -c:a aac -b:a 128k -movflags +faststart $2
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $2
