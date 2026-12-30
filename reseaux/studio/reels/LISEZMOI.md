# Réels de Studio ES (30 décembre 2026, deuxième cadrage)

Demande d'Ewen : cadrer d'abord les formats et les idées, prendre de l'avance, et que cela ne devienne jamais une recette. Il pose lui-même la musique.

## Les cinq formats
On ne publie jamais deux fois de suite le même format.
1. **Le fil.** Un objet ne bouge pas, tout change autour de lui. Pour la culture et le graphisme. Essai : `une-chaise/`.
2. **La lumière.** De vraies photos en grand, une seule unité (un artiste, un soir, un geste), la lumière qui s'allume et se coupe. Pour la photographie. Essai : `sept-lumieres/`.
3. **Le geste.** Un site ou un outil à l'écran, utilisé du premier au dernier geste par quelqu'un dont on comprend le métier. Pour les sites et les outils : un boulanger doit se reconnaître. À essayer.
4. **La même annonce.** Une affiche de village comme on en voit partout, puis les mêmes mots, composés. L'« avant » est toujours reconstruit avec un comité, une commune, une date et un téléphone inventés : jamais la vraie affiche d'une association, jamais une moquerie. À essayer.
5. **Les cartes.** Le décor en volume du réel du bilan (`une-date/` pour le moteur). Une fois tous les deux mois au plus.

## Ce qui ne change pas : la charte
- L'image est une feuille arrondie sur papier noir, avec l'**encoche noire** en bas à droite. L'encoche porte le contexte : de quoi il s'agit, où l'on en est, puis studioes.fr à la fin. Elle est dans `scene.html` (`#o`).
- Titres en Bricolage Grotesque 800, suite en Urbanist italique, petits textes en Inter Tight. Monogramme avec son contour fin. Pas de dégradé, pas de retournement de carte par habitude.
- Fenêtre utile : de 110 à 1569 px de haut. Dessous, les boutons d'Instagram.

## Le contexte, avant tout
- Dans les deux premières secondes, quelqu'un qui ne connaît rien au métier sait de quoi on parle. Test : « un boulanger qui tombe dessus, que raconte-t-il ensuite ? ». La réponse tient en une phrase.
- Studio ES parle comme un studio de création : une idée, un détail, un résultat. On ne pose pas de question sur l'organisation du client (« Qui les fait, chez vous ? » est du Fill).
- 10 à 17 secondes, 1080 x 1920, 30 images par seconde. La première image est la couverture.
- Fin : ce que fait le studio en une ligne, studioes.fr. Pas de prix, sauf ceux du site.

## Refusé par Ewen
- « Une date » (30 déc.) : aucun contexte pour un visiteur, cartes sans encoche, toujours les mêmes mouvements de caméra et cartes qui se retournent, accroche qui ressemble à Fill.
- « Cinq formats, sept secondes » : trop pauvre, et il ne faut JAMAIS laisser croire que les déclinaisons prennent quelques secondes.
- « L'erreur » (trois affiches, laquelle part à la poubelle).
- Les faux clients présentés comme des vrais, le nom d'un client sans accord, un visage de client pour vendre une offre, un outil montré sans dire ce que c'est ni à qui il sert.
- Un fait non vérifié sur une photo (morceau joué, heure, nombre d'images).

## Les sujets proposés, dans l'ordre
| Format | Sujet | Ce qu'on raconte après l'avoir vu |
|---|---|---|
| Le fil | Une chaise (fait) | Une idée simple peut tenir toute une saison de théâtre. |
| La lumière | Sept lumières (fait) | En un seul concert, le même homme donne sept photos différentes. |
| Le geste | Le pain du samedi | La boulangerie prend ses commandes toute seule, même la nuit. |
| La même annonce | Le loto du comité | Les mots sont les mêmes, on a juste envie d'y aller. |
| La lumière | Derrière la scène | Un festival, ce sont aussi des gens qui montent, portent et servent. |
| Le geste | Un samedi de juillet au camping | Les réservations se rangent seules pendant qu'on accueille. |
| Le fil | Un numéro de téléphone | Le même numéro, de la camionnette à la carte de visite : l'enseigne se reconnaît partout. |
| La même annonce | Le fest-noz | Idem, avec une autre idée graphique. |
| Les cartes | Complet, reporté | Une date change, tous les visuels changent avec elle. |

## Fabriquer
- `une-chaise/` et `sept-lumieres/` : une page `scene.html` avec une fonction `rendu(t)`, photographiée image par image. `python3 r.py pl` donne la planche, `python3 r.py pl 0 2.5 …` les moments choisis, `python3 r.py film` les images dans `k/` (moins d'une minute), puis `enc.sh k sortie.mp4`.
- Nouveau réel : une nouvelle mise en scène, pas une copie avec d'autres images.
- Regarder la planche du film fini en entier : fautes, textes coupés, restes d'image, sauts.
- En base, `rappel = true` : la musique se choisit dans Instagram. Dire dans la légende quand la salle, le commerce ou le comité est imaginaire.
