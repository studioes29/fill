// Page de relecture par lien : la version pend au fil, une réponse par pièce, envoyée en une fois, sans compte.
// Le jeton est lu dans le fragment de l'adresse (#j=…) et n'est envoyé qu'en POST à la fonction « relecture ».
// Tout texte venu de la base est posé avec textContent : jamais de HTML interprété.
// « ?demo », « ?demo=une », « ?demo=lot », « ?demo=avis » ou « ?demo=delegation » montrent la page sans rien envoyer.

const API = `https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/relecture`;
const JETON = /^[A-Za-z0-9_-]{43}$/;
const EMAIL = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const TYPES = { email: `Newsletter`, web: `Page du site`, post: `Publication`, story: `Story`, affiche: `Affiche`, visuel: `Visuel`, pdf: `Document`, video: `Vidéo`, photos: `Reportage` };

const calme = matchMedia(`(prefers-reduced-motion:reduce)`).matches, GD = () => innerWidth >= 900;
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
    else if (k === `v`) for (const [p, x] of Object.entries(v)) e.style.setProperty(`--${p}`, x);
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

const NB = `\u00a0`;
// insécables avant la ponctuation double, petits mots avec le mot suivant
const ty = (t) => String(t ?? ``).replace(/ ([:;?!»€%])/g, `${NB}$1`).replace(/« /g, `«${NB}`).replace(/(^|[\s(])(à|a|de|du|des|et|le|la|les|un|une|en|au|aux|ou|sur) (?=\S)/gi, `$1$2${NB}`).replace(/(\d) (?=h\b|janv|févr|mars|avr|mai|juin|juil|août|sept|oct|nov|déc)/g, `$1${NB}`).replace(/(\dh?\u00a0h) (?=\d)/g, `$1${NB}`).replace(/(\p{L})-(?=\p{L})/gu, `$1\u2060-\u2060`);
const NS = `http://www.w3.org/2000/svg`;
const trace = (d, cl = `i`, vb = `0 0 24 24`) => { const s = document.createElementNS(NS, `svg`), p = document.createElementNS(NS, `path`); s.setAttribute(`viewBox`, vb); s.setAttribute(`class`, cl); s.setAttribute(`aria-hidden`, `true`); p.setAttribute(`d`, d); s.append(p); return s; };
const FL = `M5 12h14M13 6l6 6-6 6`, OK = `M5 12.5l4.5 4.5L19 7.5`, CRA = `M4 20l4-1L19 8l-3-3L5 16z`;
const LL = [[`#B8A4FF`, `M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600`], [`#FF8A6B`, `M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575`]];
const logo = (entier) => {
  const s = document.createElementNS(NS, `svg`); s.setAttribute(`viewBox`, entier ? `0 0 1376 720` : `500 20 860 720`); s.setAttribute(`aria-hidden`, `true`);
  if (entier) for (const [t, a] of [[`path`, { d: `M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z` }], [`rect`, { x: 18, y: 330, width: 282, height: 104, rx: 8 }], [`rect`, { x: 360, y: 330, width: 124, height: 370, rx: 8 }], [`circle`, { cx: 422, cy: 178, r: 72 }]]) { const e = document.createElementNS(NS, t); for (const [k, v] of Object.entries(a)) e.setAttribute(k, v); e.setAttribute(`fill`, `#1A1A1A`); s.append(e); }
  for (const [c, d] of LL) { const p = document.createElementNS(NS, `path`); p.setAttribute(`d`, d); p.setAttribute(`fill`, `none`); p.setAttribute(`stroke`, c); p.setAttribute(`stroke-width`, entier ? 96 : 104); p.setAttribute(`stroke-linecap`, `round`); p.setAttribute(`stroke-linejoin`, `round`); s.append(p); }
  return s;
};
const titreH = (n, t, suite, a = {}) => h(n, a, ty(t), suite ? h(`span`, { class: `re` }, ty(suite)) : null);
const entete = (nom) => h(`header`, { class: `hd` }, h(`a`, { href: `https://fill.studioes.fr`, "aria-label": `Fill, le site` }, logo(true)), h(`p`, {}, nom ?? ``));
const pl = (n, t) => `${n}${NB}${t}${n > 1 ? `s` : ``}`;

// ---------- corriger sur l'image : reperes.js, le même outil que dans l'espace

const images = [], points = [];
const CLE = `fill-corr-lien-${jeton.slice(0, 16)}`;
const garder = () => { if (!jeton) return; try { points.length ? localStorage.setItem(CLE, JSON.stringify(points)) : localStorage.removeItem(CLE); } catch { /* sans stockage, la page garde ce qu'elle a */ } };
let suivre = () => {};
const outil = Reperes({ images, points, change: () => { garder(); suivre(); }, fin: () => suivre(true) });

// ---------- la corde : la même que dans l'espace client

const fc = (a) => { const w = 2 * Math.PI / 28.8; return .62 * Math.sin(w * a) + .2 * Math.sin(2 * w * a + 1); };
const corde = (feuilles, vu) => {
  const cde = h(`div`, { class: `cd`, "aria-hidden": `true` }), ol = h(`ol`, { class: feuilles.length < 2 ? `un` : null }, feuilles), co = h(`div`, { class: `co` }, ol), boite = h(`div`, { class: `sc` }, cde, co);
  let cour = 0, a = 0, v = 0, sx = 0, sy = 0, on = false, att;
  const tirer = () => { cde.style.backgroundPositionX = `${-co.scrollLeft}px`; };
  const poser0 = () => { if (!co.isConnected) return; const cw = innerWidth < 700 ? 760 : 1180, H = cw / 8, o = GD() ? 20 : 26; [ol, cde].forEach((e) => { e.style.setProperty(`--cw`, `${cw}px`); e.style.setProperty(`--ch`, `${H}px`); }); cde.style.top = `${o}px`; feuilles.forEach((l) => { const c = l.offsetLeft + l.offsetWidth / 2, x = (((c % cw) / cw) - .5) * 28.8; l.style.setProperty(`--y`, `${Math.round(H * (.5 - (fc(x) + .35) / 3.6) + o)}px`); }); ol.querySelectorAll(`.fe0 i`).forEach((i) => { i.style.webkitLineClamp = ``; i.style.webkitLineClamp = Math.max(1, Math.floor(i.parentNode.getBoundingClientRect().height ? (i.parentNode.clientHeight - (i.offsetTop - i.parentNode.offsetTop) - 22) / parseFloat(getComputedStyle(i).lineHeight) : 6)); }); tirer(); };
  const pas = () => { if (!co.isConnected) { on = false; return; } const x = co.scrollLeft, y = scrollY, dx = x - sx + (y - sy) * .1; sx = x; sy = y; v += -a * .055 + Math.max(-1.5, Math.min(1.5, -dx * .05)); v *= .93; a += v; feuilles.forEach((l, i) => l.querySelector(`.pi`)?.style.setProperty(`--b`, `${(a * (1 - i * .12)).toFixed(2)}deg`)); if (Math.abs(a) + Math.abs(v) + Math.abs(dx) > .02) requestAnimationFrame(pas); else on = false; };
  const eveil = (p) => { if (on || calme) return; on = true; sx = co.scrollLeft; sy = scrollY; if (p) v = p; requestAnimationFrame(pas); };
  const viser = (n, net) => { const l = feuilles[n]; if (!l) return; cour = n; co.scrollTo({ left: l.offsetLeft + l.offsetWidth / 2 - co.clientWidth / 2, behavior: calme || net ? `auto` : `smooth` }); vu?.(n); };
  co.addEventListener(`scroll`, () => { tirer(); eveil(); clearTimeout(att); att = setTimeout(() => { if (co.scrollWidth <= co.clientWidth + 4) return; const m = co.scrollLeft + co.clientWidth / 2; let b = 0, d = 1e9; feuilles.forEach((l, i) => { const x = Math.abs(l.offsetLeft + l.offsetWidth / 2 - m); if (x < d) { d = x; b = i; } }); if (b !== cour) { cour = b; vu?.(b); } }, 80); }, { passive: true });
  addEventListener(`scroll`, () => eveil(), { passive: true }); addEventListener(`resize`, poser0);
  const prete = () => Promise.all([...ol.querySelectorAll(`img`)].map((i) => (i.decode ? i.decode().catch(() => {}) : Promise.resolve()).then(() => { if (i.naturalWidth) haut(i.closest(`li`), i.naturalWidth / i.naturalHeight); }))).then(() => { poser0(); viser(cour, true); eveil(2.2); });
  return { boite, viser, prete, elan: eveil };
};
// des pièces de même surface à l'œil, quel que soit leur format
const haut = (l, r) => { let H = Math.min(560, Math.max(300, Math.sqrt(188000 / r))); const m = Math.min(GD() ? 560 : innerWidth * .8, 560); if (H * r > m) H = m / r; l.style.setProperty(`--h`, `${Math.round(GD() ? H : H * .86)}px`); };
const penche = (i) => [-1.4, 1.1, -.8, 1.5, -1.1][i % 5];
const pince = () => h(`span`, { class: `pn`, "aria-hidden": `true` });

// ---------- les pièces de la version

const typeDe = (f) => f.type ?? (/\.(mp4|mov)$/i.test(f.nom ?? ``) ? `video` : /\.pdf$/i.test(f.nom ?? ``) ? `pdf` : `visuel`);
const texteDe = (f) => f.legende || [f.contenu?.chapo, ...(f.contenu?.corps ?? []), ...(f.contenu?.sections ?? []).map((s) => s.texte)].filter(Boolean).join(` `);
const court = (t) => (t.length > 260 ? `${t.slice(0, 260).replace(/\s+\S*$/, ``)}…` : t);
const piecesDe = (fichiers) => {
  const noms = fichiers.map((f) => (typeof f.libelle === `string` && f.libelle.trim() ? f.libelle.trim() : TYPES[typeDe(f)] ?? `Fichier`));
  return fichiers.map((f, i) => {
    const type = typeDe(f), nom = noms.filter((x) => x === noms[i]).length > 1 ? `${noms[i]} ${noms.slice(0, i + 1).filter((x) => x === noms[i]).length}` : noms[i];
    const vues = f.pages?.length ? f.pages : [...new Set([...(Array.isArray(f.srcs) ? f.srcs : []), ...(f.src && type !== `pdf` && type !== `video` ? [f.src] : [])])];
    const k0 = images.length; vues.forEach((src, n) => images.push({ nom: vues.length > 1 ? `${nom}, page ${n + 1}` : nom, src, f: i }));
    return { f, i, type, nom, vues, k: vues.length ? k0 : -1, r: null, texte: `` };
  });
};
const feuille = (p, ouvrir) => {
  const c = p.f.contenu;
  const dedans = p.type === `video` && p.f.src ? h(`video`, { src: p.f.src, controls: true, playsinline: true, preload: `metadata` })
    : p.vues.length ? h(`img`, { src: p.vues[0], alt: ``, draggable: `false` })
    : h(`span`, { class: `fe0` }, c?.titre ? h(`small`, {}, p.nom) : null, h(`b`, {}, ty(c?.titre ?? p.nom)), h(`i`, {}, ty(court(texteDe(p.f)) || (p.f.src ? `À ouvrir juste en dessous` : ``))));
  const l = h(`li`, { v: { r: penche(p.i) } }, p.type === `video` ? h(`div`, { class: `pi` }, dedans) : h(`button`, { class: `pi`, type: `button`, "aria-label": `${p.vues.length ? `Voir en grand` : `Lire`} : ${p.nom}`, onclick: ouvrir }, dedans, p.vues.length > 1 ? h(`span`, { class: `nb1` }, `${p.vues.length}${NB}pages`) : null), pince());
  haut(l, .8);
  return l;
};
// ce qui se lit : le texte qui paraît avec l'image, ou la page entière
const lecture = (p) => {
  const c = p.f.contenu, e = [];
  if (p.f.legende) e.push(h(`div`, { class: `tx` }, h(`small`, {}, p.type === `post` || p.type === `story` ? `Le texte de la publication` : `La légende`), h(`p`, {}, ty(p.f.legende))));
  if (c) e.push(h(`div`, { class: `tx` }, c.titre ? h(`h3`, {}, ty(c.titre)) : null, c.chapo ? h(`p`, {}, h(`b`, {}, ty(c.chapo))) : null, (c.corps ?? []).map((t) => h(`p`, {}, ty(t))), (c.sections ?? []).flatMap((s) => [s.titre ? h(`h3`, {}, ty(s.titre)) : null, s.image ? h(`img`, { src: s.image, alt: s.titre ?? ``, loading: `lazy` }) : null, s.texte ? h(`p`, {}, ty(s.texte)) : null])));
  if (p.type === `pdf` && p.f.src) e.push(h(`a`, { class: `lk`, href: p.f.src, target: `_blank`, rel: `noopener` }, `Ouvrir le document`));
  return e;
};

// ---------- liens fermés, et réponse envoyée

const page = (nom, titre, suite, texte, action, feuilles, apres) => {
  document.body.classList.toggle(`nuit`, Boolean(apres));
  const c = corde(feuilles ?? [h(`li`, { v: { r: -3, h: `230px` } }, h(`span`, { class: `pi`, v: { r: 0 } }, h(`span`, { class: `sr` })), pince())]);
  poser(main, h(`section`, { class: `f t1 fin` }, entete(nom), h(`div`, { class: `w` }, titreH(`h1`, titre, suite)), c.boite, h(`div`, { class: `w le`, role: `status` }, h(`p`, {}, ty(texte)), action)), apres);
  main.focus({ preventScroll: true }); window.scrollTo({ top: 0 }); c.prete();
};
const versEspace = (d) => (d?.espace ? h(`a`, { class: `bt`, href: `${d.espace}/` }, `Ouvrir mon espace`) : null);
const fermes = {
  inconnu: () => page(``, `Lien introuvable`, `il n’est pas complet`, `Rouvrez-le depuis le mail, ou demandez un nouveau lien à la personne qui vous l’a envoyé.`),
  expire: (d) => page(d.organisation, `Ce lien a expiré`, `« ${d.demande?.titre ?? `Version à relire`} »`, d.usage === `referent` ? `La version reste à relire dans votre espace.` : `Demandez un nouveau lien à ${d.demandeur ?? `la personne qui vous l’a envoyé`}.`, d.usage === `referent` ? versEspace(d) : null),
  repondu: (d) => page(d.organisation, d.reponse === `correction` ? `Corrections envoyées` : `Votre accord est donné`, `« ${d.demande.titre} »`, d.reponse === `correction` ? `Une nouvelle version vous sera envoyée à relire.` : `Fill a pris la suite, vous n’avez plus rien à faire ici.`, d.usage === `referent` ? versEspace(d) : null),
  depasse: (d) => page(d.organisation, `Déjà décidé`, `« ${d.demande.titre} »`, `Une réponse a été donnée, ou une nouvelle version remplace celle-ci.`, d.usage === `referent` ? versEspace(d) : null),
  revoque: (d) => page(d.organisation, `Lien retiré`, `plus rien à relire`, `La personne qui vous l’avait envoyé n’attend plus votre réponse.`),
};

// ---------- la réponse est partie : les pièces quittent la corde et tombent dans l'enveloppe

const svg = (vb, cl, ...L) => { const s = document.createElementNS(NS, `svg`); s.setAttribute(`viewBox`, vb); s.setAttribute(`class`, cl); s.setAttribute(`aria-hidden`, `true`); for (const [d, c] of L) { const p = document.createElementNS(NS, `path`); p.setAttribute(`d`, d); p.setAttribute(`fill`, c); s.append(p); } return s; };
const enveloppe = (P) => {
  const L = [...P].sort((a, b) => Boolean(a.vues.length) - Boolean(b.vues.length)).slice(-5), n = L.length;
  return h(`div`, { class: `ev`, v: { n }, "aria-hidden": `true` },
    svg(`0 0 1000 1115`, `rab`, [`M56 478 455 180q24-18 48 0L901 478Z`, `#F0795D`], [`M58 474H899V800H58Z`, `#C9563E`]),
    L.map((p, i) => { const t = n < 2 ? 0 : (i - (n - 1) / 2) / ((n - 1) / 2); return h(`span`, { class: `pz`, v: { i, x: `${t * 5}%`, r: n < 2 ? -2.5 : t * 6 } }, p.vues.length ? h(`img`, { src: p.vues[0], alt: `` }) : h(`span`, { class: `fe0` }, p.f.contenu?.titre ? h(`small`, {}, p.nom) : null, h(`b`, {}, ty(p.f.contenu?.titre ?? p.nom)))); }),
    h(`img`, { class: `poc`, src: `../entrer/i/carton.webp`, alt: `` }),
    h(`span`, { class: `tp` }, h(`i`, {}, trace(OK)), `Envoyé`));
};
const confirmer = async (d, P, titre, suite, texte, action, apres) => {
  if (!calme) { window.scrollTo({ top: 0, behavior: `smooth` }); main.classList.add(`part`); await new Promise((r) => setTimeout(r, 620)); }
  main.classList.remove(`part`); document.body.classList.remove(`nuit`); setTimeout(() => document.body.classList.add(`nuit`), 700);
  poser(main, h(`section`, { class: `f t1 lav cfm` }, entete(d.organisation), h(`div`, { class: `w` }, enveloppe(P), h(`div`, { class: `ct`, role: `status` }, titreH(`h1`, titre, suite), h(`p`, {}, ty(texte)), action))), apres);
  window.scrollTo({ top: 0 }); main.focus({ preventScroll: true });
  if (!calme && navigator.vibrate) setTimeout(() => navigator.vibrate(18), 1100);
};

// ---------- la version ouverte

const etiquette = (r, p) => h(`span`, { class: p?.vues.length ? `tp` : `tp bas` }, h(`i`, {}, trace(r === `accord` ? OK : CRA)), r === `accord` ? `Validée` : `À corriger`);
const afficher = (d) => {
  document.title = `${d.demande?.titre ?? `Version à relire`} · Fill`;
  if (d.etat !== `ouvert`) return (fermes[d.etat] ?? fermes.inconnu)(d);
  const decide = d.usage !== `avis`, V = d.version, restantes = d.demande.corrections_restantes ?? 2, bloque = decide && restantes < 1, chef = d.demandeur ?? d.organisation;
  const P = piecesDe(V.fichiers ?? []), n = P.length;
  if (!n) return page(d.organisation, d.demande.titre, `version ${V.numero}`, `Cette version ne contient pas encore de pièce. Écrivez à Fill, on vous la renvoie.`, h(`a`, { class: `bt`, href: `mailto:contact@studioes.fr` }, `Écrire à Fill`));
  try { const L = JSON.parse(localStorage.getItem(CLE)); if (Array.isArray(L) && !points.length) points.push(...L.filter((q) => images.some((a) => a.nom === q.apercu))); } catch { /* rien à reprendre */ }

  let cour = 0, erreur = ``, envoi = false;
  const notes = (p) => (p.k < 0 ? `` : outil.texte((q) => images[q.i]?.f === p.i)), remarque = (p) => [notes(p), p.texte.trim()].filter(Boolean).join(`\n`);
  const pret = (p) => p.r === `accord` || (p.r === `correction` && remarque(p).length >= 3);
  const corriger = (p) => { p.r = `correction`; peindre(); if (p.k >= 0) outil.ouvrir(p.k, null, true); else ecrire(); };
  const ecrire = () => { const t = bloc.querySelector(`textarea`); if (!t) return; t.focus({ preventScroll: true }); t.scrollIntoView({ behavior: calme ? `auto` : `smooth`, block: `center` }); };

  const av = h(`div`, { class: `av`, "aria-live": `polite` }), nom = h(`div`), bloc = h(`div`, { class: `g` }), barre = h(`div`, { class: `cb`, role: `region`, "aria-label": `Votre réponse` });
  const feuilles = P.map((p) => feuille(p, () => { if (GD() && p.i !== cour) return fil.viser(p.i); if (p.k >= 0) outil.ouvrir(p.k, null, false); else nom.scrollIntoView({ behavior: calme ? `auto` : `smooth`, block: `start` }); }));
  const fil = corde(feuilles, (i) => { if (i !== cour) erreur = ``; cour = i; peindre(true); });
  const mot = V.note ? h(`div`, { class: `bu` }, h(`i`, {}, logo(false)), h(`b`, {}, `Fill`), h(`p`, {}, ty(V.note))) : null;
  const quand = d.demande.parution ? `parution ${date(d.demande.parution)}${heure(d.demande.heure)}` : V.numero > 1 ? `version ${V.numero}, corrigée` : null;

  const suivant = () => { const k = P.findIndex((p) => !pret(p)); if (k >= 0) fil.viser(k); };
  const peindre = (change) => {
    const p = P[cour], faits = P.filter(pret), ok = P.filter((x) => x.r === `accord`).length, ko = faits.length - ok, fini = faits.length === n;
    // le compte, comme à l'accueil de l'espace
    poser(av, n > 1 ? h(`ol`, { class: n > 4 ? `nb` : null, "aria-hidden": `true` }, P.map((x) => h(`li`, { class: !pret(x) ? null : x.r === `accord` ? `ok` : `cr0` }))) : null, h(`span`, {}, n > 1 ? (faits.length ? `${pl(faits.length, `pièce`)} sur ${n}` : `${pl(n, `pièce`)} à relire`) : fini ? `Prête à envoyer` : `1${NB}pièce à relire`));
    feuilles.forEach((l, i) => { const x = P[i], r = pret(x) ? x.r : null; l.classList.toggle(`on`, i === cour); l.classList.toggle(`fait`, Boolean(r)); if (l.dataset.r !== String(r)) { l.dataset.r = String(r); l.querySelector(`.tp`)?.remove(); if (r) l.querySelector(`.pi`).append(etiquette(r, x)); } });
    if (change || !nom.firstChild) poser(nom, titreH(`h2`, p.nom, n > 1 ? `${p.i + 1} sur ${n}` : null, { class: `ti` }));
    if (change || bloc.dataset.p !== `${p.i}${p.r}`) {
      bloc.dataset.p = `${p.i}${p.r}`;
      const champ = p.r === `correction` ? h(`textarea`, { id: `rem`, maxlength: `4000`, placeholder: p.k < 0 ? `Ce qui doit changer` : `Une remarque sur l’ensemble, si besoin`, oninput: (e) => { p.texte = e.target.value; peindre(); } }) : null;
      if (champ) champ.value = p.texte;
      poser(bloc, nom, champ ? h(`div`, { class: `co0` }, h(`h3`, {}, `Vos corrections`), p.k >= 0 ? outil.liste((q) => images[q.i]?.f === p.i) : null, h(`label`, { class: `sr`, for: `rem` }, `Ce qui doit changer`), champ) : null, lecture(p));
    }
    // une seule réponse à la fois, puis l'envoi
    const gauche = (t, f, a = {}) => h(`button`, { class: `bt v`, type: `button`, onclick: f, ...a }, t), droite = (f, ...t) => h(`button`, { class: `bt`, type: `button`, onclick: f, disabled: envoi }, ...t);
    const defaire = () => { P.forEach((x) => { if (x.i === p.i) x.r = null; }); peindre(); };
    let texte, sous = null, boutons, bas = null;
    if (fini) {
      const bilan = !decide ? `` : !ko ? (n > 1 ? `${pl(n, `pièce`)} validées` : `Pièce validée`) : !ok ? `${pl(ko, `pièce`)} à corriger` : `${ok}${NB}validée${ok > 1 ? `s` : ``}, ${ko}${NB}à corriger`;
      texte = n > 1 ? `Tout est relu, il reste à envoyer` : `Il reste à envoyer votre réponse`;
      sous = !decide ? `${chef} la reçoit et décide.` : !ko ? `${bilan}. Votre accord lance la suite.` : `${bilan}. Il vous reste ${restantes > 1 ? `deux corrections comprises` : `une correction comprise`}, celle-ci incluse.`;
      boutons = [gauche(`Modifier`, defaire), droite(envoyer, envoi ? `Envoi…` : `Envoyer à Fill`, envoi ? null : trace(FL))];
      if (!decide) boutons[1] = droite(envoyer, envoi ? `Envoi…` : `Envoyer mon avis`, envoi ? null : trace(FL));
    } else if (p.r === `accord` || pret(p)) {
      texte = p.r === `accord` ? `C’est validé` : `C’est noté`;
      boutons = [gauche(`Modifier`, defaire), droite(suivant, n - faits.length > 1 ? `Pièce suivante` : `Dernière pièce`, trace(FL))];
    } else if (p.r === `correction`) {
      texte = p.k >= 0 ? `Touchez l’image à l’endroit à changer, ou écrivez votre remarque.` : `Écrivez ce qui doit changer.`;
      boutons = [gauche(`Annuler`, defaire), p.k >= 0 ? droite(() => outil.ouvrir(p.k, null, true), `Corriger sur l’image`) : droite(ecrire, `Écrire`)];
    } else {
      texte = bloque ? `Vos deux corrections comprises sont utilisées.` : null;
      sous = bloque ? `Pour en demander une autre, écrivez-nous depuis votre espace.` : null;
      boutons = [gauche(decide ? `Je corrige` : `À revoir`, () => corriger(p), { disabled: bloque }), droite(() => { p.r = `accord`; peindre(); fil.elan(2.4); if (navigator.vibrate) navigator.vibrate(12); if (P.some((x) => !pret(x))) setTimeout(suivant, calme ? 0 : 1250); }, decide ? `Je valide` : `C’est bon pour moi`, trace(OK))];
      if (n > 2 && !faits.length) bas = h(`button`, { class: `lk`, type: `button`, onclick: () => { P.forEach((x) => { x.r = `accord`; }); peindre(); } }, `Valider les ${n}${NB}pièces`);
    }
    const garde = barre.contains(document.activeElement);
    barre.classList.toggle(`fini`, fini);
    poser(barre, erreur ? h(`p`, { class: `er`, role: `alert` }, erreur) : null, texte ? h(`p`, {}, ty(texte), sous ? h(`small`, {}, ty(sous)) : null) : null, h(`div`, {}, boutons), bas);
    if (garde) barre.querySelector(`div .bt:last-child`)?.focus({ preventScroll: true });
    hauteur();
  };
  const hauteur = () => document.documentElement.style.setProperty(`--bas`, GD() ? `0px` : `${barre.offsetHeight + 24}px`);
  addEventListener(`resize`, hauteur);
  // une remarque posée sur l'image met la pièce « à corriger » toute seule ; à la fermeture de l'image, la page se met à jour
  suivre = (ferme) => { if (!main.contains(barre)) return; points.forEach((q) => { const p = P[images.find((a) => a.nom === q.apercu)?.f ?? images[q.i]?.f]; if (q.t && p && p.r !== `correction` && !bloque) p.r = `correction`; }); peindre(); };

  const envoyer = async () => {
    envoi = true; erreur = ``; peindre();
    const aCorriger = P.some((p) => p.r === `correction`), liste = aCorriger ? outil.points().map(({ i, ...q }) => q).filter((q) => P[images.find((a) => a.nom === q.apercu)?.f]?.r === `correction`) : [];
    const texte = !aCorriger ? null : n > 1 ? P.map((p) => `${p.nom} : ${p.r === `accord` ? `d’accord` : `à corriger. ${remarque(p)}`}`).join(`\n`) : remarque(P[0]);
    try {
      const r = await appeler({ action: `repondre`, reponse: aCorriger ? `correction` : `accord`, remarque: texte?.slice(0, 4000) ?? null, points: liste.length ? liste : undefined });
      points.length = 0; garder();
      const bloc2 = (t, L) => h(`section`, { class: `f som` }, h(`div`, { class: `w` }, titreH(`h2`, t, null), h(`ol`, { class: `su` }, L.map(([a, b]) => h(`li`, {}, h(`h3`, {}, ty(a)), b ? h(`p`, {}, ty(b)) : null)))));
      const recu = bloc2(`Votre réponse`, P.map((p) => [p.nom, p.r === `accord` ? `Validée.` : remarque(p)])), espace = d.usage === `referent` ? versEspace(d) : null;
      if (!r.decision) await confirmer(d, P, `Avis envoyé`, `merci`, `${chef} le reçoit par mail et décide. Vous pouvez fermer cette page.`, null, recu);
      else if (!aCorriger) await confirmer(d, P, `C’est validé`, `Fill prend la suite`, `Un mail vous le confirme.`, espace, bloc2(`La suite`, [[d.demande.parution ? `Parution ${date(d.demande.parution)}` : `Mise en ligne`, d.demande.parution ? `Les contenus en ligne paraissent${heure(d.demande.heure)}. Pour l’impression, vous recevez les fichiers prêts.` : `Les contenus en ligne paraissent à la date prévue. Pour l’impression, vous recevez les fichiers prêts.`], [`Un mail quand c’est fait`, `Avec le lien ou les fichiers. Tout reste rangé dans votre espace.`]]));
      else await confirmer(d, P, `C’est noté`, `une nouvelle version arrive`, n > 1 && P.some((p) => p.r === `accord`) ? `Fill reprend ce qui est à corriger. Ce que vous avez validé ne change pas.` : `Fill reprend la version, vous la recevez à relire.`, espace, recu);
    } catch (e) { envoi = false; erreur = e.message; peindre(); }
  };

  const contexte = d.usage === `avis` ? `${chef} vous demande votre avis. La décision lui revient.` : d.usage === `delegation` ? `${chef} vous confie la validation. Votre réponse vaut la sienne.` : null;
  const referent = d.usage === `referent`;
  document.body.classList.toggle(`nuit`, referent);
  poser(main,
    h(`section`, { class: `f t1` }, entete(d.organisation),
      h(`div`, { class: `w` }, h(`div`, { class: `tt` }, titreH(`h1`, d.demande.titre, quand, { class: d.demande.titre.length > 34 ? `lg` : null }), contexte ? h(`p`, { class: `cx` }, ty(contexte)) : null), av),
      fil.boite, h(`div`, { class: `w le` }, bloc, h(`div`, { class: `d g` }, barre, mot))),
    referent ? autres(d) : null);
  const plus = main.querySelector(`.som`);
  if (plus && window.IntersectionObserver) new IntersectionObserver(([e]) => barre.classList.toggle(`loin`, e.isIntersecting), { rootMargin: `0px 0px -45% 0px` }).observe(plus);
  peindre(true); suivre(); fil.prete(); hauteur();
};

// le référent peut demander un avis ou confier la validation, sans créer de compte
const autres = (d) => {
  const liste = h(`ul`, { class: `iv` }), msg = h(`p`, { class: `er`, role: `alert`, hidden: true }), dire = (m) => { msg.textContent = m ?? ``; msg.hidden = !m; };
  let invitations = d.invitations ?? [];
  const peindre = () => liste.replaceChildren(...invitations.map((x) => h(`li`, {}, h(`div`, {}, h(`b`, {}, x.nom), h(`small`, {}, `${x.reponse ? (x.reponse === `accord` ? `D’accord` : `À corriger`) : x.ouvert ? (x.usage === `avis` ? `Son avis est attendu` : `Sa validation est attendue`) : `Lien expiré`}${x.remarque ? ` : « ${x.remarque} »` : ``}`)),
    !x.reponse && x.ouvert ? h(`button`, { class: `lk`, type: `button`, "aria-label": `Retirer l’invitation de ${x.nom}`, onclick: async (e) => { e.target.disabled = true; dire(); try { await appeler({ action: `retirer`, lien: x.id }); invitations = invitations.filter((y) => y.id !== x.id); peindre(); } catch (err) { e.target.disabled = false; dire(err.message); } } }, `Retirer`) : null)));
  peindre();
  const nom = h(`input`, { type: `text`, placeholder: `Son nom`, "aria-label": `Son nom`, autocomplete: `off`, maxlength: `120` }), email = h(`input`, { type: `email`, inputmode: `email`, placeholder: `Son adresse mail`, "aria-label": `Son adresse mail`, autocomplete: `off`, autocapitalize: `none`, maxlength: `254` });
  const radio = (v, t, x, c) => h(`label`, {}, h(`input`, { type: `radio`, name: `usage`, value: v, checked: c }), h(`span`, {}, h(`b`, {}, t), h(`small`, {}, x)));
  const bouton = h(`button`, { class: `bt`, type: `submit` }, `Envoyer le lien`, trace(FL));
  const form = h(`form`, { novalidate: true, onsubmit: async (ev) => {
    ev.preventDefault(); const usage = form.querySelector(`input[name=usage]:checked`)?.value;
    if (nom.value.trim().length < 2) return (dire(`Indiquez le nom de la personne.`), nom.focus());
    if (!EMAIL.test(email.value.trim())) return (dire(`Cette adresse mail n’est pas valide.`), email.focus());
    dire(); bouton.disabled = true;
    try { const r = await appeler({ action: `inviter`, usage, nom: nom.value, email: email.value }); invitations = [...invitations, { id: r.lien, usage: r.usage, nom: r.nom, fonction: null, reponse: null, ouvert: true }]; peindre(); nom.value = email.value = ``; } catch (e) { dire(e.message); }
    bouton.disabled = false;
  } }, nom, email, h(`fieldset`, { class: `mo` }, h(`legend`, { class: `sr` }, `Ce que vous attendez`), radio(`avis`, `Pour avis`, `Vous décidez ensuite.`, true), radio(`delegation`, `Pour validation`, `Sa réponse vaut la vôtre.`, false)), msg, bouton);
  return h(`section`, { class: `f som` }, h(`div`, { class: `w` }, titreH(`h2`, `Une autre personne ?`, `faites-lui relire, sans compte`), h(`div`, { class: `au` }, form, liste)));
};

// ---------- démonstration : rien n'est envoyé

const LOT = [[`post`, `voeux`, `Les vœux`], [`post`, `sapins`, `La collecte des sapins`], [`post`, `recensement`, `Le recensement`], [`affiche`, `nuit-v1`, `La Nuit de la lecture`]].map(([type, n, libelle]) => ({ type, libelle, nom: `${n}.webp`, src: `../entrer/i/${n}.webp` }));
const VOEUX = { type: `post`, nom: `publication.jpg`, src: `../entrer/i/voeux.webp`, legende: `Bon vent pour 2027 !\n\nLe maire et le conseil municipal vous présentent leurs vœux le vendredi 8 janvier à 18 h 30, à la salle du port. Un moment pour revenir sur l’année et partager la galette.\n\nOuvert à toutes et à tous.` };
const repondreDemo = async (corps) => {
  await new Promise((r) => setTimeout(r, 350));
  const usage = demo === `avis` || demo === `delegation` ? demo : `referent`;
  if (corps.action === `repondre`) return { ok: true, decision: usage !== `avis`, statut: corps.reponse === `accord` ? `validee` : `correction`, usage };
  if (corps.action === `inviter`) return { ok: true, lien: `demo-${Date.now()}`, nom: corps.nom.trim(), usage: corps.usage };
  if (corps.action === `retirer`) return { ok: true };
  const dans = (n) => { const j = new Date(); j.setDate(j.getDate() + n); return j.toISOString().slice(0, 10); };
  return {
    etat: `ouvert`, usage, nom: usage === `referent` ? `Marion Le Bihan` : `Yann Le Gall`, demandeur: `Marion Le Bihan`,
    organisation: `Commune de Lanvizec`, cible: `c`, expire: dans(7), espace: `..`,
    demande: { titre: `Les vœux du maire`, parution: `2027-01-04`, heure: `10:00`, corrections_restantes: 2 },
    version: {
      numero: 1, date: dans(0), note: `Le voilier vient de votre photothèque. Dites-nous si vous préférez une vue du port.`,
      fichiers: demo === `une` ? [VOEUX] : demo === `lot` ? LOT : [
        VOEUX,
        { type: `web`, nom: `actualite-site`, contenu: { titre: `Les vœux à la population, vendredi 8 janvier`, chapo: `Le maire et le conseil municipal présentent leurs vœux à 18 h 30, à la salle du port.`, corps: [`Un moment pour revenir sur l’année écoulée, présenter les projets de 2027 et partager la galette.`, `La salle ouvre à 18 h. L’entrée est libre, le parking du port reste accessible toute la soirée.`] } },
      ],
    },
    invitations: [],
  };
};


// ---------- départ

(async () => {
  if (demo == null && !JETON.test(jeton)) return fermes.inconnu();
  if (demo && fermes[demo]) return afficher({ etat: demo, usage: `referent`, organisation: `Commune de Lanvizec`, demande: { titre: `Les vœux du maire` }, espace: `..` });
  try { afficher(await appeler({ action: `lire` })); } catch (e) {
    page(``, `Connexion impossible`, `la version n’a pas pu s’ouvrir`, `Vérifiez votre connexion, puis réessayez.`, h(`button`, { class: `bt`, type: `button`, onclick: () => location.reload() }, `Réessayer`));
  }
})();
