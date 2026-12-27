// Les mails que Fill envoie à ses clients pendant la vie de l'abonnement : bienvenue, étapes d'une demande, crédits,
// accès, avis, fin de contrat. Une seule source : les fonctions serveur les envoient, Hors-champ les montre tels quels.
// Le HTML des valeurs reçues est échappé par l'appelant. Chaque mail s'ouvre par « Bonjour Camille, » et se ferme par
// « À très vite, » (voir courriel.ts). Fill écrit « on ».
// « la commune de Lanvizec », « l’office de tourisme », « le syndicat » ; de(…) accorde l'article : « du syndicat », « d’Armor Bois »
export const structure = (nom) => {
  const n = String(nom ?? "").trim(), bas = n.charAt(0).toLowerCase() + n.slice(1);
  return /^(commune|ville|mairie|communauté|métropole|région|médiathèque|société|coopérative|fédération)(?=\s|$)/i.test(n) ? `la ${bas}` : /^(office|association|agglomération|école|établissement|entreprise)(?=\s|$)/i.test(n) ? `l’${bas}` : /^(syndicat|département|centre|conseil|service|musée|pays)(?=\s|$)/i.test(n) ? `le ${bas}` : n;
};
export const de = (nom) => { const s = structure(nom); return s.startsWith("le ") ? `du ${s.slice(3)}` : s === String(nom ?? "").trim() && /^[aeiouyéèêàâîôûh]/i.test(s) ? `d’${s}` : `de ${s}`; };
const u = (n) => `${n} unité${n > 1 ? "s" : ""}`;
export const AVIS = "https://g.page/r/CSC9Zbg7od6MEBI/review";
const FICHE = 'Le lien ne s’ouvre pas ? <a href="https://maps.google.com/?cid=10150727888008494368">La fiche est aussi sur Google Maps</a>, puis « Donner un avis ».';

export const mailBienvenue = ({ prenom, organisation, collectivite, transfert, site, relais = false }) => ({
  sujet: "Votre espace Fill est ouvert",
  titre: "Bienvenue", suite: prenom || organisation, bonjour: null,
  aperçu: "Votre espace Fill est ouvert : trois gestes pour bien démarrer.",
  texte: [
    "Merci de nous confier votre communication. Votre espace est ouvert, et on est contents de commencer avec vous.",
    relais ? "Votre relais est signé, il n’y a rien à régler ici. Vos unités arrivent le jour où il commence."
    : collectivite
      ? "On vous appelle sous 24 heures ouvrées pour caler le volume d’unités avec vous, puis on vous envoie le devis et le bon de commande. Vos unités arrivent dès réception du bon signé, à déposer dans votre espace."
      : "Vos unités arrivent dès le premier règlement, par carte ou par virement, depuis l’accueil de votre espace. On vous appelle aussi pour faire connaissance et caler le volume avec vous.",
    "Trois gestes pour bien démarrer :",
  ],
  etapes: [
    { titre: "Écrivez votre première demande", texte: (transfert ? "Dans votre espace, ou par mail à l’adresse ci-dessous. " : "Dans votre espace, en trois lignes. ") + (relais ? "Elle est gardée, et lancée le premier jour." : collectivite ? "Elle est gardée, et lancée dès votre bon de commande reçu." : "Elle est gardée, et lancée dès le premier règlement.") },
    { titre: "Envoyez votre logo et votre charte", texte: "En réponse à ce message. Vous ne les avez pas sous la main ? On les reprend depuis votre site." },
    { titre: "Dites-nous qui publie", texte: "Vous, avec des visuels et des textes prêts à poster. Ou Fill, si vous nous ouvrez vos comptes : droits limités, aucun mot de passe à communiquer. Vous choisissez quand vous voulez, vos demandes avancent sans attendre." },
  ],
  encart: transfert ? { titre: "Votre adresse pour les demandes", texte: `<a href="mailto:${transfert}" style="color:#F8F5F2;text-decoration:none">${transfert}</a>` } : null,
  bouton: { libelle: "Ouvrir mon espace", lien: `${site}/` },
  apres: [
    ...(transfert ? ["Écrivez ou transférez à cette adresse depuis votre boîte habituelle : votre mail devient une demande, comme si vous l’aviez déposée en ligne."] : []),
    "Pour vous connecter : votre adresse e-mail et le mot de passe choisi à l’inscription. Une question, même petite ? Répondez à ce message.",
  ],
});

