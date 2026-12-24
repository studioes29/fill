// Formulaires des sites (studioes.fr, fill.studioes.fr, dossiers.studioes.fr, piercevaltattoo.fr), à la place de FormSubmit.
// Chaque message est d'abord enregistré (table formulaire_message), puis envoyé par mail depuis la boîte OVH contact@studioes.fr (_partage/smtp.ts).
// POST JSON ou multipart (pièces jointes) : champs libres ; champs réservés :
//   _subject (objet du mail), _honey (piège à robots), _next (redirection après un envoi de formulaire classique),
//   _dest ("studio" par défaut, ou "pierceval"), _replyto, _autoresponse (bons de commande), _type et _fin (résiliation d'un suivi), _template et _captcha ignorés.
// Réponse JSON {success:"true"} comme FormSubmit, ou redirection 303 vers _next pour un formulaire HTML classique.
import { CLE_ENVOI, envoyerSmtp } from "../_partage/smtp.ts";
import { gabarit } from "../_partage/courriel.ts";
// l'accusé de réception est le même modèle que celui du suivi de projet (dépôt « dossiers »), montré tel quel dans Hors-champ
import { mailDe, prenom } from "https://raw.githubusercontent.com/studioes29/dossiers/d9679b60e1068a70c9bb233aac2818f038598a0f/outils/projet/mails.js";
import { createClient } from "npm:@supabase/supabase-js@2.49.4";

const lire = (nom: string) => {
  const v = Deno.env.get(nom);
  if (!v) return undefined;
  if (!v.trim().startsWith("{")) return v;
  try { const o = JSON.parse(v); return o.default ?? Object.values(o)[0]; } catch { return undefined; }
};
const CLE_SECRETE = lire("CLE_SECRETE") ?? lire("SUPABASE_SECRET_KEY") ?? lire("SUPABASE_SECRET_KEYS") ?? lire("SUPABASE_SERVICE_ROLE_KEY") ?? "";
const ORIGINES = [
  "https://studioes.fr", "https://www.studioes.fr", "https://fill.studioes.fr", "https://dossiers.studioes.fr",
  "https://piercevaltattoo.fr", "https://www.piercevaltattoo.fr",
];
const DEST: Record<string, { to: string; nom: string; origines: string[] }> = {
  studio: { to: Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr", nom: "Formulaire Studio ES", origines: ORIGINES.slice(0, 4) },
  pierceval: { to: Deno.env.get("PIERCEVAL_EMAIL") ?? "piercevaltattoo@gmail.com", nom: "Site Pierceval Tattoo", origines: ORIGINES.slice(4) },
};
// marque de l'accusé envoyé au visiteur, selon le site d'où vient le message
const MARQUE: Record<string, "studio" | "fill"> = { "https://studioes.fr": "studio", "https://www.studioes.fr": "studio", "https://fill.studioes.fr": "fill" };
const NOM = { studio: "Studio ES", fill: "Fill" };
// ce que l'accusé reprend de la saisie : un prénom et un lieu courts, sans adresse web (il part vers une adresse non vérifiée)
const sage = (t: unknown, n: number) => { const x = String(t ?? "").trim(); return x.length <= n && !/https?:|www\.|\/\/|@|\.[a-z]{2,}(\/|$)/i.test(x) ? x : ""; };
const enTexte = (h: string) => h.replace(/<style[\s\S]*?<\/style>|<title>[\s\S]*?<\/title>|<div style="display:none[\s\S]*?<\/div>/g, "").replace(/<a href="(https:[^"]+)"[^>]*>(?:(?!<\/a>)[\s\S])*?<img[\s\S]*?<\/a>/g, "").replace(/<a href="(https:[^"]+)"[^>]*>([\s\S]*?)<\/a>/g, "$2 : $1").replace(/<br>|<\/(p|h1|tr)>/g, "\n").replace(/<[^>]+>/g, " ").replace(/&nbsp;/g, " ").replace(/&rarr;/g, "").replace(/&amp;/g, "&").replace(/[ \t]+/g, " ").replace(/ ?\n[ \n]*/g, "\n\n").trim();
const MAX_PJ = 8 * 1024 * 1024;
const MAIL = /^[^@\s]+@[^@\s]+\.[^@\s]+$/;

const cors = (req: Request) => {
  const o = req.headers.get("Origin") ?? "";
  return {
    "Access-Control-Allow-Origin": ORIGINES.includes(o) ? o : ORIGINES[0],
    "Access-Control-Allow-Headers": "content-type, accept",
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Vary": "Origin",
  };
};
const json = (req: Request, d: unknown, status = 200) =>
  new Response(JSON.stringify(d), { status, headers: { ...cors(req), "Content-Type": "application/json" } });
const esc = (s: string) => s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const propre = (s: unknown, n = 5000) => String(s ?? "").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f]/g, "").trim().slice(0, n);
const b64 = (u: Uint8Array) => { let s = ""; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode(...u.subarray(i, i + 0x8000)); return btoa(s); };

