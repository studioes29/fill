# Règles apprises (retours d'Ewen)

Ce fichier complète la charte du prompt de production. En cas de doute, il fait foi.

## 23 novembre 2026 : qualité globale des posts (retour sur le budget 2027 et la série « Une semaine de com »)

- De vraies photos dès qu'elles servent le propos, surtout en couverture. Les chercher avec le connecteur Unsplash (search_photos), puis ajouter « nom photo-xxxxxxxx » à liste.txt (branche photos) : l'action photos.yml les télécharge dans img/. Vérifier chaque photo (planche) : pas de document étranger lisible (formulaire d'impôt américain, etc.), pas de marque visible.
- La couverture doit donner envie d'ouvrir : photo dans un cadre net ou visuel fort, un chiffre ou un mot en très gros, titre court. Couverture TOUJOURS fixe, jamais animée.
- Aucun dégradé de couleur, ni sur les photos ni sous le texte. Le texte est toujours posé sur un aplat (fond de page, carte, pastille), jamais sur une photo : lisible en toute circonstance.
- Un seul message par page, lisible d'un coup d'œil : un titre de 6 mots au plus, une relance, un visuel, une phrase au plus. Couper le texte plutôt que réduire la taille.
- Des cartes et maquettes plus graphiques : grands chiffres, tuiles, téléphones, tampons, pastilles, photos dans les cartes. Pas de listes de texte en petit corps.
- Le motion n'est pas réservé au lancement, mais seulement quand il apporte un vrai plus : une page intérieure dont l'animation explique quelque chose (calendrier qui avance, demandes qui arrivent une à une). Jamais d'animation décorative (éléments qui glissent ou apparaissent sans raison).
- Une pastille doit dire quelque chose d'utile au lecteur (« Avant le 15 avril », « Une semaine de com · 1/6 »). Pas d'étiquette de série seule comme « Constat ».
- Alignements et espacements : tout calé sur les marges de 88 px, rien ne déborde dans la marge basse, rien ne passe sous un autre élément par erreur.
- Modèles de référence (version 2) : moteur/v2.py (briques), budget2.py (constat), semaine2.py (série). Les vidéos se rendent avec video.py ; dans reseaux_post.pages, une page animée est un .mp4 (avec un .jpg du même nom à côté pour la miniature Buffer).

## 23 novembre 2026 (2) : retour sur le budget, la semaine de com et le guide accessible

- La photo de couverture parle du sujet, pas de la cible (budget : billets et calculatrice, pas une mairie).
- Jamais la même photo sur deux pages, ni d'un post à l'autre. Tenir la liste des photos déjà utilisées (liste.txt et posts publiés) avant d'en choisir une.
- Pas de photo « décorative » en fond d'une carte, pas de tampon ni d'effet gadget : un visuel doit servir le propos. Recadrer pour que le sujet de la photo soit visible.
- Espaces titre / visuel / pied toujours égaux : utiliser mise() de v2.py (titre en haut, pied sur la marge basse, visuel centré et mesuré).
- Ombres portées légères (OMBRE de v2.py), chiffres à taille raisonnable : pas de prix géants.
- Storytelling : on comprend de quoi parle le post sur la couverture, puis pourquoi c'est important, puis comment faire, puis ce qu'on y gagne. Quelqu'un qui n'y connaît rien doit suivre.
- Pas de série étalée sur plusieurs semaines : une histoire tient dans un seul post (jusqu'à 10 pages). Pas de « épisode 1 sur 6 ».
- L'ordre des couvertures se vérifie dans Hors-champ, rubrique Réseaux, page « Feed » (jamais deux couleurs identiques à la suite).

## 23 nov. (3)
- Écarts titre / visuel / pied égaux mais plafonnés (mise(), 120 px max) : jamais de grand vide entre deux blocs.
- Budget des communes : voté en mars ou en avril (au plus tard le 15 avril), jamais « en avril » seul.
- Un constat montre assez de manques pour que la cible se reconnaisse, puis une page dit ce que la solution règle (sans / avec).
- Toujours une page de contexte avant d'entrer dans le contenu d'un guide.
- Le titre porte l'info clé (ex. « dans une commune de 3 000 habitants ») : pas de détail important relégué dans une pastille.
- Quand une liste appartient à une personne ou un service, le montrer (en-tête « fiche de poste », etc.).
- Vérifier le recadrage de chaque photo : le sujet entier visible, jamais masqué par une carte.
- Thème hors saison des fêtes quand il n'a pas de lien avec elles (ex. accessibilité déplacée en janvier).
- LinkedIn reçoit le PDF des pages fixes (état final, sans animation).
- Feed du canevas : board Feed.dc.html régénéré par reseaux/canevas/feed.py à chaque changement de post.

## 24 nov. (retour sur le baromètre)
- Un post déplacé s'adapte à sa nouvelle date (plus de référence à un événement passé) ; un créneau déjà pris dans la semaine ne se double pas.
- Un constat ne s'arrête jamais au constat : il se termine par une réponse concrète (sans / avec, formules) et parle aussi aux entreprises quand le sujet les concerne.
- Une couverture doit être dynamique et donner envie de lire la suite : photo forte qui raconte le sujet, chiffre clé en grand.
- Buffer refuse thumbnailUrl sur une vidéo : la fonction Supabase « reseaux » le retire et pose metadata.thumbnailOffset = 0 (vignette Instagram = première image de la vidéo, donc soigner l'image de départ d'une page animée).

## 25 nov. (retours sur la démo du 8 déc., le guide de janvier et le constat sur les sites arrêtés)
- Hiérarchie de lecture : titre, relance et description d'abord, visuel ensuite (briques tete() et mise2() de v2.py, plus de pied sous le visuel).
- Exemples mis en scène universels : une même situation qui vaut pour une collectivité comme pour une entreprise (ex. nouveaux horaires d'accueil), plutôt qu'une page « côté entreprise » à part.
- Un post qui parle aussi aux entreprises les montre dès la couverture et les premières pages, à égalité, jamais seulement en fin de carrousel.
- Pas de date de relevé ni de date inutile dans les visuels.
- Une maquette doit se reconnaître tout de suite : une publication ressemble à un vrai post (téléphone, en-tête, icônes, légende), un site à un vrai site (navigateur, menu, bannière, actualités).
- Les mentions qui annotent un visuel restent collées à ce qu'elles désignent (dans la carte ou posées sur l'élément), jamais flottantes à distance.
- Éviter les rangées de cartes alignées : calendrier, frise, semaine planifiée, dossier ouvert, grille de 100 cases plutôt qu'une liste.
- Demande : « pas besoin de texte rédigé » ; la photo est facultative (si le client en a une, sinon Fill propose un visuel).
- Couverture d'un guide de saison : photo vivante de la saison (hiver, fêtes) avec un élément graphique fort.
- Série « La com de <mois> » (modèle guide2.py) : format jugé très intéressant par Ewen, à tenir chaque mois, publié juste avant le mois concerné (dernier mardi ou jeudi du mois précédent, ou le 1er). La com de janvier : mardi 29 déc. 2026 (remplace « Les vœux 2027 en quatre formats », intégré comme page).

## 4 déc. (retours sur les posts du 15 au 31 déc.)
- Fin de description et dernière page : « Parlons de votre communication. » (remplace « Écrivez-nous, on regarde ça ensemble. », jugée maladroite). Les guides du mois gardent « Parlons de votre mois de … ».
- Pas de pastille de cible en couverture (« Mairies et entreprises ») : inutile.
- Calendrier (cal27.py) : un mois par bande avec son vrai calendrier et les jours repérés, frise des douze mois en tête ; pas de colonnes de texte.
- Démo : une page dit clairement que Fill s'en occupe et annonce les étapes qui suivent (affiche.py, p3b), pages suivantes numérotées (« Format 1 sur 3 »). Titre de couverture = la situation vécue (« On vous envoie une affiche. Et maintenant ? »).
- Post de vœux (bonnes_fetes.py) : carte de vœux hors charte, sans appel à l'action ni détail de jours ouvrés ou fériés ; les deux « l » de « Belles » sont ceux du logo.
- « La com de <mois> » : toujours le modèle de guide2.py (couverture calendrier du mois, sommaire daté, semaine en tête, deux exemples, décompte, « Parlons de votre mois de … »), publié au plus près du 1er.
- Couverture d'un outil : visuel qui dit le sujet (douze interrupteurs pour douze réglages), pas une photo d'ambiance.
- Photos écartées : cj-bonnets et cj-flutes2 (marques lisibles).

## 4 déc. (2) : passage aux réels

Décision d'Ewen : à partir des prochains posts proposés, le format est le réel, à la place du carrousel. La ligne éditoriale ne change pas.

- Un réel répond à une question que la cible se pose et pour laquelle elle serait prête à payer. La question ouvre le réel, dans les deux premières secondes.
- But à terme : promouvoir les réels en publicité. Ils doivent intriguer, puis convertir : une seule idée, une seule réponse, une seule action à la fin.
- Montage dynamique, voix off (voix de synthèse), sous-titres lisibles sans le son.
- Images : motion design et captures d'écran mises en scène (sites, fiches Google, publications), dans la continuité des visuels actuels. Pas de plans filmés.
- Les règles existantes restent valables : pas de dégradés, texte sur aplat, alignements, exemples universels (collectivité et entreprise), pas de tiret long.
- Pilote en cours : sujet de janvier à choisir par Ewen, voix à valider sur un essai.
- Voix retenue par Ewen le 4 déc. : ElevenLabs, voix « Manon » (voice_id m5U7XCsc8v988k2RJAqN), modèle eleven_v4. La même pour tous les réels.
- Son : bruitages calés sur ce qui se passe à l'écran et musique, jamais un habillage de publicité générique.
- Pilote : « Votre dernier post date de quand ? », script validé à l'écoute (prise de 14,6 s).

## 22 décembre 2026 : nouveau niveau d'exigence et nouvelle identité (l'emporte sur tout ce qui précède en cas de contradiction)

- Niveau attendu : celui du post de fin d'année de Studio ES (images dans reseaux/studio/3d/reference/). Matière, lumière et profondeur réelles, objets crédibles, une idée visuelle forte par post, des pages qui se prolongent de l'une à l'autre. Un carrousel de cartes à plat et de texte ne suffit plus.
- Le moteur 3D est réutilisable : reseaux/studio/3d/LISEZMOI.md. Fill garde SA propre image : ne pas reprendre la table beige, les cartes à collectionner ni le métal nacré de Studio ES.
- L'identité de Fill est en cours de refonte (petite sœur de Studio ES, positionnement premium, formes arrondies plutôt que lignes droites, fil réaliste, exemples de supports au niveau d'une agence). Avant chaque post, relire l'identité EN LIGNE : dépôt studioes29/fill, branche main (index.html, assets/t.css, captures de l'accueil sur mobile et ordinateur). Elle fait foi sur les anciens modèles (v2.py, budget2.py, semaine3.py, accessible2.py), qui ne servent plus que pour le déroulé du propos.
- Le premier post daté après le 14 janvier 2027 sert d'essai : n'en produire aucun autre dans cette présentation avant qu'Ewen l'ait validé.
- Si le niveau n'est pas atteint, laisser le post en « a_produire » et le dire, plutôt que proposer un post moyen.
- Description : chaleureuse, courte, sans hashtag, qui complète le carrousel au lieu de le répéter.

