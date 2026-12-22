// Les mails que Fill envoie à ses clients pendant la vie de l'abonnement : bienvenue, étapes d'une demande, crédits,
// accès, avis, fin de contrat. Une seule source : les fonctions serveur les envoient, Hors-champ les montre tels quels.
// Le HTML des valeurs reçues est échappé par l'appelant. Chaque mail s'ouvre par « Bonjour Camille, » et se ferme par
// « À très vite, » (voir courriel.ts). Fill écrit « on ».
const u = (n) => `${n} unité${n > 1 ? "s" : ""}`;
export const AVIS = "https://g.page/r/CSC9Zbg7od6MEBI/review";
const FICHE = 'Le lien ne s’ouvre pas ? <a href="https://maps.google.com/?cid=10150727888008494368">La fiche est aussi sur Google Maps</a>, puis « Donner un avis ».';

export const mailBienvenue = ({ prenom, organisation, collectivite, transfert, site }) => ({
  sujet: "Votre espace Fill est ouvert",
  titre: "Bienvenue", suite: prenom || organisation, bonjour: null,
  aperçu: "Votre espace Fill est ouvert : trois gestes pour bien démarrer.",
  texte: [
    "Merci de nous confier votre communication. Votre espace est ouvert, et on est contents de commencer avec vous.",
    collectivite
      ? "On vous appelle sous 24 heures ouvrées pour caler le volume d’unités avec vous, puis on vous envoie le devis et le bon de commande. Vos unités arrivent dès réception du bon signé, à déposer dans votre espace."
      : "Vos unités arrivent dès le premier règlement, à faire en ligne depuis l’accueil de votre espace. On vous appelle aussi pour faire connaissance et caler le volume avec vous.",
    "Trois gestes pour bien démarrer :",
  ],
  etapes: [
    { titre: "Donnez l’accès à vos canaux", texte: "Site, réseaux sociaux, lettre d’information : menu Comptes de votre espace. Vous invitez Fill avec des droits limités, sans communiquer de mot de passe, et vous les retirez quand vous voulez." },
    { titre: "Envoyez votre logo et votre charte", texte: "En réponse à ce message. Vous ne les avez pas sous la main ? On les reprend depuis votre site." },
    { titre: "Déposez votre première demande", texte: transfert ? "Au choix : le formulaire de votre espace, ou un mail à l’adresse ci-dessous." : "Depuis votre espace, en quelques minutes." },
  ],
  encart: transfert ? { titre: "Votre adresse pour les demandes", texte: `<a href="mailto:${transfert}" style="color:#F8F5F2;text-decoration:none">${transfert}</a>` } : null,
  bouton: { libelle: "Ouvrir mon espace", lien: `${site}/` },
  apres: [
    ...(transfert ? ["Écrivez ou transférez à cette adresse depuis votre boîte habituelle : votre mail devient une demande, comme si vous l’aviez déposée en ligne."] : []),
    "Pour vous connecter : votre adresse e-mail et le mot de passe choisi à l’inscription. Une question, même petite ? Répondez à ce message.",
  ],
});

export const mailCredit = ({ unites, organisation, paiement, motif, lien }) => ({
  sujet: `${unites} unités créditées sur votre espace Fill`,
  titre: "Vos unités sont là", suite: `${unites} de plus`,
  texte: [paiement ? "Merci, votre paiement est bien arrivé." : `${motif}.`, `Les ${unites} unités sont disponibles dès maintenant dans l’espace de ${organisation}. On attend vos idées.`],
  bouton: { libelle: "Déposer une demande", lien },
});

export const mailAcces = ({ canal, note, lien }) => ({
  sujet: `Accès à redonner : ${canal}`,
  titre: "Un accès à redonner", suite: canal,
  texte: ["On n’arrive pas à entrer sur ce compte. Voici ce que l’on a noté :", `<i>${note}</i>`, "D’ici là, rien ne se perd : on vous remet les contenus de ce canal prêts à publier."],
  bouton: { libelle: "Redonner l’accès", lien }, apres: ["Ça coince ? Répondez à ce message, on le fait avec vous au téléphone."],
});

export const mailDeposee = ({ titre, unites, parution, lien }) => ({
  titre: "C’est bien reçu", suite: titre,
  texte: [`Merci pour votre demande${parution ? `, à publier le ${parution}` : ""} : ${u(unites)}. On la regarde et on vous confirme la date de livraison.`, "D’ici là, rien n’est engagé : vous pouvez encore l’annuler depuis votre espace."],
  bouton: { libelle: "Suivre la demande", lien },
});

export const mailReponse = ({ valide, titre, suite, lien }) => valide
  ? { titre: "C’est validé", suite: titre, texte: [`Merci pour votre retour. ${suite}`], bouton: { libelle: "Suivre la demande", lien } }
  : { titre: "C’est noté", suite: titre, texte: ["Merci pour vos remarques. On reprend la version et on vous en remet une nouvelle à relire."], bouton: { libelle: "Suivre la demande", lien } };