async function courriel(corps: Record<string, unknown>) {
  const cle = CLE_ENVOI;
  if (!cle) return false;
  const r = await envoyerSmtp({
    method: "POST",
    headers: { "api-key": cle, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify(corps),
  }).catch(() => null);
  return Boolean(r?.ok);
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return json(req, { success: "false", message: "Méthode" }, 405);

  const origine = req.headers.get("Origin") ?? (req.headers.get("Referer") ? new URL(req.headers.get("Referer")!).origin : "");
  if (!ORIGINES.includes(origine)) return json(req, { success: "false", message: "Origine non autorisée" }, 403);

  const champs: Record<string, string> = {};
  const pj: { name: string; content: string }[] = [];
  let taille = 0;
  const type = req.headers.get("content-type") ?? "";
  try {
    if (type.includes("application/json")) {
      const b = await req.json();
      for (const [k, v] of Object.entries(b ?? {})) champs[propre(k, 80)] = typeof v === "string" ? propre(v) : propre(JSON.stringify(v));
    } else {
      const fd = await req.formData();
      for (const [k, v] of fd.entries()) {
        if (typeof v === "string") { const c = propre(k, 80); champs[c] = champs[c] ? champs[c] + ", " + propre(v) : propre(v); }
        else if (v.size > 0 && (taille += v.size) <= MAX_PJ && pj.length < 6) pj.push({ name: propre(v.name, 120) || "piece-jointe", content: b64(new Uint8Array(await v.arrayBuffer())) });
      }
    }
  } catch { return json(req, { success: "false", message: "Requête illisible" }, 400); }

  const next = champs._next;
  const repondre = () => next && ORIGINES.some((o) => next.startsWith(o + "/"))
    ? new Response(null, { status: 303, headers: { Location: next } })
    : json(req, { success: "true", message: "Message envoyé" });
  if (champs._honey) return repondre(); // robot : on fait comme si

  const cle = Object.keys(DEST).find((d) => d === champs._dest) ?? (DEST.pierceval.origines.includes(origine) ? "pierceval" : "studio");
  const d = DEST[cle];
  if (!d.origines.includes(origine)) return json(req, { success: "false", message: "Destination non autorisée" }, 403);

  const sujet = propre(champs._subject, 180) || `Nouveau message depuis ${origine.replace("https://", "")}`;
  const visibles = Object.entries(champs).filter(([k, v]) => !k.startsWith("_") && v !== "");
  if (!visibles.length) return json(req, { success: "false", message: "Formulaire vide" }, 400);

  const sb = createClient(Deno.env.get("SUPABASE_URL")!, CLE_SECRETE, { auth: { persistSession: false } });
  const ip = req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ?? "?";
  const { count } = await sb.from("formulaire_message").select("id", { count: "exact", head: true })
    .eq("ip", ip).gte("recu_le", new Date(Date.now() - 600e3).toISOString());
  if ((count ?? 0) >= 12) return json(req, { success: "false", message: "Trop d'envois, réessayez dans quelques minutes" }, 429);
  const { data: ligne } = await sb.from("formulaire_message")
    .insert({ dest: cle, origine, sujet, champs: Object.fromEntries(visibles), ip }).select("id").single();

  const email = visibles.find(([k]) => /^(email|e-mail|mail|courriel)$/i.test(k))?.[1] ?? champs._replyto;
  const nom = visibles.find(([k]) => /^(nom|name|prenom|structure)$/i.test(k))?.[1];
  // le formulaire d'un client (Pierceval) reste sans marque Studio ES
  const html = cle === "pierceval"
    ? `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>${esc(sujet)}</title></head><body style="margin:0;padding:24px;font:16px/1.55 Arial,Helvetica,sans-serif;color:#1C1A19"><p style="margin:0 0 18px;font-size:21px;font-weight:bold">${esc(sujet)}</p>${visibles.map(([k, v]) => `<p style="margin:0 0 14px"><b>${esc(k)}</b><br>${esc(v).replace(/\n/g, "<br>")}</p>`).join("")}</body></html>`
    : gabarit({ marque: origine.includes("fill.") ? "fill" : "studio", interne: true, titre: esc(sujet),
    lignes: visibles.map(([k, v]) => [esc(k), esc(v).replace(/\n/g, "<br>")]),
    apres: [`Envoyé depuis ${esc(origine)} le ${new Date().toLocaleString("fr-FR", { timeZone: "Europe/Paris" })}.`] });
  const texte = visibles.map(([k, v]) => `${k}: ${v}`).join("\n");
  const expediteur = Deno.env.get("EXPEDITEUR_EMAIL") ?? "contact@studioes.fr";

  const ok = await courriel({
    sender: { name: d.nom, email: expediteur },
    to: [{ email: d.to }],
    ...(email && MAIL.test(email) ? { replyTo: { email, ...(nom ? { name: nom.slice(0, 70) } : {}) } } : {}),
    subject: sujet, htmlContent: html, textContent: texte,
    ...(pj.length ? { attachment: pj } : {}),
  });

  // Accusé de réception au signataire d'un bon de commande (champ _autoresponse, comme FormSubmit),
  // limité aux bons de commande des dossiers pour ne pas servir de relais d'envoi.
  const ar = propre(champs._autoresponse, 2500);
  if (ar && cle === "studio" && origine === "https://dossiers.studioes.fr" && /^commande/i.test(sujet) && email && MAIL.test(email)) {
    await courriel({
      sender: { name: "Studio ES", email: expediteur },
      to: [{ email }], replyTo: { email: "contact@studioes.fr", name: "Ewen Soupault, Studio ES" },
      subject: sujet, textContent: ar,
      htmlContent: gabarit({ marque: /\bfill\b|relais/i.test(sujet) ? "fill" : "studio", titre: "Commande reçue", suite: "merci",
        texte: ar.split(/\n{2,}/).map((x) => esc(x).replace(/\n/g, "<br>")) }),
    });
  }
  // Accusé de réception au visiteur (studioes.fr et fill.studioes.fr) : il garde une trace de sa demande et peut réserver
  // un appel sans attendre la réponse. La fiche de suivi vient d'être créée par la base : l'accusé reprend le devis choisi.
  const marque = MARQUE[origine];
  if (marque && cle === "studio" && email && MAIL.test(email)) {
    let sujetA = "Votre demande est bien arrivée", htmlA = "";
    if (champs._type === "resiliation" && marque === "studio") {
      // Résiliation d'un suivi (page /resilier/ de studioes.fr) : l'accusé confirme la réception et la date de fin,
      // calculée ici (un mois de préavis, ou la date demandée si elle est plus tardive).
      const jour = (d: Date) => d.toLocaleDateString("fr-FR", { timeZone: "Europe/Paris", day: "numeric", month: "long", year: "numeric" }).replace(/^1 /, "1er ");
      const fin = new Date(); fin.setMonth(fin.getMonth() + 1);
      const voulue = new Date(propre(champs._fin, 10) + "T12:00:00Z");
      const contrat = sage(visibles.find(([k]) => /^contrat$/i.test(k))?.[1], 80);
      sujetA = "Votre demande est bien arrivée : la fin du suivi";
      htmlA = gabarit({ marque, titre: "Demande reçue", suite: "la fin de votre suivi", bonjour: esc(prenom({ contact: sage(nom, 60) })),
        texte: ["Votre demande de résiliation est bien arrivée. Merci pour le temps passé ensemble."],
        lignes: [...(contrat ? [["Contrat", esc(contrat)]] : []), ["Reçue", `le ${jour(new Date())}`], ["Fin", `le ${jour(!isNaN(voulue.getTime()) && voulue > fin ? voulue : fin)}`]],
        apres: ["Jusqu’à cette date, l’hébergement et la maintenance sont assurés comme aujourd’hui. Je vous écris avant pour vous transmettre votre site.", "Une question, ou un changement d’avis ? Répondez à ce message."] });
    } else {
      const { data: p } = ligne ? await sb.from("projet").select("marque, proc, contact, structure, objet, devis, suivi, type_client").eq("ref", "form:" + ligne.id).maybeSingle() : { data: null };
      const c = { marque, proc: p?.proc ?? "message", contact: sage(p?.contact ?? nom, 60), structure: p && p.structure === p.contact ? sage(p.contact, 60) : "", objet: p?.objet, type_client: p?.type_client, devis: (p?.devis?.lignes ?? []).every((x: any) => sage(x.l, 90)) ? p?.devis ?? null : null, suivi: { date: p?.suivi?.date ?? null, lieu: sage(p?.suivi?.lieu, 80) } };
      htmlA = mailDe("accuse", c)!.html;
    }
    await courriel({
      sender: { name: NOM[marque], email: expediteur },
      to: [{ email }], replyTo: { email: "contact@studioes.fr", name: `Ewen Soupault, ${NOM[marque]}` },
      subject: sujetA, textContent: enTexte(htmlA), htmlContent: htmlA,
    });
  }
  if (ligne) await sb.from("formulaire_message").update({ envoye: ok }).eq("id", ligne.id);
  // Le message est enregistré même si l'envoi du mail échoue : on répond donc toujours « envoyé » au visiteur.
  return repondre();
});