export const mailCredit = ({ unites, organisation, paiement, motif, facture = false, lien }) => ({
  sujet: `${unites} unités créditées sur votre espace Fill`,
  titre: "Vos unités sont là", suite: `${unites} de plus`,
  texte: [paiement || facture ? "Merci, votre règlement est bien arrivé." : `${motif}.`, `Les ${unites} unités sont disponibles dès maintenant dans l’espace de ${organisation}. On attend vos idées.`, ...(facture ? ["La facture est jointe à ce message. Vous la retrouvez aussi dans votre espace, rubrique Compte."] : [])],
  bouton: { libelle: "Déposer une demande", lien },
});

export const mailAcces = ({ canal, note, lien }) => ({
  sujet: `Accès à redonner : ${canal}`,
  titre: "Un accès à redonner", suite: canal,
  texte: ["On n’arrive pas à entrer sur ce compte. Voici ce que l’on a noté :", `<i>${note}</i>`, "D’ici là, rien ne se perd : on vous remet les contenus de ce canal prêts à publier."],
  bouton: { libelle: "Redonner l’accès", lien }, apres: ["Ça coince ? Répondez à ce message, on le fait avec vous au téléphone."],
});

export const mailDeposee = ({ titre, unites, parution, attente = false, lien }) => ({
  titre: "C’est bien reçu", suite: titre,
  texte: [`Merci pour votre demande${parution ? `, à publier le ${parution}` : ""} : ${u(unites)}. ${attente ? "Elle est gardée, et lancée dès que vos premières unités arrivent. Vous recevez alors la date de livraison." : "On la regarde et on vous confirme la date de livraison."}`, "D’ici là, rien n’est engagé : vous pouvez encore l’annuler depuis votre espace."],
  bouton: { libelle: "Suivre la demande", lien },
});

export const mailReponse = ({ valide, titre, suite, lien }) => valide
  ? { titre: "C’est validé", suite: titre, texte: [`Merci pour votre retour. ${suite}`], bouton: { libelle: "Suivre la demande", lien } }
  : { titre: "C’est noté", suite: titre, texte: ["Merci pour vos remarques. On reprend la version et on vous en remet une nouvelle à relire."], bouton: { libelle: "Suivre la demande", lien } };

