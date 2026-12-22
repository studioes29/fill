// Diagnostic express (page fill.studioes.fr/diagnostic-express/, encarts de l'accueil, de Collectivités et d'Entreprises).
//
// Le visiteur donne l'adresse de son site et son profil (commune, collectivité, structure publique, entreprise, association).
// La fonction lit la page d'accueil, puis les pages Actualités, Agenda, Publications et Lettre, et ouvre les articles et les
// rendez-vous pour en vérifier le titre et la date (releve.ts, lecture.ts). verdict.ts n'affirme que ce qui est prouvé :
// le reste est « à vérifier ». Le visiteur peut signaler une erreur sur chaque point (reponses.faux).
// Les réseaux ne se lisent pas automatiquement : le visiteur répond à deux questions pendant la lecture (réponses « déclarées »).
//
// POST {action:"lire", site, profil, habitants?, objectif?, vacant?}   lecture du site (8 par heure et par connexion)
// POST {action:"completer", id, reponses}                               réponses déclarées (réseaux, lettre), points contestés, constats recalculés
// POST {action:"envoyer", id, email}                                    bilan complet et proposition par mail, alerte à Fill,
//                                                                       fiche « à contacter » dans Hors-champ (diagnostic_a_importer)
// POST {action:"voir", id}                                              relecture d'un diagnostic (lien partagé, 60 jours)
//
// Secrets : clés Supabase ; envoi par la boîte contact (CONTACT_SMTP_USER, CONTACT_SMTP_PASS, _partage/smtp.ts) ;
// facultatifs ALERTE_EMAIL, EXPEDITEUR_EMAIL.
import { createClient } from "npm:@supabase/supabase-js@2.49.4";
import { envoyerSmtp } from "../_partage/smtp.ts";
import { gabarit } from "../_partage/courriel.ts";
import { couleurs } from "./couleurs.ts";
import { alleger, net, titrePage } from "./lecture.ts";
import { relever, type Releve } from "./releve.ts";
import { constats, priorites, publique, type Constat, type Etat, type Rep } from "./verdict.ts";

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

const PROFILS = ["commune", "collectivite", "structure", "entreprise", "association"] as const;
type Profil = typeof PROFILS[number];

const JOUR = 864e5;
const aujourdhui = () => new Date().toLocaleDateString("en-CA", { timeZone: "Europe/Paris" });
const VERSION = 2; // relevé : 2 = seules les informations prouvées par une page sont affirmées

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

