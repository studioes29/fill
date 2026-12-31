# Identité des réels Studio ES : essai du 31 décembre 2026 (à valider par Ewen)

Demande d'Ewen (0 h 23) : rester conforme à ce qui existe pour les cartes (bords, épaisseurs, encoches, tailles, ombres, effets, lumières) ; soigner les détourages, sinon jouer sur la profondeur ; ne pas mettre des cartes partout : une affiche reste une affiche.

- `carte.py` : la face de la carte, au gabarit de `../../3d/v5/cards.py` (313 x 489, rayon 22, liseré 5, encoches 13, Bricolage 33, Inter Tight 13). Ne jamais redessiner une carte autrement.
- `r10.c` : le moteur des stories (r8.c), avec des masques à bord progressif. Même table, même lumière de fenêtre, même nacre (`foil=20` : liseré seul).
- `essai.py <passes>` : les deux écrans. Le mot est imprimé sur la table, l'objet est posé dessus, les bras sont une feuille à part qui se soulève de la carte : l'ombre et le décalage sont calculés, pas dessinés.
- Détourage : la photo a un fond noir, donc l'opacité d'un bord est sa lumière divisée par celle de la peau voisine. Ne marche que sur fond noir ; ailleurs, préférer un premier plan flou ou un objet entier.
- Une carte = une pièce du studio (ici la photo, carte rare « Photographie »). Affiche : feuille à angles droits. Site : écran. Outil : téléphone.
- Titre : un mot en Bricolage 800 serré (-0,045), 1000 px de large, le reste de la phrase en Urbanist italique 350, 86 px.

Il faut `/home/claude/v7` (base8.py), `/home/claude/r3/sc2.py`, les morceaux agrandis `/tmp/w/a1.png` et `a2.png` (voir `../photo-affiche/LISEZMOI.md`) et `../photo-affiche/t/` (decl.py).

## Essai 4 (31 déc.) : la photo d'abord (`photo_dabord.py`), direction acceptée le 31 déc. (« Ok »)
Son retour sur l'essai 3 : l'encoche de la première carte n'a pas de sens, crainte d'un rendu IA en couverture, garder l'exigence photographique du feed avec notre patte.
- Couverture : la vraie photo plein écran, jamais agrandie par calcul (Real-ESRGAN lisse les peaux). Ni carte, ni encoche, ni 3D.
- La patte : un seul mot énorme (Bricolage 800) pris dans la profondeur de la photo, le reste de la phrase en Urbanist italique fin.
- Les affiches restent des affiches, collées sur un mur photographié ; le mot y est peint.
- Titre sous y=240 : la grille du profil recadre en 3:4. Mot et affiches calés sur les marges de 58 px.
