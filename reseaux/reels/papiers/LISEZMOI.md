# Réels Fill « plan continu » (30 décembre 2026)

Une seule prise de vue : la caméra traverse un damier de grandes feuilles aux couleurs de Fill (corail, lavande, sable, noir), les papiers entrent dans le champ et se posent, tout se découvre en entier à la fin, puis la carte noire au logo tombe. Même moteur que les stories de Studio ES, mais ni table beige, ni cartes à collectionner, ni nacre.

- `presentation.py` : « Fill cherche un poste » (26 s), validé par Ewen le 30 décembre 2026 (« c'est top »). `plateforme.py` : « Laquelle est la bonne ? », l'espace client (20 s). `fonctionnement.py` : « Une affiche en trois lignes » (24,5 s).
- `outils_reel.py` : textures (`tx`, `tximg`), damier, papiers qui arrivent (`arrive`), téléphone (`tel`), rendu (`film`). Il s'appuie sur `../../papier` et `../../papier/posts/outils.py`, et sur les exemples du site (branche main clonée dans /home/claude/fillmain).
- Installer : `bash installer.sh`. Planche rapide : `python3 presentation.py pl 0 26 48 12 /tmp/w/pl.jpg` (20 s). Film : `python3 presentation.py film 1080 /tmp/w/f1` (40 à 60 min sur 2 cœurs, reprend où il s'est arrêté), puis `bash enc.sh /tmp/w/f1 sortie.mp4`.
- `python3 controle.py presentation.py` repère un papier qui surgit au lieu d'entrer dans le champ : la liste doit être vide.

## Règles
- Accroche lisible dès la première image, compréhensible sans tout lire : une action par arrêt (un papier tombe, une pastille se pose, un mot s'écrit), pas de fiche de texte.
- Un arrêt dure 1,1 à 1,6 s, avec une légère dérive ; déplacements de 0,85 s, angles de 10 à 15 degrés.
- L'essentiel reste dans les trois quarts hauts de l'image (les boutons d'Instagram couvrent le bas).
- Pas de musique dans le fichier. Elle s'ajoute à la programmation : colonnes `musique` et `rappel` de `reseaux_post` (voir plus bas).

## Ce qui rend un réel clair (retours d'Ewen du 30 décembre 2026)
- La première version du réel 2 (« Où en est l'affiche ? ») a été rejetée : « j'ai rien compris ». Elle montrait des notes, des statuts, des unités et des initiales, sans dire de quoi elle parlait.
- Montrer une transformation, pas une liste d'avantages. Dans `fonctionnement.py`, chaque mot surligné du message s'envole et devient un élément de l'affiche ; la correction refait le même geste.
- La cause et l'effet restent dans la même image pendant l'action.
- Jamais d'unité, de statut ou de sigle non expliqué : « On la dessine », « À relire », « C'est publié ».

## Outils ajoutés
- `piece(nom, fichier)` : un élément détouré du site (webp transparent) avec son masque et son ombre ; `devoile(nom, u)` le découvre de gauche à droite dans `avant(t)`.
- La lumière bouge lentement pendant tout le film (`_vive`), les flous de mouvement ont plus d'instants : ne pas revenir en arrière.

## La musique
- `select public.reseaux_musiques_demander('instagram')` (tendances) ou `('instagram', 'nom du morceau')`, puis lire `net._http_response`. « Connect this Instagram channel through Facebook Login » : le compte n'est pas encore relié par Facebook, mettre `rappel = true`.
- Poser le choix dans `reseaux_post.musique` : {"audioId","title","type":"music","duration","displayArtist","audioVolume":100,"videoVolume":0}. Le morceau démarre toujours à son début.
