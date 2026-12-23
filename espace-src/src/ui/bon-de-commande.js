// Composant bon-de-commande (Svelte 5 compilé : gabarits puis fonction du composant).
// Fichier de l'Espace Fill reconstitué depuis le bundle en ligne ; concaténé dans l'ordre de src/ordre.txt.

var t_ = new URL(`br-Cre6nC2_.woff2`, import.meta.url).href;
var n_ = new URL(`it-DX-nOvPD.woff2`, import.meta.url).href;
var r_ = new URL(`ur-i-BOChW9eM.woff2`, import.meta.url).href;
var LOGO_SVG = `<svg viewBox="0 0 1376 720" width="96" height="50" role="img" aria-label="Fill"><g fill="#1A1A1A"><path d="M100 700V262C100 158 168 90 274 90H300V214H282C246 214 224 236 224 274V700Z"/><rect x="18" y="330" width="282" height="104" rx="8"/><rect x="360" y="330" width="124" height="370" rx="8"/><circle cx="422" cy="178" r="72"/></g><g fill="none" stroke-width="96" stroke-linecap="round" stroke-linejoin="round"><path stroke="#B8A4FF" d="M560 655C590 540 672 260 732 144C762 74 854 59 860 120C866 234 800 400 660 570C630 620 640 668 710 664C750 662 763 640 788 600"/><path stroke="#FF8A6B" d="M788 600C818 540 900 260 960 144C990 74 1082 59 1088 120C1094 234 1028 400 888 570C858 620 868 668 938 664C1038 660 1088 615 1188 612C1258 610 1288 600 1318 575"/></g></svg>`;
var urlAbsolue = (e) => new URL(e, document.baseURI).href;
var EMETTEUR = {
    nom: `Studio ES (Fill)`,
    responsable: `Ewen Soupault, entrepreneur individuel`,
    siret: `834 922 486 00016`,
    tva: `TVA non applicable, article 293 B du CGI`,
    email: `contact@studioes.fr`,
    telephone: `06 51 22 21 07`,
    site: `fill.studioes.fr`,
  };
var dateLongue = (e) =>
    new Date(e + `T12:00:00`).toLocaleDateString(`fr-FR`, {
      day: `numeric`,
      month: `long`,
      year: `numeric`,
    }).replace(/^1 /, `1er `);
