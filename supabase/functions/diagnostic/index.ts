// Diagnostic express (page fill.studioes.fr/diagnostic-express/).
//
// Le visiteur donne l'adresse de son site et son profil (commune, collectivité, structure publique, entreprise, association).
// La fonction lit la page d'accueil puis la page des actualités, avec la même analyse que les relevés de prospection
// (fonction SQL vivier_constat_faits), en tire cinq constats et une formule, et enregistre le tout dans la table « diagnostic ».
//
// POST {action:"lire", site, profil, habitants?, objectif?, vacant?}   lecture d'un site (8 par heure et par connexion)
// POST {action:"voir", id}                                              relecture d'un diagnostic (lien partagé, 60 jours)
//
// Aucun secret propre : clés Supabase seulement (CLE_SECRETE ou variables fournies par Supabase).
import { createClient } from "npm:@supabase/supabase-js@2.49.4";

const lire = (nom: string) => {
  const v = Deno.env.get(nom);
  if (!v) return undefined;
  if (!v.trim().startsWith("{")) return v;
  try { const o = JSON.parse(v); return o.default ?? Object.values(o)[0]; } catch { return undefined; }
};
const CLE = lire("CLE_SECRETE") ?? lire("SUPABASE_SECRET_KEY") ?? lire("SUPABASE_SECRET_KEYS") ?? lire("SUPABASE_SERVICE_ROLE_KEY") ?? "";
const sb = createClient(Deno.env.get("SUPABASE_URL")!, CLE, { auth: { persistSession: false } });
const ORIGINES = ["https://fill.studioes.fr", "https://www.fill.studioes.fr"];
const PAR_HEURE = 8;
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
const ident = () => { const a = "abcdefghijkmnpqrstuvwxyz23456789"; const b = crypto.getRandomValues(new Uint8Array(10)); return [...b].map((x) => a[x % a.length]).join(""); };
const sansTiret = (t: string) => t.replace(/\s*[—–]\s*/g, " : ");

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

/* ---------- constats ---------- */
type Constat = { cle: string; titre: string; etat: "ok" | "moyen" | "alerte" | "neutre"; texte: string; source?: string; date?: string; jours?: number; liste?: string[]; mobile?: boolean; https?: boolean; annee?: number };

