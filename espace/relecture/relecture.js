// Page de relecture par lien : un livrable à relire, deux réponses, sans compte.
// Le jeton est lu dans le fragment de l'adresse (#j=…) et n'est envoyé qu'en POST à la fonction « relecture ».
// Tout texte venu de la base est posé avec textContent : jamais de HTML interprété.
// « ?demo », « ?demo=avis » ou « ?demo=delegation » montrent la page sans rien envoyer.

const API = `https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/relecture`;
const JETON = /^[A-Za-z0-9_-]{43}$/;
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const TYPES = { email: `Newsletter`, web: `Page du site`, post: `Publication`, story: `Story`, affiche: `Affiche`, visuel: `Visuel`, pdf: `Document`, video: `Vidéo`, photos: `Reportage` };

const main = document.getElementById(`contenu`);
const demo = new URLSearchParams(location.search).get(`demo`);
const jeton = (location.hash.match(/j=([A-Za-z0-9_-]+)/) ?? [])[1] ?? ``;

// petit constructeur d'éléments : h(`p`, { class: `x` }, `texte`, enfant…)
const h = (balise, attributs = {}, ...enfants) => {
  const e = document.createElement(balise);
  for (const [k, v] of Object.entries(attributs)) {
    if (v === false || v == null) continue;
    if (k === `class`) e.className = v;
    else if (k.startsWith(`on`)) e.addEventListener(k.slice(2), v);
    else if (v === true) e.setAttribute(k, ``);
    else e.setAttribute(k, v);
  }
  for (const c of enfants.flat()) if (c != null && c !== false) e.append(c);
  return e;
};
const poser = (parent, ...enfants) => parent.replaceChildren(...enfants.flat().filter((c) => c != null && c !== false));
const date = (iso) => new Date(`${String(iso).slice(0, 10)}T12:00:00`).toLocaleDateString(`fr-FR`, { weekday: `long`, day: `numeric`, month: `long` });
const heure = (t) => (t ? ` à ${String(t).replace(/:00$/, ` h`).replace(`:`, ` h `)}` : ``);

const appeler = async (corps) => {
  if (demo != null) return repondreDemo(corps);
  const r = await fetch(API, { method: `POST`, headers: { "content-type": `application/json` }, body: JSON.stringify({ ...corps, j: jeton }) });
  const d = await r.json().catch(() => ({}));
  if (!r.ok && !d.etat) throw Error(d.erreur ?? `Cette action n’a pas pu aboutir. Réessayez dans un instant.`);
  return d;
};

// ---------- corriger sur l'image : l'image s'ouvre en grand, on touche l'endroit, on écrit ; chaque remarque reste modifiable (reperes.js)

const AIDE_IMAGE = `Touchez l’image là où quelque chose doit changer, puis écrivez quoi.`;
const images = [], points = [], suiveurs = new Set();
const CLE = `fill-corr-lien-${jeton.slice(0, 16)}`;
const garder = () => { try { points.length ? localStorage.setItem(CLE, JSON.stringify(points)) : localStorage.removeItem(CLE); } catch { /* sans stockage, la page garde ce qu'elle a */ } };
const outil = Reperes({ images, points, change: () => { garder(); suiveurs.forEach((f) => f()); }, fin: () => suiveurs.forEach((f) => f()) });
// le bloc à poser sous un contenu : le geste, puis tout ce qui a été noté ; null quand il n'y a pas d'image à toucher
const poseur = (n, change) => {
  const k = images.findIndex((a) => n == null || a.f === n);
  if (k < 0) return null;
  suiveurs.add(change);
  const ouvrir = () => outil.ouvrir(k, null, true);
  return { ouvrir, bloc: h(`div`, { class: `sur-image` }, h(`button`, { class: `bt cl`, type: `button`, onclick: ouvrir }, `Toucher l’endroit sur l’image`), outil.liste(n == null ? null : (q) => images[q.i]?.f === n)), texte: () => outil.texte(n == null ? null : (q) => images[q.i]?.f === n) };
};
const pointsA = (f = () => true) => { const L = outil.points().map(({ i, ...q }) => q).filter(f); return L.length ? L : undefined; };

// ---------- livrables

const typeDe = (f) => f.type ?? (/\.(mp4|mov)$/i.test(f.nom ?? ``) ? `video` : /\.pdf$/i.test(f.nom ?? ``) ? `pdf` : `visuel`);
const image = (src, alt) => h(`figure`, { class: `image` }, h(`img`, { src, alt, loading: `lazy`, decoding: `async` }));

