# enc.sh <dossier d'images> <sortie>
ffmpeg -v error -y -framerate 30 -i $1/%04d.jpg -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset medium -crf 18 -maxrate 24M -bufsize 34M -movflags +faststart $2; ffprobe -v error -show_entries format=duration,size -of csv=p=0 $2
