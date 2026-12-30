#!/bin/bash
# Remonte l'atelier du film « Une date » dans /home/claude/film (la branche photos est attendue dans /home/claude/photos)
set -e
D=/home/claude/film; S=/home/claude/photos/reseaux/studio; mkdir -p $D/{a,t,dom,k}; cd $D
cp $S/reels/une-date/{sc.py,tex.py,r.c} .
tar xzf $S/stories/montage-2d/a.tgz -C a; [ -d a/a ] && mv a/a/* a/ || true
cp $S/3d/v5/br.woff2 $S/3d/v5/it.woff2 dom/
gcc -O3 -march=native -ffast-math -shared -fPIC -o r.so r.c -lm -lpthread
python3 -c "import cv2,numpy,playwright" || pip install --break-system-packages opencv-python-headless numpy playwright
python3 tex.py && python3 sc.py pl 24 8 planche.jpg && echo "Prêt : planche.jpg"
