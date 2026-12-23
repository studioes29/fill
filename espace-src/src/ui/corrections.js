// Module corrections : relire, toucher l'endroit à changer sur l'image, retrouver et modifier chaque remarque.
// La vue en grand vient de ../../espace/relecture/reperes.js (même outil que la page par lien et Hors-champ), ajoutée par construire.mjs.
// Les remarques en cours sont gardées dans le navigateur, version par version : fermer la page ne les perd pas.

// les fichiers d'une version tels qu'on les relit : un PDF dont l'image est déjà là ne s'affiche pas deux fois, il se télécharge avec elle
function rangerFichiers(L) {
  const pdf = (f) => /\.pdf$/i.test(f.chemin ?? ``), image = (f) => /\.(png|jpe?g|webp|gif)$/i.test(f.chemin ?? ``);
  const doc = (f) => ({ nom: f.nom, chemin: f.chemin });
  const double = (f) => pdf(f) && L.find((g) => g !== f && g.livrable && g.livrable === f.livrable && image(g));
  return L.filter((f) => !double(f)).map((f) => {
    const docs = f.chemin ? [...L.filter((g) => double(g) === f).map(doc), doc(f)] : [];
    return pdf(f) ? { ...f, type: `pdf`, src: f.pages?.[0], docs } : { ...f, docs };
  });
}

