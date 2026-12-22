// Diagnostic express (page fill.studioes.fr/diagnostic-express/, encarts de l'accueil, de Collectivités et d'Entreprises).
//
// Le visiteur donne l'adresse de son site et son profil (commune, collectivité, structure publique, entreprise, association).
// La fonction lit la page d'accueil puis la page des actualités, avec la même analyse que les relevés de prospection
// (fonction SQL vivier_constat_faits), y cherche la lettre d'information et le bulletin, puis tire des constats par canal
// de communication courante (le périmètre de Fill : actualités, agenda, réseaux, lettre, bulletin, recrutement).
// Les réseaux ne se lisent pas automatiquement : le visiteur répond à deux questions pendant la lecture (réponses « déclarées »).
//
// POST {action:"lire", site, profil, habitants?, objectif?, vacant?}   lecture du site (8 par heure et par connexion)
// POST {action:"completer", id, reponses}                               réponses déclarées (réseaux, lettre), constats recalculés
// POST {action:"envoyer", id, email}                                    bilan complet et proposition par mail, alerte à Fill,
//                                                                       fiche « à contacter » dans Hors-champ (diagnostic_a_importer)
// POST {action:"voir", id}                                              relecture d'un diagnostic (lien partagé, 60 jours)
//
// Secrets : clés Supabase ; envoi par la boîte contact (CONTACT_SMTP_USER, CONTACT_SMTP_PASS, _partage/smtp.ts) ;
// facultatifs ALERTE_EMAIL, EXPEDITEUR_EMAIL.
import { createClient } from "npm:@supabase/supabase-js@2.49.4";
import { envoyerSmtp } from "../_partage/smtp.ts";
import { gabarit } from "../_partage/courriel.ts";

const lire = (nom: string) => {
  const v = Deno.env.get(nom);
  if (!v) return undefined;
  if (!v.trim().startsWith("{")) return v;
  try { const o = JSON.parse(v); return o.default ?? Object.values(o)[0]; } catch { return undefined; }
};
const CLE = lire("CLE_SECRETE") ?? lire("SUPABASE_SECRET_KEY") ?? lire("SUPABASE_SECRET_KEYS") ?? lire("SUPABASE_SERVICE_ROLE_KEY") ?? "";
const sb = createClient(Deno.env.get("SUPABASE_URL")!, CLE, { auth: { persistSession: false } });
const EXPEDITEUR = Deno.env.get("EXPEDITEUR_EMAIL") ?? "contact@studioes.fr";
const ALERTE = Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr";
const ORIGINES = ["https://fill.studioes.fr", "https://www.fill.studioes.fr"];
const PAGE = "https://fill.studioes.fr/diagnostic-express/";
const RDV = "https://cal.com/studioes/30min";
const OUVRIR = "https://fill.studioes.fr/espace/#ouverture";
const PAR_HEURE = 8;
const MAIL = /^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/;
const UA = { "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130 Safari/537.36", "Accept-Language": "fr-FR,fr", "Accept": "text/html,application/xhtml+xml" };

const cors = (req: Request) => {
  const o = req.headers.get("Origin") ?? "";
  return {
    "Access-Control-Allow-Origin": ORIGINES.includes(o) ? o : ORIGINES[0],
    "Access-Control-Allow-Headers": "content-type, authorization, apikey, x-client-info",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Vary": "Origin",
  };
};
const json = (req: Request, d: unknown, status = 200) =>
  new Response(JSON.stringify(d), { status, headers: { ...cors(req), "Content-Type": "application/json", "Cache-Control": "no-store" } });