const livrable = (f, n, titre, choix) => {
  const type = typeDe(f), nom = TYPES[type] ?? `Fichier`, c = f.contenu, corps = h(`div`, { class: `corps` });
  const vues = f.pages?.length ? f.pages : [...(Array.isArray(f.srcs) ? f.srcs : []), ...(f.src && type !== `pdf` && type !== `video` ? [f.src] : [])], de = f.libelle?.trim() || (titre ?? nom);
  if (type === `video` && f.src) corps.append(h(`video`, { src: f.src, controls: true, playsinline: true, preload: `metadata` }));
  vues.forEach((src, i) => { const k = images.push({ nom: vues.length > 1 ? `${de}, page ${i + 1}` : de, src, f: n - 1 }) - 1, im = image(src, `${nom} ${n}${vues.length > 1 ? `, image ${i + 1}` : ``}`); im.append(h(`button`, { class: `loupe`, type: `button`, "aria-label": `Voir en grand : ${images[k].nom}`, onclick: () => outil.ouvrir(k, null, false) })); corps.append(im); });
  if (c) {
    if (c.titre) corps.append(h(`h3`, {}, c.titre));
    if (c.chapo) corps.append(h(`p`, { class: `chapo` }, c.chapo));
    for (const p of c.corps ?? []) corps.append(h(`p`, {}, p));
    for (const s of c.sections ?? []) {
      if (s.titre) corps.append(h(`h4`, {}, s.titre));
      if (s.image) corps.append(image(s.image, s.titre ?? `Illustration`));
      if (s.texte) corps.append(h(`p`, {}, s.texte));
    }
  }
  if (f.legende) corps.append(h(`div`, { class: `legende` }, h(`small`, {}, type === `post` || type === `story` ? `Texte de la publication` : `Légende`), h(`p`, {}, f.legende)));
  if (type === `pdf` && f.src) corps.append(h(`a`, { class: `bt cl`, href: f.src, target: `_blank`, rel: `noopener` }, `Ouvrir le document`));
  if (!corps.childNodes.length) corps.append(h(`p`, { class: `absent` }, `Ce fichier ne peut pas être affiché ici.`));
  // plusieurs contenus : un volet par contenu ; un seul : affiché tel quel
  return h(`li`, {}, titre ? h(`details`, { class: `livrable`, open: n === 1 }, h(`summary`, {}, h(`span`, {}, titre), h(`span`, { class: `pastille` })), corps, choix) : h(`article`, { class: `livrable` }, corps));
};

// ---------- états sans réponse possible

const etat = (titre, texte, action, fait = false) => {
  document.querySelector(`.barre`)?.remove();
  const bloc = h(`section`, { class: `etat${fait ? ` fait` : ``}`, role: `status` }, h(`h1`, {}, titre), h(`p`, {}, texte), action);
  poser(main, bloc);
  main.focus();
  window.scrollTo({ top: 0 });
};
// fin de parcours : une carte, ce qui vient d'être fait, ce qui suit, et le message de confirmation
const coche = () => {
  const s = document.createElementNS(`http://www.w3.org/2000/svg`, `svg`);
  s.setAttribute(`viewBox`, `0 0 24 24`); s.setAttribute(`aria-hidden`, `true`);
  s.innerHTML = `<path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/>`;
  return s;
};
const fin = (d, titre, texte, suite) => {
  points.length = 0; garder();
  document.querySelector(`.barre`)?.remove();
  const quoi = d?.demande?.titre ? h(`p`, { class: `quoi` }, `« ${d.demande.titre} »${d.version?.numero ? `, version ${d.version.numero}` : ``}`) : null;
  const carte = h(`section`, { class: `etat fait fin`, role: `status` },
    h(`span`, { class: `pastille` }, coche()),
    h(`h1`, {}, titre), quoi, h(`p`, {}, texte),
    suite?.length ? h(`ol`, { class: `suite` }, ...suite.map((t) => h(`li`, {}, t))) : null,
    d?.usage === `referent` ? versEspace(d) : null);
  poser(main, carte);
  main.focus();
  window.scrollTo({ top: 0 });
};
const suiteValidee = (d) => [
  d?.demande?.parution ? `Fill publie le contenu ${date(d.demande.parution)}${heure(d.demande.heure)}, ou vous remet les fichiers finaux pour les supports imprimés.` : `Fill publie le contenu à la date prévue, ou vous remet les fichiers finaux pour les supports imprimés.`,
  `Vous êtes prévenu dès que c’est en ligne ou livré, et tout reste disponible dans votre espace.`,
];
const versEspace = (d) => (d?.espace ? h(`a`, { class: `bt cl`, href: `${d.espace}/` }, `Ouvrir mon espace`) : null);

