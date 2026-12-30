// « Envoyez-nous votre affiche » (studioes.fr/votre-affiche/) : reçoit l'affiche et le logo, les range (table affiche_recue, bucket privé « fichiers »),
// les transmet à contact@studioes.fr et accuse réception. Séparé du formulaire de contact : une affiche n'ouvre pas de fiche client.
// POST multipart : affiche (fichier), logo (fichier, facultatif), vue (JPEG réduit fait par le navigateur, facultatif), email, accord=oui, nouvelles=oui, _honey.
import { CLE_ENVOI, envoyerSmtp } from "../_partage/smtp.ts";
import { gabarit } from "../_partage/courriel.ts";
import { createClient } from "npm:@supabase/supabase-js@2.49.4";

const lire = (nom: string) => {
  const v = Deno.env.get(nom);
  if (!v) return undefined;
  if (!v.trim().startsWith("{")) return v;
  try { const o = JSON.parse(v); return o.default ?? Object.values(o)[0]; } catch { return undefined; }
};
const CLE = lire("CLE_SECRETE") ?? lire("SUPABASE_SECRET_KEY") ?? lire("SUPABASE_SECRET_KEYS") ?? lire("SUPABASE_SERVICE_ROLE_KEY") ?? "";
const ORIGINES = ["https://studioes.fr", "https://www.studioes.fr"];
const MAIL = /^[^@\s<>"]+@[^@\s<>"]+\.[^@\s<>"]+$/;
const TYPES: Record<string, string> = { "image/jpeg": "jpg", "image/png": "png", "image/webp": "webp", "image/heic": "heic", "image/heif": "heif", "application/pdf": "pdf", "image/svg+xml": "svg" };
const MAX = 9 * 1024 * 1024;
const cors = (req: Request) => {
  const o = req.headers.get("Origin") ?? "";
  return { "Access-Control-Allow-Origin": ORIGINES.includes(o) ? o : ORIGINES[0], "Access-Control-Allow-Headers": "content-type, accept", "Access-Control-Allow-Methods": "POST, OPTIONS", "Vary": "Origin" };
};
const rep = (req: Request, d: unknown, status = 200) => new Response(JSON.stringify(d), { status, headers: { ...cors(req), "Content-Type": "application/json" } });
const b64 = (u: Uint8Array) => { let s = ""; for (let i = 0; i < u.length; i += 0x8000) s += String.fromCharCode(...u.subarray(i, i + 0x8000)); return btoa(s); };
const courriel = (corps: Record<string, unknown>) => !CLE_ENVOI ? Promise.resolve(false) : envoyerSmtp({ method: "POST", headers: { "api-key": CLE_ENVOI, "content-type": "application/json", accept: "application/json" }, body: JSON.stringify(corps) }).then((r) => Boolean(r?.ok)).catch(() => false);

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  if (req.method !== "POST") return rep(req, { ok: false }, 405);
  if (!ORIGINES.includes(req.headers.get("Origin") ?? "")) return rep(req, { ok: false }, 403);
  let fd: FormData;
  try { fd = await req.formData(); } catch { return rep(req, { ok: false, message: "Envoi illisible." }, 400); }
  if (fd.get("_honey")) return rep(req, { ok: true });
  const email = String(fd.get("email") ?? "").trim().slice(0, 160);
  if (!MAIL.test(email)) return rep(req, { ok: false, message: "Vérifiez votre adresse mail." }, 400);
  if (fd.get("accord") !== "oui") return rep(req, { ok: false, message: "Votre accord est nécessaire." }, 400);
  const fichiers: { role: string; nom: string; ext: string; type: string; u: Uint8Array }[] = [];
  let total = 0;
  for (const role of ["affiche", "logo"]) {
    const f = fd.get(role);
    if (!(f instanceof File) || !f.size) continue;
    const ext = TYPES[f.type];
    if (!ext) return rep(req, { ok: false, message: "Envoyez une image ou un PDF." }, 400);
    total += f.size; if (total > MAX) return rep(req, { ok: false, message: "Les fichiers sont trop lourds : 9 Mo au plus." }, 413);
    fichiers.push({ role, nom: `${role}.${ext}`, ext, type: f.type, u: new Uint8Array(await f.arrayBuffer()) });
  }
  if (!fichiers.some((f) => f.role === "affiche")) return rep(req, { ok: false, message: "Ajoutez votre affiche." }, 400);
  const v = fd.get("vue");
  const vue = v instanceof File && v.type === "image/jpeg" && v.size < 700e3 ? b64(new Uint8Array(await v.arrayBuffer())) : null;

  const sb = createClient(Deno.env.get("SUPABASE_URL")!, CLE, { auth: { persistSession: false } });
  const ip = req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ?? "?";
  const { count } = await sb.from("affiche_recue").select("id", { count: "exact", head: true }).eq("ip", ip).gte("recue_le", new Date(Date.now() - 3600e3).toISOString());
  if ((count ?? 0) >= 6) return rep(req, { ok: false, message: "Trop d'envois : réessayez dans une heure." }, 429);
  const id = crypto.randomUUID(), chemins: string[] = [];
  for (const f of fichiers) {
    const c = `affiches/${id}/${f.nom}`;
    const { error } = await sb.storage.from("fichiers").upload(c, f.u, { contentType: f.type });
    if (error) { console.error(error.message); return rep(req, { ok: false }, 500); }
    chemins.push(c);
  }
  const nouvelles = fd.get("nouvelles") === "oui";
  const { error } = await sb.from("affiche_recue").insert({ id, email, nouvelles, fichiers: chemins, vue, ip });
  if (error) { console.error(error.message); return rep(req, { ok: false }, 500); }

  const de = Deno.env.get("EXPEDITEUR_EMAIL") ?? "contact@studioes.fr";
  await Promise.all([
    courriel({ sender: { name: "Formulaire Studio ES", email: de }, to: [{ email: Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr" }], replyTo: { email }, subject: "Une affiche reçue depuis studioes.fr",
      htmlContent: gabarit({ marque: "studio", interne: true, titre: "Une affiche reçue", lignes: [["Email", email], ["Logo", chemins.length > 1 ? "Joint" : "Pas envoyé"], ["Publication", "Accord donné"], ["Nouvelles", nouvelles ? "Oui" : "Non"]], apres: ["L’affiche est en pièce jointe."] }),
      textContent: `Email : ${email}`, attachment: fichiers.map((f) => ({ name: f.nom, content: b64(f.u) })) }),
    courriel({ sender: { name: "Studio ES", email: de }, to: [{ email }], replyTo: { email: "contact@studioes.fr", name: "Studio ES" }, subject: "Votre affiche est bien arrivée",
      htmlContent: gabarit({ marque: "studio", titre: "Affiche reçue", suite: "merci de nous l’avoir envoyée", texte: ["Votre affiche est bien arrivée. Chaque semaine, nous en choisissons une et nous la redessinons.", "Si c’est la vôtre, nous vous écrivons à cette adresse. Vous voyez le résultat avant toute publication, et vous nous dites ce qui est à changer."], apres: ["Vous avez changé d’avis ? Répondez à ce message : nous supprimons votre affiche et votre adresse."] }),
      textContent: "Votre affiche est bien arrivée. Chaque semaine, nous en choisissons une et nous la redessinons.\n\nSi c'est la vôtre, nous vous écrivons à cette adresse. Vous voyez le résultat avant toute publication, et vous nous dites ce qui est à changer.\n\nVous avez changé d'avis ? Répondez à ce message : nous supprimons votre affiche et votre adresse.\n\nStudio ES" }),
  ]);
  return rep(req, { ok: true });
});
