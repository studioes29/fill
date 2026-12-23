// Prix des lots d'unités, et formule supérieure quand elle revient moins cher (page Unités, commande d'unités).
var ag = [5, 10, 20],
  og = (e) => e * OFFRE.uniteSup,
  sg = (e, t) => {
    let n = [`essentiel`, `regulier`, `soutenu`],
      r = n.indexOf(e);
    if (r < 0 || r === n.length - 1) return null;
    let i = formule(e),
      a = formule(n[r + 1]);
    return i.prix + Math.max(0, t - i.unites) * OFFRE.uniteSup > a.prix ? a.id : null;
  },
  lg = (e, t) => {
    let n = formule(e),
      r = t >= OFFRE.engagementLong,
      i = r ? 0 : n.mise_en_place;
    return {
      formule: e,
      engagementMois: t,
      mensuel: n.prix,
      miseEnPlace: i,
      miseEnPlaceOfferte: r && n.mise_en_place > 0,
      acompte: 0,
      premiereFacture: n.prix,
      premierReglement: n.prix,
      totalEngagement: n.prix * t + i,
    };
  };