## 23 décembre 2026 : présentation validée, elle l'emporte sur tout ce qui précède en cas de contradiction (22 décembre compris)

- La nouvelle présentation est validée (posts du 24 décembre au 14 janvier) : l'essai est terminé, les posts se produisent normalement. Moteur et mode d'emploi : `reseaux/papier/LISEZMOI.md`. Niveau attendu : `reseaux/papier/reference/`.
- Un post = un objet de papier que tout le monde reconnaît et qui raconte le sujet, du début à la fin. Pas d'objet 3D, pas de cartes de texte à plat, pas de page vide.
- Tout doit se comprendre sans connaître Fill : « combien d'heures » plutôt que « combien », des mots de tous les jours, une unité claire.
- La conclusion amène à Fill directement (jamais vers un outil ou un calcul à faire soi-même), et la dernière page est toujours « Pas le temps ? ».
- Les visuels suivent la saison de parution : pas de plage en janvier, sauf si le décalage est le sujet.
- Ni nom ni photo d'Ewen, un « nous » d'agence. Ne jamais citer de collectivité réelle.
- Légende : une scène que tout le monde connaît, l'idée, ce qu'on peut enregistrer, puis « Parlons de votre communication. » Sans mot-dièse.

## 30 décembre 2026 : réels en plan continu

