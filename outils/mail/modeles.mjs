// Modèles de mails consultables à https://fill.studioes.fr/assets/mail/tpl/<nom>.html : ce que reçoit le client,
// avec {{ params.x }} à la place des valeurs. Les textes vivent dans supabase/functions/_partage/regles/mails.ts et la
// mise en page dans _partage/courriel.ts ; relancer ce script après toute modification : node outils/mail/modeles.mjs
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
const racine = path.resolve(import.meta.dirname, "../.."), tmp = fs.mkdtempSync(path.join(os.tmpdir(), "mails-"));
const lire = async (f) => { const c = path.join(tmp, path.basename(f).replace(".ts", ".mjs")); fs.copyFileSync(path.join(racine, "supabase/functions/_partage", f), c); return import(c); };
const { gabarit } = await lire("courriel.ts"), R = await lire("regles/mails.ts");
const p = (n) => `{{ params.${n} }}`, tout = (l) => Object.fromEntries(l.map((n) => [n, p(n)]));
const FIN = ["structure", "date_fin", "nb_semaines", "nb_livrables", "nb_demandes", "duree", "nb_publications", "nb_creations", "lien_dossier", "lien_stop"];
const M = {
  avis: { ...R.mailAvisFill({ livrable: p("livrable") }), bonjour: p("prenom") },
  ses_avis: { ...R.mailAvisStudio({ projet: p("projet") }), bonjour: p("prenom"), marque: "studio" },
  relais: { ...R.mailFinRelais({ ...tout(FIN), avis: true }), bonjour: p("prenom") },
  restitution: { ...R.mailRestitution({ ...tout(FIN), avis: true }), bonjour: p("prenom") },
  relance: { ...R.mailRelanceRelais(tout(FIN)), bonjour: p("prenom") },
  lancement: R.mailLancement(),
  newsletter: R.mailLettre(),
};
for (const [nom, m] of Object.entries(M)) fs.writeFileSync(path.join(racine, "assets/mail/tpl", nom + ".html"), gabarit(m));
fs.rmSync(tmp, { recursive: true });
console.log(Object.keys(M).length, "modèles écrits");
