export const EQUIPE = ["admin", "producteur"];
export const T = {
  confirmer: { de: ["deposee"], vers: "confirmee", roles: ["admin"] },
  demander_accord: { de: ["deposee"], vers: "accord_requis", roles: ["admin"] },
  donner_accord: { de: ["accord_requis"], vers: "confirmee", roles: ["referent"] },
  refuser: { de: ["accord_requis"], vers: "annulee", roles: ["referent"] },
  demarrer: { de: ["confirmee"], vers: "production", roles: EQUIPE },
  livrer_version: { de: ["production", "correction", "confirmee"], vers: "a_valider", roles: EQUIPE },
  valider: { de: ["a_valider"], vers: "validee", roles: ["referent"] },
  demander_correction: { de: ["a_valider"], vers: "correction", roles: ["referent", "contributeur"] },
  livrer: { de: ["validee"], vers: "livree", roles: EQUIPE },
  suspendre: { de: ["confirmee", "production", "correction"], vers: "attente_client", roles: EQUIPE },
  reprendre: { de: ["attente_client"], vers: "production", roles: [...EQUIPE, "referent", "contributeur"] },
  annuler: { de: ["deposee", "accord_requis", "confirmee", "attente_client"], vers: "annulee", roles: ["admin", "referent", "contributeur"] }
};
export const PUBLIEES = ["post", "story", "videoligne", "actu", "agenda", "majpage", "page", "formulaire", "bandeau", "news", "newsint", "presse", "invitpresse", "annonce", "video"];
export const SANS_LIVRABLE = ["point", "moder", "impression", "prestataire"];
// Fill publie seulement sur les comptes ouverts ; sinon le client reçoit ses contenus prêts à publier
const RESEAUX = ["facebook", "instagram", "linkedin"], SITE_ = ["site"];
const CANAUX = { post: RESEAUX, story: RESEAUX, videoligne: RESEAUX, video: RESEAUX, actu: SITE_, agenda: SITE_, majpage: SITE_, page: SITE_, formulaire: SITE_, bandeau: SITE_, news: ["newsletter"] };
export const parFill = (prestation, acces) => !acces || !CANAUX[prestation] || CANAUX[prestation].some((c) => acces.some((a) => a.canal === c && (a.statut === "donne" || a.statut === "verifie")));
export const issue = (lignes, acces = null) => {
  const L = lignes.filter((l) => PUBLIEES.includes(l.prestation));
  if (L.length && !L.some((l) => parFill(l.prestation, acces))) return "pret";
  const pub = L.length > 0;
  const fic = lignes.some((l) => !PUBLIEES.includes(l.prestation) && !SANS_LIVRABLE.includes(l.prestation));
  return pub && fic ? "mixte" : pub ? "publication" : "fichiers";
};