const fermes = {
  inconnu: () => etat(`Ce lien n’est pas valide.`, `Vérifiez que l’adresse est complète, ou demandez un nouveau lien à la personne qui vous l’a envoyé.`),
  expire: (d) => etat(`Ce lien a expiré.`, d.usage === `referent` ? `La version reste à relire dans votre espace.` : `Demandez un nouveau lien à ${d.demandeur ?? `la personne qui vous l’a envoyé`}.`, d.usage === `referent` ? versEspace(d) : null),
  repondu: (d) => etat(`Votre réponse est enregistrée.`, d.reponse === `correction` ? `Vous avez demandé des corrections sur « ${d.demande.titre} ».` : `Vous avez donné votre accord sur « ${d.demande.titre} ».`),
  depasse: (d) => etat(`Cette version n’attend plus de réponse.`, `Une décision a été prise sur « ${d.demande.titre} », ou une nouvelle version la remplace.`, d.usage === `referent` ? versEspace(d) : null),
  revoque: () => etat(`Ce lien a été retiré.`, `La personne qui vous l’avait envoyé n’attend plus de réponse de votre part.`),
};

// ---------- page ouverte

const afficher = (d) => {
  document.documentElement.dataset.cible = d.cible === `e` ? `e` : `c`;
  document.getElementById(`client`).textContent = d.organisation ?? ``;
  document.title = `${d.demande?.titre ?? `Version à relire`} · Fill`;
  if (d.etat !== `ouvert`) return (fermes[d.etat] ?? fermes.inconnu)(d);

  const decide = d.usage !== `avis`;
  const contexte = d.usage === `avis` ? `${d.demandeur ?? d.organisation} vous demande votre avis. La décision lui revient.`
    : d.usage === `delegation` ? `${d.demandeur ?? d.organisation} vous confie la validation. Votre réponse lance la suite.`
    : null;
  const v = d.version, fichiers = v.fichiers ?? [];
  // le nom du livrable commandé quand la version le porte (« Affiche », « Publication 2 »), sinon le type de fichier
  const noms = fichiers.map((f) => (typeof f.libelle === `string` && f.libelle.trim() ? f.libelle.trim() : TYPES[typeDe(f)] ?? `Fichier`));
  const titres = noms.map((nom, i) => (fichiers.length < 2 ? null : noms.filter((x) => x === nom).length > 1 ? `${nom} ${noms.slice(0, i + 1).filter((x) => x === nom).length}` : nom));
  // plusieurs contenus : une réponse par contenu, envoyée en une fois
  const multi = fichiers.length > 1 ? { reponses: fichiers.map(() => ({ r: null, texte: `` })), peintres: [], maj: () => {} } : null;
  poser(main,
    h(`h1`, {}, d.demande.titre),
    h(`p`, { class: `reperes` }, [`Version ${v.numero}`, d.demande.parution ? `parution ${date(d.demande.parution)}${heure(d.demande.heure)}` : null].filter(Boolean).join(` · `)),
    contexte ? h(`p`, { class: `contexte` }, contexte) : null,
    v.note ? h(`p`, { class: `mot` }, h(`b`, {}, `Fill : `), v.note) : null,
    h(`ul`, { class: `livrables` }, fichiers.length ? fichiers.map((f, i) => livrable(f, i + 1, titres[i], multi ? choixContenu(i, titres[i], multi, d, decide) : null)) : h(`li`, {}, h(`p`, { class: `absent` }, `Cette version ne contient pas de fichier à afficher.`))),
    d.usage === `referent` ? autres(d) : null,
  );
  const total = {}, rang = {};
  images.forEach((a) => { total[a.nom] = (total[a.nom] ?? 0) + 1; });
  images.forEach((a) => { if (total[a.nom] > 1) { rang[a.nom] = (rang[a.nom] ?? 0) + 1; a.nom = `${a.nom}, page ${rang[a.nom]}`; } });
  try { const L = JSON.parse(localStorage.getItem(CLE)); if (Array.isArray(L) && !points.length) points.push(...L.filter((q) => images.some((a) => a.nom === q.apercu))); } catch { /* rien à reprendre */ }
  multi?.peintres.forEach((f) => f());
  if (multi) barreMulti(d, decide, multi, titres);
  else barre(d, decide);
};

