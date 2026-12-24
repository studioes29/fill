// Chantier « Le site est déjà fait » : commande d'un site prêt, depuis le bandeau de sa page privée
// (https://studioes.fr/votre-site/?<jeton>). Offre Essentiel de studioes.fr : 490 € en 1, 6 ou 12 fois sans frais,
// plus le suivi du site à 9 € par mois (hébergement, nom de domaine, sauvegardes), résiliable avec un mois de préavis.
// Le paiement vaut commande : le site n'est mis en ligne qu'après les ajustements et l'accord du client.
// POST {site, fois}            -> ouvre la page de paiement Stripe et rend {url}
// GET  ?session=cs_...         -> confirme le paiement au retour de Stripe et rend l'état de la commande
// POST {action:"rattraper"}    -> (jeton pilote) confirme les paiements dont le client n'est pas revenu sur la page
// Au paiement : le site est gardé (plus de purge), Ewen est prévenu, le client reçoit sa confirmation, et pour un
// paiement en plusieurs fois les mensualités s'arrêtent seules après la dernière, le suivi continue.
// Les échéances suivantes passent par le webhook Stripe du compte (mails « Échéance reçue » et « Échéance refusée »).
import { CLE_ENVOI, envoyerSmtp } from "../_partage/smtp.ts";
import { gabarit, prenomDe } from "../_partage/courriel.ts";
import { mailSitePaye } from "../_partage/regles/mails.ts";
import Stripe from "npm:stripe@17.7.0";
import { createClient } from "npm:@supabase/supabase-js@2.49.4";

const lire = (nom: string) => {
  const v = Deno.env.get(nom);
  if (!v) return undefined;
  if (!v.trim().startsWith("{")) return v;
  try { const o = JSON.parse(v); return o.default ?? Object.values(o)[0]; } catch { return undefined; }
};
const CLE_SECRETE = (lire("CLE_SECRETE") ?? lire("SUPABASE_SECRET_KEY") ?? lire("SUPABASE_SECRET_KEYS") ?? lire("SUPABASE_SERVICE_ROLE_KEY") ?? "") as string;
const PRIX = 490, SUIVI = 9, FOIS = [1, 6, 12];
const PAGE = "https://studioes.fr/votre-site/";
const ORIGINES = ["https://studioes.fr", "https://www.studioes.fr"];
const cors = (req: Request) => {
  const o = req.headers.get("Origin") ?? "";
  return { "Access-Control-Allow-Origin": ORIGINES.includes(o) ? o : ORIGINES[0], "Access-Control-Allow-Headers": "content-type, authorization", "Access-Control-Allow-Methods": "GET, POST, OPTIONS", Vary: "Origin" };
};
const json = (req: Request, d: unknown, status = 200) => new Response(JSON.stringify(d), { status, headers: { ...cors(req), "Content-Type": "application/json", "Cache-Control": "no-store" } });
const net = (s: unknown, n = 200) => String(s ?? "").replace(/[\u0000-\u001f<>]/g, " ").trim().slice(0, n);
const euros = (n: number) => n.toLocaleString("fr-FR", { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 }) + " €";
const ajouterMois = (d: Date, n: number) => {
  const r = new Date(d.getTime()), j = r.getUTCDate();
  r.setUTCDate(1); r.setUTCMonth(r.getUTCMonth() + n);
  r.setUTCDate(Math.min(j, new Date(Date.UTC(r.getUTCFullYear(), r.getUTCMonth() + 1, 0)).getUTCDate()));
  return r;
};
const jour = (d: Date) => d.toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric", timeZone: "Europe/Paris" });

async function courriel(a: { email: string; name?: string }[], sujet: string, m: Record<string, unknown>, repondreA?: { email: string; name?: string }) {
  if (!CLE_ENVOI || !a.length) return;
  await envoyerSmtp({
    sender: { name: "Studio ES", email: Deno.env.get("EXPEDITEUR_EMAIL") ?? "contact@studioes.fr" }, to: a, replyTo: repondreA ?? { email: "contact@studioes.fr", name: "Studio ES" },
    subject: sujet, htmlContent: gabarit({ marque: "studio", ...m }),
  }).catch((e: unknown) => console.error("courriel", String(e)));
}

type Sb = ReturnType<typeof createClient>;
const etat = (c: any, nom?: string) => ({ statut: c.statut, nom: nom ?? null, fois: c.fois, premier: Number(c.premier), mensuel: Number(c.mensuel), suivi: Number(c.suivi) });

