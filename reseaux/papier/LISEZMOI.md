# Moteur « papier » des posts Fill (validé le 23 décembre 2026)

La présentation en vigueur : un objet de papier par post (carte postale, lettre, ticket de caisse, annonce à languettes, jeu de l'oie), dessiné à plat en HTML et SVG, puis imprimé sur un papier dont la vraie lumière a été calculée une fois. `reference/` montre le niveau attendu.

## Produire une page (quelques secondes, sans moteur 3D)
- `pip install opencv-python-headless playwright --break-system-packages` ; Chrome : `/usr/bin/google-chrome` ou `python3 -m playwright install chromium`.
- `python3 exemple.py <photo.jpg> <dossier>` fait une couverture, une page de conseils et la dernière page : partir de lui.
- `papier.py` : `Presse().plat()` (HTML vers image), `grain()` (toujours), `imprimer(pose, planche, fond, sortie)`, `titre()`, `photo()`, `lignes()`, `ic()` (dessins des supports : site, post, story, agenda, affiche, papier, presse, radio, mail, carte, photo…), `fin()` (dernière page commune), `planche_contact()`.
- Poses : `carte1`, `carte2`, `feuille1` (920 x 1180, la carte penche dans un sens ou dans l'autre, la feuille a un coin corné), `tic1` (ticket, 800 x 1240). Alterner `carte1` et `carte2`.

## Un objet nouveau (facultatif)
Les scripts de `scene/` et `exemples/` ont servi aux posts de janvier (Blender en Python, chemins absolus à adapter). `scene/sc.py` calcule une pose neuve : `annonce()` pour des languettes, `pticket()` pour un ticket plié. À ne faire que si l'idée le demande : une planche forte sur une pose existante vaut mieux.

## Règles
- Fonds : corail, lavande, sable, noir, jamais deux fois le même d'affilée, la couverture différente du post d'avant et d'après.
- Titre Bricolage 800 à plat, suite en Urbanist italique sur la ligne d'après, texte de 34 px au moins, grille franche, marges égales, rien d'essentiel hors du recadrage 3:4 de la grille Instagram.
- L'objet est le même du début à la fin et il avance d'une page à l'autre (une languette de moins par semaine, un ticket qui s'allonge).
- Page 2 : ce que le lecteur va y gagner. Pages suivantes : le support et la phrase exacte à écrire. Avant-dernière : la suite logique, qui passe par Fill. Dernière : « Pas le temps ? ».
- Refusés : objets 3D brillants, titres en volume, papiers découpés, visages dessinés en couverture, tissu ou laine hors des fêtes, date géante sans raison, page vide, pagination.
- Photos vraies, différentes à chaque page, d'accord avec la saison de parution, sans marque visible.
