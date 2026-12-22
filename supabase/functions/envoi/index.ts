// Envois automatiques de Hors-champ (prospection, campagnes, parcours clients).
// Appelée par pg_cron toutes les 10 minutes en semaine : envoie les messages arrivés à échéance,
// en arrêtant une séquence si l'adresse est en erreur, désinscrite ou a signalé un spam.
// 18 nov 2026 : Brevo a coupé l'envoi du compte (prospection à froid refusée par sa politique).
// Les messages partent désormais par la boîte MX Plan d'OVH (SMTP ssl0.ovh.net, port 465) dès que les secrets
// OVH_SMTP_USER et OVH_SMTP_PASS sont posés dans Supabase.
// 18 nov 2026 (suite) : par OVH, les images de la signature sont jointes au message (cid) au lieu d'être chargées
// depuis les sites : Outlook et les autres messageries bloquent les images distantes d'un expéditeur qu'elles ne
// connaissent pas encore, ce qui laissait une carte vide. Plus aucun appel à Brevo (compte clos) ; un message de
// séquence peut porter un HTML complet (vagues de lancement de Fill), envoyé tel quel avec le lien de désinscription.
import { createClient } from "npm:@supabase/supabase-js@2.49.4";
import nodemailer from "npm:nodemailer@6.9.16";
import { Buffer } from "node:buffer";
import { carteSignature, cidImage, MORCEAUX, urlImage, type Marque } from "../_partage/signature.ts";

const lire = (nom: string) => {
  const v = Deno.env.get(nom);
  if (!v) return undefined;
  if (!v.trim().startsWith("{")) return v;
  try { const o = JSON.parse(v); return o.default ?? Object.values(o)[0]; } catch { return undefined; }
};
const CLE = lire("CLE_SECRETE") ?? lire("SUPABASE_SECRET_KEY") ?? lire("SUPABASE_SECRET_KEYS") ?? lire("SUPABASE_SERVICE_ROLE_KEY") ?? "";
const URL_SB = Deno.env.get("SUPABASE_URL")!;
const SMTP_HOTE = (Deno.env.get("OVH_SMTP_HOST") ?? "").trim() || "ssl0.ovh.net";
const SMTP_USER = (Deno.env.get("OVH_SMTP_USER") ?? "").trim();
const SMTP_PASS = Deno.env.get("OVH_SMTP_PASS") ?? "";
const PAR_SMTP = Boolean(SMTP_USER && SMTP_PASS);
const EXPEDITEUR = Deno.env.get("EXPEDITEUR_EMAIL") ?? "contact@studioes.fr";
// Adresse d'envoi distincte pour la prospection si le secret PROSPECTION_EXPEDITEUR est posé (avec OVH, ce doit être
// la même boîte que OVH_SMTP_USER ou un alias de celle-ci). Les réponses vont toujours à contact@studioes.fr (replyTo).
const EXPEDITEUR_PROSPECTION = (Deno.env.get("PROSPECTION_EXPEDITEUR") ?? "").trim() || EXPEDITEUR;
// Avec OVH, l'adresse d'envoi doit être la boîte authentifiée : sinon le message est refusé ou part mal signé.
const DE_SMTP = SMTP_USER;
const PAR_PASSAGE = 6;      // messages au plus par passage (toutes les 10 minutes)
// plafond quotidien, toutes séquences confondues ; réglable par le secret PLAFOND_JOUR (3 déc 2026 : 20 conseillé
// tant que la boîte d'envoi n'est pas une boîte dédiée à la prospection)
const PAR_JOUR = Math.max(1, Math.min(200, Number(Deno.env.get("PLAFOND_JOUR") ?? "45") || 45));
const sb = createClient(URL_SB, CLE, { auth: { persistSession: false } });
const smtp = PAR_SMTP ? nodemailer.createTransport({ host: SMTP_HOTE, port: 465, secure: true, auth: { user: SMTP_USER, pass: SMTP_PASS } }) : null;

