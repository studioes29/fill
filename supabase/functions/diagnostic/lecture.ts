// Lecture d'un site pour le bilan. Règle unique : on n'affirme que ce qu'une page a prouvé (titre, date et lien à l'appui).
// Ce qui ne se lit pas est dit « non lu », jamais « absent ». Fonctions pures, testées dans supabase/tests/lecture.test.mjs.

export type Lien = { url: string; texte: string; pos: number; fin: number; dedans: string; alt: string };
export type Page = { url: string; html: string };
export type Fiche = { titre: string; lien: string; debut?: string; fin?: string; lieu?: string; heure?: string; resume?: string };

const JOUR = 864e5;
const ENT: Record<string, string> = { amp: "&", nbsp: " ", quot: '"', apos: "’", rsquo: "’", lsquo: "‘", laquo: "«", raquo: "»", hellip: "…", ndash: "-", mdash: "-", eacute: "é", egrave: "è", ecirc: "ê", agrave: "à", acirc: "â", ccedil: "ç", ocirc: "ô", ucirc: "û", ugrave: "ù", icirc: "î", iuml: "ï", euml: "ë", Eacute: "É", Egrave: "È", Agrave: "À", oelig: "œ", deg: "°", euro: "€", lt: "<", gt: ">" };
export const entites = (t: string) => t.replace(/&#x([0-9a-f]+);/gi, (_, h) => sur(parseInt(h, 16))).replace(/&#(\d+);/g, (_, n) => sur(+n)).replace(/&([a-z]+);/gi, (m, n) => ENT[n] ?? m);
const sur = (n: number) => (n === 8211 || n === 8212 ? "-" : n === 39 ? "’" : n > 31 && n < 0x10ffff ? String.fromCodePoint(n) : " ");
export const net = (h: string) => entites(h.replace(/<(script|style|svg|noscript)\b[\s\S]*?<\/\1>/gi, " ").replace(/<!--[\s\S]*?-->/g, " ").replace(/<[^>]+>/g, " ")).replace(/[\u00a0\u202f]/g, " ").replace(/\s+/g, " ").trim();
export const plat = (t: string) => t.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/œ/g, "oe").replace(/’/g, "'");
const iso = (d: Date) => d.toISOString().slice(0, 10);
const d0 = (s: string) => new Date(s + "T00:00:00Z");

