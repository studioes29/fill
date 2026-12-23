// Les trois mails d'accès à l'Espace Fill : confirmer son adresse, choisir un nouveau mot de passe, entrer sans mot de passe.
// Supabase crée le lien (generateLink), le mail part de contact@studioes.fr au gabarit commun. Le lien ouvre l'Espace
// avec ?token_hash=…&type=…, vérifié par verifierLienEmail (espace-src/src/donnees/supabase.js), comme les modèles d'origine.
// Publique, donc limitée : une demande par minute et cinq par heure pour une adresse, dix par heure pour une connexion.
// POST {action:"inscription", email, mdp, ouverture}   crée le compte à confirmer
// POST {action:"lien", email}                          même lien que « oublie », la page ouvre l'Espace sans rien demander de plus
// POST {action:"oublie", email}                        répond toujours oui : ne dit pas si l'adresse a un compte
// Réponse 5xx : l'Espace repasse par l'envoi de Supabase, personne n'est bloqué.
import { CLE_SECRETE, cors, SITE } from "../_partage/cles.ts";
import { createClient } from "npm:@supabase/supabase-js@2.49.4";
import { envoyerSmtp } from "../_partage/smtp.ts";
import { gabarit, prenomDe } from "../_partage/courriel.ts";
import { mailConfirmer, mailLien, mailMotDePasse } from "../_partage/regles/mails.ts";

const json = (corps, status = 200) => new Response(JSON.stringify(corps), { status, headers: { ...cors, "content-type": "application/json" } });
const echap = (t) => String(t ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
const ouvrir = (jeton, type) => `${SITE}/?token_hash=${encodeURIComponent(jeton)}&type=${type}`;
const sb = createClient(Deno.env.get("SUPABASE_URL"), CLE_SECRETE, { auth: { persistSession: false } });
const CHAMPS = ["type", "structure", "siret", "fo", "engagement", "nom", "fonction", "telephone", "adresse", "pj"];

const depuis = (ms) => new Date(Date.now() - ms).toISOString();
const combien = async (champ, valeur, ms) => (await sb.from("acces_essai").select("id", { count: "exact", head: true }).eq(champ, valeur).gte("cree", depuis(ms))).count ?? 0;
const envoyer = async (email, nom, m) => (await envoyerSmtp({ sender: { name: "Fill", email: "contact@studioes.fr" }, to: [{ email }],
  replyTo: { email: "contact@studioes.fr", name: "Fill" }, subject: m.sujet, htmlContent: gabarit({ ...m, bonjour: echap(prenomDe(nom)) }) })).ok;

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors });
  if (req.method !== "POST") return json({ erreur: "méthode" }, 405);
  const c = await req.json().catch(() => ({}));
  const email = String(c.email ?? "").trim().toLowerCase(), action = c.action;
  if (!["inscription", "oublie", "lien"].includes(action)) return json({ erreur: "action inconnue" }, 400);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email) || email.length > 200) return json({ erreur: "invalid email" }, 400);
  const ip = req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ?? "?";
  await sb.from("acces_essai").delete().lt("cree", depuis(864e5));
  if (await combien("email", email, 6e4) >= 1 || await combien("email", email, 36e5) >= 5 || await combien("ip", ip, 36e5) >= 10) return json({ erreur: "too many" }, 429);
  await sb.from("acces_essai").insert({ action, email, ip });

  if (action !== "inscription") {
    const { data, error } = await sb.auth.admin.generateLink({ type: "recovery", email });
    if (error) return /not found|not exist/i.test(error.message) || error.status === 404 ? json({ ok: true }) : json({ erreur: "envoi" }, 502);
    const { data: p } = await sb.from("profil").select("nom").eq("id", data.user.id).maybeSingle();
    const parti = await envoyer(email, p?.nom ?? data.user.user_metadata?.ouverture?.nom, (action === "lien" ? mailLien : mailMotDePasse)({ lien: echap(ouvrir(data.properties.hashed_token, "recovery") + (action === "lien" ? "&entrer=1" : "")) }));
    return parti ? json({ ok: true }) : json({ erreur: "envoi" }, 502);
  }

  const mdp = String(c.mdp ?? "");
  if (mdp.length < 8 || mdp.length > 72) return json({ erreur: "password should be at least 8 characters" }, 400);
  const o = c.ouverture && typeof c.ouverture === "object" ? Object.fromEntries(CHAMPS.filter((k) => c.ouverture[k] != null).map((k) => [k, typeof c.ouverture[k] === "number" ? c.ouverture[k] : String(c.ouverture[k]).slice(0, 200)])) : {};
  const { data, error } = await sb.auth.admin.generateLink({ type: "signup", email, password: mdp, options: { data: { ouverture: o } } });
  if (error) return /already|registered|exists/i.test(error.message) ? json({ erreur: "already registered" }, 409) : json({ erreur: /password/i.test(error.message) ? error.message : "envoi" }, /password/i.test(error.message) ? 400 : 502);
  const parti = await envoyer(email, o.nom, mailConfirmer({ structure: echap(o.structure || "votre structure"), lien: echap(ouvrir(data.properties.hashed_token, "signup")) }));
  return parti ? json({ ok: true }) : json({ erreur: "envoi" }, 502);
});
