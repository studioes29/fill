# Moteur 3D des posts Studio ES (bilan 2026, validé par Ewen le 22 décembre 2026)

Niveau de référence de tout post Studio ES : `reference/p01.jpg` à `p08.jpg` (carton mat à grain, dorure, métal nacré, lumière douce, ombres légères).

- Installer : `pip install bpy opencv-python-headless OpenEXR playwright --break-system-packages`. Recopier `v5`, `v6` dans `/home/claude/bilan/` et `profil` dans `/home/claude/profil/` (chemins absolus dans les scripts ; dépôt du site attendu dans `/home/claude/site`, celui de Fill dans `/home/claude/fill`).
- `v6/lib7.py` : scène Cycles, table en papier, lumière, matières (`m_front`, `m_back`, `m_foil`), `card()` (une carte).
- `v5/cards.py` : textes et visuels des cartes en HTML ; `v6/tex7.py` les rend en textures dans `v6/t7`.
- `v6/sc7.py` : plusieurs cartes posées sur la table ; `still7o.py <page>` : une page fixe ; `sc8.py` et `scs.py` : retournement animé (4:5 et story).
- `v6/prof.py` : exemple le plus simple, une carte seule ou le monogramme en relief.
- `v6/post.py` (`dev`) : développe le rendu EXR en image.
- Une page fixe en 1080 x 1350 se calcule en une à deux minutes. Une animation prend une heure : seulement si elle apporte un vrai plus.

## Carte posée sur l'affiche sérigraphiée (post du 13 janvier 2027, couverture validée le 24 décembre 2026)

`serigraphie/pages.py` : la même photo occupe toute l'image en trame de points (une encre sur papier noir) et la carte rare, posée exactement à sa place, la montre en couleurs. Une encre par page, prise dans la photo. Réglages par page dans `P` (photo, cadrage, position et largeur de la carte, encre, textes). À lancer dans un dossier où `v6/t` et `v6/lib7.py` sont liés. Aperçu : `SPP=12 RES=60 python3 pages.py p2` ; rendu final : `SPP=48 RES=100`, deux à trois minutes par page.