// les étapes d'une demande ; iss : « fichiers », « publication », « mixte » ou « pret » (le client publie lui-même)
export const mailEtape = ({ statut, titre, unites, livraison, iss, apres, lien, direct, jours }) => ({
  confirmee: { titre: "C’est confirmé", suite: titre, texte: [`Votre demande est dans le calendrier : ${u(unites)}${livraison ? `, livraison prévue le ${livraison}` : ""}.`, "On vous écrit dès qu’il y a quelque chose à relire."], bouton: { libelle: "Suivre la demande", lien }, apres },
  a_valider: { titre: "À vous de voir", suite: titre, texte: [direct ? "Votre version est prête, et elle s’ouvre sans vous connecter. « D’accord » si tout vous va, « À corriger » sinon : écrivez ce qui doit changer, comme cela vous vient." : "Votre version est prête dans votre espace. Validez-la, ou notez vos corrections au bon endroit."], bouton: { libelle: "Relire la version", lien: direct || lien },
    apres: ["Deux allers-retours sont compris.", ...(direct ? [`Un élu, un associé ou un collègue doit relire aussi ? Vous pouvez l’inviter depuis la même page, sans lui créer de compte. Votre lien est personnel et reste valable ${jours} jours.`] : [])] },
  attente_client: { titre: "Il nous manque un élément", suite: titre, texte: ["On avance sur votre demande, et il nous manque une chose pour continuer. Le détail est dans les échanges de la demande.", "On reprend dès votre réponse."], bouton: { libelle: "Répondre", lien } },
  accord_requis: { titre: "Votre accord, et c’est lancé", suite: titre, texte: ["Cette demande dépasse ce qui était prévu, en unités ou au regard du plafond du contributeur. On préfère vous demander avant de commencer."], bouton: { libelle: "Donner mon accord", lien } },
  livree: iss === "pret"
    ? { titre: "À vous de publier", suite: titre, texte: ["Merci pour vos retours en chemin. Visuels aux bons formats et textes à copier : tout est dans la demande, prêt à publier.", "Vous préférez qu’on s’en charge la prochaine fois ? Ouvrez-nous vos comptes depuis votre espace, rubrique Compte, sans communiquer de mot de passe."], bouton: { libelle: "Récupérer mes contenus", lien } }
    : iss === "fichiers"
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
  apres: ["Quelque chose à améliorer ? Répondez à ce message : on le lit, et on en tient compte.", "Fill est un service de Studio ES : l’avis se dépose sur la fiche Google du studio.", FICHE],
});
export const mailAvisStudio = ({ projet }) => ({
  sujet: "Votre avis sur Studio ES ?",
  titre: "Comment c’était ?", suite: projet,
  texte: ["Merci encore pour ce projet mené ensemble. J’aimerais savoir comment vous l’avez vécu.", "Quelques lignes sur Google aident beaucoup un studio indépendant : c’est souvent là que l’on me découvre. Deux minutes suffisent."],
  bouton: { libelle: "Laisser un avis", lien: AVIS }, apres: ["Un point à revoir ? Répondez-moi ici, je m’en occupe.", FICHE],
});
const demanderAvis = (avis) => avis ? [`Un mot sur ces semaines ensemble ? <a href="${AVIS}">Un avis sur Google</a> aide d’autres structures à nous trouver.`] : [];
export const mailFinRelais = ({ structure, date_fin, nb_semaines, nb_livrables, nb_demandes, lien_dossier, jusqu_au, avis }) => ({
  sujet: "Fin du relais : votre dossier de passation est prêt",
  titre: "On vous rend la main", suite: `le ${date_fin}`,
  texte: [`Merci de nous avoir confié la communication de ${structure} pendant cette absence. Elle a suivi son cours, et tout est prêt pour la personne qui arrive ou qui revient.`],
  lignes: [["Durée", `${nb_semaines} semaines`], ["Remis", `${nb_livrables} livrables`], ["Traité", `${nb_demandes} demandes`]],
  bouton: { libelle: "Ouvrir le dossier", lien: lien_dossier },
  apres: ["Dans le dossier : tout ce qui a été fait, les fichiers livrés, les dates qui restent à annoncer, vos accès et vos habitudes. Le lien se transmet tel quel à la personne qui arrive.",
    `Il reste en ligne jusqu’au ${jusqu_au}, comme votre espace. Tout s’efface ensuite, sauf les factures : enregistrez d’ici là ce que vous voulez garder.`,
    "Si la reprise demande un peu de temps, la formule Essentiel peut prendre le relais quelques mois : 15 unités par mois. Dites-le-nous en réponse.", ...demanderAvis(avis)],
});
export const mailRestitution = ({ structure, date_fin, duree, nb_livrables, nb_publications, nb_creations, lien_dossier, jusqu_au, avis }) => ({
  sujet: "Fin d’abonnement : votre dossier de restitution est prêt",
  titre: "Tout vous revient", suite: `merci pour ces ${duree}`,
  texte: [`Votre abonnement se termine le ${date_fin}. Merci pour le chemin fait ensemble : tout ce qui a été produit pour ${structure} est à vous.`],
  lignes: [["Livrables", nb_livrables], ["Publications", nb_publications], ["Créations", nb_creations]],
  bouton: { libelle: "Télécharger le dossier", lien: lien_dossier },
  apres: ["Dans le dossier : les fichiers sources classés par support, les gabarits à vos couleurs, le récapitulatif des parutions et la liste des accès à retirer.",
    `Votre espace reste ouvert jusqu’au ${jusqu_au}. Tout s’efface ensuite, sauf les factures.`,
    'Un congé, un arrêt, un poste vacant un jour ? <a href="https://fill.studioes.fr/relais/">Fill Relais</a> prend la suite à partir de deux semaines, sans abonnement.', ...demanderAvis(avis)],
});
export const mailRelanceRelais = ({ structure, date_fin, jusqu_au, lien_stop }) => ({
  sujet: "Trois mois après le relais",
  titre: "Comment va la reprise ?", suite: "trois mois après",
  texte: [`Le relais auprès de ${structure} s’est terminé le ${date_fin}. On pense à vous : la communication a-t-elle retrouvé son rythme ?`, "Si tout roule, tant mieux, il n’y a rien à faire. Un fichier introuvable, un accès à retirer ? Répondez à ce message, on s’en occupe.", `Votre espace et votre dossier de passation restent en ligne jusqu’au ${jusqu_au}, puis tout s’efface, sauf les factures. Enregistrez avant ce que vous voulez garder.`],
  lignes: [["Un mois chargé", "Essentiel, 490 € par mois"], ["Une absence", "Relais, 690 € par semaine"]],
  bouton: { libelle: "Comparer les formules", lien: "https://fill.studioes.fr/formules/" },
  apres: ["Prévenu tôt, on prépare les accès et le calendrier avant le départ."],
  pied: `Ce message fait suite au relais assuré par Fill. Il n’y en aura pas d’autre à ce sujet. <a href="${lien_stop}" style="color:#5F5953">Ne plus recevoir de messages de Fill</a>`,
});

