# prépare le moteur : bash installer.sh (chemins attendus par base8.py)
D=$(cd "$(dirname "$0")" && pwd); mkdir -p /home/claude/v7 /home/claude/r3 /tmp/w
cp $D/moteur/base8.py $D/moteur/r8.c /home/claude/v7/; cp $D/moteur/sc2.py /home/claude/r3/
cd /home/claude/v7 && gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC r8.c -o r8.so -lm
pip install opencv-python-headless playwright --break-system-packages -q
