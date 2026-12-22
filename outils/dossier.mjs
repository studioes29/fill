// Dossier de présentation de Fill (/dossier/) : une seule source pour la page en ligne et les PDF.
//
//   node outils/dossier.mjs           écrit dossier/index.html (prix et règles lus dans assets/offre.js)
//   node outils/dossier.mjs --pdf     écrit aussi les deux PDF, avec Chrome (Playwright) :
//       assets/pj/fill-dossier-de-presentation.pdf   A4 paysage, captures allégées : site, prospection, Hors-champ
//       assets/pj/fill-dossier-imprimeur.pdf         même contenu, fonds perdus de 3 mm et traits de coupe (317 × 230 mm)
//
// Les captures viennent de outils/dossier-captures.mjs (Espace en démonstration, données fictives).
// Après une modification de l'offre ou d'un écran : captures, puis ce script avec --pdf.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { createRequire } from 'node:module';

const RACINE = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const FILL = JSON.parse(fs.readFileSync(path.join(RACINE, 'assets', 'offre.js'), 'utf8').replace(/^\s*window\.FILL\s*=\s*/, '').replace(/;\s*$/, ''));
const O = FILL.offre, S = FILL.site;
const F = Object.fromEntries(O.formules.map((f) => [f.id, f]));
const R = O.relais;
const eur = (n) => `${String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' ')} €`;

// logo : « fi », « ll » d'un seul fil (assets/fill.svg)
const FI = '<path d="M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z"/><rect x="18" y="330" width="282" height="104" rx="8"/><rect x="360" y="330" width="124" height="370" rx="8"/><circle cx="422" cy="178" r="72"/>';
const L1 = 'M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600';
const L2 = 'M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575';
const logo = (mono) => `<svg viewBox="0 0 1376 720" role="img" aria-label="Fill"><g fill="#1A1A1A">${FI}</g><g fill="none" stroke-width="96" stroke-linecap="round" stroke-linejoin="round"><path stroke="${mono ? '#1A1A1A' : '#B8A4FF'}" d="${L1}"/><path stroke="${mono ? '#1A1A1A' : '#FF8A6B'}" d="${L2}"/></g></svg>`;

