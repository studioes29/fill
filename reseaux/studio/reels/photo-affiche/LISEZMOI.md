# « Votre prochaine affiche est déjà dans vos photos » (24 s, version 3)

Tiré du duo Saison + Photo, sans la table de cartes ni le bandeau. À valider par Ewen (30 décembre 2026).

- **Pour qui** : une salle, un festival, une association qui a des photos et une saison à annoncer.
- **Le problème, en deux secondes** : il faut une affiche, et les photos dorment.
- **Ce qu'on explique** : on repère un détail, on ne garde que lui, il devient l'affiche, puis chaque soirée se décline.
- **Ce qu'on en retient** : vos photos d'hier font votre prochaine saison.

Aucun visage : le bas de la photo passe dans l'ombre, le public y est flou. Le Contrepoids est une salle imaginaire, à dire dans la légende.

## Retours d'Ewen (30 décembre, 23 h 27)
- « Chaque soirée a sa main et son dessin » remplacé : la phrase continue la précédente (« La photo devient l'affiche de la saison, / et le fil rouge de chaque soirée. »).
- Pas d'écran de signature à la fin (logo, liste de prestations, adresse du site) : la fin fait partie de l'histoire. 
- Montage plus rythmé : tout tombe sur la demi-seconde (120 battements par minute), une action par temps, coupes franches et passages rapides, le texte reste fixe pendant que les affiches défilent.

- 23 h 39, sur la version 2 (20 s) : pas le temps de tout lire, et « Cette photo en cache d'autres. Les vôtres aussi. » incompris. Version 3 : une phrase en moins, chaque texte reste environ 3 s ou plus, et la conclusion dit simplement ce que fait le studio (« Studio ES photographie vos événements, / et en fait les affiches de votre saison. »).

## Refaire
1. Cloner `studioes29/site` dans `/home/claude/site` (photos dans `p/`), modèle RealESRGAN_x4plus.pth dans `/tmp/sr`, `pip install torch brotli`, `mkdir -p t /tmp/w`.
2. `python3 sr.py <photo> x0 y0 x1 y1 /tmp/w/<nom>.png` :
   pub-festidreuz-7 0 0 420 480 a1 ; pub-festidreuz-7 400 0 825 480 a2 ; pub-petites-folies-8 770 90 1050 480 b1 ; pub-festidreuz-8 140 180 340 470 c1 ; pub-eucalyptus-8 240 230 450 620 d1 ; pub-eucalyptus-2 390 240 700 721 e1.
3. `python3 decl.py` (affiches dans `t/`), `python3 reel.py pl 0 0 48 12 planche.jpg`, `python3 reel.py im 3 12 24`, `python3 reel.py film <dossier> [début fin]` (4 minutes à trois processus), puis ffmpeg depuis les PNG.

## Version 4 (31 déc.) : `film4.py`, la photo d'abord
Même rythme et mêmes textes que la v3 (acceptés). Vrais pixels de la photo (plus de Real-ESRGAN dans les plans couleur), aucun visage reconnaissable au premier plan, « Averse » à la place de « Polaire ».
Un grand mot par phrase : derrière les mains et derrière le couple de dos (`evenement-masque.png`), peint au rouleau sur le crépi. Affiches collées l'une sur l'autre, sans carte.
Si l'original de Festidreuz arrive : le mettre à la place de `pub-festidreuz-7.jpg` (825 x 1100, même cadrage) et adapter `k`.

## Version 5 (31 déc.) : `film5.py`
Retours sur la v4 : il préfère les visages au début ; « Studio ES photographie vos événements et en fait vos affiches » fait trop pub ; la photo du couple de dos n'est pas une bonne vitrine.
- La foule entière revient en couverture et dans les coupes (son choix, la question des visages lui a été posée).
- Fin : « Toute une saison, / partie d'une seule photo. » puis le crédit « Photo et affiches : Studio ES ». Retour au cadrage de la première image, le film boucle.
- Règle pour les suivants : la fin conclut l'histoire, elle ne présente pas une offre. Un crédit suffit à dire qui a fait quoi.

## Version 6 (31 déc.) : `film6.py` (0 à 22 s) puis `cartes.py` (22 à 28 s), `lumiere.py` d'abord
Retours sur la v5 : « beaucoup mieux », mais l'identité des cartes et l'explication de la fusion des deux formules avaient disparu, et le texte était trop près des bords.
- **La fusion** : les cartes Photo et Saison (symboles nacrés de studioes.fr, gabarit exact, liseré 5/313, moteur des stories `r11.c`) se rejoignent, se retournent ensemble, et ne font plus qu'une carte « Saison + Photo » : la photo en couleur et le trait de l'affiche. Texte : « Deux métiers, / la même main. » L'encoche de la carte porte son nom, elle a donc un sens.
- **Marges** : 96 px à gauche et à droite pour tous les textes et les affiches (58 avant). Italiques un peu plus gras.
- **Photo d'origine** : 2843 x 3790, sur le Mac d'Ewen, CLIENTS/FESTIDREUZ 2026/sans fili/@Studio ES_04_07_Franglish-165.jpg. À copier dans `/tmp/w/orig.jpg`, ne jamais la déposer dans ce dépôt public.
- Les murs du film reçoivent la lumière de fenêtre des stories, pour que tout appartienne au même lieu.
- Attention : `decl.py` relit b1, c1, d1, e1 dans `/tmp/w/` ; ne rien écrire d'autre sous ces noms.
