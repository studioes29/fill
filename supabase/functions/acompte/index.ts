// Acomptes Studio ES : une seule page de paiement pour tous les dossiers (plus de lien Stripe par total).
// POST {action:"creer"|"virement", dossier, devis, structure, nom, email, total, etale, echeances, suivi, particulier, demarrage_anticipe, retour}
// Paiement en plusieurs fois sans frais (sites, professionnels et associations) : etale = montant réglé en `echeances`
// mensualités (6, 12 ou 24), suivi = abonnement mensuel du site (9 €). Une seule page Stripe en mode abonnement :
// première mensualité + premier mois de suivi (+ acompte éventuel des autres prestations) à la commande, puis chaque
// mois ; après la dernière mensualité, l'abonnement continue sur le seul suivi (calendrier d'abonnement Stripe).
// Chaque échéance donne lieu à sa propre facture.
// GET  ?session=cs_...  -> état du paiement pour la page de retour du dossier
// GET  ?reprendre=<id>   -> les choix d'une commande de studioes.fr non payée (lien de l'e-mail « Reprendre ma commande »)
import { CLE_ENVOI, envoyerSmtp } from "../_partage/smtp.ts";
import { gabarit, prenomDe } from "../_partage/courriel.ts";
import Stripe from "npm:stripe@17.7.0";
import { createClient } from "npm:@supabase/supabase-js@2.49.4";

const lire = (nom: string) => {
  const v = Deno.env.get(nom);
  if (!v) return undefined;
  if (!v.trim().startsWith("{")) return v;
  try { const o = JSON.parse(v); return o.default ?? Object.values(o)[0]; } catch { return undefined; }
};
const CLE_SECRETE = lire("CLE_SECRETE") ?? lire("SUPABASE_SECRET_KEY") ?? lire("SUPABASE_SECRET_KEYS") ?? lire("SUPABASE_SERVICE_ROLE_KEY") ?? "";
const ORIGINES = ["https://dossiers.studioes.fr", "https://studioes.fr"];
const cors = (req: Request) => {
  const o = req.headers.get("Origin") ?? "";
  return {
    "Access-Control-Allow-Origin": ORIGINES.includes(o) ? o : ORIGINES[0],
    "Access-Control-Allow-Headers": "content-type",
    "Access-Control-Allow-Methods": "GET, POST, OPTIONS",
    "Vary": "Origin",
  };
};
const json = (req: Request, d: unknown, status = 200) =>
  new Response(JSON.stringify(d), { status, headers: { ...cors(req), "Content-Type": "application/json" } });
const net = (s: unknown, n = 200) => String(s ?? "").replace(/[\u0000-\u001f<>]/g, " ").trim().slice(0, n);
const euros = (n: number) => n.toLocaleString("fr-FR", { minimumFractionDigits: n % 1 ? 2 : 0, maximumFractionDigits: 2 }) + " €";