// typographie française, appliquée au texte seulement (jamais aux balises)
const typo = (html) => html.split(/(<[^>]+>)/).map((m) => m.startsWith('<') ? m : m
  .replace(/'/g, '’')
  .replace(/ ([:;?!»])/g, ' $1').replace(/« /g, '« ')
  .replace(/(\d) (\d{3})(?!\d)/g, '$1 $2')
  .replace(/(\d) (€|%|h\b|j\b|u\.|unités?\b|mois\b|jours?\b|semaines?\b|ans?\b|km\b|pages?\b|minutes\b|personnes\b|Mo\b)/g, '$1 $2')
  .replace(/\b(n°|art\.|p\.) /g, '$1 ')).join('');

// Le dossier tient en quinze pages : il sert à décider. Le mode d'emploi de l'espace n'y figure plus
// (la démonstration en ligne le remplace) ; l'ancienne version complète reste dans l'historique du dépôt.
const it = (s) => `<i>${s}</i>`;
const v = (n) => `../assets/img/v/${n}.webp`;
const li = (l) => `<div class="li">${l.map(([a, b]) => `<div><b>${a}</b><p>${b}</p></div>`).join('')}</div>`;
const pages = [];
const page = (id, ton, titre, corps, cls = '') => pages.push({ id, ton, titre, corps, cls });
const DESC = 'Fill en quinze pages : ce que le service produit, les formules et leurs prix, Relais pendant une absence, le démarrage et les conditions.';

page('couverture', 'noir', '', `<img class="plein" src="${v('co-h3b')}" alt="Affiche de la fête du port, exposée dans un abribus la nuit"><div class="cv"><div class="lgc">${logo(false).replace(/#1A1A1A/g, '#F8F5F2')}</div><h1>Votre communication ${it('sans perdre le fil')}</h1><p>Le service de communication externalisé des communes, des collectivités et des PME</p></div>`, 'couv');

page('situations', 'clair', `Qui publie ${it('quand personne n’a le temps ?')}`, li([
  ['Pas de service communication', 'Le secrétariat ou le dirigeant s’en charge, entre deux dossiers.'],
  ['Un service qui manque de temps', 'Le bulletin, une grosse période, un reportage : tout arrive en même temps.'],
  ['Un poste vide', 'Recrutement, congé, arrêt, été : le site et les réseaux s’arrêtent.'],
  ['Pas assez de volume pour embaucher', 'Il y a du travail chaque semaine, mais pas un temps plein.'],
]));

page('service', 'lav', `Vous demandez ${it('Fill s’occupe du reste')}`, `<div class="t3">${[['Vous transmettez', 'Une information, une date, une photo. Par mail ou dans votre espace.'], ['Fill réalise', 'Le texte, le visuel, la mise en page, à votre charte.'], ['Vous validez', 'Rien ne paraît sans votre accord. Fill publie ensuite sur vos comptes.']].map(([a, b]) => `<div><b>${a}</b><p>${b}</p></div>`).join('')}</div>`);

page('commune', 'clair', `Pour une commune ${it('un hiver de publications')}`, `<div class="im4">${[['k-mobiliser', 'Appel aux bénévoles'], ['k-prevenir', 'Prévention grand froid'], ['k-programmer', 'Programme des vacances'], ['k-raconter', 'Bulletin municipal']].map(([n, l]) => `<figure><img src="${v(n)}" alt="${l}, exemple"><figcaption>${l}</figcaption></figure>`).join('')}</div>`);
page('entreprise', 'noir', `Pour une entreprise ${it('la même exigence')}`, `<div class="im4">${[['f-annoncer', 'Annonce d’un produit'], ['f-recruter', 'Offre d’emploi'], ['f-inviter', 'Affiche d’un événement'], ['f-presenter', 'Carte']].map(([n, l]) => `<figure><img src="${v(n)}" alt="${l}, exemple"><figcaption>${l}</figcaption></figure>`).join('')}</div>`);

const U = Object.fromEntries(O.catalogue.map((p) => [p.id, p.u]));
page('unite', 'clair', `Une unité ${it('à quoi elle sert')}`, `<p class="ch">Vos besoins changent d’un mois à l’autre, le prix ne change pas. Chaque support vaut un nombre d’unités connu d’avance ; votre formule en donne un nombre par mois.</p><div class="un">${[['post', 'une publication'], ['actu', 'une actualité'], ['news', 'une lettre d’information'], ['affiche', 'une affiche']].map(([k, l]) => `<div><b>${U[k]}</b><span>${l}</span></div>`).join('')}</div><p class="nt">Ce qui n’est pas utilisé est reporté une fois, sur le mois suivant. Au-delà du forfait, ${eur(O.unite_sup)} l’unité, seulement après votre accord écrit.</p>`);

const mt = { essentiel: '9 publications, 3 actualités et 1 lettre d’information', regulier: '14 publications, 8 actualités ou événements, 2 lettres d’information, 1 affiche et 3 déclinaisons', soutenu: '20 publications, 16 actualités ou événements, 2 lettres d’information, 2 affiches, 1 reportage photo et 6 pages de bulletin' };
page('formules', 'clair', `Trois abonnements ${it('un prix fixe')}`, `<div class="fo3">${O.formules.map((f) => `<div><h3>${f.nom}</h3><p class="px">${eur(f.prix)}<small>par mois</small></p><p><b>${f.unites} unités</b></p><p>Par exemple ${mt[f.id]}.</p></div>`).join('')}</div><p class="nt">Les mêmes prix pour une commune et pour une entreprise. TVA non applicable, art. 293 B du CGI.</p>`);

page('comparer', 'clair', `Les formules ${it('côte à côte')}`, `<table><tr><th></th><th>Essentiel</th><th>Régulier</th><th>Soutenu</th><th>Relais</th></tr>
<tr><td>Prix par mois</td><td>${eur(F.essentiel.prix)}</td><td>${eur(F.regulier.prix)}</td><td>${eur(F.soutenu.prix)}</td><td>${eur(R.prix_mois)}</td></tr>
<tr><td>Unités par mois</td><td>${F.essentiel.unites}</td><td>${F.regulier.unites}</td><td>${F.soutenu.unites}</td><td>${R.unites_mois}</td></tr>
<tr><td>Demandes courantes</td><td>${F.essentiel.delai}</td><td>${F.regulier.delai}</td><td>${F.soutenu.delai}</td><td>1 jour ouvré</td></tr>
<tr><td>Créations</td><td>${F.essentiel.creation_j} jours ouvrés</td><td>${F.regulier.creation_j} jours ouvrés</td><td>${F.soutenu.creation_j} jours ouvrés</td><td>${R.creation_j} jours ouvrés</td></tr>
<tr><td>Urgences</td><td>+${O.urgence_unites} unité</td><td>+${O.urgence_unites} unité</td><td>${F.soutenu.urgences_incluses} incluses par mois</td><td>sans majoration</td></tr>
<tr><td>Reportage photo</td><td>non</td><td>oui</td><td>oui</td><td>oui</td></tr>
<tr><td>Point de suivi</td><td>chaque trimestre</td><td>chaque mois</td><td>tous les 15 jours</td><td>chaque semaine</td></tr>
<tr><td>Engagement</td><td colspan="3">1er mois libre, puis ${O.engagement_mois} mois</td><td>durée de l’absence</td></tr></table>
<p class="nt">Toute demande est confirmée sous 24 h ouvrées, avec son coût et sa date. Deux allers-retours de corrections par support.</p>`);

page('relais', 'noir', `Le poste est vide ${it('la communication continue')}`, `<div class="dx"><div><p class="px">${eur(R.prix_semaine)}<small>par semaine, dès ${R.semaines_min} semaines</small></p><p class="px">${eur(R.prix_mois)}<small>par mois</small></p></div>${li([['Avant', 'Relais se prépare à l’avance : devis prêt, sans date, sans rien payer.'], ['Le jour venu', 'Opérationnel sous 24 h après votre accord écrit.'], ['Pendant', 'Les demandes courantes en 1 jour ouvré, un point chaque semaine.'], ['Au retour', 'Accès, fichiers, calendrier et demandes en cours : tout est remis.']])}</div>`);

page('demande', 'clair', `Une demande ${it('de l’envoi à la parution')}`, `<div class="dx cap">${li([['Vous écrivez', 'À fill@studioes.fr, ou dans votre espace.'], ['Fill confirme', 'Le coût en unités et la date, sous 24 h ouvrées.'], ['Vous relisez', 'Sur un lien reçu par mail, sans mot de passe.'], ['C’est publié', 'Ou livré en fichiers prêts à imprimer.']])}<figure><img src="captures/nouvelle-supports.jpg" alt="Espace client : choix des supports d’une demande, avec leur coût en unités"><figcaption>L’espace client. Démonstration libre sur fill.studioes.fr/espace</figcaption></figure></div>`);

page('demarrer', 'lav', `Démarrer ${it('sans rien installer')}`, `<div class="t3 q">${[['30 minutes', 'Un échange sur vos canaux et votre volume. Rien à préparer.'], ['48 h ouvrées', 'La proposition écrite : formule, contenu d’un mois, prix, dates.'], ['24 h', 'Après votre accord, le service est opérationnel.'], ['1er mois', 'Vous jugez sur pièces, et vous pouvez en rester là.']].map(([a, b]) => `<div><b>${a}</b><p>${b}</p></div>`).join('')}</div>`);

page('cadre', 'clair', `L’engagement ${it('et le règlement')}`, li([
  ['Durée', `Le premier mois est libre. Ensuite, ${O.engagement_mois} mois au total, puis de mois en mois avec un mois de préavis.`],
  ['Pour une collectivité', 'Bon de commande, puis facture mensuelle à terme échu sur Chorus Pro, payable à 30 jours.'],
  ['Règle d’achat', `Sous 60 000 € HT sur la durée du besoin, un marché de services peut être conclu sans mise en concurrence. Sur deux ans : ${eur(F.essentiel.prix * 24)}, ${eur(F.regulier.prix * 24)} ou ${eur(F.soutenu.prix * 24)} selon la formule. À confirmer avec votre service des marchés.`],
  ['Pour une entreprise', 'Chaque mois à l’avance, par virement permanent ou par carte. Aucun prélèvement.'],
]));

page('catalogue', 'clair', `Le catalogue ${it('en unités')}`, `<div class="cat">${O.categories.map((c) => `<div><h3>${c.nom}</h3>${O.catalogue.filter((p) => p.cat === c.id).map((p) => `<p><span>${p.nom}</span><b>${p.u}</b></p>`).join('')}</div>`).join('')}</div>`, 'dense');

page('questions', 'clair', `Avant de décider ${it('les questions qui reviennent')}`, li([
  ['Fill remplace-t-il un agent ?', 'Il remplace la production, pas la présence sur place ni les réunions.'],
  ['À qui sont les fichiers ?', 'À vous. Les fichiers sources sont remis et vos accès restent les vôtres.'],
  ['Faut-il écrire les textes ?', 'Non. Quelques lignes suffisent, Fill rédige et vous relisez.'],
  ['Et hors de Bretagne ?', 'Tout se fait à distance. Seuls les reportages photo dépendent du lieu : au-delà de 40 km, sur devis.'],
  ['Qui répond ?', 'Un seul interlocuteur, du premier échange à la dernière publication.'],
]));

page('contact', 'noir', `Parlons ${it('de votre mois')}`, `<div class="ct"><p><a href="https://cal.com/studioes/30min">cal.com/studioes/30min</a></p><p><a href="mailto:${S.email}">${S.email}</a></p><p><a href="tel:+33651222107">${S.telephone}</a></p><p><a href="${S.domaine}">fill.studioes.fr</a></p></div><p class="nt">Fill est un service de ${S.maison}, entrepreneur individuel (Ewen Soupault), SIRET ${S.siret}. TVA non applicable, art. 293 B du CGI. Les exemples sont conçus pour des structures fictives.</p>`);

const rendre = (p, i) => `<section class="page ${p.ton} ${p.cls}" id="${p.id}"><div class="corps">${p.titre ? `<h2>${p.titre}</h2>` : ''}<div class="co">${p.corps}</div>${p.id === 'couverture' ? '' : `<p class="pied"><span>Fill</span><span>${i + 1}</span></p>`}</div></section>`;

const html = `<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'self'; script-src 'none'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; font-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Dossier de présentation · Fill</title>
<meta name="description" content="${DESC}">
<link rel="canonical" href="${S.domaine}/dossier/">
<meta name="theme-color" content="#F8F5F2">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="Fill">
<meta property="og:url" content="${S.domaine}/dossier/">
<meta property="og:title" content="Dossier de présentation · Fill">
<meta property="og:description" content="${DESC}">
<meta property="og:image" content="${S.domaine}/assets/og.png">
<meta property="og:image:alt" content="Logo Fill et accroche « Votre communication, sans perdre le fil. »">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="preload" href="../assets/f/br.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../assets/f/it.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="dossier.css?v=8">
</head>
<body>
<a class="saut" href="#situations">Aller au contenu</a>
<header class="barre">
  <a class="lg" href="../" aria-label="Fill, retour à l’accueil">${logo(false)}</a>
  <span class="ti">Dossier de présentation</span>
  <a class="bt s2" href="../contact/">Prendre rendez-vous</a>
  <a class="bt pl" href="../assets/pj/fill-dossier-de-presentation.pdf" download>Télécharger le PDF</a>
</header>
<main class="doc">
${typo(pages.map(rendre).join('\n'))}
</main>
</body>
</html>
`;
fs.writeFileSync(path.join(RACINE, 'dossier', 'index.html'), html);
console.log(`dossier/index.html : ${pages.length} pages, ${(html.length / 1024).toFixed(0)} Ko`);
if (/[—–]/.test(html)) console.error('Attention : tiret long ou demi-cadratin dans le texte.');

// ---------------------------------------------------------------- PDF
if (process.argv.includes('--pdf')) {
  const require = createRequire(import.meta.url);
  const { chromium } = require('playwright');
  const { servir } = await import('./dossier-captures.mjs');
  const { s, base } = await servir();
  const nav = await chromium.launch({ executablePath: process.env.CHROME || undefined, args: ['--no-sandbox'] });
  const sortie = async (fichier, { imprimeur }) => {
    const p = await (await nav.newContext({ viewport: { width: 1400, height: 990 } })).newPage();
    await p.goto(`${base}/dossier/`);
    await p.evaluate((imp) => {
      document.documentElement.classList.add('pdf');
      if (imp) {
        document.documentElement.classList.add('imp');
        for (const pg of document.querySelectorAll('.page')) for (const c of ['hg', 'hd', 'bg', 'bd']) { const i = document.createElement('i'); i.className = `tc ${c}`; pg.appendChild(i); }
      }
      for (const im of document.querySelectorAll('img')) { im.loading = 'eager'; im.removeAttribute('srcset'); im.removeAttribute('sizes'); if (!imp) im.src = im.getAttribute('src').replace('captures/', 'captures/l/'); }
    }, imprimeur);
    await p.addStyleTag({ content: `@page{size:${imprimeur ? '317mm 230mm' : '297mm 210mm'};margin:0}` });
    await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map((i) => i.decode().catch(() => {}))); });
    // contrôle : aucun contenu ne dépasse de sa page
    const debords = await p.evaluate(() => [...document.querySelectorAll('.page')].flatMap((pg) => {
      const c = pg.querySelector('.corps'), pied = pg.querySelector('.pied'), r = c.getBoundingClientRect(), cs = getComputedStyle(c);
      const bas = pied ? pied.getBoundingClientRect().top : r.bottom - parseFloat(cs.paddingBottom), droite = r.right - parseFloat(cs.paddingRight);
      const pb = [];
      for (const e of c.querySelectorAll('*')) {
        if (e.closest('svg') || e.closest('.pied')) continue;
        const b = e.getBoundingClientRect();
        if (!b.width || !b.height) continue;
        if (b.bottom > bas + 1.5 || b.right > droite + 1.5) { pb.push(`${pg.id} : ${e.tagName.toLowerCase()}.${e.className || ''} dépasse (${Math.round(b.bottom - bas)} / ${Math.round(b.right - droite)})`); break; }
        const carte = e.closest('.c');
        if (carte && carte !== e && b.bottom > carte.getBoundingClientRect().bottom + 1) { pb.push(`${pg.id} : carte rognée (${Math.round(b.bottom - carte.getBoundingClientRect().bottom)})`); break; }
      }
      return pb;
    }));
    if (debords.length) console.error(`Contenu qui dépasse :\n  ${debords.join('\n  ')}`);
    const f = path.join(RACINE, 'assets', 'pj', fichier);
    await p.pdf({ path: f, printBackground: true, preferCSSPageSize: true, margin: { top: 0, right: 0, bottom: 0, left: 0 }, tagged: !imprimeur, outline: false });
    console.log(`${fichier} : ${(fs.statSync(f).size / 1048576).toFixed(2)} Mo`);
  };
  await sortie('fill-dossier-de-presentation.pdf', { imprimeur: false });
  await sortie('fill-dossier-imprimeur.pdf', { imprimeur: true });
  await nav.close(); s.close();
}