const enc = new TextEncoder();
const signer = async (txt: string) => {
  const k = await crypto.subtle.importKey("raw", enc.encode(CLE), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  const s = new Uint8Array(await crypto.subtle.sign("HMAC", k, enc.encode(txt)));
  return btoa(String.fromCharCode(...s)).replace(/[+/=]/g, (c) => ({ "+": "-", "/": "_", "=": "" } as Record<string, string>)[c]).slice(0, 32);
};
// lien de désinscription : la fonction « desinscription » demande une confirmation sur GET (les robots de sécurité des
// messageries cliquent sur tous les liens) et n'inscrit dans mail_stop que sur POST (bouton ou désabonnement en un clic)
const lienStop = async (email: string) => `${URL_SB}/functions/v1/desinscription?e=${encodeURIComponent(email)}&s=${await signer("stop:" + email)}`;
const echap = (t: string) => t.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" } as Record<string, string>)[c]);
// mesure des clics, sans cookie ni pixel (21 déc 2026). Jusqu'ici la marque était écrite DANS le texte du mail : le
// destinataire lisait « …?utm_source=prospection&utm_campaign=fill-1 ». Désormais le texte montre l'adresse nue, et seul
// le lien HTML porte la marque, avec un mot neutre (« courrier ») et l'identifiant de la campagne. Les dossiers
// (dossiers.studioes.fr) ne portent aucune marque : leur adresse est déjà propre à une structure.
const NOS_SITES = /^https:\/\/(www\.)?(studioes\.fr|fill\.studioes\.fr)(\/|$)/i;
const avecUtm = (u: string, source: string, campagne: string) => {
  if (!NOS_SITES.test(u) || /[?&]utm_source=/.test(u)) return u;
  const [base, frag] = u.split("#");
  return `${base}${base.includes("?") ? "&" : "?"}utm_source=${source}&utm_campaign=${encodeURIComponent(campagne)}${frag !== undefined ? "#" + frag : ""}`;
};
const marquerLiens = (t: string, source: string, campagne: string) => t.replace(/https?:\/\/[^\s<)"]+[^\s<).,;:!?"]/g, (u) => avecUtm(u, source, campagne));
// adresse affichée : sans « https:// », sans paramètre ni clé (la clé d'un dossier reste dans le lien)
const adresseLisible = (u: string) => u.replace(/^https?:\/\/(www\.)?/, "").replace(/[?#].*$/, "").replace(/\/$/, "");
// t est déjà échappé pour le HTML : on déséchappe « & » le temps de marquer l'adresse
const lierUrls = (t: string, source: string, campagne: string) => t.replace(/https?:\/\/[^\s<)]+[^\s<).,;:!?]/g, (u) => {
  const brut = u.replace(/&amp;/g, "&");
  const lisible = NOS_SITES.test(brut) || /^https:\/\/dossiers\.studioes\.fr\//i.test(brut) ? adresseLisible(brut) : brut;
  return `<a href="${avecUtm(brut, source, campagne).replace(/&/g, "&amp;")}" style="color:#141414">${lisible.replace(/&/g, "&amp;")}</a>`;
});

const SIGNATURE: Record<string, string> = {
  studio: "Ewen Soupault\nPhotographie de reportage, sites et applications\n06 51 22 21 07 · studioes.fr · Prendre rendez-vous : https://cal.com/studioes/30min",
  fill: "Ewen Soupault\nFill, service de communication externalisé\n06 51 22 21 07 · fill.studioes.fr · Prendre rendez-vous : https://cal.com/studioes/30min",
};
// carte de signature : images seulement (_partage/signature.ts), jointes au message (cid) quand l'envoi passe par OVH
const signatureHtml = (marque: string, joint = false) => {
  const m: Marque = marque === "fill" ? "fill" : "studio";
  return carteSignature(m, joint ? (p) => `cid:${cidImage(p)}` : (p) => urlImage(m, p));
};
// images de la signature, lues une fois par démarrage de la fonction et jointes à chaque message envoyé par OVH
const IMAGES: Record<string, Promise<Record<string, Buffer> | null>> = {};
const imagesSignature = (marque: string) => IMAGES[marque] ??= (async () => {
  const m: Marque = marque === "fill" ? "fill" : "studio";
  try {
    const out: Record<string, Buffer> = {};
    await Promise.all(MORCEAUX.map(async (p) => { const r = await fetch(urlImage(m, p)); if (!r.ok) throw new Error(`${p} : ${r.status}`); out[p] = Buffer.from(await r.arrayBuffer()); }));
    return out;
  } catch { delete IMAGES[marque]; return null; }
})();