const str = (v: unknown, n = 300) => String(v ?? "").replace(/[\u0000-\u001f]/g, " ").replace(/\s+/g, " ").trim().slice(0, n);
const esc = (t: string) => String(t ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" } as Record<string, string>)[c]);
const ident = () => { const a = "abcdefghijkmnpqrstuvwxyz23456789"; const b = crypto.getRandomValues(new Uint8Array(10)); return [...b].map((x) => a[x % a.length]).join(""); };
const sansTiret = (t: string) => t.replace(/\s*[—–]\s*/g, " : ");
const entites = (t: string) => t.replace(/&#8211;|&#8212;|&ndash;|&mdash;/g, "-").replace(/&#0?39;|&#8217;|&rsquo;/g, "’").replace(/&amp;/g, "&").replace(/&nbsp;|&#160;/g, " ").replace(/&eacute;/g, "é").replace(/&egrave;/g, "è").replace(/&agrave;/g, "à");

const PROFILS = ["commune", "collectivite", "structure", "entreprise", "association"] as const;
type Profil = typeof PROFILS[number];
const public_ = (p: Profil) => p === "commune" || p === "collectivite" || p === "structure";

/* ---------- dates ---------- */
const JOUR = 864e5;
const auj = () => { const s = new Date().toLocaleDateString("en-CA", { timeZone: "Europe/Paris" }); return new Date(s + "T00:00:00Z"); };
const dt = (s?: string | null) => (s && /^\d{4}-\d{2}-\d{2}/.test(s) ? new Date(s.slice(0, 10) + "T00:00:00Z") : null);
const dateFr = (d: Date) => d.toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" }).replace(/^1 /, "1er ");
const depuis = (d: Date) => {
  const j = Math.round((auj().getTime() - d.getTime()) / JOUR);
  if (j <= 0) return "aujourd’hui";
  if (j === 1) return "hier";
  if (j < 14) return `il y a ${j} jours`;
  if (j < 61) return `il y a ${Math.round(j / 7)} semaines`;
  if (j < 730) return `il y a ${Math.round(j / 30.4)} mois`;
  return `il y a plus de ${Math.floor(j / 365)} ans`;
};

/* ---------- lecture d'une page ---------- */
const hoteInterdit = (h: string) =>
  !h.includes(".") || /^(localhost|.*\.local|.*\.internal|.*\.lan|.*\.home|.*\.arpa)$/i.test(h) || /^\[?[0-9a-f:.]+\]?$/i.test(h);

function normaliser(site: string): URL | null {
  let s = site.trim().replace(/^<|>$/g, "");
  if (!/^https?:\/\//i.test(s)) s = "https://" + s.replace(/^\/+/, "");
  try {
    const u = new URL(s);
    if (!/^https?:$/.test(u.protocol) || u.username || u.password || (u.port && !["80", "443"].includes(u.port))) return null;
    if (hoteInterdit(u.hostname)) return null;
    u.hash = "";
    return u;
  } catch { return null; }
}

async function charger(u: URL, sauts = 0): Promise<{ url: string; html: string } | { erreur: string }> {
  if (hoteInterdit(u.hostname)) return { erreur: "adresse refusée" };
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), 12000);
  try {
    const r = await fetch(u.href, { headers: UA, redirect: "manual", signal: ctl.signal });
    if ([301, 302, 303, 307, 308].includes(r.status)) {
      const loc = r.headers.get("location");
      await r.body?.cancel();
      if (!loc || sauts >= 4) return { erreur: "trop de redirections" };
      return charger(new URL(loc, u), sauts + 1);
    }
    if (r.status !== 200) { await r.body?.cancel(); return { erreur: `le site répond ${r.status}` }; }
    const type = r.headers.get("content-type") ?? "";
    if (type && !/html|xml/i.test(type)) { await r.body?.cancel(); return { erreur: "la page n’est pas une page web" }; }
    const buf = new Uint8Array(await r.arrayBuffer()).slice(0, 1_500_000);
    let html = new TextDecoder("utf-8").decode(buf);
    const cs = (type.match(/charset=([\w-]+)/i)?.[1] ?? html.slice(0, 2000).match(/charset=["']?([\w-]+)/i)?.[1] ?? "").toLowerCase();
    if (cs && !/utf-?8/.test(cs)) { try { html = new TextDecoder(cs).decode(buf); } catch { /* garde l'UTF-8 */ } }
    return { url: u.href, html };
  } catch (e) {
    return { erreur: (e as Error).name === "AbortError" ? "le site met trop de temps à répondre" : "le site ne répond pas" };
  } finally { clearTimeout(t); }
}

// même choix de lien que vivier_constat_relever : actualités d'abord, puis blog ou nouvelles, puis agenda, sur le même site
function lienActus(html: string, base: string): string | null {
  const hote = new URL(base).origin;
  const liens: { l: string; p: number; o: number }[] = [];
  let o = 0;
  for (const m of html.matchAll(/href=["']([^"'#]{1,200})["']/gi)) {
    const l = m[1].replace(/&amp;/g, "&");
    o++;
    if (!/(actualit|actus|\/blog|\/news|nouvelles|\/agenda)/i.test(l)) continue;
    if (/\.(pdf|jpe?g|png|css|js|xml|ico|webp)(\?|$)/i.test(l) || /^(mailto|tel|javascript):/i.test(l)) continue;
    let abs: URL;
    try { abs = new URL(l, base); } catch { continue; }
    if (abs.origin !== hote) continue;
    liens.push({ l: abs.href, p: /actualit|actus/i.test(l) ? 1 : /blog|news|nouvelles/i.test(l) ? 2 : 3, o });
  }
  liens.sort((a, b) => a.p - b.p || a.o - b.o);
  const l = liens[0]?.l ?? null;
  return l && l.replace(/\/$/, "") !== base.replace(/\/$/, "") ? l : null;
}

async function faits(html: string, url: string) {
  const { data, error } = await sb.rpc("vivier_constat_faits", { p_html: html, p_url: url });
  if (error) throw error;
  return (data ?? {}) as Record<string, any>;
}

/* lettre d'information : une mention, et un formulaire d'inscription ou un outil d'envoi connu */
function lettre(pages: string[]) {
  const h = pages.join(" ");
  const mention = /(newsletter|lettre d['’]information|lettre d['’]info|infolettre|news ?letter|lettre num[ée]rique)/i.test(h);
  const outil = h.match(/(list-manage\.com|mailchimp|sendinblue|brevo|mailjet|sarbacane|mailerlite|sendy|cmail|mlsend|substack|kessel|campaign-archive)/i)?.[1] ?? null;
  const champ = /<input[^>]+type=["']?email/i.test(h);
  return { mention, outil, formulaire: Boolean(mention && (champ || outil)) };
}

/* date de publication d'une page d'article : métadonnées d'abord (Yoast, JSON-LD, microdonnées), puis <time> */
function datePage(html: string): string | null {
  const h = html.slice(0, 400_000);
  const m = h.match(/article:published_time["']\s+content=["'](20\d{2}-\d{2}-\d{2})/i)
    ?? h.match(/"datePublished"\s*:\s*"(20\d{2}-\d{2}-\d{2})/i)
    ?? h.match(/itemprop=["']datePublished["'][^>]*(?:content|datetime)=["'](20\d{2}-\d{2}-\d{2})/i)
    ?? h.match(/(?:name|property)=["'](?:date|dc\.date|publish[-_]date|pubdate)["']\s+content=["'](20\d{2}-\d{2}-\d{2})/i)
    ?? h.match(/<time[^>]+datetime=["'](20\d{2}-\d{2}-\d{2})/i);
  const d = m?.[1] ?? null;
  return d && dt(d)! <= new Date(auj().getTime() + JOUR) ? d : null;
}

/* liens vers les articles d'une page de liste : premier lien de chaque <article>, puis adresses du type /actualites/<titre>/ */
function liensArticles(html: string, base: string, liste: string | null): string[] {
  const o = new URL(base).origin, vus = new Set<string>(), res: string[] = [];
  const ajoute = (href: string) => {
    let u: URL; try { u = new URL(href.replace(/&amp;/g, "&"), base); } catch { return; }
    if (u.origin !== o || /\.(pdf|jpe?g|png|webp|gif|docx?|xlsx?|zip)(\?|$)/i.test(u.pathname)) return;
    if (/\/(page|categor[a-z]*|tag|tags|theme|themes|auteur|author|feed|recherche|search)\//i.test(u.pathname) || u.search.length > 1) return;
    u.hash = "";
    const k = u.href.replace(/\/$/, "");
    if (k === base.replace(/\/$/, "") || (liste && k === liste.replace(/\/$/, "")) || vus.has(k)) return;
    vus.add(k); res.push(u.href);
  };
  for (const m of html.matchAll(/<article\b[^>]*>([\s\S]{0,3000}?)<\/article>/gi)) {
    const h = m[1].match(/href=["']([^"'#]{2,300})["']/i); if (h) ajoute(h[1]);
    if (res.length >= 3) return res;
  }
  const racine = liste ? new URL(liste).pathname.replace(/\/$/, "") : "";
  for (const m of html.matchAll(/href=["']([^"'#]{2,300})["']/gi)) {
    let p = ""; try { p = new URL(m[1].replace(/&amp;/g, "&"), base).pathname; } catch { continue; }
    const seg = p.split("/").filter(Boolean);
    const sous = racine && p.startsWith(racine + "/") && p.length > racine.length + 3;
    const motif = seg.length >= 2 && seg.slice(0, -1).some((x) => /^(actualites?|actus?|news|blog|articles?|breves?|a-la-une|infos?)$/i.test(x));
    if (sous || motif) ajoute(m[1]);
    if (res.length >= 3) break;
  }
  return res;
}

/* bulletin ou magazine : liens dont le texte, l'adresse ou la classe en parlent (bulletin, magazine, « …Mag », journal) */
const MOIS = ["janvier", "fevrier", "mars", "avril", "mai", "juin", "juillet", "aout", "septembre", "octobre", "novembre", "decembre"];
const SAISONS: Record<string, number> = { printemps: 4, ete: 7, automne: 10, hiver: 1 };
const BULL = /(bulletin|magazine|[a-z]mag\b|\bmag\b|mag[-_ #]?\d|journal (municipal|communal|de la ville|d.information)|lettre municipale|infos? municipales?|l.echo d|reflets? d|trait d.union|gazette|le petit journal)/;
function bulletin(pages: { html: string; url: string }[]) {
  const an = auj().getUTCFullYear();
  const cands: { annee: number; mois: number; libelle: string; lien: string; ordre: number; pdf: boolean; numero: boolean }[] = [];
  let ordre = 0;
  for (const p of pages) {
    for (const m of p.html.matchAll(/<a\b([^>]*)href=["']([^"'#]{1,300})["']([^>]*)>([\s\S]{0,400}?)<\/a>/gi)) {
      ordre++;
      const texte = entites(m[4].replace(/<[^>]+>/g, " ")).replace(/\s+/g, " ").trim();
      const tout = (m[2] + " " + texte + " " + m[1] + " " + m[3]).toLowerCase().normalize("NFD").replace(/[̀-ͯ]/g, "");
      if (!BULL.test(tout) || /(abonn|inscri|newsletter|lettre d.info)/.test(tout)) continue;
      let lien = m[2];
      try { lien = new URL(m[2].replace(/&amp;/g, "&"), p.url).href; } catch { continue; }
      const annees = [...tout.matchAll(/(?:^|[^0-9])(20[12]\d)(?![0-9])/g)].map((x) => +x[1]).filter((x) => x <= an);
      const pdfDate = lien.match(/\/uploads\/(?:[^?]*?\/)?(20\d{2})\/(\d{2})\//);
      let annee = annees.length ? Math.max(...annees) : 0, mois = 0;
      MOIS.forEach((n, k) => { if (tout.includes(n)) mois = Math.max(mois, k + 1); });
      for (const [sn, v] of Object.entries(SAISONS)) if (tout.includes(sn)) mois = Math.max(mois, v);
      if (pdfDate && (!annee || +pdfDate[1] >= annee)) { annee = +pdfDate[1]; mois = +pdfDate[2]; }
      const fichier = (() => { try { return decodeURIComponent(lien.split("?")[0].split("/").filter(Boolean).pop() ?? ""); } catch { return ""; } })().replace(/\.[a-z0-9]{2,4}$/i, "").replace(/[-_]+/g, " ").trim();
      const generique = !texte || /^(t[ée]l[ée]charger|lire|voir|consulter|ouvrir|feuilleter|pdf|en savoir plus|d[ée]couvrir)\b|^\(?\d+([.,]\d+)?\s?[km]o\)?$/i.test(texte) || texte.length < 4;
      cands.push({ annee, mois, libelle: str(generique ? fichier || texte : texte, 90), lien, ordre, pdf: /\.pdf(\?|$)/i.test(lien), numero: /(#\s?\d|n[°o]\s?\d|numero)/.test(tout) });
    }
  }
  if (!cands.length) return { vu: false };
  // le plus récent daté ; à défaut, le premier numéro présenté sur la page
  const dates = cands.filter((c) => c.annee).sort((a, b) => b.annee - a.annee || b.mois - a.mois);
  const choisi = dates[0] ?? cands.filter((c) => c.numero)[0] ?? cands[0];
  return { vu: true, annee: choisi.annee || undefined, mois: choisi.mois || undefined, libelle: choisi.libelle, lien: choisi.lien, pdf: choisi.pdf, aDater: !choisi.annee };
}

/* ---------- constats par canal ---------- */
type Etat = "ok" | "moyen" | "alerte" | "neutre";
type Constat = { cle: string; titre: string; etat: Etat; texte: string; declare?: boolean; source?: string; date?: string; jours?: number; liste?: string[]; annee?: number; mois?: number };
type Rep = { rs_derniere?: string; rs_rythme?: string; lettre?: string };
const RS_DER: Record<string, string> = { semaine: "il y a moins d’une semaine", mois: "dans le mois", trimestre: "il y a un à trois mois", plus: "il y a plus de trois mois" };
const RS_RYT: Record<string, string> = { "0": "moins d’une publication par mois", "1-3": "1 à 3 publications par mois", "4-8": "4 à 8 publications par mois", "9+": "plus de 8 publications par mois" };

function constats(p: Profil, f: Record<string, any>, a: Record<string, any> | null, pageActus: string | null, objectif: string, x: { lettre: any; bulletin: any }, r: Rep): Constat[] {
  const max = (u?: Date | null, v?: Date | null) => (u && v ? (u > v ? u : v) : u ?? v ?? null);
  const min = (u?: Date | null, v?: Date | null) => (u && v ? (u < v ? u : v) : u ?? v ?? null);
  const art = dt(f._articles?.date);
  const der = max(max(dt(f.derniere_date), dt(a?.derniere_date)), art);
  const pro = min(dt(f.prochaine_date), dt(a?.prochaine_date));
  const source = der && art && art.getTime() === der.getTime() ? f._articles.lien : der && a?.derniere_date && dt(a.derniere_date)?.getTime() === der.getTime() ? pageActus ?? undefined : undefined;
  const c: Constat[] = [];
  const pub = public_(p);

  // 1. actualités du site
  if (der) {
    const j = Math.round((auj().getTime() - der.getTime()) / JOUR);
    const etat: Etat = j <= 31 ? "ok" : j <= 90 ? "moyen" : "alerte";
    const suite = etat === "ok" ? "Le site est tenu à jour."
      : etat === "moyen" ? "Un rythme plus régulier rassure les visiteurs."
      : pub ? "Un habitant qui consulte le site ne voit pas la vie actuelle de la commune ou de la structure."
      : "Un client qui consulte le site peut douter que les informations soient encore valables.";
    c.push({ cle: "actu", titre: "Actualités du site", etat, texte: `Publication la plus récente datée du ${dateFr(der)}, ${depuis(der)}. ${suite}`, source, date: der.toISOString().slice(0, 10), jours: j });
  } else {
    const rubA = [...(f.rubriques ?? []), ...(a?.rubriques ?? [])].some((x: string) => x === "actualit" || x === "blog");
    c.push({ cle: "actu", titre: "Actualités du site", etat: pageActus || rubA ? "neutre" : "moyen",
      texte: pageActus || rubA ? "Le site a des actualités, mais leur date de publication ne se lit pas automatiquement : impossible de dire de quand date la dernière." : "Aucune rubrique d’actualités repérée sur la page d’accueil.",
      source: pageActus ?? undefined });
  }

  // 2. agenda
  const rub: string[] = [...(f.rubriques ?? []), ...(a?.rubriques ?? [])];
  const tA = pub ? "Agenda" : "Agenda et événements";
  if (pro) c.push({ cle: "agenda", titre: tA, etat: "ok", texte: `Prochain rendez-vous annoncé : ${dateFr(pro)}.`, date: pro.toISOString().slice(0, 10) });
  else if (rub.includes("agenda")) c.push({ cle: "agenda", titre: tA, etat: "moyen", texte: "Une rubrique agenda existe, mais aucun événement à venir n’y a été trouvé." });
  else c.push({ cle: "agenda", titre: tA, etat: pub ? "moyen" : "neutre",
    texte: pub ? "Aucun agenda repéré sur le site." : "Aucun événement à venir annoncé. Utile si vous organisez des portes ouvertes, salons ou ateliers." });

  // 3. réseaux : liens lus sur le site, activité déclarée
  const rs = [["Facebook", f.facebook], ["Instagram", f.instagram], ["LinkedIn", f.linkedin]].filter(([, v]) => v).map(([n]) => n as string);
  const liens = rs.length ? `Liens vers ${rs.join(", ").replace(/, ([^,]+)$/, " et $1")} sur le site.` : "Aucun lien vers un réseau social sur la page d’accueil.";
  if (r.rs_derniere && r.rs_derniere !== "aucun" && RS_DER[r.rs_derniere]) {
    const ryt = r.rs_rythme && RS_RYT[r.rs_rythme] ? `, ${RS_RYT[r.rs_rythme]}` : "";
    const etat: Etat = r.rs_derniere === "plus" || r.rs_rythme === "0" ? "alerte" : r.rs_derniere === "trimestre" || r.rs_rythme === "1-3" ? "moyen" : "ok";
    c.push({ cle: "reseaux", titre: "Réseaux sociaux", etat, declare: true, liste: rs, texte: `${liens} Dernière publication ${RS_DER[r.rs_derniere]}${ryt} (selon vos réponses).` });
  } else if (r.rs_derniere === "aucun") {
    c.push({ cle: "reseaux", titre: "Réseaux sociaux", etat: pub ? "moyen" : "alerte", declare: true, liste: rs, texte: `${liens} Vous indiquez ne pas publier sur les réseaux.` });
  } else {
    c.push({ cle: "reseaux", titre: "Réseaux sociaux", etat: rs.length ? "neutre" : pub ? "moyen" : "alerte", liste: rs,
      texte: rs.length ? `${liens} Leur activité ne se lit pas automatiquement : elle se précise avec vos réponses ou lors d’un échange.` : `${liens} Si des pages existent, un lien depuis le site aide les visiteurs à les trouver.` });
  }

  // 4. lettre d'information
  const L = x.lettre ?? {};
  const vu = L.formulaire ? "Un formulaire d’inscription à une lettre d’information est présent sur le site." : L.mention ? "Le site mentionne une lettre d’information." : "Aucune lettre d’information repérée sur le site.";
  if (r.lettre === "mois") c.push({ cle: "lettre", titre: "Lettre d’information", etat: "ok", declare: true, texte: `${vu} Vous indiquez un envoi chaque mois.` });
  else if (r.lettre === "parfois") c.push({ cle: "lettre", titre: "Lettre d’information", etat: "moyen", declare: true, texte: `${vu} Vous indiquez des envois irréguliers : un rendez-vous mensuel fidélise les abonnés.` });
  else if (r.lettre === "non") c.push({ cle: "lettre", titre: "Lettre d’information", etat: "moyen", declare: true, texte: `${vu} Une lettre mensuelle reprend les actualités déjà publiées et touche ceux qui ne vont ni sur le site ni sur les réseaux.` });
  else c.push({ cle: "lettre", titre: "Lettre d’information", etat: L.formulaire || L.mention ? "neutre" : "moyen", texte: L.formulaire || L.mention ? `${vu} Son rythme d’envoi ne se lit pas sur le site.` : `${vu} Une lettre mensuelle reprend les actualités déjà publiées et touche ceux qui ne vont ni sur le site ni sur les réseaux.` });

  // 5. bulletin (public) ou recrutement (entreprise qui se développe)
  if (pub) {
    const B = x.bulletin ?? {};
    const tB = p === "structure" ? "Magazine ou brochure" : "Bulletin ou magazine";
    const an = auj().getUTCFullYear();
    if (B.annee) {
      const d = new Date(Date.UTC(B.annee, (B.mois || 1) - 1, B.jour || 1));
      const mois = Math.max(0, Math.round((auj().getTime() - d.getTime()) / (30.4 * JOUR)));
      const etat: Etat = B.mois ? (mois <= 5 ? "ok" : mois <= 9 ? "moyen" : "alerte") : (B.annee >= an ? "ok" : B.annee === an - 1 ? "moyen" : "alerte");
      const quand = B.mois ? `${["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"][B.mois - 1]} ${B.annee}` : String(B.annee);
      c.push({ cle: "bulletin", titre: tB, etat, annee: B.annee, mois: B.mois || undefined, source: B.lien,
        texte: `Numéro le plus récent repéré : « ${B.libelle} », publié en ${quand}.` + (etat === "ok" ? "" : etat === "moyen" ? " Le prochain numéro se prépare." : " Le dernier numéro en ligne date de plus de neuf mois.") });
    } else c.push({ cle: "bulletin", titre: tB, etat: "neutre", source: B.lien, texte: B.vu ? `Le site présente un bulletin ou un magazine${B.libelle ? ` (« ${B.libelle} »)` : ""}, sans date lisible.` : "Pas de bulletin ni de magazine repéré depuis la page d’accueil ou les actualités. S’il existe, le mettre en avant aide les habitants à le trouver." });
  } else if (objectif === "developper") {
    const rec = rub.includes("recrut") || rub.includes("carri");
    c.push({ cle: "recrutement", titre: "Recrutement", etat: rec ? "ok" : "moyen",
      texte: rec ? "Le site mentionne le recrutement ou les carrières." : "Le site ne mentionne pas le recrutement : une page et des publications dédiées aident les candidats à se projeter." });
  }
  return c.map((k) => ({ ...k, texte: sansTiret(k.texte) }));
}

/* ---------- priorités, formule, mois type ---------- */
const PRIO: Record<string, [string, string]> = {
  actu: ["Reprendre les actualités du site", "Une actualité par semaine, rédigée, illustrée et mise en ligne à partir de vos informations."],
  agenda: ["Annoncer les prochains rendez-vous", "Chaque événement mis à l’agenda du site et relayé sur les réseaux."],
  reseaux: ["Publier chaque semaine sur vos réseaux", "Texte et visuel adaptés à chaque compte, programmés après votre validation."],
  lettre: ["Envoyer une lettre d’information chaque mois", "Rédigée et mise en page à partir des actualités déjà publiées."],
  bulletin: ["Préparer le prochain numéro", "Mise en page à partir de vos textes et de vos photos, page par page."],
  recrutement: ["Faire connaître vos offres d’emploi", "Une publication et une actualité par offre, avec un visuel."],
};
function priorites(cs: Constat[]) {
  const poids = { alerte: 0, moyen: 1, neutre: 3, ok: 4 } as Record<Etat, number>;
  const l = cs.filter((c) => c.etat === "alerte" || c.etat === "moyen").sort((a, b) => poids[a.etat] - poids[b.etat]).slice(0, 3);
  if (!l.length) return [{ cle: "rythme", titre: "Garder le rythme", texte: "Tout ce qui se lit est à jour : l’enjeu est de tenir ce rythme toute l’année, y compris pendant les congés." }];
  return l.map((c) => ({ cle: c.cle, titre: PRIO[c.cle]?.[0] ?? c.titre, texte: PRIO[c.cle]?.[1] ?? "" }));
}
function formule(p: Profil, habitants: number | null, objectif: string, vacant: boolean) {
  if (vacant) return { id: "relais", raison: "Le poste de communication est vacant ou la personne absente : Relais tient la communication pendant l’absence, sans abonnement." };
  if (p === "commune") {
    if (!habitants) return { id: "regulier", raison: "Proposition par défaut pour une commune : indiquez le nombre d’habitants pour l’ajuster." };
    if (habitants < 2000) return { id: "essentiel", raison: "Commune de moins de 2 000 habitants : une présence tenue à jour, au fil des actualités." };
    if (habitants <= 8000) return { id: "regulier", raison: "Commune de 2 000 à 8 000 habitants : une présence chaque semaine." };
    return { id: "soutenu", raison: "Commune de plus de 8 000 habitants : un volume soutenu, avec des urgences incluses." };
  }
  if (p === "collectivite") return { id: "soutenu", raison: "Intercommunalité ou collectivité : plusieurs services et compétences à faire connaître, un volume soutenu." };
  if (p === "structure") return { id: "regulier", raison: "Office de tourisme ou structure publique : une présence chaque semaine." };
  if (objectif === "developper") return { id: "soutenu", raison: "Vous recrutez ou vous développez : un volume soutenu, avec des urgences incluses." };
  if (objectif === "semaine") return { id: "regulier", raison: "Vous voulez publier chaque semaine : la formule Régulier." };
  return { id: "essentiel", raison: "Vous voulez une présence tenue à jour, sans plus : la formule Essentiel." };
}
// prix et mois types publiés sur fill.studioes.fr/formules/
const OFFRE: Record<string, { nom: string; prix: string; mois: string }> = {
  essentiel: { nom: "Essentiel", prix: "490 € par mois", mois: "9 publications, 3 actualités et 1 lettre d’information" },
  regulier: { nom: "Régulier", prix: "990 € par mois", mois: "14 publications, 8 actualités ou événements, 2 lettres d’information, 1 affiche et 3 déclinaisons" },
  soutenu: { nom: "Soutenu", prix: "1 890 € par mois", mois: "20 publications, 16 actualités ou événements, 2 lettres d’information, 2 affiches, 1 reportage photo et 6 pages de bulletin" },
  relais: { nom: "Relais", prix: "690 € par semaine (deux semaines au moins) ou 2 490 € par mois", mois: "la communication courante telle que le poste la tenait : actualités, agenda, réseaux, lettre, affiches, urgences sans majoration" },
};

function resultat(row: Record<string, any>) {
  const f = (row.faits ?? {}) as Record<string, any>;
  return { id: row.id, le: row.cree, site: row.site, url: row.url_lue, profil: row.profil, habitants: row.habitants, objectif: row.objectif, vacant: row.vacant,
    titre: row.titre, nom: f._nom ?? null, constats: row.constats, priorites: row.priorites ?? [], formule: { id: row.formule, raison: f._raison ?? "" },
    rattrapage: Boolean(f._rattrapage), reponses: row.reponses ?? {}, envoye: Boolean(row.email),
    couleurs: f._couleurs ?? [], evenements: f._evenements ?? [] };
}

function calculer(row: Record<string, any>, rep: Rep) {
  const f = (row.faits ?? {}) as Record<string, any>;
  const cs = constats(row.profil, f, f.actus ?? null, f.actus?.page ?? null, row.objectif ?? "", { lettre: f._lettre, bulletin: f._bulletin }, rep);
  const fo = formule(row.profil, row.habitants, row.objectif ?? "", row.vacant);
  const rattrapage = !row.vacant && cs.find((c) => c.cle === "actu")?.etat === "alerte";
  return { constats: cs, priorites: priorites(cs), formule: fo.id, faits: { ...f, _raison: fo.raison, _rattrapage: rattrapage } };
}

/* ---------- premier mois : couleurs et événements relevés sur le site ---------- */
// mêmes règles que la fonction SQL charte_couleurs : teintes franches, les plus fréquentes, distinctes entre elles
export function couleurs(txt: string): string[] {
  const n = new Map<string, number>();
  const ajoute = (h: string) => n.set(h, (n.get(h) ?? 0) + 1);
  for (const m of txt.matchAll(/#([0-9a-f]{6}|[0-9a-f]{3})(?![0-9a-f])/gi)) ajoute(m[1].length === 3 ? [...m[1].toLowerCase()].map((c) => c + c).join("") : m[1].toLowerCase());
  for (const m of txt.matchAll(/rgba?\(\s*(\d{1,3})\s*,\s*(\d{1,3})\s*,\s*(\d{1,3})/gi)) ajoute([m[1], m[2], m[3]].map((v) => Math.min(255, +v).toString(16).padStart(2, "0")).join(""));
  const rvb = (h: string) => [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
  const garde: string[] = [];
  for (const [h] of [...n].sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))) {
    const c = rvb(h), mx = Math.max(...c), mi = Math.min(...c), l = (mx + mi) / 510;
    const s = mx === mi ? 0 : (mx - mi) / (mx + mi > 255 ? 510 - mx - mi : mx + mi);
    if (s < 0.28 || l < 0.14 || l > 0.82) continue;
    if (garde.some((g) => rvb(g).reduce((t, v, i) => t + Math.abs(v - c[i]), 0) < 70)) continue;
    garde.push(h);
    if (garde.length === 4) break;
  }
  return garde.map((h) => "#" + h);
}
// événements à venir : uniquement ceux que le site déclare lui-même (données structurées schema.org), jamais devinés
export function evenements(pages: string[], depuisLe: string): { titre: string; date: string }[] {
  const out = new Map<string, { titre: string; date: string }>();
  const visite = (o: any, p = 0) => {
    if (!o || typeof o !== "object" || p > 6) return;
    if (Array.isArray(o)) { o.slice(0, 200).forEach((x) => visite(x, p + 1)); return; }
    if (/Event$/.test([o["@type"]].flat().join(" ")) && typeof o.name === "string" && /^\d{4}-\d{2}-\d{2}/.test(o.startDate ?? "")) {
      const date = o.startDate.slice(0, 10), titre = str(entites(o.name.replace(/<[^>]+>/g, " ")), 70);
      if (date >= depuisLe && titre.length > 3) out.set(date + titre, { titre, date });
    }
    Object.values(o).forEach((v) => visite(v, p + 1));
  };
  for (const h of pages) for (const m of h.matchAll(/<script[^>]+ld\+json[^>]*>([\s\S]*?)<\/script>/gi)) { try { visite(JSON.parse(m[1])); } catch { /* bloc illisible */ } }
  return [...out.values()].sort((a, b) => a.date.localeCompare(b.date)).slice(0, 12);
}
async function styles(html: string, base: string): Promise<string> {
  const h = new URL(base).hostname, liens: URL[] = [];
  for (const m of html.matchAll(/<link\b[^>]*>/gi)) {
    if (!/stylesheet/i.test(m[0]) || /(bootstrap|font-?awesome|dashicons|block-library|jquery|swiper|cookie)/i.test(m[0])) continue;
    const l = m[0].match(/href=["']([^"']+)/i)?.[1];
    try { const u = new URL((l ?? "").replace(/&amp;/g, "&"), base); if (l && /^https?:$/.test(u.protocol) && u.hostname === h && !u.port) liens.push(u); } catch { /* lien ignoré */ }
  }
  const t = await Promise.all(liens.slice(0, 4).map(async (u) => {
    try { const r = await fetch(u.href, { headers: UA, redirect: "error", signal: AbortSignal.timeout(4000) }); return r.ok ? (await r.text()).slice(0, 400_000) : (await r.body?.cancel(), ""); } catch { return ""; }
  }));
  return t.join("\n") + (html.match(/<style[\s\S]*?<\/style>/gi) ?? []).join("\n").slice(0, 300_000);
}

/* ---------- mail du bilan ---------- */
const ETATS: Record<Etat, string> = { ok: "À jour", moyen: "À surveiller", alerte: "À reprendre", neutre: "Pour information" };
const PUCE: Record<Etat, string> = { ok: "#2F8F5B", moyen: "#D99A12", alerte: "#D2452F", neutre: "#A3A09B" };
function mailBilan(row: Record<string, any>) {
  const r = resultat(row);
  const o = OFFRE[r.formule.id] ?? OFFRE.regulier;
  const nom = r.nom || r.titre || r.site;
  const lien = PAGE + "?d=" + r.id;
  const cs = (r.constats ?? []) as Constat[];
  const aJour = cs.filter((c) => c.etat === "ok").length;
  const P = "margin:0 0 6px;font:400 15px/1.55 Arial,Helvetica,sans-serif;color:#2E2A27";
  const canaux = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 22px">${cs.map((c) => `<tr><td style="padding:12px 0;border-top:1px solid #EFEAE4">
      <p style="margin:0 0 4px;font:700 16px/1.4 Arial,Helvetica,sans-serif;color:#1A1A1A"><span style="display:inline-block;width:10px;height:10px;border-radius:5px;background:${PUCE[c.etat]};margin-right:8px"></span>${esc(c.titre)} <span style="font-weight:400;color:#6B6560">· ${ETATS[c.etat]}</span></p>
      <p style="${P}">${esc(c.texte)}</p></td></tr>`).join("")}</table>`;
  const html = gabarit({
    titre: `Le bilan de communication de ${esc(nom)}`,
    aperçu: `${aJour} canaux sur ${cs.length} à jour. Vos priorités et la formule proposée.`,
    texte: [
      `Voici le bilan de votre diagnostic express sur fill.studioes.fr. Il porte sur ce que voient vos visiteurs : le site (${esc(String(r.url ?? r.site).replace(/^https?:\/\//, "").replace(/\/$/, ""))}) et vos réponses sur les réseaux et la lettre d’information.`,
      `<b>${aJour} canal${aJour > 1 ? "aux" : ""} sur ${cs.length} à jour.</b>`,
    ],
    etapes: [],
    encart: null,
    bouton: null,
    apres: [],
  });
  // corps détaillé : canaux, priorités, proposition
  const prio = (r.priorites ?? []) as { titre: string; texte: string }[];
  const corps = `
      ${canaux}
      <h2 style="margin:6px 0 12px;font:700 21px/1.25 'Bricolage Grotesque',Arial,Helvetica,sans-serif;color:#1A1A1A">Vos ${prio.length > 1 ? prio.length + " priorités" : "priorité"}</h2>
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 18px">${prio.map((x, i) => `<tr>
        <td width="40" valign="top" style="padding:0 0 16px"><div style="width:30px;height:30px;border-radius:15px;background:${i % 2 ? "#FFE1D8" : "#E6DDFF"};color:#1A1A1A;font:700 15px/30px Arial,Helvetica,sans-serif;text-align:center">${i + 1}</div></td>
        <td valign="top" style="padding:3px 0 16px"><p style="margin:0;font:700 16px/1.45 Arial,Helvetica,sans-serif;color:#1A1A1A">${esc(x.titre)}</p><p style="margin:4px 0 0;font:400 15px/1.6 Arial,Helvetica,sans-serif;color:#4A4540">${esc(x.texte)}</p></td></tr>`).join("")}</table>
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:6px 0 22px"><tr><td style="background:#1A1A1A;border-radius:18px;padding:22px 22px 20px">
        <p style="margin:0 0 4px;font:400 14px/1.4 Arial,Helvetica,sans-serif;color:#CFC9C2">Notre proposition</p>
        <p style="margin:0 0 4px;font:700 26px/1.15 'Bricolage Grotesque',Arial,Helvetica,sans-serif;color:#F8F5F2">${o.nom}</p>
        <p style="margin:0 0 14px;font:700 16px/1.4 Arial,Helvetica,sans-serif;color:#F8F5F2">${o.prix}</p>
        <p style="margin:0 0 10px;font:400 15px/1.6 Arial,Helvetica,sans-serif;color:#E9E4DE">${esc(r.formule.raison)}</p>
        <p style="margin:0 0 10px;font:400 15px/1.6 Arial,Helvetica,sans-serif;color:#E9E4DE">Par exemple, un mois avec Fill : ${o.mois}.${r.rattrapage ? " Le premier mois peut être consacré au rattrapage du site : actualités, agenda, page d’accueil." : ""}</p>
        <p style="margin:0;font:400 14px/1.6 Arial,Helvetica,sans-serif;color:#CFC9C2">${r.formule.id === "relais" ? "Sans abonnement, démarrage sous 24 h après l’accord." : "Premier mois sans engagement, puis 6 mois."} TVA non applicable, art. 293 B du CGI.</p>
      </td></tr></table>
      <p style="margin:0 0 16px;font:400 16px/1.6 Arial,Helvetica,sans-serif;color:#2E2A27">Pour démarrer, il suffit de répondre à ce mail ou de choisir un créneau de 30 minutes : nous regardons ensemble ce que vous publiez déjà, puis Fill prend le relais dès la semaine suivante.</p>
      <table role="presentation" cellpadding="0" cellspacing="0" style="margin:8px 0 12px"><tr><td style="border-radius:999px;background:#1A1A1A"><a href="${RDV}" style="display:inline-block;padding:16px 30px;font:700 16px Arial,Helvetica,sans-serif;color:#F8F5F2;text-decoration:none;border-radius:999px">Choisir un créneau&nbsp;&nbsp;&rarr;</a></td></tr></table>
      <p style="margin:0 0 6px;font:400 15px/1.6 Arial,Helvetica,sans-serif;color:#4A4540">Ou <a href="${OUVRIR}">ouvrir votre espace Fill</a> directement. Le bilan reste consultable en ligne pendant 60 jours : <a href="${lien}">voir le bilan</a>.</p>
      <p style="margin:14px 0 0;font:400 13px/1.6 Arial,Helvetica,sans-serif;color:#7A746D">Vous recevez ce message parce que ce bilan a été demandé sur fill.studioes.fr avec cette adresse. Aucun autre envoi automatique ne suivra.</p>`;
  // insertion du corps juste avant la signature du gabarit
  const sig = '<p style="margin:24px 0 0;padding-top:18px';
  const i = html.indexOf(sig);
  const final = i > 0 ? html.slice(0, i) + corps + html.slice(i) : html;
  const texte = [`Le bilan de communication de ${nom}`, `${aJour} canaux sur ${cs.length} à jour.`, "",
    ...cs.map((c) => `${c.titre} (${ETATS[c.etat]}) : ${c.texte}`), "", "Vos priorités :", ...prio.map((x, k) => `${k + 1}. ${x.titre} : ${x.texte}`), "",
    `Notre proposition : ${o.nom}, ${o.prix}. ${r.formule.raison}`, `Par exemple, un mois avec Fill : ${o.mois}.`, "",
    `Choisir un créneau : ${RDV}`, `Ouvrir votre espace : ${OUVRIR}`, `Le bilan en ligne : ${lien}`].join("\n");
  return { html: final, texte, sujet: `Le bilan de communication de ${nom}` };
}

/* ---------- service ---------- */
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return json(req, { erreur: "méthode" }, 405);
  const corps = await req.json().catch(() => ({}));
  const action = String(corps.action ?? "");
  const jeton = (req.headers.get("Authorization") ?? "").replace(/^Bearer /, "");
  const pilote = Boolean(CLE) && jeton.length >= 32 && (jeton === CLE || (await sb.rpc("verifier_jeton_pilote", { p: jeton })).data === true);
  if (!pilote && !ORIGINES.includes(req.headers.get("Origin") ?? "")) return json(req, { erreur: "origine non autorisée" }, 403);
  const ip = req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ?? "?";
  const idDe = (v: unknown) => str(v, 16).replace(/[^a-z0-9]/g, "");

  try {
    if (action === "voir") {
      const { data } = await sb.from("diagnostic").select("*").eq("id", idDe(corps.id)).maybeSingle();
      if (!data || !data.constats) return json(req, { erreur: "Ce diagnostic est introuvable." }, 404);
      if (Date.now() - new Date(data.cree).getTime() > 60 * JOUR) return json(req, { erreur: "Ce diagnostic date de plus de 60 jours : relancez-le pour un relevé à jour." }, 410);
      sb.from("diagnostic").update({ vues: (data.vues ?? 0) + 1, vu_le: new Date().toISOString() }).eq("id", data.id).then(() => {});
      return json(req, resultat(data));
    }

    if (action === "completer") {
      const { data: row } = await sb.from("diagnostic").select("*").eq("id", idDe(corps.id)).maybeSingle();
      if (!row || !row.constats) return json(req, { erreur: "Ce diagnostic est introuvable." }, 404);
      if (Date.now() - new Date(row.cree).getTime() > 3 * 36e5) return json(req, resultat(row));
      const q = corps.reponses ?? {};
      const rep: Rep = {
        rs_derniere: ["semaine", "mois", "trimestre", "plus", "aucun"].includes(q.rs_derniere) ? q.rs_derniere : undefined,
        rs_rythme: ["0", "1-3", "4-8", "9+"].includes(q.rs_rythme) ? q.rs_rythme : undefined,
        lettre: ["mois", "parfois", "non"].includes(q.lettre) ? q.lettre : undefined,
      };
      const k = calculer(row, rep);
      const maj = { reponses: rep, constats: k.constats, priorites: k.priorites, formule: k.formule, faits: k.faits };
      await sb.from("diagnostic").update(maj).eq("id", row.id);
      return json(req, resultat({ ...row, ...maj }));
    }

    if (action === "envoyer") {
      const email = str(corps.email, 160).toLowerCase();
      if (!MAIL.test(email)) return json(req, { erreur: "Cette adresse e-mail ne semble pas valide." }, 400);
      const { data: row } = await sb.from("diagnostic").select("*").eq("id", idDe(corps.id)).maybeSingle();
      if (!row || !row.constats) return json(req, { erreur: "Ce diagnostic est introuvable : relancez-le." }, 404);
      if (row.email) return json(req, { ok: true, deja: true });
      if (!pilote) {
        const { count } = await sb.from("diagnostic").select("id", { count: "exact", head: true }).eq("ip", ip).not("email", "is", null).gte("envoye_le", new Date(Date.now() - 864e5).toISOString());
        if ((count ?? 0) >= 3) return json(req, { erreur: "Trois bilans ont déjà été envoyés depuis cette connexion aujourd’hui : écrivez-nous à contact@studioes.fr." }, 429);
      }
      const { error } = await sb.from("diagnostic").update({ email, envoye_le: new Date().toISOString() }).eq("id", row.id).is("email", null);
      if (error) throw error;
      row.email = email;
      const m = mailBilan(row);
      let envoye = false;
      try {
        const r = await envoyerSmtp({ sender: { name: "Fill", email: EXPEDITEUR }, to: [{ email }], replyTo: { email: EXPEDITEUR, name: "Fill" }, subject: m.sujet, htmlContent: m.html, textContent: m.texte });
        envoye = r.ok;
      } catch (e) { console.error(e); }
      await sb.from("diagnostic").update({ mail_envoye: envoye }).eq("id", row.id);
      const r0 = resultat(row);
      const o = OFFRE[r0.formule.id] ?? OFFRE.regulier;
      envoyerSmtp({ sender: { name: "Fill", email: EXPEDITEUR }, to: [{ email: ALERTE }], replyTo: { email }, subject: `Diagnostic express : ${r0.nom || r0.titre || row.site}`,
        textContent: `${r0.nom || r0.titre} (${row.profil}${row.habitants ? ", " + row.habitants + " habitants" : ""})\n${row.site}\n${email}\nFormule proposée : ${o.nom}\n\n${(r0.constats as Constat[]).map((c) => `${c.titre} : ${ETATS[c.etat]}`).join("\n")}\n\n${PAGE}?d=${row.id}\n\nMail du bilan ${envoye ? "envoyé" : "NON envoyé (erreur d'envoi)"}. La fiche arrive dans Hors-champ, Clients, à contacter.` }).catch(() => {});
      return json(req, { ok: true, envoye });
    }

    if (action !== "lire") return json(req, { erreur: "action inconnue" }, 400);
    if (corps._honey) return json(req, { erreur: "Lecture impossible." }, 400);
    const profil = (PROFILS as readonly string[]).includes(corps.profil) ? corps.profil as Profil : null;
    if (!profil) return json(req, { erreur: "Choisissez le type de structure." }, 400);
    const u = normaliser(str(corps.site, 300));
    if (!u) return json(req, { erreur: "Cette adresse n’est pas reconnue. Exemple : www.macommune.fr" }, 400);
    let habitants = Number.parseInt(String(corps.habitants ?? "").replace(/\D/g, ""), 10) || null;
    if (habitants && (habitants < 1 || habitants > 3_000_000)) habitants = null;
    const objectif = ["presence", "semaine", "developper"].includes(corps.objectif) ? String(corps.objectif) : "";
    const vacant = corps.vacant === true;

    if (!pilote) {
      const { count } = await sb.from("diagnostic").select("id", { count: "exact", head: true }).eq("ip", ip).gte("cree", new Date(Date.now() - 36e5).toISOString());
      if ((count ?? 0) >= PAR_HEURE) return json(req, { erreur: "Plusieurs diagnostics ont déjà été lancés depuis cette connexion : réessayez dans une heure." }, 429);
    }

    const id = ident();
    const base = { id, ip, site: u.href, profil, habitants, objectif: objectif || null, vacant };

    let page = await charger(u);
    if ("erreur" in page && u.protocol === "https:") {
      const h = new URL(u.href); h.protocol = "http:";
      const p2 = await charger(h);
      if (!("erreur" in p2)) page = p2;
    }
    if ("erreur" in page || page.html.length < 300) {
      const erreur = "erreur" in page ? page.erreur : "la page est vide";
      await sb.from("diagnostic").insert({ ...base, erreur });
      return json(req, { erreur: `Le site n’a pas pu être lu (${erreur}). Vérifiez l’adresse, ou réessayez dans quelques minutes.` }, 422);
    }
    const f = await faits(page.html, page.url);
    if (/^\s*(404|403|page (non trouv|introuvable)|erreur|not found|access denied|just a moment|attention required)/i.test(f.titre ?? "")) {
      await sb.from("diagnostic").insert({ ...base, url_lue: page.url, erreur: "page d'erreur ou de contrôle" });
      return json(req, { erreur: "Le site renvoie une page d’erreur ou de contrôle anti-robots : il ne peut pas être lu automatiquement." }, 422);
    }

    const lien = lienActus(page.html, page.url);
    let a: Record<string, any> | null = null;
    const pages = [{ html: page.html, url: page.url }];
    if (lien) {
      const p2 = await charger(new URL(lien));
      if (!("erreur" in p2) && p2.html.length > 300) { a = await faits(p2.html, p2.url); pages.push(p2); }
    }

    // articles récents (date de publication de chaque article) et page du dernier bulletin, en parallèle
    const source = pages[pages.length - 1];
    const arts = liensArticles(source.html, source.url, lien).slice(0, 3);
    const B = bulletin(pages) as Record<string, any>;
    const [dates, pageB] = await Promise.all([
      Promise.all(arts.map(async (l) => { const r = await charger(new URL(l)); return "erreur" in r ? null : { lien: r.url, date: datePage(r.html) }; })),
      B.aDater && !B.pdf && B.lien ? charger(new URL(B.lien)) : Promise.resolve(null),
    ]);
    const lus = dates.filter((x): x is { lien: string; date: string } => Boolean(x?.date)).sort((x, y) => y.date.localeCompare(x.date));
    if (pageB && !("erreur" in pageB)) {
      const d = datePage(pageB.html);
      if (d) { B.annee = +d.slice(0, 4); B.mois = +d.slice(5, 7); B.jour = +d.slice(8, 10); }
    }
    delete B.aDater;
    const css = await styles(page.html, page.url).catch(() => "");
    const evts = evenements(pages.map((x) => x.html), auj().toISOString().slice(0, 10));

    const hote = new URL(page.url).hostname.replace(/^www\./, "");
    const { data: v } = await sb.from("vivier").select("id, nom, type, habitants").ilike("site", `%${hote}%`).limit(1).maybeSingle();
    if (!habitants && profil === "commune" && v?.type === "commune" && v.habitants) habitants = v.habitants;

    delete f.extrait;
    if (a) delete a.extrait;
    const titre = str(entites(f.titre ?? ""), 160) || hote;
    const nom = v?.nom && profil === "commune" && v.type === "commune" ? v.nom : null;
    const row: Record<string, any> = { ...base, habitants, url_lue: page.url, titre, vid: v?.id ?? null, cree: new Date().toISOString(),
      faits: { ...f, actus: a ? { page: lien, ...a } : undefined, _nom: nom, _lettre: lettre(pages.map((x) => x.html)), _bulletin: B, _couleurs: couleurs(css), _evenements: evts, _articles: lus[0] ?? (arts.length ? { lus: arts.length } : undefined) } };
    const k = calculer(row, {});
    Object.assign(row, { constats: k.constats, priorites: k.priorites, formule: k.formule, faits: k.faits, reponses: {} });
    await sb.from("diagnostic").insert(row);
    return json(req, resultat(row));
  } catch (e) {
    console.error(e);
    return json(req, { erreur: "Le diagnostic n’a pas abouti. Réessayez dans quelques minutes." }, 500);
  }
});