// catalogue de la commande en ligne (même contenu que dossiers.studioes.fr/commander/data.json)
type Article = { p: number; type: "site" | "app" | "photo" | "mariage" | "annee" | "opt-site" | "opt-photo"; et?: number[]; sv?: number; m?: number; qmax?: number };
const CATALOGUE: Record<string, Article> = {
  "site-essentiel": { p: 490, type: "site", et: [6, 12], sv: 9 },
  "site-vitrine": { p: 990, type: "site", et: [6, 12, 24], sv: 9 },
  "app-outil": { p: 490, type: "app", et: [6, 12], sv: 9 },
  "app-application": { p: 990, type: "app", et: [6, 12, 24], sv: 19 },
  "concert": { p: 250, type: "photo" },
  "demi": { p: 350, type: "photo" },
  "journee": { p: 550, type: "photo", qmax: 5 },
  "mariage-ceremonie": { p: 1290, type: "mariage" },
  "mariage-journee": { p: 1890, type: "mariage" },
  "mariage-album": { p: 2590, type: "mariage" },
  "annee-4": { p: 1290, type: "annee", m: 109 },
  "annee-8": { p: 2490, type: "annee", m: 209 },
  "annee-12": { p: 3590, type: "annee", m: 299 },
  "site-photo": { p: 350, type: "opt-site" },
  "soir": { p: 150, type: "opt-photo" },
  "heure": { p: 80, type: "opt-photo" },
};
const PRINCIPAUX = ["site", "app", "photo", "mariage", "annee"];
const OPTIONS_OK: Record<string, string> = { site: "opt-site", photo: "opt-photo", mariage: "opt-photo" };
// prestation principale de la commande (pour nommer le suivi), ou "" si la liste est illisible
function principale(brut: unknown): string {
  if (!Array.isArray(brut)) return "";
  return brut.map((x) => String(x).split("*")[0]).find((k) => CATALOGUE[k] && PRINCIPAUX.includes(CATALOGUE[k].type)) ?? "";
}
function verifierCatalogue(brut: unknown, total: number, etale: number, engagement: number, suivi: number): string {
  if (!Array.isArray(brut) || !brut.length || brut.length > 4) return "Commande incomplète";
  const lus = [...new Set(brut.map(String))].map((x) => { const [k, n] = x.split("*"); return { k, q: n === undefined ? 1 : Number(n) }; });
  if (lus.some(({ k, q }) => !CATALOGUE[k] || !Number.isInteger(q) || q < 1 || q > (CATALOGUE[k].qmax ?? 1))) return "Commande inconnue";
  const princ = lus.filter(({ k }) => PRINCIPAUX.includes(CATALOGUE[k].type));
  if (princ.length !== 1) return "Une seule prestation par commande";
  const m = CATALOGUE[princ[0].k], q = princ[0].q;
  const opts = lus.filter(({ k }) => k !== princ[0].k);
  if (opts.some(({ k }) => CATALOGUE[k].type !== OPTIONS_OK[m.type])) return "Option incompatible";
  const sOpts = opts.reduce((x, { k }) => x + CATALOGUE[k].p, 0);
  const egal = (a: number, b: number) => Math.abs(a - b) < 0.01;
  if (etale > 0) {
    if (m.type === "annee") {
      if (engagement !== 12 || !egal(etale, m.m! * 12) || total !== 0 || suivi !== 0 || opts.length) return "Montant incohérent : rechargez la page";
      return "";
    }
    if (!m.et || !m.et.includes(engagement)) return "Paiement en plusieurs fois indisponible pour cette commande";
    if (!egal(etale, m.p) || !egal(total, sOpts) || !egal(suivi, m.sv ?? 0)) return "Montant incohérent : rechargez la page";
    return "";
  }
  if (!egal(total, m.p * q + sOpts) || suivi !== 0) return "Montant incohérent : rechargez la page";
  return "";
}

// lien du mail interne : le dossier de prospection, ou Hors-champ pour une commande passée sur studioes.fr
const HORS_CHAMP = "https://claude.ai/artifact/EQsrQBTmm8EYhZo1zhFCDT";
const lienInterne = (dossier: unknown): { libelle: string; lien: string } => dossier && dossier !== "commander"
  ? { libelle: "Ouvrir le dossier", lien: `https://dossiers.studioes.fr/${dossier}/` }
  : { libelle: "Ouvrir Hors-champ", lien: HORS_CHAMP };
// hors commande en ligne, le montant vient de la page du dossier (souvent chiffrée) : à rapprocher du devis envoyé
const aVerifier = (dossier: unknown) => dossier && dossier !== "commander" ? ["Montant calculé par la page du dossier : vérifie qu'il correspond au devis envoyé avant de facturer."] : [];

