# tout.sh <nom> : filme et encode
python3 film.py 0 2 $1.html f_$1 > film_$1.log 2>&1 & python3 film.py 1 2 $1.html f_$1 > film_$1b.log 2>&1 & wait; bash enc.sh f_$1 /home/claude/story-$1-essai.mp4 >> film_$1.log
