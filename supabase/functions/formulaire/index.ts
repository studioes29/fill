// Formulaires des sites (studioes.fr, fill.studioes.fr, dossiers.studioes.fr, piercevaltattoo.fr), à la place de FormSubmit.
// Chaque message est d'abord enregistré (table formulaire_message), puis envoyé par mail depuis la boîte OVH contact@studioes.fr (_partage/smtp.ts).
// POST JSON ou multipart (pièces jointes) : champs libres ; champs réservés :
//   _subject (objet du mail), _honey (piège à robots), _next (redirection après un envoi de formulaire classique),
//   _dest ("studio" par défaut, ou "pierceval"), _replyto, _autoresponse (bons de commande), _type et _fin (résiliation d'un suivi), _template et _captcha ignorés.
// Réponse JSON {success:"true"} comme FormSubmit, ou redirection 303 vers _next pour un formulaire HTML classique.
import { CLE_ENVOI, envoyerSmtp } from "../_partage/smtp.ts";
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
const RDV = "https://cal.com/studioes/30min";
type Accuse = { marque: string; fond: string; site: string; lignes: string[]; texte: string };
const accuser = (marque: string, fond: string, site: string, lignes: string[]): Accuse => ({
  marque, fond, site, lignes,
  texte: ["Bonjour,", ...lignes, "Bien cordialement,", `Ewen Soupault\n${marque} · ${site}`].join("\n\n"),
});
const ACCUSES: Record<string, Accuse> = {};
ACCUSES["https://studioes.fr"] = ACCUSES["https://www.studioes.fr"] = accuser("Studio ES", "#F4F1E8", "studioes.fr", [
  "Votre demande est bien arrivée chez Studio ES. Vous recevrez une réponse sous 48 heures, avec un devis détaillé si votre projet s’y prête.",
  `Pour aller plus vite, vous pouvez réserver un appel de 30 minutes, en visio ou au téléphone : ${RDV}`,
  "Pour compléter votre demande, il suffit de répondre à ce message.",
]);
ACCUSES["https://fill.studioes.fr"] = accuser("Fill", "#EDE7F8", "fill.studioes.fr", [
  "Votre demande est bien arrivée chez Fill. Vous recevrez une réponse écrite sous 48 heures ouvrées.",
  "En attendant, vous pouvez parcourir l’espace client sur une commune fictive, sans créer de compte : https://fill.studioes.fr/espace/?demo",
  `Vous préférez en parler de vive voix ? Réservez un appel de 30 minutes : ${RDV}`,
]);
const lien = (t: string) => t.replace(/https:\/\/[^\s]+/g, (u) => `<a href="${u}" style="color:#1A1A1A">${u.replace("https://", "")}</a>`);
const accuseHtml = (a: Accuse) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Votre demande est bien arrivée</title></head><body style="margin:0;padding:24px;background:#FFFFFF"><table role="presentation" style="max-width:560px;width:100%;margin:0 auto;font:16px/1.6 Arial,Helvetica,sans-serif;color:#1A1A1A"><tr><td><p style="margin:0 0 16px">Bonjour,</p>${a.lignes.map((l) => `<p style="margin:0 0 16px">${lien(l)}</p>`).join("")}<p style="margin:0 0 24px">Bien cordialement,</p><table role="presentation" style="width:100%;background:${a.fond};border-radius:14px"><tr><td style="padding:18px 20px;font:15px/1.5 Arial,Helvetica,sans-serif;color:#1A1A1A"><b>Ewen Soupault</b><br>${a.marque} · <a href="https://${a.site}" style="color:#1A1A1A">${a.site}</a></td></tr></table></td></tr></table></body></html>`;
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
  const lignes = visibles.map(([k, v]) => `<tr><th align="left" valign="top" style="padding:6px 12px 6px 0;font:600 14px Arial;color:#3D3A36;white-space:nowrap">${esc(k)}</th><td style="padding:6px 0;font:14px/1.5 Arial;color:#3D3A36;white-space:pre-wrap">${esc(v)}</td></tr>`).join("");
  const html = `<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>${esc(sujet)}</title></head><body style="margin:0;padding:24px;background:#F0EEE9"><table style="max-width:640px;width:100%;background:#fff;border-radius:12px;padding:20px"><tr><td><p style="font:700 18px Arial;color:#1E1C1A;margin:0 0 12px">${esc(sujet)}</p><table>${lignes}</table><p style="font:12px Arial;color:#8A857E;margin:16px 0 0">Envoyé depuis ${esc(origine)} le ${new Date().toLocaleString("fr-FR", { timeZone: "Europe/Paris" })}.</p></td></tr></table></body></html>`;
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
      htmlContent: `<!doctype html><html lang="fr"><head><meta charset="utf-8"></head><body style="font:15px/1.6 Arial;color:#3D3A36;white-space:pre-wrap">${esc(ar)}</body></html>`,
    });
  }
  // Accusé de réception au visiteur (studioes.fr et fill.studioes.fr) : texte fixe, sans reprise de la saisie,
  // pour qu'il garde une trace de sa demande et puisse réserver un appel sans attendre la réponse.
  const accuse = ACCUSES[origine];
  // Résiliation d'un suivi (page /resilier/ de studioes.fr, champ _type = "resiliation") : l'accusé confirme la réception
  // et la date de fin, calculée ici (un mois de préavis, ou la date demandée si elle est plus tardive).
  if (champs._type === "resiliation" && accuse && cle === "studio" && origine.endsWith("studioes.fr") && !origine.includes("fill.") && email && MAIL.test(email)) {
    const fin = new Date(); fin.setMonth(fin.getMonth() + 1);
    const voulue = new Date(propre(champs._fin, 10) + "T12:00:00Z");
    const date = (!isNaN(voulue.getTime()) && voulue > fin ? voulue : fin).toLocaleDateString("fr-FR", { timeZone: "Europe/Paris", day: "numeric", month: "long", year: "numeric" }).replace(/^1 /, "1er ");
    const contrat = visibles.find(([k]) => /^contrat$/i.test(k))?.[1] ?? "";
    const r = accuser(accuse.marque, accuse.fond, accuse.site, [
      `Votre demande de résiliation du suivi${contrat ? " (" + contrat.slice(0, 120) + ")" : ""} a bien été reçue le ${new Date().toLocaleDateString("fr-FR", { timeZone: "Europe/Paris", day: "numeric", month: "long", year: "numeric" }).replace(/^1 /, "1er ")}.`,
      `Le suivi prend fin le ${date}. Jusqu’à cette date, l’hébergement et la maintenance sont assurés comme aujourd’hui.`,
      "Nous vous écrivons avant cette date pour le transfert de votre site. Pour toute question, il suffit de répondre à ce message.",
    ]);
    await courriel({
      sender: { name: r.marque, email: expediteur },
      to: [{ email }], replyTo: { email: "contact@studioes.fr", name: `Ewen Soupault, ${r.marque}` },
      subject: "Résiliation de votre suivi : demande reçue",
      textContent: r.texte,
      htmlContent: accuseHtml(r).replace("<title>Votre demande est bien arrivée</title>", "<title>Résiliation de votre suivi : demande reçue</title>"),
    });
  } else if (accuse && cle === "studio" && email && MAIL.test(email)) {
    await courriel({
      sender: { name: accuse.marque, email: expediteur },
      to: [{ email }], replyTo: { email: "contact@studioes.fr", name: `Ewen Soupault, ${accuse.marque}` },
      subject: "Votre demande est bien arrivée",
      textContent: accuse.texte,
      htmlContent: accuseHtml(accuse),
    });
  }
  if (ligne) await sb.from("formulaire_message").update({ envoye: ok }).eq("id", ligne.id);
  // Le message est enregistré même si l'envoi du mail échoue : on répond donc toujours « envoyé » au visiteur.
  return repondre();
});