- Demande d'Ewen : privilégier le réel dynamique avec mouvements de caméra, comme les stories et le réel du bilan de Studio ES. Le carrousel de papier (23 décembre) reste la présentation des posts déjà programmés.
- Moteur et règles : `reseaux/reels/papiers/LISEZMOI.md`. Format validé par Ewen le 30 décembre 2026 : le réel est le format principal des posts Fill.
- Un réel par sujet, une histoire portée par un papier que tout le monde connaît (CV, notes autocollantes, notice).
- Comprendre avant tout : une situation vécue, puis une seule transformation montrée du début à la fin. Un réel qui aligne des étiquettes a été rejeté (« j'ai rien compris »).
- Musique connue et dans la tendance, jamais une musique libre de droits sans énergie. C'est Ewen qui la pose (voir la section du soir).

## 30 décembre 2026, au soir : deux réels par semaine, et rien d'autre (l'emporte sur ce qui précède en cas de contradiction)

- Demande d'Ewen : sur Fill, deux réels par semaine, le mardi et le jeudi. Plus de posts ni de carrousels, « La com de <mois> » comprise : elle devient un réel. Les carrousels déjà programmés jusqu'au 14 janvier partent comme prévu.
- **Aucun prix affiché dans la vidéo ni dans la légende**, dernière carte comprise : le logo, la promesse, fill.studioes.fr. On vend par la démonstration.
- Les formats se relaient, jamais deux fois de suite le même. Des formats propres à Fill, proposés à Ewen le 30 décembre :
  1. **Le mot devient l'affiche** : un message ordinaire se transforme en visuel.
  2. **Le papier que tout le monde connaît** : une notice, un plan, un mot scotché sur une porte raconte une situation.
  3. **Dans l'Espace Fill** : une vraie fonction, du premier au dernier geste (déposer une demande, corriger sur l'image, suivre, retrouver un fichier).
  4. **Une semaine tenue** : du lundi au vendredi, ce qui sort pour une commune ou une entreprise, pendant qu'on y fait autre chose.
  5. **Trois lecteurs** : la même information, écrite pour un parent, un commerçant et un nouvel arrivant.
  6. **Pendant l'absence** : un bureau vide, une communication qui continue.