// les étapes d'une demande ; iss : « fichiers », « publication » ou « mixte »
export const mailEtape = ({ statut, titre, unites, livraison, iss, apres, lien, direct, jours }) => ({
  confirmee: { titre: "C’est confirmé", suite: titre, texte: [`Votre demande est dans le calendrier : ${u(unites)}${livraison ? `, livraison prévue le ${livraison}` : ""}.`, "On vous écrit dès qu’il y a quelque chose à relire."], bouton: { libelle: "Suivre la demande", lien }, apres },
  a_valider: { titre: "À vous de voir", suite: titre, texte: [direct ? "Votre version est prête, et elle s’ouvre sans vous connecter. « D’accord » si tout vous va, « À corriger » sinon : écrivez ce qui doit changer, comme cela vous vient." : "Votre version est prête dans votre espace. Validez-la, ou notez vos corrections au bon endroit."], bouton: { libelle: "Relire la version", lien: direct || lien },
    apres: ["Deux allers-retours sont compris.", ...(direct ? [`Un élu, un associé ou un collègue doit relire aussi ? Vous pouvez l’inviter depuis la même page, sans lui créer de compte. Votre lien est personnel et reste valable ${jours} jours.`] : [])] },
  attente_client: { titre: "Il nous manque un élément", suite: titre, texte: ["On avance sur votre demande, et il nous manque une chose pour continuer. Le détail est dans les échanges de la demande.", "On reprend dès votre réponse."], bouton: { libelle: "Répondre", lien } },
  accord_requis: { titre: "Votre accord, et c’est lancé", suite: titre, texte: ["Cette demande dépasse ce qui était prévu, en unités ou au regard du plafond du contributeur. On préfère vous demander avant de commencer."], bouton: { libelle: "Donner mon accord", lien } },
  livree: iss === "fichiers"
    ? { titre: "Vos fichiers sont prêts", suite: titre, texte: ["Merci pour vos retours en chemin. Les fichiers finaux sont dans la demande, prêts à imprimer ou à diffuser."], bouton: { libelle: "Récupérer les fichiers", lien }, apres: ["Il vous manque un format ? Répondez à ce message."] }
    : { titre: "C’est en ligne", suite: titre, texte: [iss === "mixte" ? "Votre publication est sur vos comptes, et les fichiers des supports imprimés sont à télécharger dans la demande." : "Votre publication est sur vos comptes. Vous pouvez la partager à votre tour.", "Les liens et les fichiers restent rangés dans la demande."], bouton: { libelle: "Voir la demande", lien } },
  annulee: { titre: "C’est annulé", suite: titre, texte: ["Votre demande est annulée et les unités réservées sont revenues sur votre compte. Le motif est dans les échanges de la demande."], bouton: { libelle: "Voir la demande", lien } },
})[statut] ?? null;

export const mailMessage = ({ titre, texte, lien }) => ({ titre: "Un message pour vous", suite: titre, texte: [`<i>${texte}</i>`], bouton: { libelle: "Répondre dans l’espace", lien } });

