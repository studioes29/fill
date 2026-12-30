# Réels Fill « plan continu » (30 décembre 2026)

Une seule prise de vue : la caméra traverse un damier de grandes feuilles aux couleurs de Fill (corail, lavande, sable, noir), les papiers entrent dans le champ et se posent, tout se découvre en entier à la fin, puis la carte noire au logo tombe. Même moteur que les stories de Studio ES, mais ni table beige, ni cartes à collectionner, ni nacre.

- `presentation.py` : « Cinq métiers, un seul service » (26 s). Il remplace « Fill cherche un poste », refusé : Fill n'est jamais candidat. `absence.py` : « Trois semaines de congé », le calendrier qui se remplit (26 s). `plateforme.py` : « Laquelle est la bonne ? », refusé, à ne pas reprendre. `fonctionnement.py` : « Une affiche en trois lignes » (24,5 s).
- `bulletin.py` : « Votre bulletin est plein de publications » (25 s). Une semaine vide, cinq articles entourés au feutre (`cerne`) ; chacun se retourne et devient la publication d'un jour (`pub`), puis la semaine se remplit.
- `mot-sur-la-porte.py` : « Le mot scotché sur la porte » (24,5 s) : la feuille écrite à la main voyage de support en support et se retourne, le visuel prêt est au dos (`vol`, `retourne`).
- `outils_reel.py` : textures (`tx`, `tximg`), damier, papiers qui arrivent (`arrive`), téléphone (`tel`), rendu (`film`). Il s'appuie sur `../../papier` et `../../papier/posts/outils.py`, et sur les exemples du site (branche main clonée dans /home/claude/fillmain).
- Installer : `bash installer.sh`. Planche rapide : `python3 presentation.py pl 0 26 48 12 /tmp/w/pl.jpg` (20 s). Film : `python3 presentation.py film 1080 /tmp/w/f1` (40 à 60 min sur 2 cœurs, reprend où il s'est arrêté), puis `bash enc.sh /tmp/w/f1 sortie.mp4`.
- `python3 controle.py presentation.py` repère un papier qui surgit au lieu d'entrer dans le champ : la liste doit être vide.

## Règles
- Accroche lisible dès la première image, compréhensible sans tout lire : une action par arrêt (un papier tombe, une pastille se pose, un mot s'écrit), pas de fiche de texte.
- Un arrêt dure 1,1 à 1,6 s, avec une légère dérive ; déplacements de 0,85 s, angles de 10 à 15 degrés.
- L'essentiel reste dans les trois quarts hauts de l'image (les boutons d'Instagram couvrent le bas).
- Pas de musique dans le fichier : Ewen la pose (voir plus bas). Aucun prix, dernière carte comprise.

## Ce qui rend un réel clair (retours d'Ewen du 30 décembre 2026)
- La première version du réel 2 (« Où en est l'affiche ? ») a été rejetée : « j'ai rien compris ». Elle montrait des notes, des statuts, des unités et des initiales, sans dire de quoi elle parlait.
- Montrer une transformation, pas une liste d'avantages. Dans `fonctionnement.py`, chaque mot surligné du message s'envole et devient un élément de l'affiche ; la correction refait le même geste.
- La cause et l'effet restent dans la même image pendant l'action.
- Jamais d'unité, de statut ou de sigle non expliqué : « On la dessine », « À relire », « C'est publié ».

## Outils ajoutés
- `piece(nom, fichier)` : un élément détouré du site (webp transparent) avec son masque et son ombre ; `devoile(nom, u)` le découvre de gauche à droite dans `avant(t)`.
- La lumière bouge lentement pendant tout le film (`_vive`), les flous de mouvement ont plus d'instants : ne pas revenir en arrière.

## La musique
- Le film part sans son. Ewen valide, pose lui-même la musique et renvoie la vidéo : c'est ce fichier-là qui est programmé, jamais le film muet. À réception : déposer la vidéo dans un nouveau dossier de `assets/reseaux/` (branche main), attendre qu'elle réponde, puis `select public.reseaux_musique_recue('<id>', '<adresse du mp4>')`, qui la range et la programme. La base refuse de programmer un réel dont la colonne `son` est fausse. Ne jamais appeler `reseaux_programmer` ni `reseaux_valider` sur un film muet, même pour un essai : la programmation part tout de suite chez Buffer.

## La caméra
- Pas de tremblement : pas de `ressort` dans `cam()` (retour d'Ewen du 30 décembre). `absence.py` est le modèle.
