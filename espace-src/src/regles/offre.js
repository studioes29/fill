// Module regles/offre.
// Fichier de l'Espace Fill reconstitué depuis le bundle en ligne ; concaténé dans l'ordre de src/ordre.txt.

var offreJson = {
  "version": "2026-11-13",
  "unite_sup": 39,
  "engagement_mois": 6,
  "formules": [
    {
      "id": "essentiel",
      "nom": "Essentiel",
      "prix": 490,
      "unites": 15,
      "delai": "2 jours ouvrés",
      "delai_j": 2,
      "suivi": "Point de 30 minutes chaque trimestre",
      "urgences": "+1 unité par demande urgente",
      "urgences_incluses": 0,
      "pour": "Petite commune, structure publique ou PME qui veut une présence tenue à jour, sans plus.",
      "promesse": "Une communication tenue à jour, au fil de vos actualités.",
      "exemples": [
        [
          "5 publications",
          "4 actualités",
          "2 événements à l’agenda",
          "1 lettre d’information",
          "1 story"
        ],
        [
          "1 affiche",
          "3 déclinaisons",
          "1 événement à l’agenda",
          "1 actualité",
          "2 publications",
          "1 story",
          "1 communiqué de presse",
          "1 annonce dans les agendas des médias"
        ],
        [
          "6 publications",
          "3 déclinaisons",
          "1 invitation",
          "1 communiqué de presse",
          "2 actualités"
        ]
      ],
      "repartitions": [
        {
          "nom": "Site et réseaux",
          "panier": {
            "post": 5,
            "actu": 4,
            "agenda": 2,
            "news": 1,
            "story": 1
          }
        },
        {
          "nom": "Événement",
          "panier": {
            "affiche": 1,
            "gabarit": 3,
            "agenda": 1,
            "actu": 1,
            "post": 2,
            "story": 1,
            "presse": 1,
            "annonce": 1
          }
        },
        {
          "nom": "Visuels",
          "panier": {
            "post": 6,
            "gabarit": 3,
            "invitation": 1,
            "presse": 1,
            "actu": 2
          }
        }
      ],
      "points": [
        "Site et réseaux entretenus",
        "Demandes courantes en 2 jours ouvrés",
        "Un point de suivi par trimestre"
      ],
      "mise_en_place": 0,
      "court": "présence entretenue",
      "atouts": [
        "<b>15 unités</b> par mois",
        "Point de suivi <b>chaque trimestre</b>",
        "Courant <b>2 j</b> · création <b>5 j</b> ouvrés"
      ],
      "creation_j": 5
    },
    {
      "id": "regulier",
      "nom": "Régulier",
      "prix": 990,
      "unites": 35,
      "delai": "2 jours ouvrés",
      "delai_j": 2,
      "suivi": "Point de 30 minutes chaque mois",
      "urgences": "+1 unité par demande urgente",
      "urgences_incluses": 0,
      "pour": "Commune de 2 000 à 8 000 habitants, PME active, office de tourisme.",
      "promesse": "Une présence chaque semaine sur vos principaux canaux.",
      "exemples": [
        [
          "10 publications",
          "6 actualités",
          "4 événements à l’agenda",
          "1 lettre d’information",
          "1 affiche",
          "2 déclinaisons",
          "1 communiqué de presse",
          "2 stories",
          "2 mises à jour de page"
        ],
        [
          "6 pages de bulletin",
          "8 publications",
          "5 actualités",
          "3 événements à l’agenda",
          "1 communiqué de presse",
          "2 déclinaisons",
          "1 édito",
          "1 story"
        ],
        [
          "1 reportage photo",
          "8 publications",
          "5 actualités",
          "3 événements à l’agenda",
          "1 lettre d’information",
          "3 stories"
        ]
      ],
      "repartitions": [
        {
          "nom": "Tous les canaux",
          "panier": {
            "post": 10,
            "actu": 6,
            "agenda": 4,
            "news": 1,
            "affiche": 1,
            "gabarit": 2,
            "presse": 1,
            "story": 2,
            "majpage": 2
          }
        },
        {
          "nom": "Mois du bulletin",
          "panier": {
            "bulletin": 6,
            "post": 8,
            "actu": 5,
            "agenda": 3,
            "presse": 1,
            "gabarit": 2,
            "edito": 1,
            "story": 1
          }
        },
        {
          "nom": "Mois photo",
          "panier": {
            "photo": 1,
            "post": 8,
            "actu": 5,
            "agenda": 3,
            "news": 1,
            "story": 3
          }
        }
      ],
      "points": [
        "Site, réseaux et lettre d’information",
        "Demandes courantes en 2 jours ouvrés",
        "Un point de suivi par mois"
      ],
      "mise_en_place": 0,
      "court": "présence chaque semaine",
      "atouts": [
        "<b>35 unités</b> par mois",
        "Point de suivi <b>chaque mois</b>",
        "<b>Reportage photo</b> possible"
      ],
      "creation_j": 5
    },
    {
      "id": "soutenu",
      "nom": "Soutenu",
      "prix": 1890,
      "unites": 75,
      "delai": "1 jour ouvré",
      "delai_j": 1,
      "suivi": "Point toutes les deux semaines, bilan chaque semestre",
      "urgences": "2 par mois incluses, puis +1 unité",
      "urgences_incluses": 2,
      "pour": "Commune de plus de 8 000 habitants sans service, intercommunalité, PME qui recrute ou se développe.",
      "promesse": "Une production soutenue : bulletin, réseaux, site et presse.",
      "exemples": [
        [
          "12 pages de bulletin",
          "16 publications",
          "10 actualités",
          "6 événements à l’agenda",
          "2 lettres d’information",
          "1 affiche",
          "3 déclinaisons",
          "2 communiqués de presse",
          "2 stories"
        ],
        [
          "1 reportage photo",
          "16 publications",
          "10 actualités",
          "8 événements à l’agenda",
          "2 lettres d’information",
          "1 affiche",
          "1 flyer",
          "4 déclinaisons",
          "2 communiqués de presse",
          "4 stories",
          "1 invitation presse",
          "2 annonces dans les agendas des médias"
        ],
        [
          "2 reportages photo",
          "14 publications",
          "10 actualités",
          "6 événements à l’agenda",
          "2 lettres d’information",
          "1 affiche",
          "3 déclinaisons",
          "4 stories",
          "1 communiqué de presse"
        ]
      ],
      "repartitions": [
        {
          "nom": "Bulletin et réseaux",
          "panier": {
            "bulletin": 12,
            "post": 16,
            "actu": 10,
            "agenda": 6,
            "news": 2,
            "affiche": 1,
            "gabarit": 3,
            "presse": 2,
            "story": 2
          }
        },
        {
          "nom": "Temps fort",
          "panier": {
            "photo": 1,
            "post": 16,
            "actu": 10,
            "agenda": 8,
            "news": 2,
            "affiche": 1,
            "flyer": 1,
            "gabarit": 4,
            "presse": 2,
            "story": 4,
            "invitpresse": 1,
            "annonce": 2
          }
        },
        {
          "nom": "Deux reportages",
          "panier": {
            "photo": 2,
            "post": 14,
            "actu": 10,
            "agenda": 6,
            "news": 2,
            "affiche": 1,
            "gabarit": 3,
            "story": 4,
            "presse": 1
          }
        }
      ],
      "points": [
        "Demandes courantes en 1 jour ouvré",
        "Créations en 3 jours ouvrés",
        "Deux urgences par mois incluses"
      ],
      "mise_en_place": 0,
      "court": "production soutenue",
      "atouts": [
        "<b>75 unités</b> par mois",
        "Courant <b>1 j</b> · création <b>3 j</b> ouvrés",
        "<b>2 urgences</b> incluses par mois"
      ],
      "creation_j": 3
    }
  ],
  "relais": {
    "id": "relais",
    "nom": "Relais",
    "prix_mois": 2490,
    "unites_mois": 85,
    "prix_semaine": 690,
    "unites_semaine": 20,
    "semaines_min": 2,
    "delai_demarrage": "24 h",
    "delai": "1 jour ouvré pour les demandes courantes, 3 jours ouvrés pour les créations, urgences sans majoration",
    "promesse": "Pendant une absence, la communication continue.",
    "points": [
      "Opérationnel sous 24 h après l’accord",
      "Urgences sans majoration",
      "Passation complète au retour"
    ],
    "mise_en_place": 0,
    "urgences": "Incluses, sans unité supplémentaire",
    "creation_j": 3
  },
  "categories": [
    {
      "id": "reseaux",
      "nom": "Réseaux sociaux",
      "it": "ce qui se publie sur vos comptes"
    },
    {
      "id": "site",
      "nom": "Site internet",
      "it": "ce qui se met en ligne"
    },
    {
      "id": "lettres",
      "nom": "Lettres d’information",
      "it": "ce qui s’envoie à vos abonnés"
    },
    {
      "id": "presse",
      "nom": "Presse",
      "it": "ce qui part aux rédactions"
    },
    {
      "id": "redaction",
      "nom": "Rédaction",
      "it": "les textes"
    },
    {
      "id": "petits",
      "nom": "Petits formats",
      "it": "les supports du quotidien"
    },
    {
      "id": "affiches",
      "nom": "Affiches et campagnes",
      "it": "les supports d’un événement"
    },
    {
      "id": "edition",
      "nom": "Édition",
      "it": "les documents mis en page"
    },
    {
      "id": "photo",
      "nom": "Photo et vidéo",
      "it": "les images"
    },
    {
      "id": "fabrication",
      "nom": "Fabrication et prestataires",
      "it": "le suivi jusqu’à la livraison"
    }
  ],
  "catalogue": [
    {
      "id": "post",
      "cat": "reseaux",
      "nom": "Publication",
      "u": 1,
      "detail": "Texte et visuel (ou carrousel), adaptés à chacun de vos comptes, programmés",
      "max": 40,
      "t": "#B9B4FF",
      "creation": false
    },
    {
      "id": "story",
      "cat": "reseaux",
      "nom": "Story",
      "u": 1,
      "detail": "Jusqu’à 3 écrans au format vertical",
      "max": 20,
      "t": "#B9B4FF",
      "creation": false
    },
    {
      "id": "habillage",
      "cat": "reseaux",
      "nom": "Habillage des comptes",
      "u": 2,
      "detail": "Photo de profil et image de couverture, pour tous vos réseaux",
      "max": 2,
      "t": "#B9B4FF",
      "creation": true
    },
    {
      "id": "videoligne",
      "cat": "reseaux",
      "nom": "Mise en ligne d’une vidéo",
      "u": 1,
      "detail": "Titre, description et miniature, sur YouTube ou vos réseaux",
      "max": 10,
      "t": "#B9B4FF",
      "creation": false
    },
    {
      "id": "moder",
      "cat": "reseaux",
      "nom": "Modération, par mois",
      "u": 4,
      "detail": "Réponses aux commentaires et aux messages, signalement de ce qui vous revient",
      "max": 1,
      "t": "#B9B4FF",
      "creation": false,
      "bascule": true
    },
    {
      "id": "actu",
      "cat": "site",
      "nom": "Actualité",
      "u": 1,
      "detail": "Article rédigé, illustré et mis en ligne",
      "max": 30,
      "t": "#9FDCC3",
      "creation": false
    },
    {
      "id": "agenda",
      "cat": "site",
      "nom": "Événement à l’agenda",
      "u": 1,
      "detail": "Fiche complète : date, lieu, texte, visuel",
      "max": 30,
      "t": "#9FDCC3",
      "creation": false
    },
    {
      "id": "majpage",
      "cat": "site",
      "nom": "Mise à jour d’une page",
      "u": 1,
      "detail": "Texte, horaires, document à télécharger, offre d’emploi",
      "max": 20,
      "t": "#9FDCC3",
      "creation": false
    },
    {
      "id": "page",
      "cat": "site",
      "nom": "Nouvelle page",
      "u": 3,
      "detail": "Page rédigée, structurée, illustrée et mise en ligne",
      "max": 6,
      "t": "#9FDCC3",
      "creation": true
    },
    {
      "id": "formulaire",
      "cat": "site",
      "nom": "Formulaire en ligne",
      "u": 2,
      "detail": "Inscription, contact ou sondage, réponses envoyées à la bonne personne",
      "max": 6,
      "t": "#9FDCC3",
      "creation": true
    },
    {
      "id": "bandeau",
      "cat": "site",
      "nom": "Bandeau d’accueil",
      "u": 1,
      "detail": "Visuel à la une du site, au bon format",
      "max": 10,
      "t": "#9FDCC3",
      "creation": false
    },
    {
      "id": "news",
      "cat": "lettres",
      "nom": "Lettre d’information",
      "u": 3,
      "detail": "Rédaction, montage et envoi à vos abonnés",
      "max": 6,
      "t": "#F6B8C4",
      "creation": true
    },
    {
      "id": "newsint",
      "cat": "lettres",
      "nom": "Lettre interne",
      "u": 3,
      "detail": "La même chose pour vos agents ou vos équipes",
      "max": 6,
      "t": "#F6B8C4",
      "creation": true
    },
    {
      "id": "modelelettre",
      "cat": "lettres",
      "nom": "Modèle de lettre",
      "u": 3,
      "detail": "Gabarit à vos couleurs, réutilisable à chaque envoi",
      "max": 2,
      "t": "#F6B8C4",
      "creation": true
    },
    {
      "id": "presse",
      "cat": "presse",
      "nom": "Communiqué de presse",
      "u": 2,
      "detail": "Rédaction et envoi aux rédactions",
      "max": 8,
      "t": "#F6B8C4",
      "creation": false
    },
    {
      "id": "invitpresse",
      "cat": "presse",
      "nom": "Invitation presse",
      "u": 1,
      "detail": "Invitation à un point presse ou à une inauguration, envoyée aux rédactions",
      "max": 8,
      "t": "#F6B8C4",
      "creation": false
    },
    {
      "id": "dossierpresse",
      "cat": "presse",
      "nom": "Dossier de presse",
      "u": 5,
      "detail": "Jusqu’à 6 pages rédigées et mises en page",
      "max": 3,
      "t": "#F6B8C4",
      "creation": true
    },
    {
      "id": "annonce",
      "cat": "presse",
      "nom": "Annonce dans les agendas des médias",
      "u": 1,
      "detail": "Saisie de votre événement sur les agendas en ligne de la presse locale",
      "max": 20,
      "t": "#F6B8C4",
      "creation": false
    },
    {
      "id": "revue",
      "cat": "presse",
      "nom": "Revue de presse du mois",
      "u": 2,
      "detail": "Ce qui est paru sur vous, rassemblé en un document",
      "max": 1,
      "t": "#F6B8C4",
      "creation": false
    },
    {
      "id": "article",
      "cat": "redaction",
      "nom": "Article",
      "u": 2,
      "detail": "Jusqu’à 3 000 signes, pour un magazine ou un site",
      "max": 12,
      "t": "#A9CCFF",
      "creation": false
    },
    {
      "id": "edito",
      "cat": "redaction",
      "nom": "Édito",
      "u": 2,
      "detail": "Mot du maire, du président ou du dirigeant",
      "max": 6,
      "t": "#A9CCFF",
      "creation": false
    },
    {
      "id": "discours",
      "cat": "redaction",
      "nom": "Discours",
      "u": 2,
      "detail": "Environ 5 minutes de prise de parole",
      "max": 6,
      "t": "#A9CCFF",
      "creation": false
    },
    {
      "id": "relecture",
      "cat": "redaction",
      "nom": "Relecture et correction",
      "u": 1,
      "detail": "Jusqu’à 4 pages : orthographe, clarté, cohérence",
      "max": 12,
      "t": "#A9CCFF",
      "creation": false
    },
    {
      "id": "invitation",
      "cat": "petits",
      "nom": "Invitation ou carton",
      "u": 2,
      "detail": "Fichier prêt à imprimer et version à envoyer par mail",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "cartevisite",
      "cat": "petits",
      "nom": "Carte de visite",
      "u": 2,
      "detail": "Recto verso, déclinable par personne",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "voeux",
      "cat": "petits",
      "nom": "Carte de vœux",
      "u": 2,
      "detail": "Version papier et version numérique",
      "max": 3,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "menu",
      "cat": "petits",
      "nom": "Menu ou carte",
      "u": 2,
      "detail": "Menu de repas, carte de restaurant, programme d’une soirée",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "signature",
      "cat": "petits",
      "nom": "Signature de mail",
      "u": 2,
      "detail": "Signature à vos couleurs, avec la marche à suivre pour l’installer",
      "max": 3,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "couverture",
      "cat": "petits",
      "nom": "Couverture de dossier",
      "u": 2,
      "detail": "Page de garde d’un rapport, d’un dossier ou d’un devis",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "bon",
      "cat": "petits",
      "nom": "Bon d’achat ou carte cadeau",
      "u": 2,
      "detail": "Fichier prêt à imprimer",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "chevalet",
      "cat": "petits",
      "nom": "Chevalet, étiquette ou badge",
      "u": 2,
      "detail": "Série prête à imprimer à partir de votre liste",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "affiche",
      "cat": "affiches",
      "nom": "Affiche",
      "u": 4,
      "detail": "Création, fichier prêt à imprimer et version écran",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "gabarit",
      "cat": "affiches",
      "nom": "Déclinaison d’un visuel existant",
      "u": 1,
      "detail": "Un format de plus : réseaux, écran, A3, nouvelle date",
      "max": 20,
      "t": "#F5D199",
      "creation": false
    },
    {
      "id": "flyer",
      "cat": "affiches",
      "nom": "Flyer",
      "u": 3,
      "detail": "Recto verso, prêt à imprimer",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "depliant",
      "cat": "affiches",
      "nom": "Dépliant",
      "u": 6,
      "detail": "2 ou 3 volets, textes mis en forme",
      "max": 4,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "grandformat",
      "cat": "affiches",
      "nom": "Grand format",
      "u": 4,
      "detail": "Bâche, kakémono, panneau ou habillage de scène",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "plan",
      "cat": "affiches",
      "nom": "Plan ou carte illustrée",
      "u": 6,
      "detail": "Plan d’un site, d’un parcours ou d’un événement",
      "max": 3,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "objet",
      "cat": "affiches",
      "nom": "Marquage d’objet",
      "u": 2,
      "detail": "Sac, plaque, vitrine : fichier adapté au fabricant",
      "max": 6,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "identite",
      "cat": "affiches",
      "nom": "Identité d’un événement",
      "u": 8,
      "detail": "Nom mis en forme, couleurs, affiche et premiers formats",
      "max": 2,
      "t": "#F5D199",
      "creation": true
    },
    {
      "id": "bulletin",
      "cat": "edition",
      "nom": "Bulletin ou magazine, par page",
      "u": 2,
      "detail": "Mise en page, intégration des textes et des photos. Au-delà de 12 pages par numéro : devis",
      "max": 12,
      "t": "#A9CCFF",
      "creation": true
    },
    {
      "id": "doclong",
      "cat": "edition",
      "nom": "Brochure ou programme sur modèle existant, par page",
      "u": 1,
      "detail": "Brochure de saison, programme, rapport d’activité ou guide repris dans votre maquette",
      "max": 40,
      "t": "#A9CCFF",
      "creation": true
    },
    {
      "id": "diaporama",
      "cat": "edition",
      "nom": "Diaporama",
      "u": 3,
      "detail": "Jusqu’à 10 diapositives pour une réunion ou une cérémonie",
      "max": 6,
      "t": "#A9CCFF",
      "creation": true
    },
    {
      "id": "modeledoc",
      "cat": "edition",
      "nom": "Modèle de document",
      "u": 3,
      "detail": "Papier à en-tête, modèle de courrier ou de diaporama",
      "max": 4,
      "t": "#A9CCFF",
      "creation": true
    },
    {
      "id": "formulairepdf",
      "cat": "edition",
      "nom": "Formulaire à remplir",
      "u": 2,
      "detail": "Document à compléter à l’écran ou à la main",
      "max": 6,
      "t": "#A9CCFF",
      "creation": true
    },
    {
      "id": "photo",
      "cat": "photo",
      "nom": "Reportage photo",
      "u": 13,
      "detail": "Une demi-journée à moins de 40 km, 30 photos retouchées. À partir de la formule Régulier",
      "max": 3,
      "t": "#D7E8A4",
      "creation": true,
      "min": "regulier"
    },
    {
      "id": "retouche",
      "cat": "photo",
      "nom": "Retouche d’un lot de photos",
      "u": 1,
      "detail": "Jusqu’à 10 photos fournies par vous : cadrage, lumière, détourage",
      "max": 10,
      "t": "#D7E8A4",
      "creation": false
    },
    {
      "id": "montage",
      "cat": "photo",
      "nom": "Montage vidéo court",
      "u": 3,
      "detail": "Moins d’une minute, à partir de vos images, sous-titré",
      "max": 6,
      "t": "#D7E8A4",
      "creation": true
    },
    {
      "id": "animation",
      "cat": "photo",
      "nom": "Animation d’un visuel",
      "u": 2,
      "detail": "Affiche ou annonce animée pour les écrans et les réseaux",
      "max": 6,
      "t": "#D7E8A4",
      "creation": true
    },
    {
      "id": "impression",
      "cat": "fabrication",
      "nom": "Devis et suivi d’impression",
      "u": 1,
      "detail": "Demande de devis, envoi des fichiers, suivi jusqu’à la livraison",
      "max": 10,
      "t": "#E6E2D9",
      "creation": false
    },
    {
      "id": "prestataire",
      "cat": "fabrication",
      "nom": "Coordination d’un prestataire",
      "u": 1,
      "detail": "Traduction, distribution, signalétique : brief et suivi",
      "max": 10,
      "t": "#E6E2D9",
      "creation": false
    }
  ],
  "profils": [
    {
      "id": "petite",
      "nom": "Commune de moins de 2 000 habitants",
      "court": "Petite commune",
      "panier": {
        "post": 4,
        "actu": 3,
        "agenda": 3,
        "gabarit": 1
      }
    },
    {
      "id": "commune",
      "nom": "Commune de 2 000 à 8 000 habitants",
      "court": "Commune",
      "panier": {
        "post": 7,
        "actu": 4,
        "agenda": 4,
        "presse": 1,
        "news": 1,
        "affiche": 1
      }
    },
    {
      "id": "interco",
      "nom": "Intercommunalité ou commune de plus de 8 000 habitants",
      "court": "Intercommunalité",
      "panier": {
        "post": 12,
        "actu": 6,
        "agenda": 6,
        "presse": 2,
        "news": 2,
        "affiche": 1,
        "bulletin": 4
      }
    },
    {
      "id": "pme",
      "nom": "PME de 10 à 50 salariés",
      "court": "PME",
      "panier": {
        "post": 8,
        "actu": 2,
        "news": 1,
        "gabarit": 2,
        "affiche": 1
      }
    }
  ],
  "engagement_long": 6,
  "mise_en_place_regle": "Aucune mise en place facturée ; premier mois sans engagement, puis 6 mois minimum comptés depuis le premier mois, puis résiliable chaque mois avec un mois de préavis",
  "urgence_unites": 1,
  "report": "Les unités non utilisées sont reportées une fois, sur le mois suivant ; elles sont consommées en premier",
  "delais": {
    "courant": "publication, story, actualité, événement, mise à jour de page, communiqué, déclinaison d’un visuel",
    "creation": "5 jours ouvrés",
    "creation_liste": "affiche, flyer, dépliant, petits formats, lettre d’information, nouvelle page, dossier de presse, diaporama",
    "bulletin": "Rétroplanning fixé ensemble, éléments à fournir trois semaines avant parution",
    "photo": "Date convenue ensemble, au moins une semaine à l’avance",
    "courant_j": "1 à 2 jours ouvrés",
    "creation_soutenu": "3 jours ouvrés",
    "demarrage": "Opérationnel sous 24 h après l’accord"
  }
};
var OFFRE = {
    version: offreJson.version,
    uniteSup: offreJson.unite_sup,
    engagementMois: offreJson.engagement_mois,
    engagementLong: offreJson.engagement_long,
    urgenceUnites: offreJson.urgence_unites,
    delaiCreationJ: parseInt(offreJson.delais.creation, 10),
    delais: offreJson.delais,
    report: offreJson.report,
  };