// ---------- avis et fin de contrat (fonction parcours) ----------
export const mailAvisFill = ({ livrable }) => ({
  sujet: "Deux minutes pour un avis sur Fill ?",
  titre: "Comment ça se passe ?", suite: "deux minutes pour le dire",
  texte: [`« ${livrable} » vient de partir. Merci pour votre confiance depuis le début.`, "On aimerait savoir comment vous vivez le service. Quelques lignes sur Google aident d’autres communes et entreprises à nous trouver, et un avis court compte autant qu’un long."],
  bouton: { libelle: "Laisser un avis", lien: AVIS },
  apres: ["Quelque chose à améliorer ? Répondez à ce message : il arrive directement chez Ewen.", "Fill est un service de Studio ES : l’avis se dépose sur la fiche Google du studio.", FICHE],
});
export const mailAvisStudio = ({ projet }) => ({
  sujet: "Votre avis sur Studio ES ?",
  titre: "Comment c’était ?", suite: projet,
  texte: ["Merci encore pour ce projet mené ensemble. J’aimerais savoir comment vous l’avez vécu.", "Quelques lignes sur Google aident beaucoup un studio indépendant : c’est souvent là que l’on me découvre. Deux minutes suffisent."],
  bouton: { libelle: "Laisser un avis", lien: AVIS }, apres: ["Un point à revoir ? Répondez-moi ici, je m’en occupe.", FICHE],
});
const demanderAvis = (avis) => avis ? [`Un mot sur ces semaines ensemble ? <a href="${AVIS}">Un avis sur Google</a> aide d’autres structures à nous trouver.`] : [];
export const mailFinRelais = ({ structure, date_fin, nb_semaines, nb_livrables, nb_demandes, lien_dossier, avis }) => ({
  sujet: "Fin du relais : votre dossier de passation est prêt",
  titre: "On vous rend la main", suite: `le ${date_fin}`,
  texte: [`Merci de nous avoir confié la communication de ${structure} pendant cette absence. Elle a suivi son cours, et tout est prêt pour la personne qui arrive ou qui revient.`],
  lignes: [["Durée", `${nb_semaines} semaines`], ["Remis", `${nb_livrables} livrables`], ["Traité", `${nb_demandes} demandes`]],
  bouton: { libelle: "Ouvrir le dossier", lien: lien_dossier },
  apres: ["Dans le dossier : les demandes en cours, le calendrier des semaines à venir, les fichiers sources et les gabarits, la liste des accès à retirer et la fiche de fonctionnement à jour.",
    "Si la reprise demande un peu de temps, la formule Essentiel peut prendre le relais quelques mois : 15 unités par mois. Dites-le-nous en réponse.", ...demanderAvis(avis)],
});
export const mailRestitution = ({ structure, date_fin, duree, nb_livrables, nb_publications, nb_creations, lien_dossier, avis }) => ({
  sujet: "Fin d’abonnement : votre dossier de restitution est prêt",
  titre: "Tout vous revient", suite: `merci pour ces ${duree}`,
  texte: [`Votre abonnement se termine le ${date_fin}. Merci pour le chemin fait ensemble : tout ce qui a été produit pour ${structure} est à vous.`],
  lignes: [["Livrables", nb_livrables], ["Publications", nb_publications], ["Créations", nb_creations]],
  bouton: { libelle: "Télécharger le dossier", lien: lien_dossier },
  apres: ["Dans le dossier : les fichiers sources classés par support, les gabarits à vos couleurs, le récapitulatif des parutions et la liste des accès à retirer. On ne garde rien au-delà du contrat.",
    'Un congé, un arrêt, un poste vacant un jour ? <a href="https://fill.studioes.fr/relais/">Fill Relais</a> prend la suite à partir de deux semaines, sans abonnement.', ...demanderAvis(avis)],
});
export const mailRelanceRelais = ({ structure, date_fin, lien_stop }) => ({
  sujet: "Trois mois après le relais",
  titre: "Comment va la reprise ?", suite: "trois mois après",
  texte: [`Le relais auprès de ${structure} s’est terminé le ${date_fin}. On pense à vous : la communication a-t-elle retrouvé son rythme ?`, "Si tout roule, tant mieux, il n’y a rien à faire. Un fichier introuvable, un accès à retirer ? Répondez à ce message, on s’en occupe."],
  lignes: [["Un mois chargé", "Essentiel, 490 € par mois"], ["Une absence", "Relais, 690 € par semaine"]],
  bouton: { libelle: "Comparer les formules", lien: "https://fill.studioes.fr/formules/" },
  apres: ["Prévenu tôt, on prépare les accès et le calendrier avant le départ."],
  pied: `Ce message fait suite au relais assuré par Fill. Il n’y en aura pas d’autre à ce sujet. <a href="${lien_stop}" style="color:#5F5953">Ne plus recevoir de messages de Fill</a>`,
});

// ---------- Studio ES : un site déjà prêt vient d'être réglé (fonction mise-en-ligne) ----------
export const mailSitePaye = (x) => ({
  titre: "C’est parti", suite: x.prenom ? `merci, ${x.prenom}` : "merci", bonjour: x.prenom,
  texte: [`Merci pour votre confiance. Votre ${x.fois === 1 ? "paiement" : "premier paiement"} de ${x.premier} est bien arrivé pour le site de ${x.nom}.`,
    "Rien n’est encore publié. Je vous écris sous 24 heures pour recueillir vos ajustements (textes, photos, horaires, couleurs) et réserver votre nom de domaine. Si vous avez déjà des idées, envoyez-les-moi en réponse à ce message."],
  etapes: [{ titre: "Vos ajustements", texte: "Autant de remarques que nécessaire, sur la version que vous connaissez." }, { titre: "Votre accord", texte: "Le site n’est mis en ligne qu’une fois validé par vous." }, { titre: "La mise en ligne", texte: "À votre adresse, sous dix jours." }],
  bouton: { libelle: "Revoir mon site", lien: x.lien },
  apres: [x.fois === 1
    ? `Ce paiement comprend le site et le premier mois de suivi (hébergement, nom de domaine, sauvegardes). Le suivi continue ensuite à ${x.suivi} par mois, résiliable à tout moment avec un mois de préavis.`
    : `Les ${x.fois - 1} mensualités suivantes, de ${x.reste} dont ${x.suivi} de suivi, sont réglées automatiquement par carte${x.derniere ? `, jusqu’au ${x.derniere}` : ""}. Ensuite, seul le suivi continue, ${x.suivi} par mois, résiliable à tout moment avec un mois de préavis.`,
    "Un reçu vous est envoyé à chaque prélèvement."],
});
