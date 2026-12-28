# Stories à la une, plan continu

Cinq stories, même ouverture et même fin sur la table aux cartes.
Saisons : st7.py. Fill : fill9.py. Photo : photo7.py. Sites : sites7.py. Outils : outils9.py.

Textures : texf, texc (conversation), texp, texs, texs2, texq, texm (texo pour le fond).
Moteur : `gcc -O3 -march=native -ffast-math -fopenmp -shared -fPIC r8.c -o r8.so -lm`
Rendu : `ST=<module> python3 film8.py 1080 0 <dossier>`, puis band8.py <nom>, pose8.py <dossier> <nom>, enc.sh <dossier>/f <sortie.mp4>, contrôle ctrl.py <dossier> 44 11.

Échange de photos dans la story Photo (28 décembre 2026, soir) : `neuf.py` prépare les nouveaux tirages (tn/), `ech.py film` les pose dans la vidéo déjà validée (orig.mp4) avec la même caméra et la même lumière, sans toucher au reste. Moteur : r9.c (r8.c avec un second jeu de textures). Environ 50 minutes de calcul. En grand désormais : La Fouine au portrait géant, Axel Bauer à la lampe, Genezio (couverture), Franglish et la lune, Gaël Faye en silhouette.