async function courriel(a: { email: string; name?: string }[], sujet: string, titre: string, texte: string[], bouton?: { libelle: string; lien: string }, repondreA?: { email: string; name?: string }, plus?: { suite?: string; lignes?: string[][]; apres?: string[] }) {
  const cle = CLE_ENVOI;
  if (!cle || !a.length) return;
  // sans adresse de client parmi les destinataires, le message est interne : ni signature ni pied de page
  const interne = a.every((x) => x.email === (Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr"));
  const html = gabarit({ marque: "studio", titre, suite: plus?.suite, texte, lignes: plus?.lignes, bouton, apres: plus?.apres, interne, bonjour: interne ? null : prenomDe(a[0]?.name) });
  await envoyerSmtp({
    method: "POST",
    headers: { "api-key": cle, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify({
      sender: { name: "Studio ES", email: Deno.env.get("EXPEDITEUR_EMAIL") ?? "contact@studioes.fr" },
      to: a, replyTo: repondreA ?? { email: "contact@studioes.fr", name: "Ewen Soupault, Studio ES" },
      subject: sujet, htmlContent: html,
    }),
  }).catch(() => null);
}

const ajouterMois = (d: Date, n: number) => {
  const r = new Date(d.getTime()), j = r.getUTCDate();
  r.setUTCDate(1); r.setUTCMonth(r.getUTCMonth() + n);
  const dernier = new Date(Date.UTC(r.getUTCFullYear(), r.getUTCMonth() + 1, 0)).getUTCDate();
  r.setUTCDate(Math.min(j, dernier));
  return r;
};

async function confirmerAcompte(sb: ReturnType<typeof createClient>, sessionId: string, montantPaye?: number, abonnement?: { id: string; debut: number; stripe: Stripe }) {
  const { data: a } = await sb.from("acompte").update({ statut: "paye", paye_le: new Date().toISOString() })
    .eq("stripe_session", sessionId).eq("statut", "en_attente").select("*").maybeSingle();
  if (!a) return null;
  const m = Number(montantPaye ?? a.montant);
  const mensuel = Number(a.mensuel ?? 0), eng = Number(a.engagement ?? 0), suivi = Number(a.suivi ?? 0);
  let fin: Date | null = null;
  if (abonnement && mensuel > 0 && eng > 0) {
    // dernière mensualité du site à la date anniversaire, puis le suivi seul continue (ou l'abonnement s'arrête s'il n'y a pas de suivi)
    fin = ajouterMois(new Date(abonnement.debut * 1000), eng);
    try {
      const st = abonnement.stripe;
      const sub = await st.subscriptions.retrieve(abonnement.id, { expand: ["items.data.price.product"] });
      const role = (it: Stripe.SubscriptionItem) => ((it.price.product as Stripe.Product)?.metadata?.role ?? "");
      // prix redonnés en price_data : les prix créés à la volée par Checkout ne se réutilisent pas d'un abonnement à l'autre
      const ligne = (it: Stripe.SubscriptionItem) => ({ quantity: it.quantity ?? 1, price_data: { currency: "eur", product: (it.price.product as Stripe.Product).id, unit_amount: it.price.unit_amount ?? 0, recurring: { interval: "month" as const } } });
      const tous = sub.items.data.map(ligne);
      const suiviSeul = sub.items.data.filter((it) => role(it) === "suivi").map(ligne);
      if (suiviSeul.length) {
        const sch = await st.subscriptionSchedules.create({ from_subscription: sub.id });
        await st.subscriptionSchedules.update(sch.id, {
          end_behavior: "release", proration_behavior: "none",
          phases: [
            { items: tous, start_date: sch.phases[0].start_date, iterations: eng, proration_behavior: "none" },
            { items: suiviSeul, proration_behavior: "none" },
          ],
        });
      } else {
        await st.subscriptions.update(sub.id, { cancel_at: Math.floor(fin.getTime() / 1000), proration_behavior: "none" });
      }
    } catch (e) {
      console.error("calendrier", e);
      await courriel([{ email: Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr" }], `À régler dans Stripe : fin des mensualités, devis ${a.devis}`, "Fin des mensualités à programmer",
        [`L'abonnement ${net(abonnement.id)} (devis n° ${net(a.devis)}) n'a pas pu être programmé automatiquement.`,
         `Dans Stripe, programmer l'arrêt de la ligne « Paiement en ${eng} fois » après la ${eng}e échéance, en gardant le suivi du site.`, `Erreur : ${net(String((e as Error)?.message ?? e), 300)}`]);
    }
    await sb.from("acompte").update({ stripe_abonnement: abonnement.id, fin_engagement: fin.toISOString() }).eq("id", a.id);
  }
  const derniere = fin && abonnement ? ajouterMois(new Date(abonnement.debut * 1000), eng - 1) : null;
  const finTxt = derniere ? derniere.toLocaleDateString("fr-FR", { day: "numeric", month: "long", year: "numeric", timeZone: "Europe/Paris" }) : "";
  if (mensuel > 0) {
    await courriel([{ email: Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr" }],
      `Commande en ${eng} fois : ${a.structure || a.nom} (${euros(mensuel)} par mois)`,
      `Commande en ${eng} fois : ${net(a.structure || a.nom)}`,
      [`${euros(m)} payés par carte pour le devis n° ${net(a.devis)} : première mensualité de ${euros(mensuel)}${suivi ? `, premier mois de suivi de ${euros(suivi)}` : ""}${Number(a.montant) > 0 ? ` et acompte de ${euros(Number(a.montant))}` : ""}.`,
       `Paiement en ${eng} fois sans frais, prélevé chaque mois sur la carte ; dernière mensualité le ${finTxt || "(date à vérifier dans Stripe)"}${suivi ? `, puis le suivi seul (${euros(suivi)} par mois) continue` : ""}.`,
       `Client : ${net(a.nom)} &lt;${net(a.email)}&gt;.`,
       ...aVerifier(a.dossier),
       "À faire : émettre sur Indy la facture de cette échéance avec ce numéro de devis (une facture par échéance), puis lancer l'accueil depuis Hors-champ. Chaque échéance suivante arrive dans un mail « Échéance reçue », un refus dans « Échéance refusée »."],
      lienInterne(a.dossier), a.email ? { email: a.email, name: a.nom } : undefined);
    if (a.email) await courriel([{ email: a.email, name: a.nom ?? undefined }],
      `Commande confirmée, devis n° ${a.devis}`,
      "C’est parti",
      ["Merci pour votre confiance. Votre premier paiement est bien arrivé et votre commande est ferme : je m’y mets."],
      { libelle: "Choisir un créneau", lien: "https://cal.com/studioes/30min" }, undefined,
      { suite: a.nom && prenomDe(a.nom) ? `merci, ${prenomDe(a.nom)}` : "merci",
        lignes: [["Devis", net(a.devis)], ["Reçu", euros(m)], ["Ensuite", `${eng - 1} mensualités de ${euros(mensuel + suivi)}${finTxt ? `, jusqu’au ${finTxt}` : ""}`]],
        apres: [`Les mensualités se règlent automatiquement par carte${suivi ? `, dont ${euros(suivi)} de suivi du site. Ensuite, seul le suivi continue, résiliable à tout moment avec un mois de préavis` : ""}. Un reçu vous est envoyé à chaque prélèvement.`,
          "On cale le démarrage ensemble ? Trente minutes au téléphone suffisent, au moment qui vous va."] });
    return a;
  }

  await courriel([{ email: Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr" }],
    `Acompte reçu : ${a.structure || a.nom} (${euros(m)})`,
    `Acompte reçu : ${net(a.structure || a.nom)}`,
    [`${euros(m)} payés par carte pour le devis n° ${net(a.devis)} (total ponctuel ${euros(Number(a.total_ponctuel))}).`,
     `Client : ${net(a.nom)} &lt;${net(a.email)}&gt;${a.particulier ? ", particulier (démarrage anticipé demandé)" : ""}.`,
     ...aVerifier(a.dossier),
     "À faire : émettre la facture d'acompte sur Indy avec ce numéro de devis, puis lancer l'accueil depuis Hors-champ."],
    lienInterne(a.dossier), a.email ? { email: a.email, name: a.nom } : undefined);
  if (a.email) await courriel([{ email: a.email, name: a.nom ?? undefined }],
    `Acompte bien reçu, devis n° ${a.devis}`,
    "C’est parti",
    ["Merci pour votre confiance. Votre acompte est bien arrivé et votre commande est ferme : je m’y mets."],
    { libelle: "Choisir un créneau", lien: "https://cal.com/studioes/30min" }, undefined,
    { suite: a.nom && prenomDe(a.nom) ? `merci, ${prenomDe(a.nom)}` : "merci",
      lignes: [["Devis", net(a.devis)], ["Acompte", euros(m)]],
      apres: ["La facture d’acompte vous parvient sous 24 h.", "On cale le démarrage ensemble ? Trente minutes au téléphone suffisent, au moment qui vous va."] });
  return a;
}

// état de la page de commande gardé pour la reprise : nombres, booléens et textes courts sans balises, profondeur limitée
const nettoyer = (v: unknown, n = 0): unknown => {
  if (n > 5 || v === null || v === undefined) return null;
  if (typeof v === "number") return Number.isFinite(v) ? v : null;
  if (typeof v === "boolean") return v;
  if (typeof v === "string") return v.replace(/[<>"'`\\]/g, "").slice(0, 300);
  if (Array.isArray(v)) return v.slice(0, 60).map((x) => nettoyer(x, n + 1));
  if (typeof v === "object") { const o: Record<string, unknown> = {}; for (const [k, x] of Object.entries(v as Record<string, unknown>).slice(0, 60)) if (/^[A-Za-z0-9_]{1,24}$/.test(k)) o[k] = nettoyer(x, n + 1); return o; }
  return null;
};

Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors(req) });
  const sb = createClient(Deno.env.get("SUPABASE_URL")!, CLE_SECRETE, { auth: { persistSession: false } });
  const stripe = new Stripe(Deno.env.get("STRIPE_SECRET_KEY") ?? "");
  const url = new URL(req.url);

  if (req.method === "GET" && url.searchParams.has("reprendre")) {
    const id = url.searchParams.get("reprendre") ?? "";
    if (!/^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/.test(id)) return json(req, { erreur: "Lien invalide" }, 400);
    const { data: a } = await sb.from("acompte").select("statut, reprise, cree, dossier").eq("id", id).maybeSingle();
    if (!a || a.dossier !== "commander" || !a.reprise) return json(req, { statut: "inconnu" }, 404);
    if (a.statut === "paye") return json(req, { statut: "paye" });
    if (Date.now() - new Date(a.cree).getTime() > 14 * 864e5) return json(req, { statut: "expire" });
    return json(req, { statut: "a_reprendre", reprise: a.reprise });
  }
  if (req.method === "GET") {
    const session = url.searchParams.get("session") ?? "";
    if (!/^cs_(live|test)_[A-Za-z0-9]{10,}$/.test(session)) return json(req, { erreur: "Session invalide" }, 400);
    let { data: a } = await sb.from("acompte").select("devis, structure, montant, mensuel, suivi, engagement, statut, dossier").eq("stripe_session", session).maybeSingle();
    if (!a) return json(req, { statut: "inconnu" }, 404);
    let paye: number | undefined;
    if (a.statut === "en_attente") {
      try {
        const s = await stripe.checkout.sessions.retrieve(session);
        if (s.payment_status === "paid") {
          paye = (s.amount_total ?? 0) / 100;
          let abo;
          if (s.mode === "subscription" && s.subscription) {
            const sub = await stripe.subscriptions.retrieve(String(typeof s.subscription === "string" ? s.subscription : s.subscription.id));
            abo = { id: sub.id, debut: sub.start_date, stripe };
          }
          await confirmerAcompte(sb, session, paye, abo); a = { ...a, statut: "paye" };
        }
      } catch (e) { console.error("confirmation", e); /* reste en attente */ }
    }
    const mens = Number(a.mensuel ?? 0), sv = Number(a.suivi ?? 0);
    return json(req, { statut: a.statut, devis: a.devis, structure: a.structure, montant: Number(a.montant) + mens + sv, acompte: Number(a.montant), mensuel: mens, suivi: sv, engagement: a.engagement });
  }

  if (req.method !== "POST") return json(req, { erreur: "Méthode" }, 405);
  let b: Record<string, unknown>;
  try { b = await req.json(); } catch { return json(req, { erreur: "Requête illisible" }, 400); }
  const action = String(b.action ?? "creer");
  const total = Math.round(Number(b.total) * 100) / 100;
  const devis = net(b.devis, 40), dossier = net(b.dossier, 80), structure = net(b.structure, 160), nom = net(b.nom, 120);
  const email = net(b.email, 160).toLowerCase();
  const particulier = Boolean(b.particulier);
  const etale = Math.round(Number(b.etale ?? 0) * 100) / 100;
  const engagement = Math.round(Number(b.echeances ?? 0));
  const suivi = Math.round(Number(b.suivi ?? 0) * 100) / 100;
  // mensualité arrondie au centime inférieur : le total payé ne dépasse jamais le prix
  const mensuel = etale > 0 && engagement > 0 ? Math.floor(etale * 100 / engagement) / 100 : 0;
  if (!devis || !/^[a-z0-9][a-z0-9-]{1,79}$/.test(dossier)) return json(req, { erreur: "Dossier ou devis manquant" }, 400);
  if (etale > 0 && ![6, 12, 24].includes(engagement)) return json(req, { erreur: "Nombre de mensualités invalide" }, 400);
  if (!(etale === 0 || (etale >= 300 && etale <= 30000))) return json(req, { erreur: "Montant à étaler hors limites" }, 400);
  if (!(suivi === 0 || (suivi >= 5 && suivi <= 200)) || (suivi > 0 && etale === 0)) return json(req, { erreur: "Suivi hors limites" }, 400);
  if (etale > 0 && particulier) return json(req, { erreur: "Le paiement en plusieurs fois est réservé aux professionnels et associations" }, 400);
  if (!((total >= 50 || (total === 0 && etale > 0)) && total <= 30000)) return json(req, { erreur: "Montant hors limites" }, 400);
  if (email && !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return json(req, { erreur: "E-mail invalide" }, 400);
  if (particulier && !b.demarrage_anticipe) return json(req, { erreur: "La demande de démarrage avant la fin du délai de rétractation doit être cochée" }, 400);
  // commande publique (studioes.fr ou dossiers.studioes.fr/commander) : le prix est recalculé ici à partir du catalogue, le montant envoyé par la page ne fait pas foi
  if (dossier === "commander") {
    const err = verifierCatalogue(b.cles, total, etale, engagement, suivi);
    if (err) return json(req, { erreur: err }, 400);
  }
  const montant = Math.round(total * 30) / 100;
  const pr = dossier === "commander" ? principale(b.cles) : "";
  const nomSuivi = pr === "app-outil" ? "Suivi de l'outil" : pr === "app-application" ? "Suivi de l'application" : "Suivi du site";

  const { data: dejaPaye } = await sb.from("acompte").select("id").eq("devis", devis).eq("statut", "paye").limit(1).maybeSingle();
  if (dejaPaye) return json(req, { erreur: "L'acompte de ce devis est déjà réglé" }, 409);

  if (action === "virement" && etale > 0) return json(req, { erreur: "Le paiement en plusieurs fois se règle par carte" }, 400);
  if (action === "virement") {
    const { data: a, error } = await sb.from("acompte").insert({ devis, dossier, structure, nom, email, particulier, total_ponctuel: total, montant, mode: "virement" }).select("*").single();
    if (error) return json(req, { erreur: "Enregistrement impossible" }, 500);
    await courriel([{ email: Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr" }],
      `Acompte par virement demandé : ${structure || nom} (${euros(montant)})`,
      `Acompte par virement : ${structure || nom}`,
      [`Devis n° ${devis} accepté, total ponctuel ${euros(total)}, acompte de ${euros(montant)} à régler par virement.`,
       `Client : ${nom} &lt;${email}&gt;${particulier ? ", particulier" : ""}.`,
       "À faire sous 24 h : envoyer la facture d'acompte Indy (elle porte le RIB). La commande est confirmée à réception du virement."],
      lienInterne(dossier), email ? { email, name: nom } : undefined);
    return json(req, { ok: true, montant, id: a.id });
  }

  let retour = String(b.retour ?? `https://dossiers.studioes.fr/${dossier}/`);
  if (!retour.startsWith("https://dossiers.studioes.fr/") && !retour.startsWith("https://studioes.fr/")) retour = `https://dossiers.studioes.fr/${dossier}/`;
  const [base, frag] = retour.split("#");
  const sep = base.includes("?") ? "&" : "?";
  const succes = `${base}${sep}paye={CHECKOUT_SESSION_ID}${frag ? "#" + frag : ""}`;
  const annule = `${base}${frag ? "#" + frag : ""}`;

  const brut = dossier === "commander" && b.reprise ? nettoyer(b.reprise) : null;
  const reprise = brut && JSON.stringify(brut).length <= 20000 ? brut : null;
  const { data: a, error } = await sb.from("acompte").insert({ devis, dossier, structure, nom, email, particulier, total_ponctuel: total + etale, montant, mensuel, suivi, engagement: mensuel > 0 ? engagement : null, reprise }).select("id").single();
  if (error) return json(req, { erreur: "Enregistrement impossible" }, 500);
  if (etale > 0) {
    const session = await stripe.checkout.sessions.create({
      mode: "subscription", locale: "fr", currency: "eur",
      payment_method_types: ["card"],
      ...(email ? { customer_email: email } : {}),
      client_reference_id: `acompte:${a.id}`,
      line_items: [
        { quantity: 1, price_data: { currency: "eur", unit_amount: Math.round(mensuel * 100), recurring: { interval: "month" }, product_data: { name: `Studio ES, devis n° ${devis} : ${engagement} mensualités de ${euros(mensuel)}`, description: `${structure || nom}. ${euros(etale)} réglés en ${engagement} mensualités, sans frais.`, metadata: { role: "echeance" } } } },
        ...(suivi > 0 ? [{ quantity: 1, price_data: { currency: "eur", unit_amount: Math.round(suivi * 100), recurring: { interval: "month" as const }, product_data: { name: nomSuivi, description: nomSuivi === "Suivi du site" ? "Hébergement, nom de domaine, sécurité et sauvegardes. Résiliable avec un mois de préavis." : "Hébergement, sauvegardes et mises à jour. Résiliable avec un mois de préavis.", metadata: { role: "suivi" } } } }] : []),
        ...(montant > 0 ? [{ quantity: 1, price_data: { currency: "eur", unit_amount: Math.round(montant * 100), product_data: { name: `Acompte de 30 %, devis n° ${devis}`, description: "Prestations réglées une fois : solde de 70 % à la livraison." } } }] : []),
      ],
      metadata: { type: "acompte", acompte: a.id, devis, dossier },
      subscription_data: { description: `Studio ES, devis ${devis}, dossier ${dossier}, ${engagement} mensualités puis suivi`, metadata: { type: "acompte", acompte: a.id, devis, dossier, engagement: String(engagement) } },
      consent_collection: { terms_of_service: "required" },
      custom_text: { terms_of_service_acceptance: { message: `J'accepte le devis et les [conditions générales de Studio ES](https://studioes.fr/conditions/) : la commande est ferme, réglée en ${engagement} mensualités par carte${suivi > 0 ? ", suivies du suivi mensuel du site" : ""}.` } },
      success_url: succes, cancel_url: annule,
      expires_at: Math.floor(Date.now() / 1000) + 3600 * 23,
    });
    await sb.from("acompte").update({ stripe_session: session.id }).eq("id", a.id);
    return json(req, { url: session.url, montant: montant + mensuel + suivi, mensuel, suivi });
  }
  const session = await stripe.checkout.sessions.create({
    mode: "payment", locale: "fr", currency: "eur",
    payment_method_types: ["card"],
    ...(email ? { customer_email: email } : {}),
    client_reference_id: `acompte:${a.id}`,
    line_items: [{ quantity: 1, price_data: { currency: "eur", unit_amount: Math.round(montant * 100), product_data: { name: `Acompte de 30 %, devis n° ${devis}`, description: `${structure || nom}. Commande ferme selon le devis Studio ES accepté en ligne.` } } }],
    metadata: { type: "acompte", acompte: a.id, devis, dossier },
    payment_intent_data: { description: `Acompte 30 %, devis ${devis}, dossier ${dossier}`, metadata: { type: "acompte", devis, dossier } },
    consent_collection: { terms_of_service: "required" },
    custom_text: { terms_of_service_acceptance: { message: particulier
      ? "J'accepte le devis et les [conditions générales de Studio ES](https://studioes.fr/conditions/), et je demande que la prestation commence avant la fin du délai de rétractation."
      : "J'accepte le devis et les [conditions générales de Studio ES](https://studioes.fr/conditions/) : la commande est ferme." } },
    submit_type: "pay",
    success_url: succes, cancel_url: annule,
    expires_at: Math.floor(Date.now() / 1000) + 3600 * 23,
  });
  await sb.from("acompte").update({ stripe_session: session.id }).eq("id", a.id);
  return json(req, { url: session.url, montant });
});