/** Page allégée une fois pour toutes : scripts, styles, dessins et images en ligne retirés, données déclarées gardées. */
export function alleger(h: string): string {
  const parts: string[] = [], memo = new Map<string, number>(); let i = 0; const bas = h.toLowerCase(), n = h.length;
  while (i < n) {
    let k = n, fin = "", garde = false;
    for (const [d, f] of [["<script", "</script>"], ["<style", "</style>"], ["<svg", "</svg>"], ["<!--", "-->"], ["<noscript", "</noscript>"]]) { const p = proch(d, i); if (p < k) { k = p; fin = f; garde = d === "<script"; } }
    parts.push(h.slice(i, k)); if (k >= n) break;
    let e = bas.indexOf(fin, k + 4); e = e < 0 ? n : e + fin.length;
    if (garde && /^[^>]{0,120}ld\+json/i.test(h.slice(k, k + 140))) parts.push(h.slice(k, e)); else parts.push(" ");
    i = e;
  }
  function proch(d: string, a: number) { const c = memo.get(d); if (c !== undefined && c >= a) return c; const p = bas.indexOf(d, a), v = p < 0 ? n : p; memo.set(d, v); return v; }
  return parts.join("").replace(/\s(?:srcset|sizes|data-(?!date|time)[\w-]+|style|class|onclick|decoding|loading)=("[^"]*"|'[^']*')/gi, "").replace(/\s{2,}/g, " ").slice(0, 700_000);
}

/* ---------- dates françaises ---------- */
const M = "janvier|janv|jan|fevrier|fevr|fev|mars|mar|avril|avr|mai|juin|juillet|juil|aout|septembre|sept|sep|octobre|oct|novembre|nov|decembre|dec";
const NM: Record<string, number> = { jan: 1, fev: 2, mar: 3, avr: 4, mai: 5, jui: 6, juil: 7, aou: 8, sep: 9, oct: 10, nov: 11, dec: 12 };
const mois = (s: string) => (s.startsWith("juil") ? 7 : NM[s.slice(0, 3)]);
const an = (s?: string) => { if (!s) return 0; const n = +s.replace(/\D/g, ""); return n < 100 ? 2000 + n : n; };
const jour = (a: number, m: number, j: number) => { const d = new Date(Date.UTC(a, m - 1, j)); return d.getUTCMonth() === m - 1 && a > 2005 && a < 2040 ? iso(d) : null; };
/** Première date (ou période) écrite dans un texte. `sens` : année absente, on prend la date la plus proche vers l'avenir (agenda) ou le passé (actualité). */
export function periode(texte: string, auj: string, sens: "avenir" | "passe" = "avenir"): { debut: string; fin: string; an: boolean } | null {
  const t = plat(texte).replace(/\b1\s?er\b/g, "1").replace(/\b(publie|mis en ligne|mis a jour|modifie)( le)?\s*:?\s*[\d/. ]{6,12}/g, " ").replace(/\b(lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche|(lun|mer|jeu|ven|sam|dim|mar(?=\.? \d))\b)\.?,?\s*/g, "").replace(/\s+/g, " ");
  // année sur quatre chiffres, ou sur deux si un point ou une apostrophe l'annonce (« 23 décembre .26 ») : « 10 oct 31 déc » n'est pas 2031
  const A = "(?:\\s*,?\\s*(20\\d{2}|(?<=\\s|\\w)[.']\\s?\\d{2})(?![\\d:h]|\\s*h\\b))?";
  const deduit = (m: number, j: number) => {
    const y = +auj.slice(0, 4), c = [y - 1, y, y + 1].map((a) => jour(a, m, j)).filter(Boolean) as string[];
    if (sens === "passe") return c.filter((x) => x <= auj).pop() ?? null;
    const lim = iso(new Date(d0(auj).getTime() - 45 * JOUR)); return c.find((x) => x >= lim) ?? null;
  };
  const JS = ["dim", "lun", "mar", "mer", "jeu", "ven", "sam"], brut = plat(texte).replace(/\s+/g, " ");
  const jourOk = (d: string) => { const m = brut.match(new RegExp(`\\b(lun|mar|mer|jeu|ven|sam|dim)[a-z]*\\.?,?\\s*(?:le\\s*)?0?${+d.slice(8)}(?:\\s?er)?\\s+(?:${M})`)); return !m || m[1] === JS[d0(d).getUTCDay()]; };
  const cands: { i: number; debut: string; fin: string; an: boolean }[] = [];
  const garde = (i: number, a: string | null, b: string | null, y: boolean) => { if (a && b && b >= a && (y || (jourOk(a) && jourOk(b)))) cands.push({ i, debut: a, fin: b, an: y }); };
  // période : « du 3 au 5 janvier 2027 », « 12 > 14 mars », « du 1 décembre .26 au 31 décembre .26 », « 10 oct 31 déc »
  for (const m of t.matchAll(new RegExp(`(?<![\\d/.])(\\d{1,2})\\s*(?:(${M})\\b\\.?${A})?\\s*(?:au|>|-|→|et|a)?\\s*(?<!\\d)(\\d{1,2})\\s+(${M})\\b\\.?${A}`, "g"))) {
    if (!m[2] && !/^\d+\s*(au|>|-|→|et|a)/.test(m[0])) continue;
    const m2 = mois(m[5]), y2 = an(m[6]), m1 = m[2] ? mois(m[2]) : m2, y1 = an(m[3]) || (y2 ? (m1 > m2 ? y2 - 1 : y2) : 0);
    if (y1 && y2) garde(m.index!, jour(y1, m1, +m[1]), jour(y2, m2, +m[4]), true);
    else if (!y1 && !y2) { const f = deduit(m2, +m[4]); if (f) garde(m.index!, jour(+f.slice(0, 4) - (m1 > m2 ? 1 : 0), m1, +m[1]), f, false); }
  }
  for (const m of t.matchAll(new RegExp(`(?<![\\d/.])(\\d{1,2})\\s*(${M})\\b\\.?${A}`, "g"))) {
    const y = an(m[3]), d = y ? jour(y, mois(m[2]), +m[1]) : deduit(mois(m[2]), +m[1]); garde(m.index!, d, d, !!y);
  }
  for (const m of t.matchAll(/(?<![\d/.])([0-3]?\d)([/.-])([01]?\d)\2((?:20)?\d{2})(?!\d)/g)) { const d = jour(an(m[4]), +m[3], +m[1]); garde(m.index!, d, d, true); }
  for (const m of t.matchAll(/(?<!\d)(20\d{2})-(\d{2})-(\d{2})(?!\d)/g)) { const d = jour(+m[1], +m[2], +m[3]); garde(m.index!, d, d, true); }
  if (!cands.length) return null;
  cands.sort((a, b) => a.i - b.i || +(b.debut !== b.fin) - +(a.debut !== a.fin) || b.fin.localeCompare(a.fin));
  const { debut, fin, an: y } = cands[0];
  return { debut, fin, an: y };
}

/* ---------- liens et rubriques ---------- */
export function liens(p: Page): Lien[] {
  const h = p.html.replace(/<!--[\s\S]*?-->/g, (x) => " ".repeat(x.length)).replace(/<(script|style)\b[\s\S]*?<\/\1>/gi, (x) => " ".repeat(x.length));
  const o: Lien[] = [];
  for (const m of h.matchAll(/<a\b([^>]*)>([\s\S]*?)<\/a>/gi)) {
    const hr = m[1].match(/href\s*=\s*(?:"([^"]*)"|'([^']*)')/i); const l = (hr?.[1] ?? hr?.[2] ?? "").trim();
    if (!l || /^(#|mailto|tel|javascript)/i.test(l)) continue;
    let u: URL; try { u = new URL(entites(l), p.url); } catch { continue; }
    if (!/^https?:$/.test(u.protocol)) continue; u.hash = "";
    const att = (n: string, s: string) => entites(s.match(new RegExp(`\\b${n}\\s*=\\s*"([^"]*)"`, "i"))?.[1] ?? "");
    const texte = net(m[2]) || att("aria-label", m[1]) || (/<img/i.test(m[2]) ? "" : att("title", m[1]));
    o.push({ url: u.href, texte: texte.trim(), pos: m.index!, fin: m.index! + m[0].length, dedans: m[2], alt: att("alt", m[2]) });
  }
  return o;
}
const domaine = (h: string) => h.replace(/^www\./, "").split(".").slice(-2).join(".");
const memeSite = (u: string, b: string) => domaine(new URL(u).hostname) === domaine(new URL(b).hostname);
const cle = (u: string) => u.replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, "");
const FICHIER = /\.(pdf|jpe?g|png|webp|gif|svg|docx?|xlsx?|zip|ics|xml|css|js|mp[34])(\?|$)/i;
const chemin = (u: string) => { try { return plat(decodeURIComponent(new URL(u).pathname)); } catch { return plat(new URL(u).pathname); } };
const dernier = (u: string) => (chemin(u).split("/").filter(Boolean).pop() ?? "").replace(/\.(html?|php|aspx)$/, "");

export type Genre = "actu" | "agenda" | "bulletin" | "lettre";
const R: Record<Genre, { t: RegExp; s: RegExp; non: RegExp }> = {
  actu: { t: /^(voir |consulter |lire )?(toute?s? )?(les |l')?(actualites?|actus?|news(room)?|blog|nouvelles|breves|a la une|infos?|le journal|journal)( (de la|du|de) (ville|commune|mairie|moment))?$|(toutes? (les |l')?(actualites?|actus?|infos))|^plus d'(actualites?|actus?)/, s: /(^|[\d_-])(actualites?|actus?|news|newsroom|latest-news|blog|toute-lactualite|toutes-les-actualites|a-la-une|journal)([\d_-]|$)/, non: /(rss|feed|archive|categor|tag|newsletter|municipal|bulletin|magazine)/ },
  agenda: { t: /^(voir |consulter )?(tou[st]e?s? )?(les |l'|le )?(agenda|evenements?|manifestations|calendrier|rendez-vous|prochains? (evenements?|rendez-vous)|que faire|sorties?)( .{0,30})?$|tou[ts] (l'agenda|les (evenements?|rendez-vous))/, s: /(^|[\d_-])(agenda(s)?|evenements?|events?|manifestations|calendrier|calendar)([\d_-]|$)/, non: /(organiser|communiquer|annoncer|signaler|declarer|proposer|associatif|demande|location|marches?-publics|scolaire|collecte|dechets|service|salle|rss|\bpro\b|espace|reserv|en rendez-vous|prendre)/ },
  bulletin: { t: /(bulletins?( municipa(l|ux)| communa(l|ux)| d'informations?)?|magazine|\bmag\b|publications?|kiosque|journal (municipal|communal|de la ville)|gazette|documentheque)/, s: /(bulletin|magazine|(^|-)mag(-|$)|publications?|kiosque|documentheque|journal-municipal|imagazine)/, non: /(publicite|actes?\b|legale?|affichage|marches|deliberation|arrete|proposer|proposition|abonne|avis|enquete|recueil|domaine|rapport|audio|annuaire|video|photo)/ },
  lettre: { t: /(newsletter|lettre d'infos?(rmations?)?|infolettre|lettre numerique|s'abonner a la lettre)/, s: /(newsletter|lettre-?d-?info|lettredinformations?|infolettre)/, non: /(politique|confidentialite|desinscri|desabonn)/ },
};
/** Pages de rubrique, de la plus à la moins probable. Un article n'est jamais pris pour une rubrique. */
export function rubriques(p: Page, L: Lien[], g: Genre, max = 1): string[] {
  const r = R[g], vus = new Map<string, number>();
  L.forEach((l, i) => {
    if (!memeSite(l.url, p.url) || FICHIER.test(l.url) || cle(l.url) === cle(p.url)) return;
    const t = plat(l.texte).replace(/[^\w\s'@/-]/g, " ").replace(/\s+/g, " ").trim(), s = dernier(l.url), u = new URL(l.url);
    if (r.non.test(t) || r.non.test(s) || t.length > 60) return;
    const et = r.t.test(t), es = r.s.test(s);
    if (!et && !es) return;
    if (g === "actu" && !es && !/actu/.test(chemin(l.url)) && !et) return;
    let n = (et ? 4 : 0) + (es ? 3 : 0) + (/^(voir |consulter )?tou/.test(t) ? 1.5 : 0) - Math.max(0, s.split("-").length - 4) * 1.5 - (u.search.length > 1 ? 2 : 0) - i / 5000;
    if (new URL(l.url).hostname.replace(/^www\./, "") !== new URL(p.url).hostname.replace(/^www\./, "")) n -= 2;
    if (g === "bulletin") n += /(bulletin|magazine|\bmag\b)/.test(t + " " + s) ? 2 : 0;
    if (g === "agenda" && /agenda/.test(t + s)) n += 1;
    if (n < 2.5) return;
    vus.set(l.url, Math.max(vus.get(l.url) ?? -9, n));
  });
  const res: string[] = [], c = new Set<string>();
  for (const [u] of [...vus].sort((a, b) => b[1] - a[1])) { if (c.has(cle(u))) continue; c.add(cle(u)); res.push(u); if (res.length >= max) break; }
  return res;
}

/* ---------- fiches d'une liste (articles ou événements) ---------- */
const SEG = { actu: /^(\d+-)?(actualites?|actus?|news|blog|articles?|breves?|a-la-une|latest-news|toutes-les-actualites|en-ce-moment|nw)(-\d+)?$/, agenda: /^(\d+-)?(evenements?|events?|agenda|manifestations?|rdv|calendrier|ev|sortir|spectacles?)(-\d+)?$/ };
const RUB = /^(\d+-)?(toutes?-(les-|l-)?)?(actualites?|actus?|agendas?|evenements?|publications?|kiosque|a-la-une|webcams?|les-webcams|contact|newsletters?)(-\d+)?$/;
const VIDE = /^((en |plus )?(savoir plus|de details)( !)?|plus d'infos.*|visionner|lire( la suite| plus| l'article)?.{0,3}|voir( plus| la suite| le detail)?|decouvrir|plus d'infos?|details?|suite|consulter|agrandir.*|\+|>|image|photo|image cassee|facebook|partager.*|suite\.*|(le |du )?\d{1,2}[\/ ].{0,24})$/;
export type Carte = { url: string; titre: string; bloc: string; htm: string };
export function cartes(p: Page, L: Lien[], g: "actu" | "agenda", rubrique?: string | null, menu?: Lien[]): Carte[] {
  const n = lire(p, L, g, rubrique);
  if (n.length >= 2 || !menu) return n;
  // adresses sans motif reconnaissable : on garde les liens qui n'existent que sur cette page, hors menu, pied et partages
  const m = new Set(menu.map((l) => cle(l.url))), h = p.html, i0 = Math.max(0, h.search(/<(main|h1)[\s>]/i)), pied = h.search(/<footer[\s>]/i);
  const res = L.filter((l) => l.pos > i0 && (pied < i0 || l.pos < pied) && !m.has(cle(l.url)) && memeSite(l.url, p.url) && !FICHIER.test(l.url) && new URL(l.url).pathname.length > 6 && new URL(l.url).search.length < 2
    && !/\/(page|categor[a-z]*|tag|theme|author|print|proposer[^/]*|deliberations?[^/]*)(\/|$)/i.test(new URL(l.url).pathname) && !RUB.test(dernier(l.url)));
  return res.length ? [...n, ...grouper(p, res)] : n;
}
function lire(p: Page, L: Lien[], g: "actu" | "agenda", rubrique?: string | null): Carte[] {
  const base = rubrique ? chemin(rubrique).replace(/\/$/, "") : "";
  const ok = L.filter((l) => {
    if (!memeSite(l.url, p.url) || FICHIER.test(l.url) || cle(l.url) === cle(p.url) || (rubrique && cle(l.url) === cle(rubrique))) return false;
    const c = chemin(l.url), s = c.split("/").filter(Boolean);
    if (/^(page|categor|category|tag|theme|author|auteur|feed|rss)/.test(s[s.length - 2] ?? "") || /^page-?\d*$/.test(s[s.length - 1] ?? "") || (/^\d+$/.test(s[s.length - 1] ?? "") && l.texte.length < 6)) return false;
    if (s.some((x) => /^(categor|thematique|type-)/.test(x))) return false;
    if (/^(proposer|proposition|organiser|soumettre|demande)-/.test(s[s.length - 1] ?? "") || RUB.test(s[s.length - 1] ?? "")) return false;
    if (new URL(l.url).search.length > 1 && !/[?&](id|idpage|tx_)/i.test(l.url)) return false;
    if (g === "actu" && /^\/?(\w\w\/)?20\d{2}\/\d{2}\/(\d{2}\/)?[^/]{6,}/.test(c.slice(1))) return true;
    if (s.slice(0, -1).some((x) => SEG[g].test(x)) && (s[s.length - 1].length > 4 || l.texte.length > 5)) return true;
    return !!base && base.length > 1 && c.startsWith(base + "/") && (s[s.length - 1].length > 6 || l.texte.length > 5);
  });
  return grouper(p, ok);
}
function grouper(p: Page, ok: Lien[]): Carte[] {
  // liens d'une même fiche regroupés ; le bloc va de la fin de la fiche précédente au début de la suivante
  const gr: { url: string; ls: Lien[] }[] = [];
  for (const l of ok) { const d = gr[gr.length - 1]; if (d && cle(d.url) === cle(l.url)) d.ls.push(l); else gr.push({ url: l.url, ls: [l] }); }
  const vus = new Set<string>(), res: Carte[] = [];
  gr.forEach((x, i) => {
    if (vus.has(cle(x.url))) return; vus.add(cle(x.url));
    const a = x.ls[0], z = x.ls[x.ls.length - 1], fin = Math.min(gr[i + 1]?.ls[0].pos ?? z.fin + 700, z.fin + 700), deb = Math.max(gr[i - 1] ? gr[i - 1].ls[gr[i - 1].ls.length - 1].fin : 0, a.pos - 700);
    const dans = x.ls.map((l) => l.dedans).join(" "), blocLiens = p.html.slice(a.pos, z.fin);
    const hn = [...(blocLiens + p.html.slice(z.fin, fin)).matchAll(/<h[1-6][^>]*>([\s\S]*?)<\/h[1-6]>/gi)].map((m) => net(m[1])).find((t) => t.length > 3 && !VIDE.test(plat(t)));
    const hav = [...p.html.slice(deb, a.pos).matchAll(/<h[2-6][^>]*>([\s\S]*?)<\/h[2-6]>/gi)].map((m) => net(m[1])).pop();
    let tx = x.ls.map((l) => l.texte).filter((t) => t.length > 5 && !VIDE.test(plat(t))).sort((q, r) => q.length - r.length)[0];
    // un lien qui contient le titre puis le résumé : on garde le premier morceau
    if (tx && tx.length > 70) { const s1 = dans.split(/<[^>]+>/).map(net).find((t) => t.length > 21 && t.length < 90 && !VIDE.test(plat(t)) && !/^[\d\s./]+/.test(t)); if (s1 && tx.includes(s1)) tx = s1; }
    const hd = [...dans.matchAll(/<h[1-6][^>]*>([\s\S]*?)<\/h[1-6]>/gi)].map((m) => net(m[1])).find((t) => t.length > 3);
    const titre = ((hd && !VIDE.test(plat(hd)) ? hd : null) ?? tx ?? hn ?? hav ?? "").replace(/^(actualit[ée]s?|agenda)\s+/i, "").replace(/^(le\s+)?\d{2}\/\d{2}\/\d{4}\s+/i, "").replace(/\s+(lire l.article|lire la suite|en savoir plus)\.?$/i, "");
    // la date se cherche d'abord dans les liens, puis juste après, puis juste avant
    const b1 = net(blocLiens) + " " + [...blocLiens.matchAll(/datetime=["'](20\d{2}-\d{2}-\d{2})/gi)].map((m) => m[1]).join(" ");
    res.push({ url: x.url, titre: titre.slice(0, 160), bloc: b1, htm: net(p.html.slice(z.fin, fin)).slice(0, 220) + " ¦ " + net(p.html.slice(deb, a.pos)).slice(-160) });
  });
  return res;
}
/** Date d'une carte, seulement si elle est écrite dans la carte elle-même. */
export const dateCarte = (c: Carte, auj: string, sens: "avenir" | "passe") => {
  const sans = c.titre.length > 12 ? c.bloc.split(c.titre).join(" ") : c.bloc;   // une date dans le titre d'un article n'est pas sa date de publication
  return periode(sans, auj, sens) ?? (sens === "avenir" ? periode(c.bloc, auj, sens) : null);
};

/* ---------- page d'une fiche : titre, dates, lieu ---------- */
const meta = (h: string, n: string) => { const m = h.match(new RegExp(`<meta[^>]+(?:property|name)=["']${n}["'][^>]*>`, "i"))?.[0]; return m ? entites(m.match(/content=(?:"([^"]*)"|'([^']*)')/i)?.slice(1).find(Boolean) ?? "").trim() : ""; };
/** Titre présentable : sans séparateur de fichier, sans suffixe de site, sans tout en capitales. */
export const propre = (t: string) => {
  let x = t.replace(/_/g, " ").replace(/oe(?=u)/g, "œ").replace(/Oe(?=u)/g, "Œ").split(/\s\|\s/)[0].replace(/\s+[·•]\s+/g, ", ").replace(/\s+/g, " ").trim().replace(/(?<!\.)\.$/, "").replace(/\s*(\.{3}|…)$/, "…");
  if (x.length > 8 && x === x.toUpperCase()) x = x.charAt(0) + x.slice(1).toLowerCase();
  return x.replace(/\s+([:;!?»])/g, "\u00a0$1").replace(/([«])\s+/g, "$1\u00a0");
};
export function titrePage(h: string): string {
  const og = meta(h, "og:title"), t = net(h.match(/<title[^>]*>([\s\S]*?)<\/title>/i)?.[1] ?? "");
  const h1 = [...h.matchAll(/<h1[^>]*>([\s\S]*?)<\/h1>/gi)].map((m) => net(m[1])).find((x) => x.length > 3 && x.length < 170) ?? "";
  const court = (x: string) => x.split(/\s+[|·»–—]\s+|\s+-\s+(?=[^-]*$)/)[0].trim();
  if (h1 && plat(og + " " + t).includes(plat(h1).slice(0, 24))) return h1;
  return court(og || t) || h1;
}
export function datePublication(h: string, auj: string): string | null {
  const m = h.match(/article:published_time["']\s+content=["'](20\d{2}-\d{2}-\d{2})/i) ?? h.match(/content=["'](20\d{2}-\d{2}-\d{2})[^"']*["']\s+property=["']article:published_time/i) ?? h.match(/"datePublished"\s*:\s*"(20\d{2}-\d{2}-\d{2})/i)
    ?? h.match(/itemprop=["']datePublished["'][^>]*(?:content|datetime)=["'](20\d{2}-\d{2}-\d{2})/i);
  if (m && m[1] <= auj) return m[1];
  const t = corps(h).slice(0, 1500), p = plat(t).match(/(publie|mis en ligne|poste|ecrit|date de publication)[^.]{0,30}/);
  const d = p ? periode(p[0] + t.slice(plat(t).indexOf(p[0]) + p[0].length, plat(t).indexOf(p[0]) + p[0].length + 20), auj, "passe") : null;
  if (d?.an && d.debut <= auj) return d.debut;
  // une date seule, en chiffres, juste sous le titre
  const ti = titrePage(h), k = t.slice(0, 260).split(ti).join(" ").match(/(?<![\d/.])(\d{2})[/.](\d{2})[/.](20\d{2})(?![\d/])/), j = k ? jour(+k[3], +k[2], +k[1]) : null;
  return j && j <= auj && /<h1[\s>]/i.test(h) ? j : null;
}
const corps = (h: string) => { const i = h.search(/<h1[\s>]/i); return net((i > 0 ? h.slice(i) : h.replace(/<(header|nav)\b[\s\S]*?<\/\1>/gi, " ")).replace(/<(footer|nav|aside)\b[\s\S]*?<\/\1>/gi, " ")); };
type Ev = { debut: string; fin: string; heure?: string; lieu?: string; titre?: string };
export function schema(h: string): Ev[] {
  const out: Ev[] = [];
  const v = (o: any, p = 0) => {
    if (!o || typeof o !== "object" || p > 7) return;
    if (Array.isArray(o)) return void o.slice(0, 200).forEach((x) => v(x, p + 1));
    if (/Event$/.test([o["@type"]].flat().join(" ")) && /^\d{4}-\d{2}-\d{2}/.test(o.startDate ?? "")) {
      const he = o.startDate.match(/T(\d{2}):(\d{2})/), f = /^\d{4}-\d{2}-\d{2}/.test(o.endDate ?? "") ? o.endDate.slice(0, 10) : o.startDate.slice(0, 10), l = [o.location].flat()[0];
      out.push({ debut: o.startDate.slice(0, 10), fin: f, titre: typeof o.name === "string" ? net(o.name) : undefined, heure: he && he[1] !== "00" ? `${+he[1]} h${he[2] === "00" ? "" : " " + he[2]}` : undefined, lieu: typeof l?.name === "string" ? net(l.name).slice(0, 60) : undefined });
    }
    Object.values(o).forEach((x) => v(x, p + 1));
  };
  for (const m of h.matchAll(/<script[^>]+ld\+json[^>]*>([\s\S]*?)<\/script>/gi)) { try { v(JSON.parse(m[1].trim())); } catch { /* bloc illisible */ } }
  return out;
}
/** Résumé tiré de la page : description si elle parle bien du sujet, sinon rien. */
export function resume(h: string, titre: string): string {
  const d = (meta(h, "og:description") || meta(h, "description")).replace(/\s+/g, " ").trim();
  if (d.length < 40 || plat(d).startsWith("bienvenue")) return "";
  const mots = plat(titre).split(/\W+/).filter((x) => x.length > 4), dd = plat(d);
  if (mots.length && !mots.some((x) => dd.includes(x)) && !/\d/.test(d)) return "";
  const s = d.match(/^.{30,190}?[.!?](?=\s|$)/)?.[0] ?? "";
  return s && !/[<>{}[\]]|\.\.\./.test(s) ? s : "";
}
/** Heure et lieu, seulement s'ils suivent de près la date de l'événement. */
export function heureLieu(h: string, debut: string): { heure?: string; lieu?: string } {
  const [y, m, j] = debut.split("-").map(Number), nm = ["janvier", "f[ée]vrier", "mars", "avril", "mai", "juin", "juillet", "ao[uû]t", "septembre", "octobre", "novembre", "d[ée]cembre"][m - 1];
  const re = new RegExp(`(?<!\\d)0?${j}(?:er)?\\s+${nm}(?:\\s+${y})?|(?<!\\d)${String(j).padStart(2, "0")}/${String(m).padStart(2, "0")}/${y}`, "i");
  for (const t of [meta(h, "og:description"), meta(h, "description"), corps(h).slice(0, 2500)]) {
    const d = t.match(re); if (!d) continue;
    const ap = t.slice(d.index! + d[0].length, d.index! + d[0].length + 130).replace(/publi[ée].*/i, ""), k = ap.match(/^[^.!?]{0,60}?(?<![\d/])(\d{1,2})\s?[hH:]\s?(\d{2})?(?!\d)/);
    if (!k || +k[1] < 7 || +k[1] > 23 || (k[2] && +k[2] > 59)) continue;
    const heure = `${+k[1]} h${k[2] && k[2] !== "00" ? " " + k[2] : ""}`, re2 = ap.slice(k[0].length);
    const l = re2.match(/^\s*,?\s*(?:au|à la|à l['’]\s?|à)\s*((?:la |le |l['’])?(?:espace|salle|centre|h[ôo]tel|m[ée]diath[èe]que|mairie|th[ée][âa]tre|[ée]glise|chapelle|halle|parc|gymnase|complexe|maison|place|stade|foyer|cin[ée]ma|mus[ée]e|port)[^.,;:!?()/|]{0,48})/i) ?? ap.match(/\bLieu\s*:?\s*([A-ZÉÈÀ][^.,;:!?()/|]{2,40}?)(?=\s+(?:[A-Z]{4,}|T[ée]l|Contact|Tarif|Organis|Entr[ée]e|Plan)|$|[.,;])/);
    const lieu = l?.[1].split(/\s(?=(?:Comme|Le|La|Les|Un|Une|Des|Ce|Cette|Venez|Entr[ée]e|Tarifs?|Gratuit|Ouvert|Pour|Dans|Avec|Nous|Vous|Au|Organis|Infos?|Informations?|R[ée]serv|Publi|Contact|T[ée]l|Plan|Partager|Retour|Ajouter)[\wé]*(?:\s|$))/)[0].trim();
    return { heure, lieu: lieu && lieu.length > 4 ? lieu : undefined };
  }
  return {};
}
export function evenement(p: Page, auj: string, c?: Carte): Fiche | null {
  const s = schema(p.html), titre = titrePage(p.html) || c?.titre || "";
  if (!titre || titre.length < 4) return null;
  const dc0 = c ? dateCarte(c, auj, "avenir") : null, ds = s.length === 1 ? s[0] : s.find((x) => x.titre && plat(x.titre) === plat(titre));
  const t = corps(p.html).slice(0, 700), dp0 = periode(t, auj, "avenir"), a0 = +auj.slice(0, 4), annees = [...(titre + " " + t).matchAll(/(?<!\d)(20[0-3]\d)(?!\d)/g)].map((m) => +m[1]);
  // une date sans année ne vaut que si elle est proche et si rien sur la page ne parle d'une année passée
  const pub = datePublication(p.html, auj), vieux = !!pub && (d0(auj).getTime() - d0(pub).getTime()) / JOUR > 240, ti = titre.match(/(?<!\d)20[0-3]\d(?!\d)/g);
  const proche = (x: { debut: string; an: boolean } | null) => !!x && (x.an || (!vieux && !(ti && !ti.includes(x.debut.slice(0, 4))) && (d0(x.debut).getTime() - d0(auj).getTime()) / JOUR < 120 && !(annees.some((n) => n < a0) && !annees.some((n) => n >= a0))));
  const dp = proche(dp0) ? dp0 : null;
  const dc = proche(dc0) ? dc0 : null;
  // la date de la liste fait foi si la page la confirme ; sinon les données déclarées par le site, sinon une date écrite avec son année
  const d = ds ?? (dc && dp && dc.fin === dp.fin ? dp : dc?.an ? dc : dp?.an ? dp : dc ?? dp);
  if (!d) return null;
  const hl = heureLieu(p.html, d.debut);
  return { titre: propre(titre), lien: p.url, debut: d.debut, fin: d.fin, heure: ds?.heure ?? hl.heure, lieu: ds?.lieu ?? hl.lieu, resume: resume(p.html, titre) || undefined };
}

/* ---------- bulletin ---------- */
const NUM = /(bulletin|magazine|\bmag\b|[a-z]{3,}mag\b|gazetenn|\bmag\+?[-_ ]?\d|journal (municipal|communal|de la ville)|gazette|\bn\s?[°o]\s?\d{1,3}\b|\bn\s?\d{2,3}(?!\d)|\bnum(ero)?\s?\d{1,3}\b)/;
const LECTEUR = /(calameo|issuu|fliphtml5|yumpu|flipsnack|joomag|flowpaper|heyzine|publuu|pubhtml5|fliphtml|madmagz)/i;
const HORSB = /(conseil|\bcm\b|\bcr\b|\bpv\b|compte|arrete|\bavis\b|liste|offre|affiche|flyer|inscription|fiche|horaire|registre|menu|dossier)/;
const PASB = /(libre expression|tribune|propos(er|ition)|article pour|publicite|annonceur|regie|abonn|reglement|calendrier de|formulaire|enquete|pub-|tarif|\bplan\b|\bguide\b|archives?|dicrim|plu\b|deliberation|proces|budget|rapport|menu|agenda|programme)/;
const MOISAN = new RegExp(`(?<![a-z])(${M}|printemps|ete|automne|hiver)\\s*20[12]\\d`);
const SAIS: Record<string, number> = { printemps: 4, ete: 7, automne: 10, hiver: 1 };
export type Numero = { nom: string; lien: string; num?: number; an?: number; mois?: number; pub?: string; approx?: boolean };
export function numeros(p: Page, L: Lien[], rubrique = false): Numero[] {
  const y = new Date().getUTCFullYear(), r: Numero[] = [], vus = new Set<string>();
  L.forEach((l) => {
    const pdf = /\.pdf(\?|$)/i.test(l.url), lec = LECTEUR.test(l.url), int = memeSite(l.url, p.url) && !FICHIER.test(l.url);
    if (!pdf && !lec && !int) return;
    let f = ""; try { f = decodeURIComponent(new URL(l.url).pathname.split("/").filter(Boolean).pop() ?? ""); } catch { /* nom illisible */ }
    f = f.replace(/\.[a-z0-9]{2,4}$/i, "").replace(/[-_+]+/g, " ").trim();
    const gen = !l.texte || VIDE.test(plat(l.texte)) || /^(t[ée]l[ée]charger|lire|voir|consulter|ouvrir|feuilleter|pdf)\b/i.test(l.texte) || l.texte.length < 4;
    const lib = gen ? (lec || /\d/.test(l.alt) && !/\d/.test(f) ? l.alt || f : f) : l.texte, tout = plat((lec ? "" : f) + " " + (gen ? (lib === f ? "" : l.alt) : l.texte)).trim();
    if (PASB.test(tout) || !(NUM.test(tout) || (rubrique && pdf && /[a-z]{4,}\s\d{2,3}(?!\d)/.test(tout)) || (rubrique && (lec || pdf) && MOISAN.test(tout)) || (gen && pdf && MOISAN.test(tout) && f.split(" ").length <= 5 && !HORSB.test(tout) && /(publications?|magazine|bulletin|\bmag\b|journal|feuilleter)/.test(plat(net(p.html.slice(Math.max(0, l.pos - 900), l.fin + 400))))))) return;
    const n = tout.match(/(?:\bn\s?[°o]?\s*|numero\s?|num\s?|#\s?|mag\+?\s?|gazetenn\s?|mer\s{1,3}|^[a-z]{4,}\s)(\d{1,3})(?!\d|\s?\/)/), num = n ? +n[1] : undefined;
    const ans = [...tout.matchAll(/(?<!\d)(20[12]\d)(?!\d)/g)].map((m) => +m[1]).filter((a) => a <= y + 1), annee = ans.length ? Math.max(...ans) : undefined;
    // un vrai numéro : un fichier ou une liseuse, ou une page portant un numéro ou une année
    if (int && !(num || annee)) return;
    if (int && !gen && !/\d/.test(l.texte)) return;   // l'année dans l'adresse d'une rubrique ne dit rien du dernier numéro
    if (int && l.texte.length > 70) return;
    // « Bulletin_07-26 » : juillet 2026, et non le numéro 7
    const my = f.match(/(?<!\d)(0[1-9]|1[0-2])\s(1[5-9]|2\d)(?!\d)\s*$/); if (my && 2000 + +my[2] <= y + 1) { r.push({ nom: nomNumero(f.slice(0, my.index).trim(), f), lien: l.url, an: 2000 + +my[2], mois: +my[1] }); return; }
    let mo: number | undefined; for (const m of tout.matchAll(new RegExp(`(?<![a-z])(${M})(?![a-z])`, "g"))) if (m[1].length > 2) mo = Math.max(mo ?? 0, mois(m[1]));
    if (!mo) for (const [s, v] of Object.entries(SAIS)) if (new RegExp(`\\b${s}\\b`).test(tout)) mo = v;
    const up = l.url.match(/\/(20\d{2})[/-](\d{2})\/[^/]+$/), pub = up ? `${up[1]}-${up[2]}-01` : undefined;
    if (vus.has(l.url)) return; vus.add(l.url);
    let nom = nomNumero(lib, f); if (/^[a-zéûà]{3,9}\s*20\d\d$/i.test(nom)) nom = `${titrePage(p.html)}, ${nom.toLowerCase()}`;
    r.push({ nom, lien: l.url, num, an: annee, mois: mo, pub });
  });
  return r;
}
const nomNumero = (l: string, f: string) => {
  const b = (l.length > 70 ? f : l).replace(/\b(t[ée]l[ée]charger|web|bd|hd|def|vf|v\d\w*|planches?|\d{3,4}x\d{3,4}(mm)?|\d+([.,]\d+)?\s?[mk]o|pdf)\b/gi, " ").replace(/[()[\]]/g, " ").replace(/\s+/g, " ").trim().replace(/^[\d\s]+(?=[a-zà-ü])/i, "")
    .replace(/\b(d)ecembre\b/gi, "$1écembre").replace(/\b(f)evrier\b/gi, "$1évrier").replace(/\b(a)out\b/gi, "$1oût");
  const av = b.match(/^n\s?[°o]?\s?(\d{1,3})\s+([a-zà-ü][^\d]{3,40}?)(?=\s+(?:janv|f[ée]v|mars|avril|mai|juin|juil|ao|sept|oct|nov|d[ée]c)|\s*\d|$)/i); if (av) return `${av[2].trim()} n° ${av[1]}`;
  const n = b.match(/^(.*?[a-zà-ü+].*?)\s*-?\s*(?:(?<![a-zà-ü])n\s?[°o]?|num[ée]ro|#)?\s*(?<!\d)(\d{1,3})(?!\d)(.*)$/i), mo = b.match(new RegExp(`(?<![a-zà-ü])(janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[uû]t|septembre|octobre|novembre|d[ée]cembre|printemps|[ée]t[ée]|automne|hiver)(?![a-zà-ü])\\s*(20\\d{2})?`, "i"))?.[0];
  const t = n && n[1].length < 40 ? `${n[1].replace(/\s+(n|le)$/i, "").trim()} n° ${n[2]}${mo ? ", " + mo.trim() : ""}` : b || f;
  return (t.charAt(0).toUpperCase() + t.slice(1)).slice(0, 70);
};
/** Le plus récent, par date écrite, puis date de mise en ligne, puis numéro. */
export function dernierNumero(ns: Numero[]): Numero | null {
  if (!ns.length) return null;
  const v = (n: Numero) => { const a = n.an ? n.an * 12 + (n.mois ?? 1) : 0, b = n.pub ? +n.pub.slice(0, 4) * 12 + +n.pub.slice(5, 7) : 0; return n.an && n.mois ? a : Math.max(a, b); };
  const d = [...ns].sort((a, b) => v(b) - v(a) || (b.num ?? 0) - (a.num ?? 0))[0], se = (n: Numero) => plat(n.nom).replace(/[^a-z]/g, "").slice(0, 5);
  if (!d.num) return d;
  // même titre, numéro plus élevé : c'est lui le dernier, même sans date écrite
  return ns.filter((n) => n.num && n.num > d.num! && n.num < d.num! + 60 && se(n) === se(d)).sort((a, b) => b.num! - a.num!)[0] ?? d;
}

/* ---------- lettre d'information ---------- */
export function lettre(pages: Page[]): { formulaire?: string; page?: string; mention?: string } {
  for (const p of pages) {
    const h = p.html.replace(/<script\b[\s\S]*?<\/script>/gi, " ");
    for (const m of h.matchAll(/<form\b[\s\S]{0,6000}?<\/form>/gi)) {
      if (!/type=["']?email/i.test(m[0]) && !/name=["'][^"']*(e-?mail|courriel)/i.test(m[0])) continue;
      const i = m.index!, autour = plat(net(h.slice(Math.max(0, i - 600), i + m[0].length)));
      if (/(newsletter|lettre d'info|infolettre|lettre numerique|abonnez-vous|s'abonner)/.test(autour) && !/(votre message|objet de votre|mot de passe)/.test(plat(net(m[0])))) return { formulaire: p.url };
    }
    if (/(list-manage\.com\/subscribe|sibforms\.com|mailchi\.mp|app\.mailjet\.com\/widget|\.mailerlite\.com|kessel\.media|substack\.com)/i.test(h)) return { formulaire: p.url };
  }
  for (const p of pages) if (/(newsletter|lettre d'information|infolettre)/.test(plat(net(p.html)))) return { mention: p.url };
  return {};
}

/* ---------- flux RSS : dates de publication sûres ---------- */
export function flux(x: string, auj: string): { titre: string; lien: string; date: string }[] {
  return [...x.matchAll(/<item\b[\s\S]*?<\/item>/gi)].slice(0, 10).map((m) => {
    const b = m[0].replace(/<!\[CDATA\[([\s\S]*?)\]\]>/g, "$1"), g = (n: string) => net(b.match(new RegExp(`<${n}[^>]*>([\\s\\S]*?)</${n}>`, "i"))?.[1] ?? "");
    const d = new Date(g("pubDate")); return { titre: g("title"), lien: g("link"), date: isNaN(+d) ? "" : iso(d) };
  }).filter((i) => i.date && i.date <= auj && i.titre);
}
