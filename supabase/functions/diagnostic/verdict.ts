// Ce que le bilan a le droit de dire à partir du relevé. Un avis (à surveiller, à reprendre) demande une preuve lue ou une réponse
// du visiteur ; sans preuve, le canal passe « à vérifier » et n'entre ni dans le compte ni dans les priorités.
import type { Releve } from "./releve.ts";
import type { Fiche } from "./lecture.ts";

export type Etat = "ok" | "moyen" | "alerte" | "neutre";
export type Constat = { cle: string; titre: string; etat: Etat; texte: string; declare?: boolean; source?: string; date?: string; liste?: string[]; signale?: boolean };
export type Rep = { rs_derniere?: string; rs_rythme?: string; lettre?: string; faux?: string[] };
export type Profil = "commune" | "collectivite" | "structure" | "entreprise" | "association";
export const publique = (p: Profil) => p === "commune" || p === "collectivite" || p === "structure";

const J = 864e5, N = "\u00a0", d0 = (s: string) => new Date(s.slice(0, 10) + "T00:00:00Z");
const ecart = (a: string, b: string) => Math.round((d0(a).getTime() - d0(b).getTime()) / J);
export const dateFr = (s: string, auj: string, semaine = false) => {
  const o: Intl.DateTimeFormatOptions = { day: "numeric", month: "long", timeZone: "UTC" }; if (semaine) o.weekday = "long";
  if (s.slice(0, 4) !== auj.slice(0, 4) && Math.abs(ecart(s, auj)) > 120) o.year = "numeric";
  return d0(s).toLocaleDateString("fr-FR", o).replace(/(^| )1 (?=[a-zéû])/, "$11er ");
};
const moisFr = (s: string) => d0(s).toLocaleDateString("fr-FR", { month: "long", year: "numeric", timeZone: "UTC" });
const cit = (t: string) => `«${N}${(t.length > 88 ? t.slice(0, 85).replace(/\s\S*$/, "") + "…" : t).replace(/«\u00a0/g, "“").replace(/\u00a0»/g, "”")}${N}»`;
export const quand = (f: Fiche, auj: string) => (f.fin && f.fin !== f.debut ? `du ${f.debut!.slice(0, 7) === f.fin.slice(0, 7) ? String(+f.debut!.slice(8)).replace(/^1$/, "1er") : dateFr(f.debut!, auj)} au ${dateFr(f.fin, auj)}` : `${dateFr(f.debut!, auj, true)}${f.heure ? ` à ${f.heure.replace(/ /g, N)}` : ""}`);

const RS_DER: Record<string, string> = { semaine: "cette semaine", mois: "ce mois-ci", trimestre: "il y a un à trois mois", plus: "il y a plus de trois mois" };
const RS_RYT: Record<string, string> = { "0": "moins d’une par mois", "1-3": "une à trois par mois", "4-8": "quatre à huit par mois", "9+": "neuf ou plus par mois" };