var FORMULES = [
    ...offreJson.formules.map((e) => ({
      id: e.id,
      nom: e.nom,
      prix: e.prix,
      unites: e.unites,
      delai_j: e.delai_j,
      creation_j: e.creation_j,
      urgences_incluses: e.urgences_incluses,
      mise_en_place: e.mise_en_place,
      suivi: e.suivi,
      court: e.court,
    })),
    {
      id: `relais`,
      nom: offreJson.relais.nom,
      prix: offreJson.relais.prix_mois,
      unites: offreJson.relais.unites_mois,
      delai_j: 1,
      creation_j: offreJson.relais.creation_j,
      urgences_incluses: 1 / 0,
      mise_en_place: offreJson.relais.mise_en_place,
      suivi: `Point chaque semaine`,
      court: `pendant une absence`,
    },
  ];
var CATALOGUE = offreJson.catalogue;
var CATEGORIES = offreJson.categories;
var formule = (e) => {
    let t = FORMULES.find((t) => t.id === e);
    if (!t) throw Error(`Formule inconnue : ${e}`);
    return t;
  };
var prestation = (e) => CATALOGUE.find((t) => t.id === e);
var TYPES_PLANIFIES = [`bulletin`, `photo`];
var TYPES_CREATION = CATALOGUE.filter((e) => e.creation && !TYPES_PLANIFIES.includes(e.id)).map((e) => e.id);
var ABONNEMENTS = FORMULES.filter((e) => e.id !== `relais`);
var ORDRE_FORMULES = [`essentiel`, `regulier`, `soutenu`, `relais`];
