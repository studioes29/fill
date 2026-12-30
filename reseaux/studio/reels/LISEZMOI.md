# Réels de Studio ES (30 décembre 2026 au soir, cadrage d'Ewen)

Un réel par semaine, le mercredi à 11 h, sur Instagram @ewen.studioes. Plus de posts ni de carrousels. Jamais deux fois de suite le même format. Ewen valide tout le mardi, en une fois, avec les réels de Fill. Il pose lui-même la musique.

## À quoi sert un réel
Vendre sans vendre : quelqu'un voit une démonstration et se dit « il me faudrait ça ». **Aucun prix à l'écran**, aucune offre, aucune promesse de délai. On montre un savoir-faire ou le quotidien du studio.

Avant de dessiner, écrire quatre lignes. S'il en manque une, le sujet n'est pas prêt :
1. **Pour qui** : la personne qui doit se reconnaître (la programmatrice d'un théâtre, un boulanger, un comité des fêtes…).
2. **Le problème**, montré dans les deux premières secondes, sans mot de métier.
3. **Ce qu'on explique** : deux ou trois règles simples, écrites en grand pendant qu'on les voit agir.
4. **Ce qu'on en retient** : une phrase, à la fin, qui dit à quoi cela sert pour cette personne. Puis ce que fait le studio, et studioes.fr.

## Le modèle : `une-chaise/`
Problème : douze affiches réussies, aucune ne dit qu'elles viennent du même théâtre (« Ça se voit ? »). Règles : une chaise, en bois le soir, rouge pour les enfants, qui donne l'heure. Preuve : la même grille qu'au début, et « Là, ça se voit. ». Utilité : « On reconnaît votre saison avant de la lire. »
Ce qui marche : **la fin répond au début, dans la même image** ; les plans s'accélèrent quand la règle est comprise, et ralentissent quand on en explique une.

## Les huit formats
| Format | Ce qu'on voit | Ce que la personne se dit | Métier |
|---|---|---|---|
| **Le fil** | Un objet ne bouge pas, tout change autour. | On nous reconnaîtrait. | Saisons, identités |
| **La retouche** | La photo telle qu'elle sort de l'appareil, puis chaque décision : le cadre, la lumière, la couleur, ce qu'on laisse. Le même visage au centre du début à la fin. | Voilà ce que fait un photographe après le concert. | Photo |
| **L'affiche de village** | Une affiche comme on en voit partout, ses mots se décollent et se reposent. Mêmes mots, même date. | On viendrait plus volontiers. | Affiches |
| **Le geste en trop** | Une tâche refaite quatre fois à la main (carnet, téléphone, tableur, ardoise), puis une seule fois dans l'outil. | Je fais ça tous les samedis. | Outils |
| **Le client pressé** | L'écran d'un téléphone, vu par quelqu'un qui cherche : il trouve, il réserve, il arrive. | Mon site ne fait pas ça. | Sites |
| **La page blanche** | Un texte brut arrive, on pose la grille, le titre, l'image, on enlève. La double page se construit. | C'est un vrai métier. | Brochures |
| **La camionnette** | Un nom et un numéro, posés sur la camionnette, la carte, la porte, le tablier. | On ferait plus sérieux. | Identités d'entreprise |
| **Le soir** | Un concert vu du photographe : l'attente, les trois chansons, la carte mémoire, la première image publiée. | Il était au bon endroit. | Photo, quotidien |

## L'ordre des huit premières semaines
| Mercredi | Format | Sujet |
|---|---|---|
| 13 janvier | Le fil | Une chaise (fait, à valider) |
| 20 janvier | L'affiche de village | Le loto du comité (nom, commune et date inventés) |
| 27 janvier | Le geste en trop | Les commandes du samedi, à la boulangerie |
| 3 février | La retouche | Un visage de concert, du fichier brut à l'image finie (demande un fichier RAW, fourni par Ewen) |
| 10 février | Le client pressé | Il est 19 h 40, il cherche où dîner |
| 17 février | La page blanche | Une double page de saison |
| 24 février | L'affiche de village | Une affiche envoyée par une association, si elle a donné son accord ; sinon un fest-noz inventé |
| 3 mars | La camionnette | Une menuiserie inventée |

## La charte
- L'image est une feuille arrondie sur papier noir, avec l'**encoche noire** en bas à droite. L'encoche porte le contexte : de quoi il s'agit, où l'on en est, puis studioes.fr à la fin (`#o` dans `scene.html`).
- Titres en Bricolage Grotesque 800, suite en Urbanist italique, petits textes en Inter Tight. Monogramme avec son contour fin. Pas de dégradé, pas de carte qui se retourne par habitude.
- Fenêtre utile : de 110 à 1569 px de haut. Dessous, les boutons d'Instagram.
- 15 à 24 secondes, 1080 x 1920, 30 images par seconde. La première image est la couverture : elle se comprend seule.
- Studio ES ne parle pas comme Fill : pas de question sur l'organisation du client (« Qui les fait, chez vous ? »).

## Refusé par Ewen
- « Sept lumières » (30 déc.) : une suite de belles photos, sans rien apprendre ni apporter. Une série de photos n'est pas un sujet.
- « Une chaise », première version (30 déc.) : bonne histoire, mais ni rythme, ni explication, ni but.
- « Une date » (30 déc.) : aucun contexte, cartes sans encoche, toujours les mêmes mouvements de caméra, accroche qui ressemble à Fill.
- « Cinq formats, sept secondes » : trop pauvre, et il ne faut JAMAIS laisser croire que les déclinaisons prennent quelques secondes.
- « L'erreur » (trois affiches, laquelle part à la poubelle).
- Les faux clients présentés comme des vrais, le nom d'un client sans accord, un visage de client pour vendre une offre, un outil montré sans dire ce que c'est ni à qui il sert, une vraie affiche d'association montrée en « avant » sans son accord.
- Un fait non vérifié sur une photo (morceau joué, heure, nombre d'images).

## Fabriquer
- Une page `scene.html` avec une fonction `rendu(t)`, photographiée image par image. `python3 r.py pl` donne la planche, `python3 r.py pl 0 2.5 …` les moments choisis, `python3 r.py film` les images dans `k/` (une minute environ), puis `enc.sh k sortie.mp4`. Adapter les chemins de `r.py`.
- Nouveau réel : une nouvelle mise en scène, pas une copie avec d'autres images.
- Regarder la planche du film fini en entier, deux images par seconde : fautes, textes qui se chevauchent au changement de plan, restes d'image, sauts.
- En base : `rappel = true`. Dire dans la légende quand la salle, le commerce ou le comité est imaginaire.