var corrections = (() => {
  const mem = new Map();
  const garde = {
    lire: (k) => { try { return JSON.parse(localStorage.getItem(k)) ?? {}; } catch { return {}; } },
    ecrire: (k, v) => { try { v ? localStorage.setItem(k, JSON.stringify(v)) : localStorage.removeItem(k); } catch { /* sans stockage, la page garde ce qu'elle a */ } },
  };
  const cle = (v) => `fill-corr-${v.id}`;
  const vuesDe = (f) => (f.pages?.length ? f.pages : f.srcs?.length ? f.srcs : f.src && (f.type ?? ``) !== `video` && !/\.(mp4|mov|webm|pdf)$/i.test(f.nom ?? ``) ? [f.src] : f.src && f.type === `pdf` && f.pages ? [f.src] : []);
  const images = (version) => {
    const nom = (f) => f.libelle ?? f.nom ?? `Livrable`, total = {}, rang = {}, L = [];
    for (const f of version?.fichiers ?? []) total[nom(f)] = (total[nom(f)] ?? 0) + vuesDe(f).length;
    (version?.fichiers ?? []).forEach((f, k) => vuesDe(f).forEach((src) => { const n = nom(f); rang[n] = (rang[n] ?? 0) + 1; L.push({ nom: total[n] > 1 ? `${n}, page ${rang[n]}` : n, src, f: k }); }));
    return L;
  };
  const de = (version) => {
    let m = mem.get(version.id);
    if (!m) {
      const d = garde.lire(cle(version));
      m = { textes: d.textes ?? {}, points: Array.isArray(d.points) ? d.points : [], images: [], ecoutes: new Set() };
      m.sauver = () => garde.ecrire(cle(version), m.points.length || Object.values(m.textes).some((t) => t?.trim()) ? { points: m.points, textes: m.textes } : null);
      m.outil = Reperes({ images: m.images, points: m.points, titre: `Corriger sur l’image`, change: () => { m.sauver(); m.ecoutes.forEach((f) => f()); }, fin: () => m.ecoutes.forEach((f) => f()) });
      mem.set(version.id, m);
    }
    const I = images(version);
    I.forEach((a, k) => { m.images[k] = Object.assign(m.images[k] ?? {}, a); });
    m.images.length = I.length;
    return m;
  };
  const el = (t, c, ...e) => { const x = document.createElement(t); if (c) x.className = c; x.append(...e.filter((y) => y != null)); return x; };
  const bouton = (c, t, f) => { const b = el(`button`, c, t); b.type = `button`; b.addEventListener(`click`, f); return b; };
  const nombre = (version) => de(version).outil.points().length;

  // le bloc « Sur l'image » : le geste, puis tout ce qui a été noté
  const bloc = (hote, version, fichier) => {
    const m = de(version), k = Math.max(0, m.images.findIndex((a) => fichier == null || a.f === fichier));
    if (!m.images.length || (fichier != null && !m.images.some((a) => a.f === fichier))) return hote.replaceChildren();
    if (hote._pour === version.id + fichier) return m.outil.peindre();
    hote._pour = version.id + fichier;
    hote.replaceChildren(bouton(`bt ton`, `Toucher l’endroit sur l’image`, () => m.outil.ouvrir(k, null, true)), m.outil.liste(fichier == null ? null : (q) => m.images[q.i]?.f === fichier));
  };
  // la liseuse : toucher l'image l'ouvre en grand ; à côté, les remarques
  const liseuse = (cadre, version, k, peut) => {
    if (!cadre || !version) return;
    const m = de(version), L = m.images.map((a, n) => ({ ...a, n })).filter((a) => a.f === k);
    cadre.classList.toggle(`a-ouvrir`, L.length > 0);
    cadre.onclick = (e) => {
      const im = e.target.closest?.(`.document img`), a = im && L.find((x) => x.src === im.getAttribute(`src`));
      if (a) (peut ? m.outil : Reperes({ images: m.images, mots: {}, lecture: true })).ouvrir(a.n, null, false);
    };
    const notes = cadre.querySelector(`.notes`);
    if (!notes || !peut) return;
    let z = notes.querySelector(`.cor-i`);
    if (!z) notes.prepend((z = el(`div`, `cor-i`)));
    bloc(z, version, k);
    notes.querySelector(`label > span`).textContent = L.length ? `Une remarque sur le texte ou l’ensemble` : `Vos remarques sur ce livrable`;
  };
  // un message qui porte des repères : on les revoit sur la version concernée
  const revoir = (li, demande, message) => {
    if (li.querySelector(`.revoir`) || !message.points?.length) return;
    const v = [...(demande?.versions ?? [])].filter((x) => x.date <= message.date).at(-1), I = images(v);
    if (!I.some((a) => message.points.some((q) => q.apercu === a.nom))) return;
    li.append(bouton(`lien petit revoir`, `Voir sur l’image`, () => { const g = Reperes({ images: I, points: message.points.map((q) => ({ ...q })), lecture: true }); g.ouvrir(Math.max(0, I.findIndex((a) => a.nom === message.points[0].apercu)), null); }));
  };
  // une nouvelle version après une correction : ce qui a été demandé, avant et après
  const suivi = (apres, demande, version, statut) => {
    const V = demande?.versions ?? [], k = V.findIndex((v) => v.id === version?.id), avant = V[k - 1];
    const P = statut === `a_valider` && avant ? (demande.messages ?? []).filter((m) => m.points?.length && m.date >= avant.date && m.date <= version.date).flatMap((m) => m.points) : [];
    const hote = apres.parentNode, cleS = P.length ? version.id : ``;
    let z = hote?.querySelector(`.avap`);
    if ((z?._pour ?? ``) === cleS) return;
    z?.remove();
    const l = P.length && Reperes.comparer({ points: P, avant: images(avant), apres: images(version) });
    if (!l) return;
    z = el(`section`, `avap`, el(`h3`, `t3`, P.length > 1 ? `Vos corrections, avant et après` : `Votre correction, avant et après`), l);
    z._pour = cleS; apres.before(z);
  };
  // une fois validée : tous les fichiers, à télécharger
  const remise = (apres, version, statut) => {
    const D = [`validee`, `livree`].includes(statut) ? (version?.fichiers ?? []).flatMap((f) => f.docs ?? []) : [], cleD = D.map((d) => d.chemin).join();
    let z = apres.parentNode?.querySelector(`.remise`);
    if (z?._pour === cleD) return;
    z?.remove();
    if (!D.length) return;
    z = el(`section`, `remise`, el(`h3`, `t3`, `Vos fichiers`), el(`ul`, ``, ...D.map((d) => el(`li`, ``, el(`span`, ``, d.nom), bouton(`bt sm cl`, `Télécharger`, async (e) => {
      const b = e.currentTarget; b.disabled = true;
      try { const a = el(`a`); a.href = await api.telecharger(d.chemin, d.nom); a.download = d.nom; document.body.append(a); a.click(); a.remove(); } catch (x) { toast(x.message, `erreur`); } finally { b.disabled = false; }
    })))));
    z._pour = cleD; apres.after(z);
  };
  return {
    nomDe: (version, nom) => version?.fichiers?.find((f) => f.nom === nom)?.libelle ?? nom,
    bloc, liseuse, revoir, suivi, remise, nombre,
    textes: (version) => ({ ...de(version).textes }),
    noter: (version, t) => { const m = de(version); m.textes = { ...t }; m.sauver(); },
    ecouter: (version, f) => { const m = de(version); m.ecoutes.add(f); f(); return () => m.ecoutes.delete(f); },
    ouvrir: (version, k) => { const m = de(version), n = m.images.findIndex((a) => a.f === k); if (n < 0) return false; m.outil.ouvrir(n, null, true); return true; },
    envoyer: async (id, version, texte) => {
      const m = de(version), points = m.outil.points();
      await agir(id, `demander_correction`, [m.outil.texte(), (texte ?? ``).trim()].filter(Boolean).join(`\n`), points.map(({ i, ...q }) => q));
      m.outil.vider(); m.textes = {}; m.sauver();
    },
  };
})();