var echapperHtml = (e) =>
    e.replace(
      /[&<>"]/g,
      (e) =>
        ({
          "&": `&amp;`,
          "<": `&lt;`,
          ">": `&gt;`,
          '"': `&quot;`,
        })[e],
    );
var codeCourt = (e) =>
    e
      .replace(/[^a-z0-9]/gi, ``)
      .slice(0, 6)
      .toUpperCase();
var bonOuverture = (e, t) => {
    let n = formule(e.formule),
      r = lg(e.formule, e.engagementMois),
      i = [
        {
          libelle: `Abonnement Fill, formule ${n.nom}`,
          detail: `${n.unites} unités par mois, engagement de ${e.engagementMois} mois`,
          quantite: e.engagementMois,
          unitaire: n.prix,
        },
      ];
    return (
      n.mise_en_place > 0 &&
        i.push({
          libelle: `Mise en place`,
          detail: r.miseEnPlaceOfferte
            ? `offerte pour un engagement de ${OFFRE.engagementLong} mois`
            : `facturée avec le deuxième mois, si l’abonnement se poursuit`,
          quantite: 1,
          unitaire: r.miseEnPlace,
        }),
      {
        numero: `BC-${t.replace(/-/g, ``)}-${codeCourt(e.id)}`,
        date: t,
        reference: `ouverture:${e.id}`,
        objet: `Abonnement au service de communication externalisée Fill, formule ${n.nom}`,
        lignes: i,
        unites: n.unites,
        prix: n.prix,
        modalites: [
          `Premier mois sans engagement : la structure peut mettre fin à l’abonnement au terme de la première période, par simple courriel, sans autre somme due. À défaut, l’engagement de ${e.engagementMois} mois court depuis la première période, puis l’abonnement se poursuit de mois en mois, résiliable avec un mois de préavis.`,
          `Facturation mensuelle à terme échu, déposée sur Chorus Pro ; paiement à 30 jours par mandat administratif.`,
          `Les ${n.unites} unités de la première période sont créditées dans l’espace dès la validation de ce bon ; les suivantes chaque mois à la même date, le jour de cette validation fixant l’échéance.`,
          `Unités non utilisées reportées une fois sur la période suivante. Unité supplémentaire : ${euros(OFFRE.uniteSup)}, sur commande.`,
        ],
      }
    );
  };
var bonCommande = (e, t) => ({
    commande: !0,
    numero: `BC-${t.date.slice(0, 10).replace(/-/g, ``)}-${codeCourt(t.id)}`,
    date: t.date.slice(0, 10),
    reference: `commande:${t.id}`,
    objet: `Unités supplémentaires du service Fill (${t.unites} unités)`,
    lignes: [
      {
        libelle: `Unités supplémentaires`,
        detail: `créditées dans votre espace dès la réception de ce bon signé`,
        quantite: t.unites,
        unitaire: t.prixUnitaire,
      },
    ],
    modalites: [
      `Facturé avec la période en cours, déposé sur Chorus Pro ; paiement à 30 jours par mandat administratif.`,
    ],
  });
var totalBon = (e) => e.lignes.reduce((e, t) => e + t.quantite * t.unitaire, 0);
// « Commune de Lanvizec » se lit « Lanvizec » dans la phrase ; le nom complet figure dans le détail
var nomCourt = (e) => e.replace(/^(Commune|Ville|Mairie) (de |d’|d'|du )/i, ``);
var siretLisible = (e) => (e ?? ``).replace(/\D/g, ``).replace(/^(\d{3})(\d{3})(\d{3})(\d{5})$/, `$1 $2 $3 $4`);
/* Le gabarit commun au bon de commande, au devis, à la facture et au récapitulatif (charte de décembre 2026) :
   une feuille lavande porte la phrase qui dit tout, le détail suit sur les mêmes colonnes, un seul bloc sable en bas.
   phrase : lignes de morceaux, « *gras* » entre étoiles. rangees : [titre, texte (HTML), à droite (HTML)]. */
var CSS_DOCUMENT = () => `@font-face{font-family:"Bricolage Grotesque";font-weight:200 800;src:url(${urlAbsolue(t_)}) format("woff2")}
@font-face{font-family:"Inter Tight";font-weight:100 900;src:url(${urlAbsolue(n_)}) format("woff2")}
@font-face{font-family:"Urbanist";font-style:italic;font-weight:100 900;src:url(${urlAbsolue(r_)}) format("woff2")}
*{box-sizing:border-box;margin:0}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}body{background:#DAD5CC;font:400 13.3px/1.5 "Inter Tight",Arial,sans-serif;color:#1A1A1A}
.a4{width:210mm;min-height:297mm;margin:24px auto;background:#fff;display:grid;grid-template-rows:auto auto 1fr auto;padding-bottom:10mm;overflow:hidden}
.tp{background:#E9E1FF;border-radius:0 0 40px 40px;padding:13mm 15mm 38px}
.hd{display:grid;grid-template-columns:166px 1fr auto;gap:20px;align-items:start}.hd svg{height:36px;width:auto;display:block;margin-left:-1px}.hd p{line-height:1.4}.hd p:last-child{text-align:right}
.hd b,.dt h2,.dt .to{font:800 17px/1.2 "Bricolage Grotesque",Arial,sans-serif;letter-spacing:-.03em}.hd b{display:block}
.tl{font-size:calc(var(--t)*1px)}.ph{font:italic 320 1em/.98 Urbanist,Arial,sans-serif;letter-spacing:-.055em;margin:.72em 0 0 -.035em}.ph span{display:block;white-space:nowrap;width:max-content}.ph b{font:800 1.025em/.98 "Bricolage Grotesque",Arial,sans-serif;letter-spacing:-.06em;word-spacing:.045em}
.dt{padding:30px 15mm 20px;display:grid;gap:18px;align-content:start}.dt section{display:grid;grid-template-columns:166px 1fr auto;gap:0 20px}.dt p b{font-weight:650}.dt .m{text-align:right;white-space:nowrap}
.co{display:block;columns:2;column-gap:22px;font-size:11.5px;line-height:1.46}.co span{display:block;margin-bottom:6px}.dt section:has(.co){grid-template-columns:166px 1fr}
.dn .tp{padding-bottom:30px}.dn .ph{margin-top:.62em}.dn .dt{gap:14px;padding:24px 15mm 16px}.dn .ch div{min-height:54px;padding-top:8px}.dn .sg{padding:20px 24px 22px}.dn .sg h2{margin-bottom:12px}
.co span{break-inside:avoid}.bas{padding:0 15mm;align-self:end}.sg{background:#F1EDE8;border-radius:30px;padding:24px 26px 26px}.sg h2{font:800 30px/1.1 "Bricolage Grotesque",Arial,sans-serif;letter-spacing:-.05em;margin-bottom:16px}.sg h2 i{font:italic 330 27px/1 Urbanist,Arial,sans-serif;letter-spacing:-.04em;margin-left:7px}
.ch{display:grid;grid-template-columns:1fr 1fr 1.18fr;gap:10px}.ch div{background:#fff;border-radius:16px;padding:10px 14px;min-height:62px;font-weight:600;line-height:1.3}.ch div span{display:block;font-weight:400;font-size:15px;margin-top:3px}.ch .g{grid-row:1/4;grid-column:3}.ch .d{grid-column:1/3}.ch .t{grid-column:1/4}
.pi{margin-top:14px;padding:0 15mm;font-size:11.5px;line-height:1.5;display:flex;justify-content:space-between;gap:30px;color:#555}.pi p:last-child{text-align:right;white-space:nowrap}
.imp{position:sticky;top:0;z-index:5;display:flex;justify-content:center;padding:12px;background:#1A1A1A}.imp button{font:800 17px "Bricolage Grotesque",Arial,sans-serif;letter-spacing:-.03em;padding:14px 22px;border-radius:18px;border:0;background:#F8F5F2;color:#1A1A1A;cursor:pointer}
@page{size:A4;margin:0}@media print{body{background:#fff}.imp{display:none}.a4{margin:0;height:297mm}}
@media screen and (max-width:820px){.a4{width:auto;min-height:0;margin:0;padding-bottom:26px}.a4{grid-template-columns:minmax(0,1fr)}.a4 .tp,.a4 .dt,.a4 .bas,.a4 .pi{padding-left:20px;padding-right:20px}.a4 .tp{padding-top:24px}.sg h2 i{display:block;margin:2px 0 0}.hd{grid-template-columns:1fr auto;gap:22px 20px}.hd svg{grid-column:1/3}.dt section{grid-template-columns:1fr;gap:4px}.dt .m{text-align:left}.tl{font-size:calc(var(--t)*(100vw - 40px)/684)}.ch{grid-template-columns:1fr}.co{columns:1;font-size:14px}.dt section:has(.co){grid-template-columns:1fr}.ch div,.ch .g,.ch .d,.ch .t{grid-column:1;grid-row:auto}.ch .g{min-height:130px}.pi{display:block}.pi p:last-child{text-align:left;margin-top:10px;white-space:normal}}`;
// taille de la phrase : la plus longue ligne tient dans la largeur, sans dépasser 80 px (largeurs moyennes des deux polices)
var taillePhrase = (e, t) =>
    Math.floor(Math.min((t ? [62, 62, 62, 62, 50, 42] : [80, 80, 80, 80, 62, 50])[e.length] ?? 38, ...e.map((e) => 672 / e.split(`*`).reduce((e, t, n) => e + t.length * (n % 2 ? 0.44 : 0.39) + (t.match(/[mwMW€]/g)?.length ?? 0) * 0.32, 0))));
// un nom long se coupe au plus près de son milieu
var nomEnLignes = (e) => {
    if (e.length < 24) return [`*${e}*`];
    let t = [...e.matchAll(/ (?=(?:du|de|des|d’|d'|la|le|les|et|en|sur)\b)|(?<=\s\S{4,}) /gi)].map((e) => e.index).sort((t, n) => Math.abs(t - e.length / 2) - Math.abs(n - e.length / 2))[0];
    return t ? [`*${e.slice(0, t)}*`, `*${e.slice(t + 1)}*`] : [`*${e}*`];
  };
var lignePhrase = (e) => `<span>${e.replace(/\u202f/g, `\u00a0`).split(`*`).map((e, t) => (t % 2 ? `<b>${echapperHtml(e)}</b>` : echapperHtml(e))).join(``)}</span>`;
var htmlDocument = (e) => `<!doctype html><html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${e.type} ${e.numero}, ${echapperHtml(e.nom)}</title><style>${CSS_DOCUMENT()}</style></head><body>
<div class="imp"><button type="button">Imprimer ou enregistrer en PDF</button></div>
<div class="a4${e.dense ? ` dn` : ``}"><div class="tp"><header class="hd">${LOGO_SVG}<p><b>${e.type}</b>${e.numero}</p><p><b>${dateLongue(e.date).replace(/ \d{4}$/, ``)}</b>${e.date.slice(0, 4)}</p></header>
<div class="tl" style="--t:${taillePhrase(e.phrase, e.dense)}"><h1 class="ph">${e.phrase.map(lignePhrase).join(``)}</h1></div></div>
<div class="dt">${e.rangees.map(([e, t, n]) => `<section><h2>${e}</h2><p>${t}</p>${n ? `<p class="m">${n}</p>` : ``}</section>`).join(``)}</div>
<div class="bas">${e.bas ?? ``}</div>
<footer class="pi"><p>${e.pied}</p><p>${EMETTEUR.tva}<br>${EMETTEUR.site}</p></footer></div></body></html>`;
var rangeeClient = (e, t) => [
    `Client`,
    `<b>${echapperHtml(e.nom)}</b>${e.siret ? `<br>SIRET ${siretLisible(e.siret)}` : ``}`,
    t ? `${echapperHtml(t.nom)}<br>${echapperHtml(t.email)}` : ``,
  ];
var rangeeFournisseur = (e) => [
    `Fournisseur`,
    `<b>Fill, par Studio ES</b> (Ewen Soupault, EI)${e?.adresse ? `<br>${echapperHtml(e.adresse)}` : ``}<br>SIRET ${EMETTEUR.siret}`,
    `${EMETTEUR.telephone}<br>${EMETTEUR.email}`,
  ];
var lignesDocument = (e, t) =>
    e.map((e, n) => [
      n ? `` : t,
      `<b>${echapperHtml(e.libelle)}</b>${e.detail ? `<br>${echapperHtml(maj1Doc(e.detail))}` : ``}`,
      `<b class="to">${euros(e.quantite * e.unitaire)}</b>${e.quantite > 1 ? `<br>${e.quantite} × ${euros(e.unitaire)}` : ``}`,
    ]);
var blocConditions = (e) => (e.length > 2 ? `<span class="co">${e.map((e) => `<span>${echapperHtml(e)}</span>`).join(``)}</span>` : e.map(echapperHtml).join(`<br>`));
var maj1Doc = (e) => e.replace(/^./, (e) => e.toUpperCase());
var blocSignature = (e) =>
    `<section class="sg"><h2>Bon pour accord <i>à compléter et à signer</i></h2><div class="ch"><div>Nom et fonction</div><div>Date</div><div class="d">N° d’engagement</div><div class="d">Code service Chorus Pro${e.codeService ? `<span>${echapperHtml(e.codeService)}</span>` : ``}</div><div class="g">Signature et cachet</div></div></section>`;
var phraseOffre = (e, t) => {
    let n = totalBon(e),
      r = !e.commande;
    return r ? [`*${e.unites} unités* par mois`, `pour *${euros(e.prix)}*`] : [`*${t ?? e.lignes[0].quantite} unité${e.lignes[0].quantite > 1 ? `s` : ``}*`, `pour *${euros(n)}*`];
  };
var htmlBon = (e, t, n) => {
    let r = nomCourt(t.nom),
      i = phraseOffre(e);
    return htmlDocument({
      dense: e.modalites.length > 2,
      type: `Bon de commande`,
      numero: e.numero,
      date: e.date,
      nom: t.nom,
      phrase: [...(r.length > 13 ? [...nomEnLignes(r), `commande`] : [`*${r}* commande`]), e.commande ? `${i[0]} à Fill` : i[0], i[1]],
      rangees: [...lignesDocument(e.lignes, `Commande`), rangeeClient(t, n), rangeeFournisseur(), [e.modalites.length > 1 ? `Conditions` : `Règlement`, blocConditions(e.modalites)]],
      bas: blocSignature(t),
      pied: `À renvoyer signé depuis votre espace, rubrique Unités, ou par mail à ${EMETTEUR.email}.<br>Le numéro d’engagement suffit si vous n’envoyez pas le bon. `,
    });
  };
// le devis reprend la commande préparée : même contenu, sans engagement, valable un mois
var htmlDevis = (e, t, n) => {
    let a = (e) => e.replace(/de ce bon( signé)?/g, `du devis signé`);
    e = { ...e, lignes: e.lignes.map((e) => ({ ...e, detail: e.detail && a(e.detail) })), modalites: e.modalites.map(a) };
    let r = nomCourt(t.nom),
      i = phraseOffre(e);
    return htmlDocument({
      dense: e.modalites.length > 1,
      type: `Devis`,
      numero: e.numero.replace(/^BC/, `DE`),
      date: e.date,
      nom: t.nom,
      phrase: [...(r.length > 9 ? [`*Fill* propose à`, ...nomEnLignes(r)] : [`*Fill* propose à *${r}*`]), i[0], i[1]],
      rangees: [...lignesDocument(e.lignes, `Proposition`), rangeeClient(t, n), rangeeFournisseur(), [`Conditions`, blocConditions([...e.modalites, `Devis valable jusqu’au ${dateLongue(ajouterJours(e.date, 30))}.`])]],
      bas: blocSignature(t),
      pied: `Pour accepter : renvoyez ce devis signé ou votre propre bon de commande à ${EMETTEUR.email}.`,
    });
  };
// facture d'une collectivité, ou récapitulatif d'une entreprise (sa facture est émise séparément).
// c : coordonnées de règlement { titulaire, adresse, iban, bic }, gardées dans la base, jamais dans le code
var htmlFacture = (e, t, n, c) => {
    let r = nomCourt(t.nom),
      i = t.type === `collectivite`,
      a = e.date.slice(0, 10),
      o = ajouterJours(a, 30),
      s = bornesPeriode(t.id, e.periode),
      l = e.lignes.map((e) => ({ libelle: e.libelle, detail: /^Abonnement/.test(e.libelle) ? `du ${jourMois(s.debut)} au ${jourMois(s.fin)} ${s.fin.slice(0, 4)}` : ``, quantite: e.quantite, unitaire: Math.round((e.total / (e.quantite || 1)) * 100) / 100 })),
      u = maj1Doc(libelleMois(e.periode)).replace(/ \d{4}$/, ``);
    return htmlDocument({
      dense: l.length > 1,
      type: i ? `Facture` : `Récapitulatif`,
      numero: e.id,
      date: a,
      nom: t.nom,
      phrase: i ? [...(r.length > 15 ? [...nomEnLignes(r), `règle *${euros(e.totalHT)}*`] : [`*${r}* règle`, `*${euros(e.totalHT)}* à Fill`]), `avant le *${jourMois(o)}*`] : [`*${u}* avec Fill`, `*${euros(e.totalHT)}* pour`, ...nomEnLignes(r)],
      rangees: [
        ...lignesDocument(l, i ? `Facturé` : `Période`),
        ...(l.length > 1 ? [[`Total`, i ? `À régler avant le ${dateLongue(o)}` : `Sur la période`, `<b class="to">${euros(e.totalHT)}</b>`]] : []),
        [`Client`, `<b>${echapperHtml(t.nom)}</b>${t.siret ? `<br>SIRET ${siretLisible(t.siret)}` : ``}`, [t.numeroEngagement && `Engagement ${echapperHtml(t.numeroEngagement)}`, t.codeService && `Code service ${echapperHtml(t.codeService)}`].filter(Boolean).join(`<br>`)],
        rangeeFournisseur(c),
        i
          ? [`Règlement`, `Par virement, à 30 jours. En cas de retard : intérêts moratoires du code de la commande publique et indemnité forfaitaire de 40 € pour frais de recouvrement.`, `Déposée sur<br>Chorus Pro`]
          : [`Règlement`, `Récapitulatif sans valeur de facture : votre facture vous est envoyée séparément, avec le RIB.`],
      ],
      bas: i && c?.iban ? `<section class="sg"><h2>Pour régler <i>par virement</i></h2><div class="ch"><div class="d">Titulaire<span>${echapperHtml(c.titulaire ?? ``)}</span></div><div>Référence à rappeler<span>${e.id}</span></div><div class="d">IBAN<span>${echapperHtml(ibanLisible(c.iban))}</span></div><div>BIC<span>${echapperHtml(c.bic ?? ``)}</span></div></div></section>` : ``,
      pied: `Une question sur cette facture : ${EMETTEUR.email}`.replace(`cette facture`, i ? `cette facture` : `ce récapitulatif`),
    });
  };
var ouvrirHtml = (e) => {
    let t = URL.createObjectURL(
        new Blob([e], {
          type: `text/html;charset=utf-8`,
        }),
      ),
      n = window.open(t, `_blank`);
    if (!n) {
      location.href = t;
      return;
    }
    let r = () => {
      let e = n.document.querySelector(`.imp button`);
      e && (e.onclick = () => n.print());
    };
    (n.addEventListener(`load`, r), setTimeout(r, 800), setTimeout(() => URL.revokeObjectURL(t), 6e4));
  };