export function constats(p: Profil, r: Releve, rs: string[], rep: Rep, auj: string, objectif: string, recrute: boolean | null): Constat[] {
  const c: Constat[] = [], pub = publique(p);

  /* actualités */
  const a = r.actu, d = a.derniere, tA = "Actualités du site";
  if (d) {
    const j = ecart(auj, d.date), n = [d, ...(a.suite ?? [])].filter((x) => ecart(auj, x.date) <= 31).length, sur = (a.suite?.length ?? 0) >= 2 && !!a.page;
    const il = j <= 0 ? "aujourd’hui" : j === 1 ? "hier" : `le ${dateFr(d.date, auj)}`;
    const base = `La plus récente que nous ayons lue${N}: ${cit(d.titre)}, ${il}.`;
    if (j <= 31) c.push({ cle: "actu", titre: tA, etat: "ok", texte: base + (n > 1 ? ` Au moins ${n} actualités en un mois.` : ""), source: d.lien, date: d.date });
    else if (sur) c.push({ cle: "actu", titre: tA, etat: j <= 90 ? "moyen" : "alerte", texte: base + (j <= 90 ? " Un rythme plus régulier rassure les visiteurs." : pub ? " Un habitant ne voit pas la vie actuelle de la commune." : " Un client peut douter que les informations soient à jour."), source: d.lien, date: d.date });
    else c.push({ cle: "actu", titre: tA, etat: "neutre", texte: base + " Une plus récente a pu nous échapper.", source: d.lien, date: d.date });
  } else if (a.vue || a.page) c.push({ cle: "actu", titre: tA, etat: "neutre", texte: "La rubrique est en ligne, mais nous n’avons pas pu y lire de date de publication.", source: a.page });
  else c.push({ cle: "actu", titre: tA, etat: "neutre", texte: "Nous n’avons pas trouvé la rubrique depuis la page d’accueil." });

  /* agenda */
  const g = r.agenda, tG = pub ? "Agenda" : "Agenda et événements", s = g.prochains[0] ?? g.enCours[0];
  if (s) {
    const n = g.prochains.length + g.enCours.length;
    c.push({ cle: "agenda", titre: tG, etat: "ok", texte: `${g.prochains[0] ? "Prochain rendez-vous" : "En ce moment"}${N}: ${cit(s.titre)}, ${quand(s, auj)}.` + (n > 1 ? ` ${n === 2 ? "Un autre est annoncé" : `Au moins ${n - 1} autres sont annoncés`}.` : ""), source: s.lien, date: s.debut });
  } else if (g.passe && ecart(auj, g.passe.date) > 45) c.push({ cle: "agenda", titre: tG, etat: "moyen", texte: `Le rendez-vous daté le plus récent que nous y ayons lu est passé${N}: ${cit(g.passe.titre)}, le ${dateFr(g.passe.date, auj)}.`, source: g.page });
  else if (g.page) c.push({ cle: "agenda", titre: tG, etat: "neutre", texte: "La rubrique est en ligne, mais nous n’avons pas pu y lire les dates à venir.", source: g.page });
  else if (pub) c.push({ cle: "agenda", titre: tG, etat: "neutre", texte: "Nous n’avons pas trouvé d’agenda depuis la page d’accueil." });

  /* réseaux : liens lus, activité déclarée */
  const li = rs.length ? `${rs.join(", ").replace(/, ([^,]+)$/, " et $1")}${N}: lien${rs.length > 1 ? "s" : ""} présent${rs.length > 1 ? "s" : ""} sur le site.` : "";
  if (rep.rs_derniere === "aucun") c.push({ cle: "reseaux", titre: "Réseaux sociaux", etat: "moyen", declare: true, liste: rs, texte: `${li} Vous nous dites ne pas y publier.`.trim() });
  else if (rep.rs_derniere && RS_DER[rep.rs_derniere]) {
    const e: Etat = rep.rs_derniere === "plus" || rep.rs_rythme === "0" ? "alerte" : rep.rs_derniere === "trimestre" || rep.rs_rythme === "1-3" ? "moyen" : "ok";
    c.push({ cle: "reseaux", titre: "Réseaux sociaux", etat: e, declare: true, liste: rs, texte: `${li} D’après vous, dernière publication ${RS_DER[rep.rs_derniere]}${rep.rs_rythme && RS_RYT[rep.rs_rythme] ? `, ${RS_RYT[rep.rs_rythme]}` : ""}.`.trim() });
  } else c.push({ cle: "reseaux", titre: "Réseaux sociaux", etat: "neutre", liste: rs, texte: li ? `${li} Leur activité ne se lit pas depuis le site.` : "Nous n’avons pas trouvé de lien vers vos comptes depuis la page d’accueil." });

  /* lettre d'information */
  const f = r.lettre.formulaire ? "Une inscription est proposée sur le site." : "", so = r.lettre.formulaire;
  if (rep.lettre === "mois") c.push({ cle: "lettre", titre: "Lettre d’information", etat: "ok", declare: true, source: so, texte: `Vous en envoyez une chaque mois. ${f || "Nous n’avons pas vu où s’y inscrire depuis la page d’accueil."}` });
  else if (rep.lettre === "parfois") c.push({ cle: "lettre", titre: "Lettre d’information", etat: "moyen", declare: true, source: so, texte: `Vous en envoyez une de temps en temps. ${f || "Une date fixe dans le mois la fait attendre."}`.trim() });
  else if (rep.lettre === "non") c.push({ cle: "lettre", titre: "Lettre d’information", etat: "moyen", declare: true, texte: "Vous n’en envoyez pas. Les actualités déjà publiées suffisent à en remplir une chaque mois." });
  else c.push({ cle: "lettre", titre: "Lettre d’information", etat: "neutre", source: so, texte: f ? `${f} Son rythme d’envoi ne se lit pas.` : r.lettre.mention ? "Le site en mentionne une. Son rythme d’envoi ne se lit pas." : "Nous n’en avons pas trouvé trace sur les pages lues." });

  /* bulletin, ou recrutement */
  if (pub) {
    const n = r.bulletin.numero, tB = p === "structure" ? "Magazine ou brochure" : "Bulletin ou magazine";
    if (n) {
      const y = +auj.slice(0, 4), m = +auj.slice(5, 7), ec = n.an && n.mois ? `${n.an}-${String(n.mois).padStart(2, "0")}-01` : undefined, dt = ec ?? n.pub, age = dt ? (y - +dt.slice(0, 4)) * 12 + m - +dt.slice(5, 7) : n.an && n.an >= y ? 0 : n.mois && !n.an ? (m - n.mois + 12) % 12 : 99;
      const dit = /20\d{2}/.test(n.nom) ? "" : dt ? `, ${ec ? "daté de" : "mis en ligne en"} ${moisFr(dt)}`.replace("de a", "d’a").replace("de o", "d’o") : "";
      c.push({ cle: "bulletin", titre: tB, etat: age <= 7 ? "ok" : "neutre", source: n.lien, date: dt, texte: `Dernier numéro trouvé${N}: ${cit(n.nom)}${dit}.` + (age <= 7 ? "" : " S’il en existe un plus récent, un visiteur aura du mal à le trouver.") });
    } else c.push({ cle: "bulletin", titre: tB, etat: "neutre", source: r.bulletin.page, texte: r.bulletin.page ? "La page des publications est en ligne, mais nous n’avons pas pu y lire de numéro." : "Nous n’en avons pas trouvé depuis la page d’accueil." });
  } else if (objectif === "developper" && recrute) c.push({ cle: "recrutement", titre: "Recrutement", etat: "ok", texte: "Le site présente vos offres ou vos métiers." });

  // ce que le visiteur conteste sort du compte
  return c.map((k) => (rep.faux?.includes(k.cle) ? { ...k, etat: "neutre" as Etat, signale: true, texte: "Vous nous avez signalé une erreur sur ce point. Il ne compte pas dans ce bilan." } : k)).map((k) => ({ ...k, texte: k.texte.replace(/\s*[—–]\s*/g, " - ") }));
}