// ---------- Studio ES : un site déjà prêt vient d'être réglé (fonction mise-en-ligne) ----------
export const mailSitePaye = (x) => ({
  titre: "C’est parti", suite: x.prenom ? `merci, ${x.prenom}` : "merci", bonjour: x.prenom,
  texte: [`Merci pour votre confiance. Votre ${x.fois === 1 ? "paiement" : "premier paiement"} de ${x.premier} est bien arrivé pour le site de ${x.nom}.`,
    x.page ? "Rien n’est encore publié. Dites-moi sur votre page ce qui doit changer : textes, photos, horaires, nom de domaine. Quatre questions, posées une seule fois, et vos fichiers se déposent au même endroit."
      : "Rien n’est encore publié. Je vous écris sous 24 heures pour recueillir vos ajustements (textes, photos, horaires, couleurs) et réserver votre nom de domaine."],
  etapes: [{ titre: "Vos ajustements", texte: "Deux séries comprises, à partir du site que vous connaissez." }, { titre: "Votre accord", texte: "Le site n’est mis en ligne qu’une fois validé par vous." }, { titre: "La mise en ligne", texte: "À votre adresse, sous dix jours." }],
  bouton: x.page ? { libelle: "Donner mes ajustements", lien: x.page } : { libelle: "Revoir mon site", lien: x.lien },
  apres: [...(x.page ? [`Votre site reste visible <a href="${x.lien}">à son adresse privée</a> jusqu’à sa mise en ligne.`] : []), x.fois === 1
    ? `Ce paiement comprend le site et le premier mois de suivi (hébergement, nom de domaine, sauvegardes). Le suivi continue ensuite à ${x.suivi} par mois, résiliable à tout moment avec un mois de préavis.`
    : `Les ${x.fois - 1} mensualités suivantes, de ${x.reste} dont ${x.suivi} de suivi, sont réglées automatiquement par carte${x.derniere ? `, jusqu’au ${x.derniere}` : ""}. Ensuite, seul le suivi continue, ${x.suivi} par mois, résiliable à tout moment avec un mois de préavis.`,
    "Une facture vous est envoyée à chaque prélèvement."],
});

