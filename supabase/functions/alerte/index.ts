import { CLE_ENVOI, envoyerSmtp } from '../_partage/smtp.ts';
import { CLE_PUBLIABLE, CLE_SECRETE, cors, SITE } from '../_partage/cles.ts';
import { gabarit, prenomDe } from '../_partage/courriel.ts';
import { mailBienvenue } from '../_partage/regles/mails.ts';
import { adresseTransfert } from '../_partage/regles/transfert.ts';
import { createClient } from "npm:@supabase/supabase-js@2.49.4";
var echap = (t) => String(t ?? "").replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" })[c]);
Deno.serve(async (req) => {
  if (req.method === "OPTIONS") return new Response(null, { headers: cors });
  const sb = createClient(Deno.env.get("SUPABASE_URL"), CLE_PUBLIABLE, { global: { headers: { Authorization: req.headers.get("Authorization") ?? "" } } });
  const { data: u } = await sb.auth.getUser();
  if (!u.user) return new Response("Connexion requise", { status: 401, headers: cors });
  const { organisation, motif, commande } = await req.json();
  const { data: o } = await sb.from("organisation").select("id, nom, type, formule, engagement_mois, siret, statut, creee, bon_commande").eq("id", organisation).single();
  const { data: p } = await sb.from("profil").select("nom, email, fonction, telephone").eq("id", u.user.id).single();
  if (!o || !p) return new Response("Rien à signaler", { status: 404, headers: cors });
  const cle = CLE_ENVOI;
  if (!cle) return new Response("Envoi non configuré", { status: 503, headers: cors });
  const site = SITE;
  const envoyer = (corps) => envoyerSmtp({
    method: "POST",
    headers: { "api-key": cle, "content-type": "application/json", accept: "application/json" },
    body: JSON.stringify({ sender: { name: "Fill", email: Deno.env.get("EXPEDITEUR_EMAIL") ?? "contact@studioes.fr" }, ...corps })
  });
  const pourFill = Deno.env.get("ALERTE_EMAIL") ?? "contact@studioes.fr";
  if (motif === "bon_commande") {
    let quoi = "";
    if (commande) {
      const { data: c } = await sb.from("commande").select("unites, total, statut, bon_commande").eq("id", commande).single();
      if (!c || c.statut !== "a_valider" || !c.bon_commande) return new Response("Rien à signaler", { status: 404, headers: cors });
      quoi = `${c.unites} unités supplémentaires (${Number(c.total).toLocaleString("fr-FR")} €, TVA non applicable)`;
    } else {
      if (o.statut !== "a_activer" || !o.bon_commande) return new Response("Rien à signaler", { status: 404, headers: cors });
      quoi = `les premières unités de la formule ${o.formule}`;
    }
    const html2 = gabarit({
      interne: true,
      titre: `Bon de commande reçu : ${echap(o.nom)}`,
      texte: [`${echap(p.nom)} a déposé le bon de commande signé pour ${echap(quoi)}.`, "Vérifiez-le puis créditez les unités dans Hors-champ."],
      bouton: { libelle: "Ouvrir Hors-champ", lien: "https://claude.ai/artifact/EQsrQBTmm8EYhZo1zhFCDT" }
    });
    const r2 = await envoyer({ to: [{ email: pourFill }], replyTo: { email: p.email, name: p.nom }, subject: `Bon de commande reçu : ${o.nom}`, htmlContent: html2 });
    return new Response(r2.ok ? "ok" : "Envoi refusé", { status: r2.ok ? 200 : 502, headers: cors });
  }
  // conversation « Une question » de l'espace client : la réponse se fait en répondant au mail
  if (motif === "question") {
    const { data: q } = await sb.from("question").select("texte, creee").eq("organisation_id", o.id).eq("auteur_id", u.user.id).order("creee", { ascending: false }).limit(1).maybeSingle();
    // rattachée à sa fiche, la question est déjà dans Hors-champ : l'alerte part de là, une seule fois
    const { data: pj } = await createClient(Deno.env.get("SUPABASE_URL"), CLE_SECRETE, { auth: { persistSession: false } }).from("projet").select("id").eq("champs->>organisation", o.id).limit(1).maybeSingle();
    if (pj) return new Response("ok", { headers: cors });
    if (!q || Date.now() - new Date(q.creee).getTime() > 5 * 60 * 1e3) return new Response("Rien à signaler", { status: 404, headers: cors });
    const r3 = await envoyer({
      to: [{ email: pourFill }], replyTo: { email: p.email, name: p.nom }, subject: `Question de ${o.nom}`,
      htmlContent: gabarit({ interne: true, titre: `Une question de ${echap(o.nom)}`, texte: [`${echap(p.nom)}${p.fonction ? `, ${echap(p.fonction)}` : ""} :`, `<i>${echap(q.texte).replace(/\n/g, "<br>")}</i>`, `Répondez à ce mail : la réponse part à ${echap(p.email)}. Le client attend un retour sous 24 h ouvrées.`] })
    });
    return new Response(r3.ok ? "ok" : "Envoi refusé", { status: r3.ok ? 200 : 502, headers: cors });
  }
  if (o.statut !== "a_activer") return new Response("Rien à signaler", { status: 404, headers: cors });
  if (Date.now() - new Date(o.creee).getTime() > 10 * 60 * 1e3) return new Response("Déjà signalé", { status: 409, headers: cors });
  const type = o.type === "collectivite" ? "Collectivité" : "Entreprise";
  const lignes = [
    ["Structure", `${o.nom} (${type})`],
    ["SIRET", o.siret ?? ""],
    ["Formule choisie", `${o.formule}, engagement ${o.engagement_mois} mois`],
    ["Interlocuteur", `${p.nom}${p.fonction ? `, ${p.fonction}` : ""}`],
    ["E-mail", p.email],
    ["Téléphone", p.telephone ?? "non renseigné"]
  ];
  const suite = o.formule === "relais" ? "Ses demandes sont gardées. Le premier jour, touchez « Le relais commence » dans sa fiche : ses unités arrivent et ses demandes partent." : o.type === "collectivite" ? "À rappeler pour caler le volume d’unités, puis envoyer le devis et le bon de commande. Les unités se créditent dans Hors-champ, à réception du bon signé." : "Les unités se créditent seules au premier règlement en ligne. Un appel reste utile pour caler le volume.";
  const html = gabarit({
    interne: true,
    titre: `Nouvelle inscription : ${echap(o.nom)}`,
    lignes: lignes.map(([k, v]) => [k, echap(v)]),
    apres: [suite],
    bouton: { libelle: "Ouvrir Hors-champ", lien: "https://claude.ai/artifact/EQsrQBTmm8EYhZo1zhFCDT" }
  });
  // adresse de transfert de la structure ; tant que la colonne n'existe pas, le mail habituel part
  const { data: al } = await sb.from("organisation").select("alias_mail").eq("id", o.id).maybeSingle();
  const transfert = adresseTransfert(al?.alias_mail, Deno.env.get("DOMAINE_RECEPTION"));
  const b = mailBienvenue({ prenom: echap(prenomDe(p.nom)), organisation: echap(o.nom), collectivite: o.type === "collectivite", transfert, site, relais: o.formule === "relais" });
  const [r] = await Promise.all([
    envoyer({ to: [{ email: pourFill }], replyTo: { email: p.email, name: p.nom }, subject: `Nouvelle inscription : ${o.nom}`, htmlContent: html }),
    envoyer({ to: [{ email: p.email, name: p.nom }], replyTo: { email: "contact@studioes.fr", name: "Ewen Soupault, Fill" }, subject: b.sujet, htmlContent: gabarit(b) })
  ]);
  return new Response(r.ok ? "ok" : "Envoi refusé", { status: r.ok ? 200 : 502, headers: cors });
});