async function charger(u: URL, sauts = 0, delai = 12000): Promise<{ url: string; html: string } | { erreur: string }> {
  if (hoteInterdit(u.hostname)) return { erreur: "adresse refusée" };
  const ctl = new AbortController();
  const t = setTimeout(() => ctl.abort(), delai);
  try {
    const r = await fetch(u.href, { headers: UA, redirect: "manual", signal: ctl.signal });
    if ([301, 302, 303, 307, 308].includes(r.status)) {
      const loc = r.headers.get("location");
      await r.body?.cancel();
      if (!loc || sauts >= 4) return { erreur: "trop de redirections" };
      return charger(new URL(loc, u), sauts + 1, delai);
    }
    if (r.status !== 200) { await r.body?.cancel(); return { erreur: `le site répond ${r.status}` }; }
    const type = r.headers.get("content-type") ?? "";
    if (type && !/html|xml/i.test(type)) { await r.body?.cancel(); return { erreur: "la page n’est pas une page web" }; }
    const buf = new Uint8Array(await r.arrayBuffer()).slice(0, 2_000_000);
    let html = new TextDecoder("utf-8").decode(buf);
    const cs = (type.match(/charset=([\w-]+)/i)?.[1] ?? html.slice(0, 2000).match(/charset=["']?([\w-]+)/i)?.[1] ?? "").toLowerCase();
    if (cs && !/utf-?8/.test(cs)) { try { html = new TextDecoder(cs).decode(buf); } catch { /* garde l'UTF-8 */ } }
    return { url: u.href, html };
  } catch (e) {
    return { erreur: (e as Error).name === "AbortError" ? "le site met trop de temps à répondre" : "le site ne répond pas" };
  } finally { clearTimeout(t); }
}

/* ---------- formule ---------- */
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
  const f = (row.faits ?? {}) as Record<string, any>, r = f._releve as Releve | undefined, faux: string[] = row.reponses?.faux ?? [];
  return { id: row.id, le: row.cree, site: row.site, url: row.url_lue, profil: row.profil, habitants: row.habitants, objectif: row.objectif, vacant: row.vacant,
    titre: row.titre, nom: f._nom ?? null, constats: row.constats, priorites: row.priorites ?? [], formule: { id: row.formule, raison: f._raison ?? "" },
    rattrapage: Boolean(f._rattrapage), reponses: row.reponses ?? {}, envoye: Boolean(row.email), couleurs: f._couleurs ?? [],
    lues: r?.lues ?? [], evenements: faux.includes("agenda") ? [] : r?.agenda.prochains ?? [], actus: faux.includes("actu") || !r?.actu.derniere ? [] : [r.actu.derniere, ...(r.actu.suite ?? [])] };
}

function calculer(row: Record<string, any>, rep: Rep) {
  const f = (row.faits ?? {}) as Record<string, any>, r = f._releve as Releve, j = aujourdhui();
  const cs = constats(row.profil, r, f._rs ?? [], rep, j, row.objectif ?? "", f._recrute ?? null);
  const fo = formule(row.profil, row.habitants, row.objectif ?? "", row.vacant);
  return { constats: cs, priorites: priorites(cs, r, j), formule: fo.id, faits: { ...f, _raison: fo.raison, _rattrapage: !row.vacant && cs.find((c) => c.cle === "actu")?.etat === "alerte" } };
}

/* feuilles de style du site lui-même : celles du thème d'abord, jamais celles des modules */
async function styles(html: string, base: string): Promise<string> {
  const h = new URL(base).hostname, liens: { u: URL; p: number }[] = [];
  for (const m of html.matchAll(/<link\b[^>]*>/gi)) {
    if (!/stylesheet/i.test(m[0])) continue;
    const l = (m[0].match(/href=["']([^"']+)/i)?.[1] ?? "").replace(/&amp;|&#0?38;/g, "&");
    if (!l || /(\/plugins?\/|\/modules\/contrib|bootstrap|font-?awesome|fonts?[._/-]|dashicons|block-library|jquery|swiper|slick|carousel|cookie|leaflet|print|admin|icon)/i.test(l)) continue;
    try { const u = new URL(l, base); if (/^https?:$/.test(u.protocol) && u.hostname === h && !u.port) liens.push({ u, p: (/theme|template|build|dist/i.test(l) ? 2 : 0) + (/(style|main|app|global|core|site)[^/]*\.css/i.test(l) ? 1 : 0) }); } catch { /* lien ignoré */ }
  }
  const t = await Promise.all(liens.sort((a, b) => b.p - a.p).slice(0, 5).map(async ({ u }) => {
    try { const r = await fetch(u.href, { headers: UA, redirect: "error", signal: AbortSignal.timeout(5000) }); return r.ok ? (await r.text()).slice(0, 500_000) : (await r.body?.cancel(), ""); } catch { return ""; }
  }));
  return t.join("\n") + "\n" + [...html.matchAll(/<style([^>]*)>([\s\S]*?)<\/style>/gi)].filter((m) => !/(global-styles|block|plugin|cookie|emoji)/i.test(m[1])).map((m) => m[2]).join("\n").slice(0, 300_000);
}

const compte = (h: string, re: RegExp) => { for (const m of h.matchAll(re)) if (!/(sharer|share\b|share[.?/]|plugins|dialog|intent|\/tr\b|\/(p|reel|explore)\/|policy|privacy)/i.test(m[0])) return m[0]; return null; };
/** Lecture complète d'un site : page d'accueil déjà chargée, puis les rubriques utiles. */
async function analyser(page: { url: string; html: string }, profil: Profil) {
  let restant = 24;   // pages au plus, pour ne pas peser sur le site lu
  const lirePage = async (u: string, xml = false) => { if (restant-- <= 0) return null; let v: URL; try { v = new URL(u); } catch { return null; } const r = await charger(v, 0, xml ? 6000 : 10000); return "erreur" in r || r.html.length < 200 ? null : { url: r.url, html: xml ? r.html.slice(0, 300_000) : alleger(r.html) }; };
  const [releve, css] = await Promise.all([relever({ url: page.url, html: alleger(page.html) }, lirePage, aujourdhui(), publique(profil)), styles(page.html, page.url).catch(() => "")]);
  const h = alleger(page.html), rs = [["Facebook", /https?:\/\/(?:[\w-]+\.)?facebook\.com\/[^"'\s<>]{3,120}/gi], ["Instagram", /https?:\/\/(?:www\.)?instagram\.com\/[^"'\s<>]{2,80}/gi], ["LinkedIn", /https?:\/\/(?:[a-z]{2,3}\.)?linkedin\.com\/(?:company|in|school|showcase)\/[^"'\s<>]{2,80}/gi]] as [string, RegExp][];
  return { _v: VERSION, _releve: releve, _rs: rs.filter(([, re]) => compte(h, re)).map(([n]) => n), _recrute: /recrut|carri[èe]re|nous rejoindre|offres d.emploi/i.test(net(h)), _couleurs: couleurs(css, h) };
}

/* ---------- mail du bilan ---------- */
const ETATS: Record<Etat, string> = { ok: "À jour", moyen: "À surveiller", alerte: "À reprendre", neutre: "À vérifier" };
const PUCE: Record<Etat, string> = { ok: "#2F8F5B", moyen: "#D99A12", alerte: "#D2452F", neutre: "#A3A09B" };
function mailBilan(row: Record<string, any>) {
  const r = resultat(row);
  const o = OFFRE[r.formule.id] ?? OFFRE.regulier;
  const nom = r.nom || r.titre || r.site;
  const lien = PAGE + "?d=" + r.id;
  const cs = (r.constats ?? []) as Constat[];
  const comptes = cs.filter((c) => c.etat !== "neutre").length || cs.length, aJour = cs.filter((c) => c.etat === "ok").length;
  const P = "margin:0 0 6px;font:400 15px/1.55 Arial,Helvetica,sans-serif;color:#2E2A27";
  const canaux = `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:0 0 22px">${cs.map((c) => `<tr><td style="padding:12px 0;border-top:1px solid #EFEAE4">
      <p style="margin:0 0 4px;font:700 16px/1.4 Arial,Helvetica,sans-serif;color:#1A1A1A"><span style="display:inline-block;width:10px;height:10px;border-radius:5px;background:${PUCE[c.etat]};margin-right:8px"></span>${esc(c.titre)} <span style="font-weight:400;color:#6B6560">· ${ETATS[c.etat]}</span></p>
      <p style="${P}">${esc(c.texte)}${c.source ? ` <a href="${esc(c.source)}" style="color:#5B3FA0">Voir la page</a>` : ""}</p></td></tr>`).join("")}</table>`;
  const html = gabarit({
    titre: `Le bilan de communication de ${esc(nom)}`,
    aperçu: `${aJour} canaux sur ${comptes} à jour. Vos priorités et la formule proposée.`,
    texte: [
      `Voici le bilan demandé sur fill.studioes.fr. Il porte sur ce que voient vos visiteurs : le site (${esc(String(r.url ?? r.site).replace(/^https?:\/\//, "").replace(/\/$/, ""))}) et vos réponses sur les réseaux et la lettre d’information.`,
      `<b>${aJour} canal${aJour > 1 ? "aux" : ""} sur ${comptes} à jour.</b>`,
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
  const texte = [`Le bilan de communication de ${nom}`, `${aJour} canaux sur ${comptes} à jour.`, "",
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
      if (data.faits?._v !== VERSION) {
        // relevé d'avant la vérification : le site est relu, rien de l'ancien résultat n'est montré
        const p = await charger(new URL(data.url_lue ?? data.site));
        if ("erreur" in p) return json(req, { erreur: "Ce bilan doit être refait et le site ne répond pas : réessayez dans quelques minutes." }, 422);
        const faits = { ...(await analyser(p, data.profil)), _nom: data.faits?._nom ?? null }, k = calculer({ ...data, faits }, data.reponses ?? {});
        Object.assign(data, k);
        await sb.from("diagnostic").update(k).eq("id", data.id);
      }
      sb.from("diagnostic").update({ vues: (data.vues ?? 0) + 1, vu_le: new Date().toISOString() }).eq("id", data.id).then(() => {});
      return json(req, resultat(data));
    }

    if (action === "completer") {
      const { data: row } = await sb.from("diagnostic").select("*").eq("id", idDe(corps.id)).maybeSingle();
      if (!row || !row.constats) return json(req, { erreur: "Ce diagnostic est introuvable." }, 404);
      if (Date.now() - new Date(row.cree).getTime() > 60 * JOUR || row.faits?._v !== VERSION) return json(req, resultat(row));
      const q = corps.reponses ?? {}, tard = Date.now() - new Date(row.cree).getTime() > 3 * 36e5;
      const faux = (Array.isArray(q.faux) ? q.faux : []).filter((x: unknown) => ["actu", "agenda", "reseaux", "lettre", "bulletin", "recrutement"].includes(String(x))).map(String).slice(0, 6);
      const rep: Rep = tard || q.rs_derniere === undefined && q.lettre === undefined && faux.length ? { ...(row.reponses ?? {}), faux } : {
        faux,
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
    const titreLu = titrePage(page.html) || net(page.html.match(/<title[^>]*>([\s\S]*?)<\/title>/i)?.[1] ?? "");
    if (/^\s*(404|403|page (non trouv|introuvable)|erreur|not found|access denied|just a moment|attention required)/i.test(titreLu)) {
      await sb.from("diagnostic").insert({ ...base, url_lue: page.url, erreur: "page d'erreur ou de contrôle" });
      return json(req, { erreur: "Le site renvoie une page d’erreur ou de contrôle anti-robots : il ne peut pas être lu automatiquement." }, 422);
    }
    const hote = new URL(page.url).hostname.replace(/^www\./, "");
    const [lu, { data: v }] = await Promise.all([analyser(page, profil), sb.from("vivier").select("id, nom, type, habitants").ilike("site", `%${hote}%`).limit(1).maybeSingle()]);
    if (!habitants && profil === "commune" && v?.type === "commune" && v.habitants) habitants = v.habitants;
    const titre = str(net(page.html.match(/<title[^>]*>([\s\S]*?)<\/title>/i)?.[1] ?? ""), 160) || hote;
    const nom = v?.nom && profil === "commune" && v.type === "commune" ? v.nom : null;
    const row: Record<string, any> = { ...base, habitants, url_lue: page.url, titre, vid: v?.id ?? null, cree: new Date().toISOString(), faits: { ...lu, _nom: nom } };
    const k = calculer(row, {});
    Object.assign(row, { constats: k.constats, priorites: k.priorites, formule: k.formule, faits: k.faits, reponses: {} });
    await sb.from("diagnostic").insert(row);
    return json(req, resultat(row));
  } catch (e) {
    console.error(e);
    return json(req, { erreur: "Le diagnostic n’a pas abouti. Réessayez dans quelques minutes." }, 500);
  }
});
