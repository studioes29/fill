# Rubrique Ressources

Les articles de https://fill.studioes.fr/ressources/ : un fichier Markdown par article dans ce dossier, puis
`python3 ressources/sources/construire.py --og` depuis la racine du dépôt. Le script écrit les pages, les images,
le flux RSS (`ressources/flux.xml`), les entrées du sitemap et la section Ressources de `llms.txt`.
Options : `--images` réencode les images d'un article (après correction d'une page du post), `--date AAAA-MM-JJ`
construit comme à cette date. Les fichiers générés se versionnent avec la source (GitHub Pages sert le dépôt tel quel, sans étape de construction).

## En-tête d'un article

```
---
titre: Une publication lisible par tous          (titre court, en Bricolage)
relance: sept gestes à chaque post.               (relance en Urbanist italique, avec son point)
titre_seo: …                                      (facultatif : balise title et données structurées)
categorie: Guide | Constat | Récit | Étude
cible: collectivites | entreprises | tous
date: 2026-11-27                                  (publication ; une date future = publication programmée, mise en ligne
                                                   ce matin-là par l'action GitHub « Ressources programmées »)
maj: 2026-12-02                                   (facultatif : dernière mise à jour)
poids: 10                                         (facultatif : met l'article en tête de l'index à date égale)
post: 2027-01-12-guide-accessible                 (identifiant du post dans public.reseaux_post)
dossier_post: guide-accessible                    (dossier des pages du post dans assets/reseaux/)
couverture: p01.jpg
couverture_alt: …
description: …                                    (150 à 170 signes : balise description et cartes)
chapo: …                                          (le chapeau, 3 à 4 phrases)
---
```

## Couverture et pages (modèle de décembre 2026)

- Les pages reprennent l'en-tête, le menu et le pied de `guide/index.html`. `ressources/index.html` est une page du nouveau
  modèle : le script n'y remplace que ce qui se trouve entre `<!-- filtres -->` et `<!-- /filtres -->`, `<!-- liste -->` et
  `<!-- /liste -->`, et les données structurées. Ne pas retirer ces repères.
- Couverture affichée : `assets/n/i/r-<slug>.webp` (720 x 900) si elle existe, une idée graphique dessinée pour le sujet, en
  aplats lavande, corail, noir et sable. Sinon un dessin au fil est composé seul ; l'en-tête peut choisir le motif avec
  `dessin: loupe | boucles | noeud | coche | oeil | euro | liste | envoi | feuille`.
- Les pages du post ne sont plus affichées dans les articles (décision du 22 décembre 2026) : inutile de choisir des figures.
  La couverture du post reste demandée (`couverture:`) pour les données structurées et le flux.

## Suite réservée (décision d'Ewen du 9 décembre 2026)

Une ligne `::: reserve <ce que contient la suite, en une phrase>` dans le corps floute tout ce qui suit jusqu'à la fin de
l'article : la suite s'ouvre contre une adresse e-mail (fonction `ressource`, table `public.ressource_acces`), une fois pour
toutes les ressources. Le texte reste dans la page pour le référencement.

- Guides et outils : TOUJOURS un repère, placé juste avant la section qu'on a envie de garder (liste de contrôle, liste
  complète, modèles, calendrier détaillé, résumé à cocher). Tout ce qui explique reste ouvert : au moins les deux tiers de
  l'article se lisent sans adresse.
- Constats, récits et études : jamais de repère (ils amènent les lecteurs).
- Un kit (modèles prêts à adapter) est réservé d'office : la partie ouverte dit quoi écrire et pour quand, la partie
  réservée donne les textes.
- La phrase du repère dit ce qu'on obtient, sans promesse : « La liste de contrôle à cocher avant les congés. »
- Un article sans post (kit) : sa couverture `p01.jpg` (1080 × 1350, charte des posts, sans mention de cible) se range dans
  `ressources/sources/img/<slug>/`.

## Règles d'écriture (Ewen)

- Article complet et autonome, pas le carrousel recopié : 800 à 1 400 mots, une idée par section, des intertitres qui
  reprennent les questions que se pose le lecteur.
- Ton humain et sobre, descriptif et concret, sans superlatif ni promesse. Vouvoiement, « nous » pour Fill.
- Jamais de tiret long ni de demi-cadratin : « : », parenthèses, ou « à » dans les fourchettes.
- Aucun chiffre inventé : un fait daté ou réglementaire se vérifie sur une source officielle.
- Aucun cas réel identifiable issu de Moëlan-sur-Mer : les exemples sont fictifs ou anonymisés.
- Fill n'apparaît pas dans le corps (l'appel de fin est ajouté par le gabarit), sauf quand un prix sert d'exemple chiffré.
- Images (anciens articles) : les pages du post, choisies pour ce qu'elles expliquent (jamais la dernière page logo), avec un texte
  alternatif qui dit ce que l'image apporte et une légende courte.
