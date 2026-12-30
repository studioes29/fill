#!/bin/bash
# enc.sh <dossier d'images> <sortie.mp4> [images par seconde, 30 par défaut] : H.264, piste muette (Ewen pose la musique dans Instagram)
set -e
ffmpeg -y -loglevel error -framerate "${3:-30}" -i "$1/%04d.jpg" -f lavfi -i anullsrc=r=48000:cl=stereo -shortest -c:v libx264 -preset slow -crf 16 -maxrate 14M -bufsize 20M -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 128k -movflags +faststart "$2"
ffprobe -v error -show_entries format=duration,size -of csv=p=0 "$2"
