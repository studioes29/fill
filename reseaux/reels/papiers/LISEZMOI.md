# Réels Fill « plan continu » (30 décembre 2026)

Une seule prise de vue : la caméra traverse un damier de grandes feuilles aux couleurs de Fill (corail, lavande, sable, noir), les papiers entrent dans le champ et se posent, tout se découvre en entier à la fin, puis la carte noire au logo tombe. Même moteur que les stories de Studio ES, mais ni table beige, ni cartes à collectionner, ni nacre.

- `presentation.py` : « Fill cherche un poste » (26 s). `plateforme.py` : « Où en est l'affiche ? », l'espace client (21,6 s). `fonctionnement.py` : « Une affiche en trois lignes » (23 s).
- `outils_reel.py` : textures (`tx`, `tximg`), damier, papiers qui arrivent (`arrive`), téléphone (`tel`), rendu (`film`). Il s'appuie sur `../../papier` et `../../papier/posts/outils.py`, et sur les exemples du site (branche main clonée dans /home/claude/fillmain).
- Installer : `bash installer.sh`. Planche rapide : `python3 presentation.py pl 0 26 48 12 /tmp/w/pl.jpg` (20 s). Film : `python3 presentation.py film 1080 /tmp/w/f1` (40 à 60 min sur 2 cœurs, reprend où il s'est arrêté), puis `bash enc.sh /tmp/w/f1 sortie.mp4`.
- `python3 controle.py presentation.py` repère un papier qui surgit au lieu d'entrer dans le champ : la liste doit être vide.

## Règles
- Accroche lisible dès la première image, compréhensible sans tout lire : une action par arrêt (un papier tombe, une pastille se pose, un mot s'écrit), pas de fiche de texte.
- Un arrêt dure 1,1 à 1,6 s, avec une légère dérive ; déplacements de 0,85 s, angles de 10 à 15 degrés.
- L'essentiel reste dans les trois quarts hauts de l'image (les boutons d'Instagram couvrent le bas).
- Pas de musique générée : Ewen pose la sienne. Un réel n'est programmé qu'avec le fichier qu'il renvoie.
