// Module regles/remise.
// Fichier de l'Espace Fill reconstitué depuis le bundle en ligne ; concaténé dans l'ordre de src/ordre.txt.

var TYPES_PUBLIES = [`post`, `story`, `videoligne`, `actu`, `agenda`, `majpage`, `page`, `formulaire`, `bandeau`, `news`, `newsint`, `presse`, `invitpresse`, `annonce`];
var TYPES_SANS_LIVRABLE = [`point`, `moder`, `impression`, `prestataire`];
var estPublie = (e) => TYPES_PUBLIES.includes(e);
// acces : les comptes ouverts à Fill. Aucun pour ce qui est à publier ? Le client reçoit ses contenus prêts, et publie.
var CANAUX_PUBLIES = { story: [`facebook`, `instagram`, `linkedin`], videoligne: [`facebook`, `instagram`, `linkedin`], majpage: [`site`], formulaire: [`site`], bandeau: [`site`] };
var parFill = (e, t) => {
    let n = CANAUX_PAR_PRESTATION[e] ?? CANAUX_PUBLIES[e];
    return !t || !n || n.some((e) => [`donne`, `verifie`].includes(accesCanal(t, e).statut));
  };
var modeRemise = (e, r) => {
    let l = e.filter((e) => TYPES_PUBLIES.includes(e.prestation));
    if (l.length && !l.some((e) => parFill(e.prestation, r))) return `pret`;
    let t = e.some((e) => TYPES_PUBLIES.includes(e.prestation)),
      n = e.some((e) => !TYPES_PUBLIES.includes(e.prestation) && !TYPES_SANS_LIVRABLE.includes(e.prestation));
    return t && n ? `mixte` : t ? `publication` : `fichiers`;
  };
var LIBELLES_REMISE = {
    pret: {
      etape: `Prête à publier`,
      action: `Terminer : il publie lui-même`,
      fait: `Contenus remis, prêts à publier`,
      apres: `Vos visuels et vos textes sont dans la demande, prêts à publier`,
    },
    publication: {
      etape: `Publiée`,
      action: `Marquer comme publiée`,
      fait: `Publiée sur vos comptes`,
      apres: `Fill la publie sur vos comptes à la date prévue`,
    },
    fichiers: {
      etape: `Livrée`,
      action: `Remettre les fichiers finaux`,
      fait: `Fichiers finaux remis`,
      apres: `Fill vous remet les fichiers finaux, prêts à imprimer ou à diffuser`,
    },
    mixte: {
      etape: `Publiée`,
      action: `Publier et remettre les fichiers`,
      fait: `Publiée, fichiers remis`,
      apres: `Fill publie sur vos comptes à la date prévue et vous remet les fichiers des supports imprimés`,
    },
  };