// confirme une commande si Stripe dit qu'elle est payée ; sans effet si elle l'est déjà
async function confirmer(sb: Sb, stripe: Stripe, sessionId: string) {
  const { data: c } = await sb.from("site_commande").select("*").eq("stripe_session", sessionId).maybeSingle();
  if (!c) return null;
  const { data: site } = await sb.from("site_pret").select("id, nom, fiche_hc, apercu_id, expire").eq("id", c.site).maybeSingle();
  const nom = String(site?.nom ?? c.site);
  if (c.statut === "paye") return etat(c, nom);
  const s = await stripe.checkout.sessions.retrieve(sessionId);
  if (s.payment_status !== "paid") {
    if (s.status === "expired" && c.statut === "en_attente") { await sb.from("site_commande").update({ statut: "abandonne" }).eq("id", c.id).eq("statut", "en_attente"); return etat({ ...c, statut: "abandonne" }, nom); }
    return etat(c, nom);
  }
  const d = s.customer_details;
  const domaine = net((s.custom_fields ?? []).find((f) => f.key === "domaine")?.text?.value ?? "", 120);
  const client = { nom: net(d?.name, 120), email: net(d?.email, 160).toLowerCase(), telephone: net(d?.phone, 40), adresse: d?.address ?? null, domaine };
  const abo = s.subscription ? String(typeof s.subscription === "string" ? s.subscription : s.subscription.id) : null;
  const maintenant = new Date();
  const { data: pris } = await sb.from("site_commande").update({ statut: "paye", paye_le: maintenant.toISOString(), stripe_abonnement: abo, client })
    .eq("id", c.id).in("statut", ["en_attente", "abandonne"]).select("id").maybeSingle();
  if (!pris) return etat({ ...c, statut: "paye" }, nom); // confirmée entre-temps par un autre appel
  await sb.from("site_pret").update({ statut: "paye", garde: true }).eq("id", c.site);

  const fois = Number(c.fois), mensuel = Number(c.mensuel), suivi = Number(c.suivi), premier = (s.amount_total ?? 0) / 100;
  let fin: Date | null = null, derniere: Date | null = null, souci = "";
  if (abo && fois > 1) {
    try {
      const sub = await stripe.subscriptions.retrieve(abo, { expand: ["items.data.price.product"] });
      fin = ajouterMois(new Date(sub.start_date * 1000), fois);
      derniere = ajouterMois(new Date(sub.start_date * 1000), fois - 1);
      const role = (it: Stripe.SubscriptionItem) => ((it.price.product as Stripe.Product)?.metadata?.role ?? "");
      const ligne = (it: Stripe.SubscriptionItem) => ({ quantity: it.quantity ?? 1, price_data: { currency: "eur", product: (it.price.product as Stripe.Product).id, unit_amount: it.price.unit_amount ?? 0, recurring: { interval: "month" as const } } });
      const tous = sub.items.data.map(ligne);
      const suiviSeul = sub.items.data.filter((it) => role(it) === "suivi").map(ligne);
      const sch = await stripe.subscriptionSchedules.create({ from_subscription: sub.id });
      await stripe.subscriptionSchedules.update(sch.id, {
        end_behavior: "release", proration_behavior: "none",
        phases: [
          { items: tous, start_date: sch.phases[0].start_date, iterations: fois, proration_behavior: "none" },
          { items: suiviSeul, proration_behavior: "none" },
        ],
      });
    } catch (e) {
      console.error("calendrier", e);
      souci = `Attention : l'arrêt automatique des mensualités n'a pas pu être programmé (abonnement ${net(abo)}). Dans Stripe, programmer l'arrêt de la ligne des mensualités après la ${fois}e échéance, en gardant le suivi du site. Erreur : ${net(String((e as Error)?.message ?? e), 300)}`;
    }
  }
  // ligne « acompte » : le webhook Stripe s'en sert pour annoncer chaque échéance suivante
  await sb.from("acompte").insert({
    id: c.acompte_id, devis: c.devis, dossier: "site-pret", structure: nom, nom: client.nom, email: client.email, particulier: false,
    total_ponctuel: PRIX, montant: fois === 1 ? PRIX : 0, mensuel, suivi, engagement: fois > 1 ? fois : null,
    statut: "paye", paye_le: maintenant.toISOString(), stripe_abonnement: abo, fin_engagement: fin ? fin.toISOString() : null,
  });

  // les photos et les avis repris de la fiche Google ne se gardent que 30 jours : à remplacer par ceux du client
  let google = "";
  if (site?.apercu_id) {
    const { data: ap } = await sb.from("apercu").select("expire").eq("id", site.apercu_id).maybeSingle();
    if (ap?.expire) google = `Les photos et les avis repris de la fiche Google sont effacés le ${jour(new Date(ap.expire))} : demander au client ses propres photos et son accord sur les avis cités avant cette date.`;
  }
  const lienSite = `${PAGE}?${c.site}`;
  // sa page projet, ouverte par la base au moment du paiement : il y donne ses ajustements
  const { data: pj } = await sb.from("projet").select("jeton").eq("ref", `site:${c.id}`).maybeSingle();
  const page = pj?.jeton ? `https://dossiers.studioes.fr/projet/#${pj.jeton}` : "";
  const limite = jour(new Date(maintenant.getTime() + 10 * 864e5));
  const reglement = fois === 1
    ? `${euros(premier)} payés par carte : le site (${euros(PRIX)}) et le premier mois de suivi (${euros(suivi)}). Le suivi continue ensuite, ${euros(suivi)} par mois.`
    : `${euros(premier)} payés par carte : première mensualité de ${euros(mensuel)} et premier mois de suivi de ${euros(suivi)}. Paiement en ${fois} fois sans frais, dernière mensualité le ${derniere ? jour(derniere) : "(date à vérifier dans Stripe)"}, puis le suivi seul continue (${euros(suivi)} par mois).`;
  await courriel([{ email: Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr" }],
    `Site commandé : ${nom} (${fois === 1 ? euros(PRIX) : `${fois} × ${euros(mensuel)}`})`,
    { interne: true, titre: "Site commandé", suite: net(nom),
      texte: [reglement, ...(google ? [google] : []), ...(souci ? [souci] : [])],
      lignes: [["Client", client.nom || "nom non saisi"], ["Mail", client.email], ...(client.telephone ? [["Téléphone", client.telephone]] : []), ["Domaine", domaine || "non indiqué"], ["Référence", net(c.devis)], ["En ligne", `le ${limite} au plus tard`]],
      apres: ["Il donne ses ajustements sur sa page, le lien est dans sa confirmation. Les rappels partent seuls. Sa facture part seule" + (fois > 1 ? ", puis une par échéance" : "") + ". Sa fiche est ouverte dans Hors-champ, la suite s'y fait."],
      bouton: { libelle: "Voir le site", lien: `${lienSite}&moi` } }, client.email ? { email: client.email, name: client.nom } : undefined);
  if (client.email) await courriel([{ email: client.email, name: client.nom || undefined }],
    `Votre commande est confirmée : le site de ${nom}`,
    mailSitePaye({ prenom: prenomDe(client.nom), nom: net(nom), fois, premier: euros(premier), reste: euros(mensuel + suivi), suivi: euros(suivi), derniere: derniere ? jour(derniere) : "", lien: lienSite, page }));
  return etat({ ...c, statut: "paye", premier }, nom);
}

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, CLE_SECRETE, { auth: { persistSession: false } });
  const cleStripe = Deno.env.get("STRIPE_SECRET_KEY");
  if (!cleStripe) return json(req, { erreur: "Paiement indisponible pour le moment" }, 503);
  const stripe = new Stripe(cleStripe);
  const url = new URL(req.url);

  if (req.method === "GET") {
    const session = url.searchParams.get("session") ?? "";
    if (!/^cs_(live|test)_[A-Za-z0-9]{10,}$/.test(session)) return json(req, { erreur: "Session invalide" }, 400);
    try {
      const r = await confirmer(sb, stripe, session);
      return r ? json(req, r) : json(req, { statut: "inconnu" }, 404);
    } catch (e) { console.error("confirmation", e); return json(req, { statut: "en_attente" }); }
  }
  if (req.method !== "POST") return json(req, { erreur: "Méthode" }, 405);
  let b: Record<string, unknown>;
  try { b = await req.json(); } catch { return json(req, { erreur: "Requête illisible" }, 400); }

  if (b.action === "rattraper") {
    const jeton = (req.headers.get("Authorization") ?? "").replace(/^Bearer\s+/i, "");
    const ok = jeton.length >= 32 && (jeton === CLE_SECRETE || (await sb.rpc("verifier_jeton_pilote", { p: jeton })).data === true);
    if (!ok) return json(req, { erreur: "Accès refusé" }, 403);
    const { data: l } = await sb.from("site_commande").select("stripe_session").eq("statut", "en_attente").not("stripe_session", "is", null).gte("cree", new Date(Date.now() - 26 * 3600e3).toISOString()).limit(40);
    let payes = 0;
    for (const x of l ?? []) { try { const r = await confirmer(sb, stripe, String(x.stripe_session)); if (r?.statut === "paye") payes++; } catch (e) { console.error("rattrapage", e); } }
    await sb.from("site_commande").update({ statut: "abandonne" }).eq("statut", "en_attente").lt("cree", new Date(Date.now() - 26 * 3600e3).toISOString());
    return json(req, { vus: (l ?? []).length, payes });
  }

  const id = String(b.site ?? "").replace(/[^a-z0-9-]/g, "").slice(0, 80);
  const fois = Math.round(Number(b.fois));
  if (!id || !FOIS.includes(fois)) return json(req, { erreur: "Demande incomplète" }, 400);
  const { data: site } = await sb.from("site_pret").select("id, nom, statut, garde, expire, html").eq("id", id).maybeSingle();
  if (!site) return json(req, { erreur: "Site introuvable" }, 404);
  if (site.statut !== "pret") return json(req, { erreur: "Ce site est déjà commandé." }, 409);
  if (!site.html || (!site.garde && new Date(site.expire).getTime() < Date.now())) return json(req, { erreur: "Ce site n'est plus disponible à cette adresse. Écrivez à contact@studioes.fr." }, 410);
  const nom = net(site.nom, 120);
  // mensualité arrondie au centime inférieur : le total payé ne dépasse jamais le prix (règle de studioes.fr)
  const mensuel = fois > 1 ? Math.floor(PRIX * 100 / fois) / 100 : 0;
  const premier = (fois > 1 ? mensuel : PRIX) + SUIVI;
  const j = new Date().toLocaleDateString("sv-SE", { timeZone: "Europe/Paris" }).replace(/-/g, "").slice(2);
  const devis = `SP-${j}-${crypto.randomUUID().slice(0, 4).toUpperCase()}`;
  const { data: c, error } = await sb.from("site_commande").insert({ site: id, fois, prix: PRIX, mensuel, suivi: SUIVI, premier, devis }).select("id, acompte_id").single();
  if (error || !c) return json(req, { erreur: "Enregistrement impossible" }, 500);
  try {
    const session = await stripe.checkout.sessions.create({
      mode: "subscription", locale: "fr", currency: "eur",
      payment_method_types: ["card"],
      client_reference_id: `site:${c.id}`,
      line_items: [
        fois === 1
          ? { quantity: 1, price_data: { currency: "eur", unit_amount: PRIX * 100, product_data: { name: `Site internet de ${nom}`, description: "Site d'une page, textes rédigés, ajustements, référencement local, mise en ligne à votre nom de domaine et une heure de prise en main. Réglé en une fois." } } }
          : { quantity: 1, price_data: { currency: "eur", unit_amount: Math.round(mensuel * 100), recurring: { interval: "month" as const }, product_data: { name: `Site internet de ${nom} : ${fois} mensualités de ${euros(mensuel)}`, description: `${euros(PRIX)} réglés en ${fois} mensualités, sans frais. Les mensualités s'arrêtent seules après la dernière.`, metadata: { role: "echeance" } } } },
        { quantity: 1, price_data: { currency: "eur", unit_amount: SUIVI * 100, recurring: { interval: "month" as const }, product_data: { name: "Suivi du site", description: "Hébergement, nom de domaine, sécurité et sauvegardes. Résiliable avec un mois de préavis.", metadata: { role: "suivi" } } } },
      ],
      metadata: { type: "site-pret", commande: c.id, site: id, devis },
      subscription_data: { description: `Studio ES, site de ${nom}, référence ${devis}${fois > 1 ? `, ${fois} mensualités puis suivi` : ", suivi"}`, metadata: { type: "acompte", acompte: c.acompte_id, devis, dossier: "site-pret", site: id, engagement: String(fois > 1 ? fois : 0) } },
      billing_address_collection: "required",
      phone_number_collection: { enabled: true },
      custom_fields: [{ key: "domaine", label: { type: "custom", custom: "Nom de domaine souhaité (facultatif)" }, type: "text", optional: true }],
      consent_collection: { terms_of_service: "required" },
      custom_text: {
        submit: { message: "Rien n'est publié au paiement : vous ajustez d'abord le site avec Studio ES. Il est mis en ligne à votre nom de domaine après votre accord, sous dix jours." },
        terms_of_service_acceptance: { message: fois > 1
          ? `J'accepte les [conditions générales de Studio ES](https://studioes.fr/conditions/) : la commande est ferme, réglée en ${fois} mensualités par carte, suivies du suivi mensuel du site (${euros(SUIVI)} par mois, résiliable avec un mois de préavis).`
          : `J'accepte les [conditions générales de Studio ES](https://studioes.fr/conditions/) : la commande est ferme. Le suivi du site (${euros(SUIVI)} par mois) est résiliable avec un mois de préavis.` },
      },
      success_url: `${PAGE}?${id}&paye={CHECKOUT_SESSION_ID}`,
      cancel_url: `${PAGE}?${id}`,
      expires_at: Math.floor(Date.now() / 1000) + 3600 * 23,
    });
    await sb.from("site_commande").update({ stripe_session: session.id }).eq("id", c.id);
    return json(req, { url: session.url, premier, mensuel, suivi: SUIVI });
  } catch (e) {
    console.error("checkout", e);
    await sb.from("site_commande").update({ statut: "abandonne" }).eq("id", c.id);
    return json(req, { erreur: "La page de paiement ne s'ouvre pas pour le moment. Réessayez, ou écrivez à contact@studioes.fr." }, 502);
  }
});