// barre de réponse, toujours visible en bas d'écran
const barre = (d, decide, nombre = 1) => {
  document.querySelector(`.barre`)?.remove();
  const dans = h(`div`, { class: `dans` }), zone = h(`div`, { class: `barre`, role: `region`, "aria-label": `Votre réponse` }, dans);
  const erreur = h(`p`, { class: `erreur`, role: `alert`, hidden: true });
  const dire = (m) => { erreur.textContent = m ?? ``; erreur.hidden = !m; };
  const restantes = d.demande.corrections_restantes ?? 2;

  const envoyer = async (reponse, remarque, bouton) => {
    dire(); bouton.disabled = true;
    try {
      const r = await appeler({ action: `repondre`, reponse, remarque, points: reponse === `correction` ? pointsA() : undefined });
      if (!r.decision) fin(d, `Avis transmis`, `${d.demandeur ?? `Votre interlocuteur`} le reçoit par e-mail et décide. Vous pouvez fermer cette page.`, null);
      else if (reponse === `accord`) fin(d, `Version validée`, `Merci. Fill prend la suite :`, suiteValidee(d));
      else fin(d, `Corrections transmises`, `Fill reprend la version et vous en remet une nouvelle à relire.`, null);
    } catch (e) { bouton.disabled = false; dire(e.message); }
  };

  const depart = () => {
    const accord = h(`button`, { class: `bt`, type: `button`, onclick: () => (decide ? confirmer() : envoyer(`accord`, null, accord)) }, `D’accord`);
    const corriger = h(`button`, { class: `bt cl`, type: `button`, onclick: () => correction(), disabled: decide && restantes < 1 }, `À corriger`);
    poser(dans, h(`div`, { class: `choix` }, corriger, accord), decide && restantes < 1 ? h(`p`, { class: `aide` }, `Les deux allers-retours inclus sont utilisés. Pour une nouvelle correction, écrivez à Fill depuis votre espace.`) : null, erreur);
  };
  const confirmer = () => {
    const oui = h(`button`, { class: `bt`, type: `button`, onclick: () => envoyer(`accord`, null, oui) }, `Oui, valider`);
    poser(dans, h(`p`, { class: `question`, id: `q-valider` }, nombre > 1 ? `Valider les ${nombre} contenus de cette version ?` : `Valider cette version ?`), h(`div`, { class: `choix`, role: `group`, "aria-labelledby": `q-valider` }, h(`button`, { class: `bt cl`, type: `button`, onclick: depart }, `Retour`), oui), erreur);
    oui.focus();
  };
  let pt = null;
  const correction = () => {
    pt ??= poseur(null, () => {});
    const lire = () => [pt?.texte(), champ.value.trim()].filter(Boolean).join(`\n`);
    const champ = h(`textarea`, { class: `saisie`, id: `remarque`, maxlength: `4000`, "aria-describedby": `aide-rem` });
    const ok = h(`button`, { class: `bt`, type: `button`, onclick: () => (lire().length < 3 ? (dire(pt ? AIDE_IMAGE : `Indiquez ce qui est à corriger.`), champ.focus()) : envoyer(`correction`, lire().slice(0, 4000), ok)) }, `Envoyer`);
    poser(dans, 
      pt?.bloc,
      h(`label`, { for: `remarque` }, pt ? `Une remarque sur l’ensemble (facultatif)` : `Ce qui est à corriger`), champ,
      h(`p`, { class: `aide`, id: `aide-rem` }, decide ? `Deux allers-retours sont inclus. Il vous en reste ${restantes}.` : `Votre remarque est transmise à ${d.demandeur ?? `votre interlocuteur`}.`),
      h(`div`, { class: `choix` }, h(`button`, { class: `bt cl`, type: `button`, onclick: depart }, `Retour`), ok), erreur);
    if (!pt) champ.focus();
  };
  depart();
  document.body.append(zone);
  // une remarque posée sur l'image ouvre la correction toute seule
  const suivre = () => { if (points.length && !dans.querySelector(`#remarque`) && !(decide && restantes < 1)) correction(); };
  suiveurs.add(suivre);
  suivre();
};

