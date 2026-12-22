# Le site fill.studioes.fr, modèle de décembre 2026

Ce dossier n'est pas publié (voir `_config.yml`). Il fabrique les pages du site.

    python3 outils/site/build.py                    # pages, styles et scripts
    python3 ressources/sources/construire.py        # à lancer ensuite : articles et liste des ressources

- `lib.py` : en-tête, menu, pied, formulaire, exemples et leurs textes. `V` est le numéro de version des fichiers de
  `assets/n/` : l'augmenter à chaque mise en ligne qui touche un style ou un script.
- `build.py` : le contenu de chaque page. `base/` garde les pages d'avant : on y reprend les balises de tête et les textes
  juridiques, le simulateur, la demande, l'estimation et la note.
- `n.css` + `p.css` (pages refaites), `chrome.css` (en-tête, menu, retour, pied), `reste.css` (pages qui utilisent encore t.css).
- `dossier.py` et `dossier.css` : le dossier de présentation, page et PDF (`--pdf`), seize pages.
- `guide.py` : le guide « pendant une absence » en PDF ; ses listes servent aussi à la page /guide/.
- `partage.py` : images de partage (assets/og/), une par page. À relancer si un titre, un prix ou une couverture change.
- `finition()` et `META` à la fin de `build.py` : titre (60 signes au plus), description (160 au plus) et image de partage.
- `couvertures.py` : dessins des couvertures des ressources (assets/n/i/r-<slug>.webp).
- `apercu.py` et `apercu.js` : version d'essai privée, chemins à adapter.

Règles de forme : cartes sombres sur fond clair et claires sur fond sombre, pas de lignes droites ni de contours épais, pas de
liens soulignés, jamais de tiret long, aucun « : » en début de ligne, menu sous le pouce à droite et retour à gauche sur mobile.