// pièces jointes (Hors-champ ne les met que sur le premier message) : liens https vers nos sites, PDF ou Word, 2 au plus.
const PJ_HOTES = new Set(["fill.studioes.fr", "studioes.fr", "www.studioes.fr"]);
const PJ_EXT = /\.(pdf|docx|doc|odt)$/i;
const piecesJointes = (pj: unknown) => (Array.isArray(pj) ? pj : []).map((p: any) => {
  try {
    const u = new URL(String(p?.url ?? "").trim());
    const ext = PJ_EXT.exec(u.pathname);
    if (u.protocol !== "https:" || !PJ_HOTES.has(u.hostname) || !ext) return null;
    let nom = String(p?.nom ?? "").replace(/\s*:\s*/g, ", ").replace(/[\\/*?"<>|\r\n]+/g, " ").replace(/\s+/g, " ").trim() || decodeURIComponent(u.pathname.split("/").pop() ?? "");
    if (!nom.toLowerCase().endsWith(ext[0].toLowerCase())) nom += ext[0].toLowerCase();
    return { url: u.href, name: nom.slice(-120) };
  } catch { return null; }
}).filter(Boolean).slice(0, 2) as { url: string; name: string }[];

// nom affiché du destinataire : un prénom et un nom, ou rien. Les fiches portent des notes (« maire », « selon le registre »,
// « à confirmer ») qui partaient telles quelles dans l'en-tête « À » (21 déc 2026).
const nomAffiche = (n: unknown) => {
  const s = String(n ?? "").split(/[(,;:]/)[0].replace(/["<>]/g, "").replace(/\s+/g, " ").trim();
  if (/^(m\.|mr|mme|monsieur|madame|service|secr[ée]tariat|direction|mairie|commune|accueil|le |la |les |l['’])/i.test(s)) return "";
  return /^\p{Lu}[\p{L}'’.-]+( (de|du|des|le|la|Le|La|d['’])?\s?\p{Lu}[\p{L}'’.-]*){1,3}$/u.test(s) ? s.slice(0, 60) : "";
};

async function envoyer(d: any) {
  const stop = await lienStop(d.email);
  // liens de nos sites marqués pour GoatCounter : prospection ou suivi client, campagne = la marque et le rang du message
  const source = d.type === "prospection" ? "courrier" : "suivi";
  const campagne = `${d.campagne || (d.marque === "fill" ? "fill" : "studio")}-${d.rang ?? 1}`;
  d = { ...d, corps: String(d.corps ?? ""), ...(d.html ? { html: marquerLiens(String(d.html), source, campagne) } : {}) };
  const sig = SIGNATURE[d.marque] ?? SIGNATURE.studio;
  // piste « diffusion » (mails d'information, candidatures) : ni pied ni en-tête de désinscription
  const desinscription = d.type === "prospection" && !d.sans_pied;
  const pied = desinscription ? `\n\nVous ne souhaitez plus recevoir de message de Studio ES ni de Fill ? Répondez simplement « stop », ou : ${stop}` : "";
  const texte = d.html ? `${d.corps.trim()}${pied}` : `${d.corps.trim()}\n\n${sig}${pied}`;
  const images = !d.html && smtp ? await imagesSignature(d.marque) : null;
  // message en HTML complet (vague de lancement) : envoyé tel quel, le lien de désinscription remplace {{ unsubscribe }}
  const htmlComplet = d.html ? String(d.html).replace(/<a href="\{\{ mirror \}\}"[^>]*>[\s\S]*?<\/a>/g, "").replace(/\{\{\s*unsubscribe\s*\}\}/g, stop) : null;
  const html = htmlComplet ?? `<!doctype html><html lang="fr"><head><meta charset="utf-8"></head><body style="margin:0;padding:0">
<div style="font:15px/1.55 Arial,Helvetica,sans-serif;color:#141414;max-width:640px;padding:20px 18px 28px">${lierUrls(echap(d.corps.trim()), source, campagne).replace(/\n/g, "<br>")}
${signatureHtml(d.marque, Boolean(images))}
${desinscription ? `<p style="margin:28px 0 0;font-size:12px;color:#8A8680">Vous ne souhaitez plus recevoir de message de Studio ES ni de Fill ? Répondez simplement « stop », ou <a href="${stop}" style="color:#8A8680">cliquez ici</a>.</p>` : ""}
</div></body></html>`;
  const de = d.type === "prospection" ? EXPEDITEUR_PROSPECTION : EXPEDITEUR;
  const nomRetour = d.marque === "fill" ? "Ewen Soupault, Fill" : "Ewen Soupault, Studio ES";
  const enTetes: Record<string, string> = {
    ...(desinscription ? { "List-Unsubscribe": `<${stop}>`, "List-Unsubscribe-Post": "List-Unsubscribe=One-Click" } : {}),
    // une relance arrive dans la même conversation que le premier message
    ...(d.precedent ? { "In-Reply-To": d.precedent, "References": d.precedent } : {}),
  };
  const pj = piecesJointes(d.pj);

  if (smtp) {
    const nomDest = nomAffiche(d.nom);
    const jointes: any[] = pj.map((p) => ({ filename: p.name, path: p.url }));
    if (images) for (const p of MORCEAUX) jointes.push({ filename: `signature-${p}.png`, content: images[p], contentType: "image/png", cid: cidImage(p), contentDisposition: "inline" });
    const info = await smtp.sendMail({
      from: { name: "Ewen Soupault", address: DE_SMTP || de },
      replyTo: { name: nomRetour, address: "contact@studioes.fr" },
      to: nomDest ? { name: nomDest, address: d.email } : d.email,
      ...(d.cc ? { cc: d.cc } : {}),
      subject: d.objet, text: texte, html,
      headers: enTetes,
      ...(jointes.length ? { attachments: jointes } : {}),
    });
    const refuses = (info.rejected ?? []) as unknown[];
    if (refuses.length) throw new Error(`OVH : adresse refusée (${refuses.join(", ").slice(0, 150)})`);
    return String(info.messageId ?? "");
  }

  throw new Error("boîte OVH non réglée (OVH_SMTP_USER, OVH_SMTP_PASS)");
}

// erreurs qui viennent de la boîte d'envoi ou du serveur, pas de l'adresse du destinataire
function pannePlateforme(e: unknown): boolean {
  const s = String((e as any)?.code ?? "") + " " + String((e as any)?.responseCode ?? "") + " " + String(e);
  if (/recipients were rejected|adresse refusée/i.test(s)) return false;
  return /Invalid login|Authentication|\b535\b|\b534\b|\b454\b|\b421\b|EAUTH|ECONNECTION|ETIMEDOUT|ESOCKET|ECONNREFUSED|ENOTFOUND|EDNS|Greeting never received|boîte OVH non réglée|too many|rate limit/i.test(s);
}

async function passage(forcer = false) {
  const jour = new Date().toLocaleDateString("en-GB", { timeZone: "Europe/Paris", weekday: "short" });
  const heure = Number(new Date().toLocaleString("en-GB", { timeZone: "Europe/Paris", hour: "2-digit", hour12: false }));
  if (!forcer && (["Sat", "Sun"].includes(jour) || heure < 8 || heure >= 18)) return { pause: `${jour} ${heure} h` };
  const deja = (await sb.rpc("sequence_envoyes_aujourdhui")).data ?? 0;
  const place = Math.max(0, Math.min(PAR_PASSAGE, PAR_JOUR - deja));
  if (!place) return { plafond: deja };
  const { data: dus, error } = await sb.rpc("sequence_dus", { lim: place });
  if (error) throw error;
  const bilan: any[] = [];
  for (const d of dus ?? []) {
    const stop = (await sb.from("mail_stop").select("email").eq("email", d.email).maybeSingle()).data;
    if (stop) { await sb.rpc("sequence_arreter", { p_email: d.email, p_statut: "desinscrit", p_raison: "ne souhaite plus de mails" }); bilan.push({ email: d.email, arrete: "desinscrit" }); continue; }
    try {
      // sequence_dus ne renvoie pas (encore) les pièces jointes : on les lit sur le message lui-même
      if (d.pj === undefined || d.html === undefined) {
        const m = (await sb.from("sequence_message").select("pj, html").eq("id", d.message_id).maybeSingle()).data;
        d.pj ??= m?.pj ?? null; d.html ??= m?.html ?? null;
      }
      if (d.sans_pied === undefined || d.campagne === undefined) {
        const s = (await sb.from("sequence").select("sans_pied, campagne").eq("id", d.sequence_id).maybeSingle()).data;
        d.sans_pied ??= s?.sans_pied === true; d.campagne ??= s?.campagne ?? "";
      }
      const id = await envoyer(d);
      await sb.from("sequence_message").update({ statut: "envoye", envoye_le: new Date().toISOString(), brevo_id: id }).eq("id", d.message_id);
      const reste = (await sb.from("sequence_message").select("id").eq("sequence_id", d.sequence_id).eq("statut", "prevu")).data ?? [];
      if (!reste.length) await sb.from("sequence").update({ statut: "terminee", maj: new Date().toISOString() }).eq("id", d.sequence_id).eq("statut", "active");
      bilan.push({ email: d.email, rang: d.rang, envoye: true });
    } catch (e) {
      // 3 déc 2026 : une panne de la boîte (mot de passe refusé, compte bloqué, serveur injoignable) n'est pas la faute
      // du destinataire. Le 1er décembre, l'erreur 535 d'OVH a classé 91 séquences « en erreur » en un passage.
      // Désormais : on laisse le message « prévu », on ne touche pas à la séquence et on arrête le passage.
      if (pannePlateforme(e)) {
        bilan.push({ email: d.email, panne: String(e).slice(0, 200) });
        return { panne: String(e).slice(0, 300), envoyes: bilan, voie: "ovh" };
      }
      await sb.from("sequence_message").update({ statut: "echec", erreur: String(e).slice(0, 300) }).eq("id", d.message_id);
      await sb.from("sequence").update({ statut: "erreur", raison: String(e).slice(0, 200), maj: new Date().toISOString() }).eq("id", d.sequence_id);
      bilan.push({ email: d.email, erreur: String(e) });
    }
  }
  return { envoyes: bilan, voie: "ovh", expediteur_prospection: EXPEDITEUR_PROSPECTION };
}

Deno.serve(async (req) => {
  const jeton = (req.headers.get("Authorization") ?? "").replace(/^Bearer /, "");
  const ok = Boolean(CLE) && jeton.length >= 32 && (jeton === CLE || (await sb.rpc("verifier_jeton_pilote", { p: jeton })).data === true);
  if (!ok) return new Response("Réservé au serveur", { status: 401 });
  if (!smtp) return new Response(JSON.stringify({ erreur: "boîte OVH non réglée" }), { status: 500 });
  const corps = await req.json().catch(() => ({}));
  // { "test": "adresse", "marque"?: "studio" | "fill", "type"?: "prospection" } : un message d'essai par la voie en
  // place, sans toucher aux séquences
  if (typeof corps.test === "string" && corps.test.includes("@")) {
    const marque = corps.marque === "fill" ? "fill" : "studio";
    try {
      const id = await envoyer({ email: corps.test, marque, type: corps.type === "prospection" ? "prospection" : "test", objet: `Essai d'envoi Hors-champ (${marque === "fill" ? "Fill" : "Studio ES"})`, campagne: "essai", corps: "Bonjour,\n\nCeci est un essai d'envoi automatique depuis Hors-champ.\n\nUne page : https://studioes.fr/metiers/photographie/\nUn dossier : https://dossiers.studioes.fr/exemple-cadrage-saison/#k=essai\n\nBien cordialement" });
      return new Response(JSON.stringify({ test: "ok", voie: "ovh", marque, signature_jointe: Boolean(smtp && await imagesSignature(marque)), id }), { headers: { "content-type": "application/json" } });
    } catch (e) { return new Response(JSON.stringify({ test: "echec", voie: "ovh", erreur: String(e) }), { status: 500, headers: { "content-type": "application/json" } }); }
  }
  try { return new Response(JSON.stringify(await passage(corps.forcer === true)), { headers: { "content-type": "application/json" } }); }
  catch (e) { return new Response(JSON.stringify({ erreur: String(e) }), { status: 500, headers: { "content-type": "application/json" } }); }
});
