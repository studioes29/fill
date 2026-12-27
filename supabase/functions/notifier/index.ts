import { CLE_ENVOI, envoyerSmtp } from '../_partage/smtp.ts';
import { CLE_PUBLIABLE, CLE_SECRETE, cors, SITE } from '../_partage/cles.ts';
// l'étiquette signée d'un mail : la réponse d'un abonné rejoint sa demande (dossiers, outils/projet/courrier.ts)
import { identifiant } from 'https://raw.githubusercontent.com/studioes29/dossiers/c0dc177010264de596abcfbef1fea1782e170035/outils/projet/identifiants.ts';
import { gabarit, prenomDe } from '../_partage/courriel.ts';
import { mailAcces, mailCredit, mailDeposee, mailEtape, mailMessage, mailReponse } from '../_partage/regles/mails.ts';
import { issue } from '../_partage/regles/cycle.ts';
import { DUREE_JOURS, empreinte, lienPage, nouveauJeton, suppleantActif } from '../_partage/regles/relecture.ts';
import { adresseTransfert, phraseConfirmee } from '../_partage/regles/transfert.ts';
import { createClient } from "npm:@supabase/supabase-js@2.49.4";
const HORS_CHAMP = "https://claude.ai/artifact/EQsrQBTmm8EYhZo1zhFCDT";
var echap = (t) => String(t ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
var extrait = (t, n = 280) => t.length > n ? t.slice(0, n - 1).trimEnd() + "…" : t;
var recent = (iso, minutes) => Boolean(iso) && Date.now() - new Date(iso).getTime() < minutes * 6e4;
var jour = (iso) => iso ? (/* @__PURE__ */ new Date(iso + "T12:00:00")).toLocaleDateString("fr-FR", { weekday: "long", day: "numeric", month: "long" }) : "";
var EQUIPE2 = ["admin", "producteur"];
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors });
  const url = Deno.env.get("SUPABASE_URL");
  const admin = createClient(url, CLE_SECRETE, { auth: { persistSession: false } });
  const auth = req.headers.get("Authorization") ?? "";
  const serveur = Boolean(CLE_SECRETE) && auth === `Bearer ${CLE_SECRETE}`;
  let moi = null;
  if (!serveur) {
    const sb = createClient(url, CLE_PUBLIABLE, { global: { headers: { Authorization: auth } } });
    const { data: u } = await sb.auth.getUser();
    if (!u.user) return new Response("Connexion requise", { status: 401, headers: cors });
    moi = (await admin.from("profil").select("id, nom, email, role, organisation_id, actif").eq("id", u.user.id).single()).data;
    if (!moi?.actif) return new Response("Accès refusé", { status: 403, headers: cors });
  }
  const cle = CLE_ENVOI;
  if (!cle) return new Response("Envoi non configuré", { status: 503, headers: cors });
  const pourFill = Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr";
  const { evenement, demande: demandeId, commande: commandeId, organisation: orgId, canal } = await req.json();
  const estFill = serveur || EQUIPE2.includes(moi.role);
  const profils = async (org) => (await admin.from("profil").select("id, nom, email, role, organisation_id, actif, mails_etapes, suppleant_des, suppleant_jusqu_au").eq("organisation_id", org).eq("actif", true)).data ?? [];
  const mails = [];
  let essai = false;
  // l'espace s'ouvre au référent sans mot de passe, par le lien personnel de son projet ; lui seul le reçoit
  let perso = null;
  const lienPerso = async (org) => { const ref = (await profils(org)).find((p) => p.role === "referent"), { data } = await admin.from("projet").select("jeton").eq("marque", "fill").eq("champs->>organisation", org).order("cree", { ascending: false }).limit(1).maybeSingle(); perso = ref && data?.jeton ? { email: ref.email, debut: `${SITE}/#c.${data.jeton}.` } : null; };
  if (evenement === "credit" || evenement === "paiement") {
    if (!estFill && evenement === "credit") return new Response("Réservé à Fill", { status: 403, headers: cors });
    const org = commandeId ? (await admin.from("commande").select("organisation_id").eq("id", commandeId).single()).data?.organisation_id : orgId;
    const { data: o } = await admin.from("organisation").select("id, nom, essai").eq("id", org).single();
    if (!o) return new Response("Rien à signaler", { status: 404, headers: cors });
    if (!serveur && moi.organisation_id && moi.organisation_id !== o.id) return new Response("Accès refusé", { status: 403, headers: cors });
    essai = o.essai; await lienPerso(o.id);
    const { data: r } = await admin.from("registre").select("unites, motif, date").eq("organisation_id", o.id).in("type", ["credit", "ajustement"]).gt("unites", 0).order("date", { ascending: false }).limit(1).maybeSingle();
    if (!r || !recent(r.date, 10)) return new Response("Rien à signaler", { status: 409, headers: cors });
    const ref = (await profils(o.id)).find((p) => p.role === "referent");
    // la facture de ce règlement part dans le même mail ; Ewen reçoit sa copie par la fiche de suivi (fonction « projet »)
    const fac = (await fetch(`${url}/functions/v1/projet`, { method: "POST", headers: { Authorization: `Bearer ${CLE_SECRETE}`, "Content-Type": "application/json" }, body: JSON.stringify({ action: "facturer_fill", organisation: o.id }) }).then((x) => x.json()).catch(() => null))?.jointes ?? [];
    if (ref) mails.push({ a: [{ email: ref.email, name: ref.nom }], jointes: fac, ...mailCredit({ unites: r.unites, organisation: echap(o.nom), paiement: evenement === "paiement", motif: echap(r.motif ?? "Unités ajoutées par Fill"), facture: fac.length > 0, lien: `${SITE}/#nouvelle` }) });
    if (evenement === "paiement" && !fac.length) mails.push({ a: [{ email: pourFill }], sujet: `Paiement reçu : ${o.nom}`, titre: `Paiement reçu : ${echap(o.nom)}`, texte: [`${r.unites} unités créditées automatiquement (${echap(r.motif ?? "")}).`], bouton: { libelle: "Ouvrir Hors-champ", lien: HORS_CHAMP } });
  } else if (evenement === "acces") {
    const NOMS = { facebook: "Page Facebook", instagram: "Instagram", linkedin: "Page LinkedIn", site: "Site internet", newsletter: "Newsletter", google: "Fiche Google" };
    const { data: a } = await admin.from("acces_compte").select("statut, note, maj").eq("organisation_id", orgId).eq("canal", canal).maybeSingle();
    const { data: o } = await admin.from("organisation").select("id, nom, essai").eq("id", orgId).single();
    if (!a || !o || !recent(a.maj, 5)) return new Response("Rien à signaler", { status: 409, headers: cors });
    if (!estFill && moi.organisation_id !== o.id) return new Response("Accès refusé", { status: 403, headers: cors });
    essai = o.essai; await lienPerso(o.id);
    const nomC = NOMS[canal] ?? echap(canal);
    if (a.statut === "donne" && !estFill) {
      mails.push({
        a: [{ email: pourFill }],
        repondreA: { email: moi.email, name: moi.nom },
        sujet: `Accès à vérifier : ${nomC} (${o.nom})`,
        titre: `${echap(o.nom)} vous a donné l’accès : ${nomC}`,
        texte: ["Connectez-vous à l’outil, vérifiez que vous pouvez publier, puis confirmez dans Hors-champ. Le client voit l’accès comme « en vérification » d’ici là."],
        bouton: { libelle: "Ouvrir Hors-champ", lien: HORS_CHAMP }
      });
    } else if (a.statut === "a_donner" && a.note && estFill) {
      const ref = (await profils(o.id)).find((p) => p.role === "referent");
      if (ref) mails.push({ a: [{ email: ref.email, name: ref.nom }], ...mailAcces({ canal: nomC, note: echap(extrait(a.note, 300)), lien: `${SITE}/#comptes` }) });
    } else return new Response("Rien à signaler", { status: 409, headers: cors });
  } else {
    const { data: d } = await admin.from("demande").select("*").eq("id", demandeId).single();
    if (!d) return new Response("Demande introuvable", { status: 404, headers: cors });
    if (!estFill && moi.organisation_id !== d.organisation_id) return new Response("Accès refusé", { status: 403, headers: cors });
    const { data: o } = await admin.from("organisation").select("id, nom, essai, statut, formule, valideur").eq("id", d.organisation_id).single();
    const relais = o?.formule === "relais"; if (o) await lienPerso(o.id);
    essai = Boolean(o?.essai);
    const equipeClient = await profils(d.organisation_id);
    const auteur = equipeClient.find((p) => p.id === d.auteur_id);
    const referent = equipeClient.find((p) => p.role === "referent");
    // pendant une absence, la personne qui valide à la place du référent reçoit les mêmes demandes que lui
    const suppleants = equipeClient.filter((p) => p.role !== "referent" && suppleantActif(p, new Date().toISOString().slice(0, 10)));
    const lienDemande = `${SITE}/#demande-${d.id}`;
    const lignes = (await admin.from("demande_ligne").select("prestation").eq("demande_id", d.id)).data ?? [];
    const iss = issue(lignes, (await admin.from("acces_compte").select("canal, statut").eq("organisation_id", d.organisation_id)).data ?? []);
    const quand = d.heure ? ` à ${String(d.heure).replace(":", " h ")}` : "";
    const nom = `« ${echap(d.titre)} »`;
    const destClient = (qui) => [...new Map(qui.filter(Boolean).map((p) => [p.email, { email: p.email, name: p.nom }])).values()];
    // mails d'étape : seulement pour qui ne les a pas coupés dans son espace (menu Équipe)
    const etapes = (qui) => qui.filter((p) => p && p.mails_etapes !== false);
    if (evenement === "jet") {
      if (!serveur) return new Response("Réservé au serveur", { status: 403, headers: cors });
      const { data: b } = await admin.from("brouillon").select("maj, contenu").eq("demande_id", d.id).maybeSingle();
      if (!b || !recent(b.maj, 10)) return new Response("Rien à signaler", { status: 409, headers: cors });
      const n = Array.isArray(b.contenu?.fichiers) ? b.contenu.fichiers.length : 0;
      mails.push({
        a: [{ email: pourFill }],
        sujet: `Premier jet à relire : ${d.titre} (${o?.nom})`,
        titre: `Premier jet prêt : ${nom}`,
        texte: [`Le pilote a confirmé la demande${d.livraison ? `, livraison le ${jour(d.livraison)}` : ""}. L’atelier a préparé ${n || "les"} texte${n > 1 ? "s" : ""} à partir du brief.`, "Relisez, corrigez ou demandez une reprise dans la fiche, puis livrez la version au client. Rien ne part sans vous."],
        bouton: { libelle: "Ouvrir Hors-champ", lien: HORS_CHAMP }
      });
    } else if (evenement === "depot") {
      if (!recent(d.creee, 10)) return new Response("Déjà signalé", { status: 409, headers: cors });
      const auto = d.statut === "confirmee";
      mails.push({
        a: [{ email: pourFill }],
        repondreA: auteur ? { email: auteur.email, name: auteur.nom } : void 0,
        sujet: `${auto ? "Demande confirmée par le pilote" : "Nouvelle demande"} : ${d.titre} (${o?.nom})`,
        titre: `${auto ? "Confirmée par le pilote" : "Nouvelle demande"} : ${nom}`,
        texte: [
          `<b>${echap(o?.nom)}</b>, déposée par ${echap(auteur?.nom ?? "le client")} · ${d.unites} unité${d.unites > 1 ? "s" : ""}${d.urgente ? " · urgente" : ""}${d.parution ? ` · parution le ${jour(d.parution)}${quand}` : quand ? ` · publication${quand}` : ""}.`,
          `<i>${echap(extrait(d.brief ?? ""))}</i>`,
          auto ? `Le pilote l’a confirmée${d.livraison ? `, livraison le ${jour(d.livraison)}` : ""} . La première version se prépare : vous la validerez avant le client.` : o?.statut === "a_activer" ? "Elle est gardée et part seule dès que ses premières unités arrivent. Rien à faire." : "Elle attend votre confirmation (coût et date de livraison)."
        ],
        bouton: { libelle: auto ? "Ouvrir Hors-champ" : "Répondre à la demande", lien: HORS_CHAMP }
      });
      // accusé de réception pour l'auteur, quand la demande attend la confirmation de Fill ;
      // une demande arrivée par l'adresse de transfert a déjà reçu sa réponse (fonction reception)
      const parMail = (await admin.from("mail_recu").select("id").eq("demande_id", d.id).limit(1)).data?.length;
      if (!auto && auteur && !parMail && auteur.mails_etapes !== false) {
        mails.push({ a: destClient([auteur]), sujet: `Demande reçue : ${d.titre}`, ...mailDeposee({ titre: nom, unites: d.unites, parution: d.parution ? `${jour(d.parution)}${quand}` : "", attente: o?.statut === "a_activer", lien: lienDemande }), ...(relais ? { texte: [`Merci pour votre demande${d.parution ? `, à publier le ${jour(d.parution)}` : ""}. ${o?.statut === "a_activer" ? "Elle est lancée dès le premier jour du relais." : "On vous confirme la date dans la journée."}`] } : {}) });
      }
    } else if (evenement === "message") {
      const { data: msg } = await admin.from("message").select("texte, auteur_id, creee, systeme").eq("demande_id", d.id).order("creee", { ascending: false }).limit(1).maybeSingle();
      if (!msg || msg.systeme || !recent(msg.creee, 3) || moi && msg.auteur_id !== moi.id) return new Response("Rien à signaler", { status: 409, headers: cors });
      if (estFill) {
        mails.push({ a: destClient([auteur, referent, ...suppleants]), sujet: `Message de Fill : ${d.titre}`, ...mailMessage({ titre: nom, texte: echap(extrait(msg.texte, 600)), lien: lienDemande }) });
      } else {
        mails.push({ a: [{ email: pourFill }], repondreA: { email: moi.email, name: moi.nom }, sujet: `Message de ${o?.nom} : ${d.titre}`, titre: `Message de ${echap(moi.nom)}`, texte: [`Sur ${nom} (${echap(o?.nom)}) :`, `<i>${echap(extrait(msg.texte, 600))}</i>`], bouton: { libelle: "Répondre dans Hors-champ", lien: HORS_CHAMP } });
      }
    } else if (evenement === "statut") {
      const { data: h } = await admin.from("historique").select("statut, type, detail, par, date").eq("demande_id", d.id).order("id", { ascending: false }).limit(1).maybeSingle();
      if (!h || !recent(h.date, 5) || h.statut !== d.statut) return new Response("Rien à signaler", { status: 409, headers: cors });
      const parClient = equipeClient.some((p) => p.id === h.par);
      if (parClient) {
        const qui = equipeClient.find((p) => p.id === h.par);
        const quoi = {
          validee: iss === "pret" ? "a validé la version proposée : il publie lui-même, visuels et textes sont dans son espace" : iss === "fichiers" ? "a validé la version proposée : les fichiers finaux sont à remettre" : iss === "publication" ? `a validé la version proposée : elle est à publier${d.parution ? ` le ${jour(d.parution)}` : ""}${quand}` : `a validé la version proposée : à publier${d.parution ? ` le ${jour(d.parution)}` : ""}${quand}, fichiers à remettre`,
          correction: "demande des corrections sur la version proposée",
          confirmee: "a donné son accord : la demande peut être lancée",
          annulee: "a annulé la demande",
          production: "a fourni l’élément attendu : la production peut reprendre",
          deposee: "a modifié la demande avant confirmation"
        };
        const texte = quoi[h.type === "modification" ? "deposee" : d.statut];
        if (!texte) return new Response("Rien à signaler", { status: 409, headers: cors });
        // confirmation à la personne qui vient de répondre (mail d'étape : il respecte sa préférence)
        if (qui.mails_etapes !== false && (d.statut === "validee" || d.statut === "correction")) {
          const date = d.parution ? ` le ${jour(d.parution)}${quand}` : "";
          const suite = iss === "pret" ? "Vos visuels et vos textes sont dans la demande, prêts à publier quand vous voulez."
            : iss === "fichiers" ? "On prépare les fichiers finaux : ils seront à télécharger dans la demande."
            : iss === "publication" ? `On publie sur vos comptes${date}.`
            : `On publie sur vos comptes${date}, et on prépare les fichiers des supports imprimés.`;
          mails.push({ a: destClient([qui]), sujet: d.statut === "validee" ? `Version validée : ${d.titre}` : `Corrections transmises : ${d.titre}`, ...mailReponse({ valide: d.statut === "validee", titre: nom, suite, lien: lienDemande }) });
        }
        mails.push({ a: [{ email: pourFill }], repondreA: { email: qui.email, name: qui.nom }, sujet: `${o?.nom} : ${d.titre}`, titre: `${echap(qui.nom)} ${texte}`, texte: [`${nom}, ${echap(o?.nom)}.`, h.detail ? `<i>${echap(extrait(h.detail, 400))}</i>` : ""].filter(Boolean), bouton: { libelle: "Ouvrir Hors-champ", lien: HORS_CHAMP } });
      } else {
        // adresse de transfert de la structure, rappelée d'une ligne ; tant que la colonne n'existe pas, le mail habituel part
        let transfert = null;
        if (d.statut === "confirmee") {
          const { data: al } = await admin.from("organisation").select("alias_mail").eq("id", d.organisation_id).maybeSingle();
          transfert = adresseTransfert(al?.alias_mail, Deno.env.get("DOMAINE_RECEPTION"));
        }
        const versClient = {
          confirmee: { sujet: `Demande confirmée : ${d.titre}`, qui: [auteur], etape: true },
          a_valider: { sujet: `À relire : ${d.titre}`, qui: [auteur, referent, ...suppleants] },
          attente_client: { sujet: `Un élément est attendu : ${d.titre}`, qui: [auteur, referent, ...suppleants] },
          accord_requis: { sujet: `Votre accord est demandé : ${d.titre}`, qui: [referent, ...suppleants] },
          livree: { sujet: iss === "pret" ? `Prêt à publier : ${d.titre}` : iss === "fichiers" ? `Fichiers livrés : ${d.titre}` : `C’est publié : ${d.titre}`, qui: [auteur, referent], etape: true },
          annulee: { sujet: `Demande annulée : ${d.titre}`, qui: [auteur], etape: true }
        };
        const corps = (direct) => mailEtape({ statut: d.statut, titre: nom, unites: d.unites, livraison: d.livraison ? jour(d.livraison) : "", iss, apres: transfert ? [phraseConfirmee(transfert)] : void 0, lien: lienDemande, direct, jours: DUREE_JOURS });
        // la personne désignée dans le brief valide à la place du référent : son lien personnel, sans compte ; lui garde une copie
        const valideur = o?.valideur?.email ? { nom: o.valideur.nom, email: o.valideur.email } : null, lecteur = valideur ?? referent;
        const v = versClient[d.statut];
        if (!v) return new Response("Rien à signaler", { status: 409, headers: cors });
        const prefixe = h.type === "relance" ? "Rappel : " : "";
        let direct = null;
        if (d.statut === "a_valider" && referent) {
          // le référent relit et valide depuis un lien personnel, sans se connecter ; sans la table, le mail habituel part
          const jeton = nouveauJeton();
          const { error: errLien } = await admin.rpc("relecture_creer", { p_demande: d.id, p_usage: "referent", p_nom: lecteur.nom, p_fonction: null, p_email: lecteur.email, p_empreinte: await empreinte(jeton), p_par: referent.id, p_parent: null, p_jours: DUREE_JOURS });
          if (!errLien) direct = lienPage(SITE, jeton);
        }
        if (direct) {
          mails.push({ a: [{ email: lecteur.email, name: lecteur.nom }], sujet: `${prefixe}${v.sujet}`, ...corps(direct) });
          const autres = destClient(v.qui.filter((p) => p && p.email !== lecteur.email));
          if (autres.length) mails.push({ a: autres, sujet: `${prefixe}${v.sujet}`, ...corps(), ...(valideur ? { texte: [`Votre version est prête. ${echap(valideur.nom)} l’a reçue pour la valider. Vous pouvez aussi répondre depuis votre espace : la première réponse compte.`] } : {}) });
        } else mails.push({ a: destClient(v.etape ? etapes(v.qui) : v.qui), sujet: `${prefixe}${v.sujet}`, ...corps() });
      }
    } else return new Response("Événement inconnu", { status: 400, headers: cors });
  }
  // le lien personnel du référent ne part qu'à lui : un mail commun est séparé en deux
  const pourTous = mails.filter((m) => m.a.length).flatMap((m) => { const R = perso ? m.a.filter((x) => x.email === perso.email) : [], A = m.a.filter((x) => !R.includes(x)), propre = (x) => JSON.parse(JSON.stringify(x).replaceAll(`${SITE}/#`, perso.debut)); return [...(A.length ? [{ ...m, a: A }] : []), ...(R.length ? [{ ...propre({ ...m, jointes: undefined }), a: R, jointes: m.jointes }] : [])]; });
  const envois = pourTous.map(async (m) => envoyerSmtp({
    method: "POST",
    headers: { "api-key": cle, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify({
      sender: { name: "Fill", email: Deno.env.get("EXPEDITEUR_EMAIL") ?? "contact@studioes.fr" },
      to: m.a,
      replyTo: m.repondreA ?? { email: "contact@studioes.fr", name: "Ewen Soupault, Fill" },
      subject: `${essai ? "[Test] " : ""}${m.sujet}`,
      ...(demandeId && m.a[0].email !== pourFill ? { headers: { "Message-ID": await identifiant(CLE_SECRETE, "d", demandeId) } } : {}),
      htmlContent: gabarit({ ...m, a: undefined, jointes: undefined, interne: m.a[0].email === pourFill, bonjour: m.a[0].email === pourFill ? null : m.a.length === 1 ? echap(prenomDe(m.a[0].name)) : "" }),
      ...(m.jointes?.length ? { attachment: m.jointes } : {})
    })
  }));
  const res = await Promise.all(envois);
  return new Response(res.every((r) => r.ok) ? "ok" : "Envoi refusé", { status: res.every((r) => r.ok) ? 200 : 502, headers: cors });
});
