# Réels de Studio ES (30 décembre 2026)

Demande d'Ewen : au moins un réel monté par semaine, au niveau du réel du bilan 2026 (reseaux/studio/reel/table3 à table7), proposé fini dans Hors-champ. Il pose lui-même la musique.

## Le niveau
- Un seul plan continu, une vraie profondeur, une lumière. Des cartes ou du papier qui bougent parce qu'il se passe quelque chose, jamais pour décorer.
- Une seule phrase à retenir, comprise par quelqu'un qui ne connaît rien au métier. Test : « de quoi parle la vidéo ? » en une phrase, sinon on recommence.
- La première image est la couverture : elle doit dire le sujet seule. Les deux premières secondes posent la question ou la situation.
- 12 à 18 secondes, 1080 x 1920, 24 images par seconde. Texte essentiel entre 250 et 1450 px de haut (les boutons d'Instagram couvrent le bas et la droite).
- Cartes sombres sur fond clair, claires sur fond sombre. Pas de dégradé. Le logo n'est jamais modifié, la nacre reste discrète.
- Fin : une carte, l'offre en une ligne, studioes.fr. Pas de prix, sauf ceux du site.

## Refusé par Ewen
- « Cinq formats, sept secondes » (30 déc.) : trop pauvre, et il ne faut JAMAIS dire ou laisser croire que les déclinaisons prennent quelques secondes.
- « L'erreur » (trois affiches, laquelle part à la poubelle) : pas convaincu.
- Les faux clients présentés comme des vrais, le nom d'un client sans accord, un visage de client pour vendre une offre.
- Un outil montré sans dire ce que c'est ni à qui il sert.

## Les sujets (en prendre un, ne pas refaire un sujet déjà en base)
1. `une-date` : une date d'une saison demande cinq visuels, douze dates en demandent soixante. Qui les fait, chez vous ? (fait)
2. Affiche de village, une semaine sur deux : une affiche de loto, de fest-noz ou de vide-grenier comme on en voit partout, puis la même information, composée. On s'inspire de vraies affiches trouvées en ligne pour les défauts (polices mélangées, images étirées, tout de la même taille), mais l'« avant » est toujours reconstruit, avec un comité, une commune, une date et un téléphone inventés : jamais l'affiche d'une vraie association, jamais une moquerie. Le propos : l'information est la même, seul l'ordre change.
3. Le loto qui se compose : on écrit trois lignes, l'affiche se construit. Montre un outil sur mesure de Studio ES pour une association ; dire dès le début à qui il sert.
4. Le camping, un samedi de juillet : le carnet, le téléphone, les papiers, puis une page de réservation où tout se range. Offre Outils.
5. Le concert, avant et après : le même cadrage en RAW, puis traité. Demande le RAW d'origine : seulement si les deux fichiers sont dans reseaux/studio/reels/raw/.
6. Un reportage, une année : les photos d'une soirée qui servent en septembre, en janvier, en mai. Uniquement les photos déjà dans la branche photos.
7. Un site déjà fait : la fiche d'un commerce (nom inventé) devient son site, bloc par bloc.
8. Complet, reporté : une date change, la bande se pose sur les cinq visuels. Pour les salles.

## Fabriquer
- Moteur : `une-date/` (lancer de rayons en C, cartes et papiers posés dans un décor, caméra à étapes). `bash une-date/installer.sh`, puis recopier `sc.py` et `tex.py` dans un nouveau dossier et changer les faces, la scène et la caméra. Toutes les fonctions utiles sont dans `reel/table3/sc2.py`.
- Ordre : faces (`tex.py`), planche rapide (`python3 sc.py pl 24 8 planche.jpg`), corrections, images en grand aux moments lus (`python3 sc.py im 0.3 2.5 …`), puis le film (`python3 sc.py film k`, reprend où il s'est arrêté, environ 15 secondes par image sur deux cœurs), puis `enc.sh`.
- Le film se calcule par tranches au premier plan (590 secondes), jamais en tâche de fond laissée seule.
- En base, mettre `rappel = true` : la musique se choisit dans Instagram, au rappel sur le téléphone d'Ewen. Dire dans la légende quand la salle, le commerce ou le comité est imaginaire.
- Regarder la planche du film fini en entier : fautes, textes coupés, cartes translucides, saut entre deux images.