- Ewen valide tous les contenus, Fill et Studio ES, en une fois, **le mardi matin**. Un réel doit donc être prêt au plus tard le lundi soir, au moins une semaine avant sa parution.
- **Aucun réel ne se programme sans musique** (Ewen, 30 décembre). Le circuit : il valide la vidéo sans son dans Hors-champ ; le réel passe à « Validé » et attend ; il télécharge la vidéo, pose la musique et la renvoie ; Claude remplace alors le fichier et programme. La règle vaut pour Fill et pour Studio ES.
- **Pas d'effets de tremblement de caméra** : un impact se voit sur le papier et son ombre, pas sur le cadre. Dans `cam()`, aucun `ressort`, sauf un effet presque invisible quand la dernière carte tombe.
- « Laquelle est la bonne ? » a été refusé : « on ne comprend pas trop, ça n'a pas vraiment de plus-value impressionnante ». Ranger des fichiers n'impressionne personne : montrer ce que le client gagne (du temps, une absence couverte, une affiche faite), en grand.
- **Fill a le standing d'une agence, jamais celui d'un candidat.** Ewen, 30 décembre, sur « Fill cherche un poste » : « ça fait trop quémander un poste alors qu'on est au standing d'agence, pas un gars qui cherche un boulot et qui poste son CV ». Donc ni CV, ni candidature, ni petite annonce, ni « on cherche », ni « disponible ». Fill affirme ce qu'il fait et le montre. Une accroche publiée sur son compte se lit comme une phrase de Fill.