// ---------- plusieurs contenus : chacun reçoit sa réponse, le tout part en une fois

const remarqueDe = (e) => [e.pt?.texte(), e.texte.trim()].filter(Boolean).join(`\n`);
const pret = (e) => e.r === `accord` || (e.r === `correction` && remarqueDe(e).length >= 3);

const choixContenu = (i, titre, m, d, decide) => {
  const zone = h(`div`, { class: `choix-c` }), e = m.reponses[i];
  const bloque = decide && (d.demande.corrections_restantes ?? 2) < 1;
  const peindre = () => {
    const non = h(`button`, { class: `bt sm${e.r === `correction` ? `` : ` cl`}`, type: `button`, "aria-pressed": String(e.r === `correction`), disabled: bloque, onclick: () => { e.r = `correction`; peindre(); m.maj(); if (e.pt) e.pt.ouvrir(); else zone.querySelector(`textarea`)?.focus(); } }, `À corriger`);
    const oui = h(`button`, { class: `bt sm${e.r === `accord` ? `` : ` cl`}`, type: `button`, "aria-pressed": String(e.r === `accord`), onclick: () => { e.r = `accord`; peindre(); m.maj(); } }, `D’accord`);
    const champ = e.r === `correction` ? h(`textarea`, { class: `saisie`, maxlength: `1500`, "aria-label": `Ce qui est à corriger : ${titre}`, oninput: (ev) => { e.texte = ev.target.value; m.maj(); } }) : null;
    if (e.r === `correction` && !e.pt) { e.pt = poseur(i, () => m.maj()); }
    if (champ) { champ.value = e.texte; if (e.pt) champ.placeholder = `Une remarque sur l’ensemble (facultatif)`; }
    poser(zone, h(`div`, { class: `choix`, role: `group`, "aria-label": `Votre réponse : ${titre}` }, non, oui), champ && e.pt ? e.pt.bloc : null, champ);
  };
  m.peintres[i] = peindre;
  peindre();
  return zone;
};