const PRIO: Record<string, [string, string]> = {
  actu: ["Reprendre les actualités du site", "Une actualité par semaine, rédigée et illustrée à partir de vos informations."],
  agenda: ["Remettre l’agenda à jour", "Chaque rendez-vous mis en ligne, puis relayé sur les réseaux."],
  reseaux: ["Publier chaque semaine sur vos réseaux", "Texte et visuel adaptés à chaque compte, programmés après votre accord."],
  lettre: ["Envoyer une lettre chaque mois", "Elle reprend ce qui est déjà publié. Rien à écrire en plus de votre côté."],
};
export function priorites(cs: Constat[], r: Releve, auj: string) {
  const l = cs.filter((c) => (c.etat === "alerte" || c.etat === "moyen") && PRIO[c.cle]).sort((a, b) => (a.etat === "alerte" ? 0 : 1) - (b.etat === "alerte" ? 0 : 1)).slice(0, 2).map((c) => ({ cle: c.cle, titre: PRIO[c.cle][0], texte: PRIO[c.cle][1] })) as { cle: string; titre: string; texte: string; lien?: string }[];
  // un sujet réel du site plutôt qu'un conseil passe-partout
  const no = (f: Fiche) => { const n = ecart(f.debut!, auj); return (f.heure ? 2 : 0) + (f.lieu ? 1 : 0) + (/v[œo]e?ux|concert|spectacle|march[ée]|f[êe]te|expo|cin[ée]|don du sang|loto|forum|festival/i.test(f.titre) ? 2 : 0) - (/#/.test(f.titre) ? 2 : 0) - n / 30; };
  const e = r.agenda.prochains.filter((f) => ecart(f.debut!, auj) >= 6 && ecart(f.debut!, auj) <= 90 && !cs.some((c) => c.cle === "agenda" && c.signale)).sort((a, b) => no(b) - no(a))[0] ?? null;
  if (e) l.unshift({ cle: "evenement", lien: e.lien, titre: `Annoncer ${cit(e.titre)}`, texte: ecart(e.debut!, auj) >= 12 ? "Une affiche, une publication dix jours avant, un rappel la veille, puis le retour en images." : "Une publication cette semaine, un rappel la veille, puis le retour en images." });
  if (!l.length && cs.some((c) => c.etat === "ok")) l.push({ cle: "rythme", titre: "Tenir ce rythme toute l’année", texte: "Y compris pendant les congés et les périodes chargées." });
  return l;
}