// ---------- accès d'un collègue à l'espace (fonction inviter) ----------
export const mailInvite = ({ invitant, organisation, role, plafond, rouvert, lien }) => ({
  sujet: rouvert ? `Votre accès à l’espace Fill ${de(organisation)} est rouvert` : `${invitant} vous ouvre l’espace Fill ${de(organisation)}`,
  titre: rouvert ? "Vous revoilà" : "Vous êtes de l’équipe", suite: organisation,
  aperçu: rouvert ? "Choisissez un mot de passe, et votre accès est de nouveau ouvert." : "Choisissez votre mot de passe : votre accès est prêt.",
  texte: [rouvert
    ? `${invitant} a rouvert votre accès à l’espace où se préparent les supports de communication ${de(organisation)}. Il ne vous reste qu’à choisir un mot de passe.`
    : `${invitant} vous donne accès à l’espace où se préparent les supports de communication ${de(organisation)} : affiches, publications, actualités du site. Il ne vous reste qu’à choisir un mot de passe.`],
  lignes: role === "contributeur"
    ? [["Vous pouvez", "demander, commenter, relire"], ["Chaque mois", plafond ? `jusqu’à ${u(plafond)}` : "sur accord du référent"]]
    : [["Vous pouvez", "suivre les demandes et voir les supports"]],
  bouton: { libelle: "Choisir mon mot de passe", lien },
  apres: ["Ce lien est personnel et ne sert qu’une fois. S’il a expiré, demandez-en un autre depuis « Mot de passe oublié » sur la page de connexion.", "Vous n’attendiez pas ce message ? Ignorez-le : sans mot de passe, aucun accès n’est ouvert."],
});

// ---------- inscription et mot de passe (fonction acces) ----------
export const mailConfirmer = ({ structure, lien }) => ({
  sujet: "Confirmez votre adresse pour ouvrir votre espace Fill",
  titre: "Plus qu’un geste", suite: "votre espace vous attend",
  aperçu: "Confirmez votre adresse et votre espace s’ouvre.",
  texte: [`L’espace ${de(structure)} est prêt. Confirmez votre adresse : il s’ouvre aussitôt, avec les informations que vous avez données.`],
  bouton: { libelle: "Confirmer mon adresse", lien },
  apres: ["Ce lien est personnel et ne sert qu’une fois. S’il a expiré, inscrivez-vous de nouveau avec la même adresse : un autre lien part tout de suite.", "Vous n’avez rien demandé ? Ignorez ce message, aucun espace n’est ouvert."],
});
export const mailLien = ({ lien }) => ({
  sujet: "Votre lien pour entrer dans l’espace Fill",
  titre: "Votre lien", suite: "pour entrer",
  aperçu: "Un geste, et vous êtes dans votre espace.",
  texte: ["Touchez le bouton : votre espace s’ouvre, sans mot de passe à retrouver."],
  bouton: { libelle: "Entrer dans mon espace", lien },
  apres: ["Ce lien est personnel, il sert une fois et reste valable une heure. Votre mot de passe ne change pas.", "Vous n’avez rien demandé ? Ignorez ce message, et ne transmettez ce lien à personne."],
});
export const mailMotDePasse = ({ lien }) => ({
  sujet: "Choisissez un nouveau mot de passe",
  titre: "Un nouveau", suite: "mot de passe",
  aperçu: "Le lien pour choisir un nouveau mot de passe.",
  texte: ["Ça arrive à tout le monde. Choisissez un nouveau mot de passe, et vous retrouvez votre espace là où vous l’avez laissé."],
  bouton: { libelle: "Choisir mon mot de passe", lien },
  apres: ["Ce lien est personnel et ne sert qu’une fois. S’il a expiré, demandez-en un autre depuis « Mot de passe oublié » sur la page de connexion.", "Vous n’avez rien demandé ? Ignorez ce message : votre mot de passe actuel reste le bon."],
});

