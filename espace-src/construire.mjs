// Construit l'Espace Fill publié dans ../espace à partir de espace-src.
//
//   npm run construire            écrit ../espace/index.html et ../espace/assets/index-<empreinte>.js|css
//   npm run construire -- --vers <dossier>   écrit ailleurs (dossier qui contient une copie de espace/)
//
// Les fichiers de src/ sont concaténés dans l'ordre de src/ordre.txt : ils forment un seul module,
// comme le bundle d'origine. L'ordre compte (déclarations et initialisations en séquence).
// Calendrier type des temps forts (bloc « À anticiper » de l'Accueil) : extrait de ../assets/t.js entre les
// repères @calendrier-type et injecté dans regles/tempsforts.js (voir calendrier-type.mjs). Le build échoue
// si les repères sont introuvables ou les données invalides.
// Les autres fichiers de espace/ (icônes, polices, images, manifeste, écran admin-virements)
// ne sont pas générés : ils se modifient directement dans espace/.
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync, readdirSync, rmSync, existsSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { build, transform } from 'esbuild';
import { lireCalendrierType, expressionInjectee, PLACEHOLDER } from './calendrier-type.mjs';

const ici = dirname(fileURLToPath(import.meta.url));
const i = process.argv.indexOf('--vers');
const sortie = i > 0 ? process.argv[i + 1] : join(ici, '..', 'espace');
if (!existsSync(join(sortie, 'assets'))) throw new Error(`Dossier de sortie sans assets/ : ${sortie}`);

const ordre = readFileSync(join(ici, 'src', 'ordre.txt'), 'utf8').split('\n').map((l) => l.trim()).filter(Boolean);
const calendrierType = lireCalendrierType(join(ici, '..'));
const injecter = (f, t) => {
  if (f !== 'regles/tempsforts.js') return t;
  const n = t.split(`${PLACEHOLDER} null`).length - 1;
  if (n !== 1) throw new Error(`regles/tempsforts.js : point d'injection « ${PLACEHOLDER} null » attendu une fois, trouvé ${n} fois`);
  return t.replace(`${PLACEHOLDER} null`, expressionInjectee(calendrierType));
};
if (!ordre.includes('regles/tempsforts.js')) throw new Error('regles/tempsforts.js absent de src/ordre.txt : calendrier type non injecté');
// la vue « corriger sur l'image » est la même que sur la page de relecture par lien : un seul fichier, dans espace/relecture/
const relecture = (f) => readFileSync(join(ici, '..', 'espace', 'relecture', f), 'utf8');
const code = [relecture('reperes.js'), ...ordre.map((f) => injecter(f, readFileSync(join(ici, 'src', f), 'utf8')))].join('\n');
const enFeuille = async (...f) => {
  const r = await transform(f.map((x) => (x.startsWith('relecture/') ? relecture(x.slice(10)) : readFileSync(join(ici, 'styles', x), 'utf8'))).join('\n'), { loader: 'css', minify: true, legalComments: 'none', charset: 'utf8' });
  for (const w of r.warnings) console.warn(w.text);
  return r.code;
};
const empreinte = (t) => createHash('sha256').update(t).digest('base64url').slice(0, 8);
// deux feuilles : espace.css pour l'équipe Fill, client.css pour les structures (main.js charge la bonne selon le rôle)
const cssEquipe = await enFeuille('espace.css', 'relecture/reperes.css'), nomCss = `index-${empreinte(cssEquipe)}.css`;
const cssClient = await enFeuille('client.css'), nomCssClient = `client-${empreinte(cssClient)}.css`;
const js = await transform(code.replace('__CSS_EQUIPE__', nomCss).replace('__CSS_CLIENT__', nomCssClient), { loader: 'js', format: 'esm', target: 'es2022', minify: true, legalComments: 'none', charset: 'utf8' });
for (const w of js.warnings) console.warn(w.text);
const nomJs = `index-${empreinte(js.code)}.js`;

const assets = join(sortie, 'assets'), entrer = join(sortie, 'entrer');
for (const [d, m] of [[assets, /^index-.*\.(js|css)$/], [entrer, /^(entrer|client)-.*\.(js|css)$/]]) for (const f of readdirSync(d)) if (m.test(f)) rmSync(join(d, f));
writeFileSync(join(assets, nomJs), js.code);
writeFileSync(join(assets, nomCss), cssEquipe);
writeFileSync(join(entrer, nomCssClient), cssClient);
writeFileSync(join(sortie, 'index.html'), readFileSync(join(ici, 'index.html'), 'utf8').replace('%JS%', nomJs));
// pages d'accès (espace/entrer/) : même client Supabase et même offre, leur propre style
const ACCES = ['amorce.js', 'regles/calendrier.js', 'regles/dates.js', 'regles/offre.js', 'vendor/supabase-js.js', 'donnees/supabase.js', 'acces/acces.js'];
const jsAcces = (await build({ stdin: { contents: `try { sessionStorage.removeItem('fill-demo'); } catch {}\n` + ACCES.map((f) => readFileSync(join(ici, 'src', f), 'utf8')).join('\n'), loader: 'js' },
  bundle: true, write: false, format: 'esm', target: 'es2022', minify: true, legalComments: 'none', charset: 'utf8' })).outputFiles[0].text;
const cssAcces = await enFeuille('client.css', 'acces.css');
const nomJsA = `entrer-${empreinte(jsAcces)}.js`, nomCssA = `entrer-${empreinte(cssAcces)}.css`;
writeFileSync(join(entrer, nomJsA), jsAcces);
writeFileSync(join(entrer, nomCssA), cssAcces);
writeFileSync(join(entrer, 'index.html'), readFileSync(join(ici, 'entrer.html'), 'utf8').replace('%JS%', nomJsA).replace('%CSS%', nomCssA));
// l'écran admin-virements reprend la feuille de l'Espace : son lien suit la nouvelle empreinte
const admin = join(sortie, 'admin-virements.html');
writeFileSync(admin, readFileSync(admin, 'utf8').replace(/\.\/assets\/index-[^"]+\.css/, `./assets/${nomCss}`));
const nbTempsForts = Object.values(calendrierType.mois).reduce((n, t) => n + Object.values(t).flat().length, 0);
console.log(`${ordre.length} fichiers, calendrier type de assets/t.js (${nbTempsForts} temps forts, ${Object.keys(calendrierType.packs).length} ensembles), ${nomJs} (${js.code.length} octets), ${nomCss} (${cssEquipe.length} octets) dans ${sortie}`);