const barreMulti = (d, decide, m, titres) => {
  document.querySelector(`.barre`)?.remove();
  const dans = h(`div`, { class: `dans` }), zone = h(`div`, { class: `barre`, role: `region`, "aria-label": `Votre réponse` }, dans);
  const erreur = h(`p`, { class: `erreur`, role: `alert`, hidden: true });
  const dire = (t) => { erreur.textContent = t ?? ``; erreur.hidden = !t; };
  const pluriel = (n) => `${n} contenu${n > 1 ? `s` : ``}`;
  let confirme = false;

  const envoyer = async (bouton) => {
    dire(); bouton.disabled = true;
    const aCorriger = m.reponses.some((e) => e.r === `correction`);
    const remarque = aCorriger ? m.reponses.map((e, i) => `${titres[i]} : ${e.r === `accord` ? `d’accord` : `à corriger. ${remarqueDe(e)}`}`).join(`\n`) : null;
    try {
      const r = await appeler({ action: `repondre`, reponse: aCorriger ? `correction` : `accord`, remarque, points: aCorriger ? pointsA((q) => m.reponses[images.find((a) => a.nom === q.apercu)?.f]?.r === `correction`) : undefined });
      if (!r.decision) fin(d, `Avis transmis`, `${d.demandeur ?? `Votre interlocuteur`} le reçoit par e-mail et décide. Vous pouvez fermer cette page.`, null);
      else if (!aCorriger) fin(d, `Version validée`, `Merci. Fill prend la suite :`, suiteValidee(d));
      else fin(d, `Réponse transmise`, `Fill reprend ce qui est à corriger et vous remet une nouvelle version à relire. Ce que vous avez validé ne change pas.`, null);
    } catch (e) { bouton.disabled = false; dire(e.message); }
  };
  const depart = () => {
    confirme = false;
    const reste = m.reponses.filter((e) => !pret(e)).length;
    const tout = h(`button`, { class: `bt cl`, type: `button`, onclick: () => { m.reponses.forEach((e) => { e.r = `accord`; }); m.peintres.forEach((f) => f()); m.maj(); confirmer(); } }, decide ? `Tout valider` : `Tout est bon`);
    const env = h(`button`, { class: `bt`, type: `button`, disabled: reste > 0, onclick: () => confirmer() }, `Envoyer`);
    poser(dans, h(`p`, { class: `aide` }, reste ? `Une réponse par contenu : il en reste ${reste}.` : `Votre réponse est prête.`), h(`div`, { class: `choix` }, tout, env), erreur);
  };
  const confirmer = () => {
    confirme = true;
    const ok = m.reponses.filter((e) => e.r === `accord`).length, ko = m.reponses.length - ok;
    const question = !decide ? `Envoyer votre avis ?` : !ko ? `Valider les ${pluriel(ok)} ?` : !ok ? `Demander la correction des ${pluriel(ko)} ?` : `Valider ${pluriel(ok)} et demander la correction de ${pluriel(ko)} ?`;
    const oui = h(`button`, { class: `bt`, type: `button`, onclick: () => envoyer(oui) }, `Oui, envoyer`);
    poser(dans, h(`p`, { class: `question`, id: `q-envoyer` }, question), h(`div`, { class: `choix`, role: `group`, "aria-labelledby": `q-envoyer` }, h(`button`, { class: `bt cl`, type: `button`, onclick: depart }, `Retour`), oui), erreur);
    oui.focus();
  };
  // à chaque réponse : la pastille du volet, puis la barre
  m.maj = () => {
    document.querySelectorAll(`details.livrable > summary .pastille`).forEach((p, i) => {
      const e = m.reponses[i];
      p.textContent = e.r === `accord` ? `D’accord` : e.r === `correction` ? `À corriger` : ``;
      p.className = `pastille${e.r === `accord` ? ` bon` : e.r === `correction` ? ` att` : ``}`;
    });
    if (!confirme) depart();
  };
  depart();
  document.body.append(zone);
  // une remarque posée sur une image met ce contenu « à corriger » tout seul
  const suivre = () => { let neuf = false; points.forEach((q) => { const k = images.find((a) => a.nom === q.apercu)?.f; if (q.t && m.reponses[k] && !m.reponses[k].r) { m.reponses[k].r = `correction`; m.peintres[k](); neuf = true; } }); if (neuf) m.maj(); };
  suiveurs.add(suivre);
  suivre();
};

// le référent peut demander un avis ou confier la validation, sans créer de compte
const autres = (d) => {
  const liste = h(`ul`, { class: `invites` }), msg = h(`p`, { class: `erreur`, role: `alert`, hidden: true });
  const dire = (m) => { msg.textContent = m ?? ``; msg.hidden = !m; };
  let invitations = d.invitations ?? [];
  const peindre = () => liste.replaceChildren(...invitations.map((x) => {
    const quoi = x.usage === `avis` ? `Avis demandé` : `Validation confiée`;
    const p = x.reponse ? h(`span`, { class: `pastille${x.reponse === `accord` ? ` bon` : ` att`}` }, x.reponse === `accord` ? `D’accord` : `À corriger`) : h(`span`, { class: `pastille` }, x.ouvert ? `En attente` : `Lien expiré`);
    const retirer = !x.reponse && x.ouvert ? h(`button`, { class: `lien`, type: `button`, "aria-label": `Retirer l’invitation de ${x.nom}`, onclick: async (e) => {
      e.target.disabled = true; dire();
      try { await appeler({ action: `retirer`, lien: x.id }); invitations = invitations.filter((y) => y.id !== x.id); peindre(); } catch (err) { e.target.disabled = false; dire(err.message); }
    } }, `Retirer`) : null;
    return h(`li`, { class: `invite` }, h(`p`, {}, h(`b`, {}, x.nom), ` `, p, h(`small`, {}, `${quoi}${x.fonction ? ` · ${x.fonction}` : ``}${x.remarque ? ` · « ${x.remarque} »` : ``}`)), retirer);
  }));
  peindre();

  const nom = h(`input`, { class: `saisie`, id: `i-nom`, autocomplete: `off`, maxlength: `120` });
  const email = h(`input`, { class: `saisie`, id: `i-email`, type: `email`, inputmode: `email`, autocomplete: `off`, autocapitalize: `none`, maxlength: `254` });
  const radio = (v, titre, detail, coche) => h(`label`, { class: `radio` }, h(`input`, { type: `radio`, name: `usage`, value: v, checked: coche }), h(`span`, {}, h(`b`, {}, titre), h(`small`, {}, detail)));
  const bouton = h(`button`, { class: `bt sm`, type: `button` }, `Envoyer le lien`);
  const form = h(`div`, { class: `form` },
    h(`label`, { class: `champ`, for: `i-nom` }, h(`span`, {}, `Nom`), nom),
    h(`label`, { class: `champ`, for: `i-email` }, h(`span`, {}, `Adresse e-mail`), email),
    h(`fieldset`, { class: `radios` }, h(`legend`, { class: `sr` }, `Ce que vous attendez`),
      radio(`avis`, `Pour avis`, `Vous décidez ensuite.`, true),
      radio(`delegation`, `Pour validation`, `Sa réponse vaut la vôtre.`, false)),
    bouton, msg);
  bouton.addEventListener(`click`, async () => {
    const usage = form.querySelector(`input[name=usage]:checked`)?.value;
    if (nom.value.trim().length < 2) return (dire(`Indiquez le nom de la personne.`), nom.focus());
    if (!EMAIL.test(email.value.trim())) return (dire(`Cette adresse e-mail n’est pas valide.`), email.focus());
    dire(); bouton.disabled = true;
    try {
      const r = await appeler({ action: `inviter`, usage, nom: nom.value, email: email.value });
      invitations = [...invitations, { id: r.lien, usage: r.usage, nom: r.nom, fonction: null, reponse: null, ouvert: true }];
      peindre();
      nom.value = email.value = ``;
    } catch (e) { dire(e.message); }
    bouton.disabled = false;
  });
  return h(`details`, { class: `autres`, open: invitations.length > 0 }, h(`summary`, {}, `Faire relire par quelqu’un d’autre`), form, liste);
};