// ---------- lancement, aux adresses professionnelles (fonction parcours, vagues) ----------
const SITE_FILL = "https://fill.studioes.fr", IMG = `${SITE_FILL}/assets/mail`;
export const mailLancement = () => ({
  sujet: "Votre com déborde ? Fill prend le relais", bonjour: "",
  image: { src: `${IMG}/pieces-hiver.jpg`, alt: "Trois supports réalisés pour une commune fictive : les vœux, la Nuit de la lecture et la collecte des sapins", lien: `${SITE_FILL}/` },
  titre: "Votre com déborde ?", suite: "Fill prend le relais",
  aperçu: "Réseaux, site, lettre d’information, affiches : la communication courante de votre structure, à prix fixe.",
  texte: ["Fill tient la communication courante des communes, des collectivités et des PME. Pas de service communication, une personne qui manque de temps, une absence : les supports sortent quand même, à la date prévue.",
    "Vous envoyez l’information une fois. On la met en forme pour chaque canal, vous relisez, et rien ne paraît sans votre accord."],
  bouton: { libelle: "Estimer mon besoin", lien: `${SITE_FILL}/diagnostic/` },
  apres: ["Quelques questions, une formule recommandée. Deux minutes."],
  feuilles: [
    { ton: "doux", titre: "Une demande,", suite: "quatre étapes", etapes: [
      { titre: "Vous demandez", texte: "Quelques lignes et une photo. Confirmation sous 24 h ouvrées, avec le nombre d’unités et la date." },
      { titre: "On prépare", texte: "Un ou deux jours ouvrés pour une demande courante, trois à cinq pour une création." },
      { titre: "Vous relisez", texte: "En ligne ou par mail. Deux allers-retours sont compris." },
      { titre: "C’est publié", texte: "Sur vos comptes, à l’heure prévue. Les fichiers sources vous restent." } ] },
    { ton: "sombre", titre: "Trois formules,", suite: "un prix fixe", prix: true,
      lignes: [["Essentiel, 15 unités par mois", "490 €"], ["Régulier, 35 unités par mois", "990 €"], ["Soutenu, 75 unités par mois", "1 890 €"], ["Relais, pendant une absence, par semaine", "690 €"]],
      bouton: { libelle: "Voir les formules", lien: `${SITE_FILL}/formules/` },
      apres: ["Une publication vaut 1 unité, une affiche 4. Premier mois sans engagement. TVA non applicable, franchise en base. Facturation par Chorus Pro pour le secteur public."] },
  ],
  pied: 'Vous recevez ce message à votre adresse professionnelle, au titre de la communication de votre structure. <a href="{{ unsubscribe }}" style="color:#5F5953">Ne plus recevoir de messages de Fill</a>',
});

// ---------- lettre du trimestre, aux clients (modèle : outils/mail/modeles.mjs) ----------
export const mailLettre = () => ({
  sujet: "Votre premier trimestre 2027", bonjour: "",
  image: { src: `${IMG}/pieces-rentree.jpg`, alt: "Trois supports réalisés pour une commune fictive : le recensement, la lettre de janvier et les horaires des fêtes", lien: `${SITE_FILL}/espace/` },
  titre: "Le premier trimestre", suite: "se prépare maintenant",
  aperçu: "Trois rendez-vous à préparer, une règle sur les photos, une nouveauté de votre espace.",
  texte: ["Trois rendez-vous à préparer, une règle utile pour vos photos et une nouveauté de votre espace. Deux minutes de lecture."],
  etapes: [
    { titre: "Janvier : les vœux", texte: "Carte, publication, discours. Envoyez la date et les grandes lignes, on s’occupe du reste." },
    { titre: "Février : le budget", texte: "Il se vote au plus tard le 15 avril. Une page ou une infographie le rend lisible pour les habitants." },
    { titre: "Mars : le printemps", texte: "Animations, recrutements saisonniers, bulletin : trois sujets à lancer avant avril." },
  ],
  bouton: { libelle: "Faire une demande", lien: `${SITE_FILL}/espace/` },
  feuilles: [
    { ton: "doux", titre: "Une photo,", suite: "faut-il un accord ?", texte: ["Pour publier la photo d’une personne reconnaissable, il faut son accord, de préférence écrit. Pour un mineur, celui de ses parents.", "Une foule dans un lieu public, sans personne isolée, n’en demande pas. Dans le doute, on choisit une autre photo ou on recadre."] },
    { ton: "sombre", titre: "Un mois chargé ?", suite: "des unités à la demande", texte: ["Commandez 5, 10 ou 20 unités depuis la page Unités de votre espace. Elles sont créditées sur le mois en cours, et celles qui restent passent une fois au mois suivant."], prix: true, lignes: [["L’unité", "39 €"], ["Une affiche, soit 4 unités", "156 €"]], bouton: { libelle: "Commander des unités", lien: `${SITE_FILL}/espace/` } },
  ],
  pied: 'Vous recevez cette lettre parce que votre structure est cliente de Fill. <a href="{{ unsubscribe }}" style="color:#5F5953">Ne plus la recevoir</a>',
});
