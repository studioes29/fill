#!/bin/bash
# enc.sh <dossier d'images> <sortie.mp4> : 24 i/s, H.264, piste muette (Ewen pose la musique dans Instagram), et la couverture à côté
set -e
ffmpeg -y -loglevel error -framerate 24 -i "$1/%04d.jpg" -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -preset slow -crf 17 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 128k -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$2"