function constats(p: Profil, f: Record<string, any>, a: Record<string, any> | null, pageActus: string | null, objectif: string): Constat[] {
  const max = (x?: Date | null, y?: Date | null) => (x && y ? (x > y ? x : y) : x ?? y ?? null);
  const min = (x?: Date | null, y?: Date | null) => (x && y ? (x < y ? x : y) : x ?? y ?? null);
  const der = max(dt(f.derniere_date), dt(a?.derniere_date));
  const pro = min(dt(f.prochaine_date), dt(a?.prochaine_date));
  const source = der && a?.derniere_date && dt(a.derniere_date)?.getTime() === der.getTime() ? pageActus ?? undefined : undefined;
  const c: Constat[] = [];
  const pub = public_(p);

  // 1. dernière actualité
  if (der) {
    const j = Math.round((auj().getTime() - der.getTime()) / JOUR);
    const etat = j <= 31 ? "ok" : j <= 90 ? "moyen" : "alerte";
    const suite = etat === "ok" ? "Le site est tenu à jour."
      : etat === "moyen" ? "Un rythme plus régulier rassure les visiteurs."
      : pub ? "Un habitant qui consulte le site ne voit pas la vie actuelle de la commune ou de la structure."
      : "Un client qui consulte le site peut douter que les informations soient encore valables.";
    c.push({ cle: "actu", titre: "Dernière actualité", etat, texte: `Publication la plus récente datée du ${dateFr(der)}, ${depuis(der)}. ${suite}`, source, date: der.toISOString().slice(0, 10), jours: j });
  } else {
    c.push({ cle: "actu", titre: "Dernière actualité", etat: pub ? "alerte" : "moyen",
      texte: pageActus ? "Une page d’actualités existe, mais aucune date de publication n’y a été trouvée." : "Aucune actualité datée trouvée sur la page d’accueil, ni de page d’actualités.",
      source: pageActus ?? undefined });
  }

  // 2. agenda
  const rub: string[] = [...(f.rubriques ?? []), ...(a?.rubriques ?? [])];
  if (pro) c.push({ cle: "agenda", titre: pub ? "Agenda" : "Agenda et événements", etat: "ok", texte: `Prochain rendez-vous annoncé : ${dateFr(pro)}.`, date: pro.toISOString().slice(0, 10) });
  else if (rub.includes("agenda")) c.push({ cle: "agenda", titre: pub ? "Agenda" : "Agenda et événements", etat: "moyen", texte: "Une rubrique agenda existe, mais aucun événement à venir n’y a été trouvé." });
  else c.push({ cle: "agenda", titre: pub ? "Agenda" : "Agenda et événements", etat: pub ? "moyen" : "neutre",
    texte: pub ? "Aucun agenda repéré sur la page d’accueil." : "Aucun événement à venir annoncé sur la page d’accueil. Utile si vous organisez des portes ouvertes, salons ou ateliers." });

  // 3. réseaux
  const rs = [["Facebook", f.facebook], ["Instagram", f.instagram], ["LinkedIn", f.linkedin]].filter(([, v]) => v).map(([n]) => n as string);
  c.push(rs.length
    ? { cle: "reseaux", titre: "Réseaux sociaux", etat: "ok", liste: rs, texte: `Liens vers ${rs.join(", ").replace(/, ([^,]+)$/, " et $1")} présents sur le site. L’activité des pages elles-mêmes ne peut pas être lue ici : elle se vérifie lors d’un échange.` }
    : { cle: "reseaux", titre: "Réseaux sociaux", etat: pub ? "moyen" : "alerte", liste: [], texte: "Aucun lien vers un réseau social sur la page d’accueil. Si des pages existent, un lien depuis le site aide les visiteurs à les trouver." });

  // 4. téléphone et sécurité
  const mobile = Boolean(f.mobile), https = Boolean(f.https);
  c.push({ cle: "mobile", titre: "Lecture sur téléphone", etat: mobile && https ? "ok" : "alerte", mobile, https,
    texte: mobile && https ? "Le site est prévu pour les téléphones et utilise une connexion sécurisée (https)."
      : [!mobile ? "Le site ne semble pas prévu pour la lecture sur téléphone." : "", !https ? "Le site n’utilise pas de connexion sécurisée (https) : certains navigateurs l’affichent comme « non sécurisé »." : ""].filter(Boolean).join(" ") });

  // 5. entretien général
  const an = auj().getUTCFullYear();
  if (f.copyright) c.push({ cle: "entretien", titre: "Mise à jour générale", etat: f.copyright <= an - 3 ? "moyen" : "ok", annee: f.copyright,
    texte: f.copyright <= an - 3 ? `Le pied de page affiche ${f.copyright} : signe possible d’un site peu entretenu.` : `Le pied de page affiche ${f.copyright}.` });
  else c.push({ cle: "entretien", titre: "Mise à jour générale", etat: "neutre", texte: "Aucune année affichée en pied de page : rien à en conclure." });

  // entreprise qui recrute : page carrière
  if (!pub && objectif === "developper") {
    const rec = rub.includes("recrut") || rub.includes("carri");
    c.push({ cle: "recrutement", titre: "Recrutement", etat: rec ? "ok" : "moyen",
      texte: rec ? "Le site mentionne le recrutement ou les carrières." : "Le site ne mentionne pas le recrutement : une page dédiée aide les candidats à se projeter." });
  }
  return c.map((x) => ({ ...x, texte: sansTiret(x.texte) }));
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

  try {
    if (action === "voir") {
      const id = str(corps.id, 16).replace(/[^a-z0-9]/g, "");
      const { data } = await sb.from("diagnostic").select("id, cree, site, url_lue, profil, habitants, objectif, vacant, titre, constats, formule, faits, vues").eq("id", id).maybeSingle();
      if (!data || !data.constats) return json(req, { erreur: "Ce diagnostic est introuvable." }, 404);
      if (Date.now() - new Date(data.cree).getTime() > 60 * JOUR) return json(req, { erreur: "Ce diagnostic date de plus de 60 jours : relancez-le pour un relevé à jour." }, 410);
      sb.from("diagnostic").update({ vues: (data.vues ?? 0) + 1, vu_le: new Date().toISOString() }).eq("id", id).then(() => {});
      const f = (data.faits ?? {}) as Record<string, any>;
      return json(req, { id: data.id, le: data.cree, site: data.site, url: data.url_lue, profil: data.profil, habitants: data.habitants, objectif: data.objectif, vacant: data.vacant,
        titre: data.titre, constats: data.constats, formule: { id: data.formule, raison: f._raison ?? "" }, nom: f._nom ?? null, rattrapage: Boolean(f._rattrapage) });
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

    // page d'accueil (https d'abord, http ensuite)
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

    // page des actualités
    const lien = lienActus(page.html, page.url);
    let a: Record<string, any> | null = null;
    if (lien) {
      const p2 = await charger(new URL(lien));
      if (!("erreur" in p2) && p2.html.length > 300) a = await faits(p2.html, p2.url);
    }

    // commune déjà connue du fichier de prospection : population et nom
    const hote = new URL(page.url).hostname.replace(/^www\./, "");
    const { data: v } = await sb.from("vivier").select("id, nom, type, habitants").ilike("site", `%${hote}%`).limit(1).maybeSingle();
    if (!habitants && profil === "commune" && v?.type === "commune" && v.habitants) habitants = v.habitants;

    const cs = constats(profil, f, a, a ? lien : null, objectif);
    const fo = formule(profil, habitants, objectif, vacant);
    const rattrapage = !vacant && cs.find((c) => c.cle === "actu")?.etat === "alerte";
    const titre = str((f.titre ?? "").replace(/&#8211;|&#8212;|&ndash;|&mdash;/g, "-").replace(/&#0?39;|&#8217;|&rsquo;/g, "’").replace(/&amp;/g, "&"), 160) || hote;
    const nom = v?.nom && profil === "commune" && v.type === "commune" ? v.nom : null;
    delete f.extrait;
    if (a) delete a.extrait;
    await sb.from("diagnostic").insert({ ...base, habitants, url_lue: page.url, titre, constats: cs, formule: fo.id, vid: v?.id ?? null,
      faits: { ...f, actus: a ? { page: lien, ...a } : undefined, _raison: fo.raison, _nom: nom, _rattrapage: rattrapage } });
    return json(req, { id, le: new Date().toISOString(), site: u.href, url: page.url, profil, habitants, objectif, vacant, titre, nom, constats: cs, formule: fo, rattrapage });
  } catch (e) {
    console.error(e);
    return json(req, { erreur: "Le diagnostic n’a pas abouti. Réessayez dans quelques minutes." }, 500);
  }
});