// ---------- démonstration : rien n'est envoyé

const repondreDemo = async (corps) => {
  await new Promise((r) => setTimeout(r, 350));
  const usage = demo === `avis` || demo === `delegation` ? demo : `referent`;
  if (corps.action === `repondre`) return { ok: true, decision: usage !== `avis`, statut: corps.reponse === `accord` ? `validee` : `correction`, usage };
  if (corps.action === `inviter`) return { ok: true, lien: `demo-${Date.now()}`, nom: corps.nom.trim(), usage: corps.usage };
  if (corps.action === `retirer`) return { ok: true };
  const dans = (n) => { const j = new Date(); j.setDate(j.getDate() + n); return j.toISOString().slice(0, 10); };
  return {
    etat: `ouvert`, usage, nom: usage === `referent` ? `Yann Le Gall` : `Anne Kerbrat`, demandeur: `Yann Le Gall`,
    organisation: `Commune de Saint-Ivenec`, cible: `c`, expire: dans(7), espace: `..`,
    demande: { titre: `Forum des associations : annonce`, parution: dans(3), heure: `18:00`, corrections_restantes: 2 },
    version: {
      numero: 1, date: dans(0), note: `La photo vient du forum de l’an dernier. Dites-moi si l’horaire d’ouverture a changé.`,
      fichiers: [
        { type: `post`, nom: `publication-facebook.jpg`, src: `../assets/ev-forum-BTXOXytj.webp`, legende: `Le forum des associations se tient samedi, de 10 h à 17 h, à la salle omnisports. Quarante-deux clubs et associations vous y attendent pour les inscriptions de la saison.` },
        { type: `web`, nom: `actualite-site`, contenu: { titre: `Forum des associations : rendez-vous samedi`, chapo: `Quarante-deux clubs et associations seront présents à la salle omnisports, de 10 h à 17 h.`, corps: [`Sport, culture, solidarité : chaque association tient un stand pour présenter ses activités et prendre les inscriptions de la saison.`, `Des démonstrations ont lieu toute la journée sur le parquet. L’entrée est libre et le parking de la rue du Stade est ouvert.`] } },
      ],
    },
    invitations: [],
  };
};

// ---------- départ

(async () => {
  if (demo == null && !JETON.test(jeton)) return fermes.inconnu();
  try {
    afficher(await appeler({ action: `lire` }));
  } catch (e) {
    etat(`Connexion impossible.`, `La version n’a pas pu être ouverte. Vérifiez votre connexion, puis réessayez.`, h(`button`, { class: `bt`, type: `button`, onclick: () => location.reload() }, `Réessayer`));
  }
})();
