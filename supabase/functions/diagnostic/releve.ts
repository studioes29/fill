// Relevé d'un site : quelles pages lire, dans quel ordre, et ce qu'elles prouvent. `charger` est fourni par l'appelant.
import { cartes, dateCarte, datePublication, dernierNumero, evenement, flux, lettre, liens, net, numeros, periode, plat, propre, resume, rubriques, schema, titrePage, type Fiche, type Numero, type Page } from "./lecture.ts";

export type Releve = {
  lues: { url: string; quoi: string }[];
  actu: { page?: string; derniere?: { titre: string; date: string; lien: string; resume?: string }; suite?: { titre: string; date: string; lien: string }[]; vue: boolean };
  agenda: { page?: string; prochains: Fiche[]; enCours: Fiche[]; passe?: { titre: string; date: string }; vue: boolean };
  bulletin: { page?: string; numero?: Numero; vue: boolean };
  lettre: { formulaire?: string; mention?: string; vue: boolean };
};
type Charger = (u: string, xml?: boolean) => Promise<Page | null>;
const cle = (u: string) => u.replace(/^https?:\/\/(www\.)?/, "").replace(/\/$/, "");

export async function relever(accueil: Page, charger: Charger, auj: string, publique: boolean): Promise<Releve> {
  const L = liens(accueil), lues: Releve["lues"] = [{ url: accueil.url, quoi: "Accueil" }], cache = new Map<string, Promise<Page | null>>();
  const va = (u: string, quoi?: string) => { const k = cle(u); if (!cache.has(k)) cache.set(k, charger(u).then((p) => { if (p && quoi) lues.push({ url: p.url, quoi }); return p; })); return cache.get(k)!; };
  const uA = rubriques(accueil, L, "actu")[0], uG = rubriques(accueil, L, "agenda")[0], uB = publique ? rubriques(accueil, L, "bulletin", 2) : [], uL = rubriques(accueil, L, "lettre")[0];
  const [pA, pG, pL, pF, ...pB] = await Promise.all([
    uA ? va(uA, "Actualités") : null, uG ? va(uG, "Agenda") : null, uL ? va(uL, "Lettre d’information") : null,
    /wp-content|\/feed\//i.test(accueil.html) ? charger(new URL("/feed/", accueil.url).href, true) : null,
    ...uB.map((u) => va(u, "Publications")),
  ]);

  /* actualités : date écrite dans la carte, dans le flux, ou dans l'article lui-même */
  type A = { titre: string; date: string; lien: string };
  const arts: A[] = [], sansDate: { titre: string; lien: string }[] = [], vus = new Set<string>();
  const ajoute = (t: string, d: string, l: string) => { if (t.length > 5 && d <= auj && !vus.has(cle(l))) { vus.add(cle(l)); arts.push({ titre: propre(t), date: d, lien: l }); } };
  const cA = [...(pA ? cartes(pA, liens(pA), "actu", uA, L) : []), ...cartes(accueil, L, "actu", uA)].filter((c) => c.titre.length > 5);
  for (const c of cA.slice(0, 40)) {
    const d = dateCarte(c, auj, "passe");
    if (d?.an && d.debut === d.fin && d.debut <= auj) ajoute(c.titre, d.debut, c.url); else if (!sansDate.some((x) => cle(x.lien) === cle(c.url))) sansDate.push({ titre: c.titre, lien: c.url });
  }
  if (pF) for (const i of flux(pF.html, auj)) ajoute(i.titre, i.date, i.lien);
  // les articles du haut de la liste sont ouverts : leur date de publication confirme ou complète celle de la carte
  const ouvrir = [...new Map([...arts.sort((a, b) => b.date.localeCompare(a.date)).slice(0, 1), ...(arts.length < 2 ? sansDate.slice(0, 4) : [])].map((x) => [cle(x.lien), x])).values()];
  const ouverts = await Promise.all(ouvrir.map(async (x) => ({ x, p: await va(x.lien) })));
  for (const { x, p } of ouverts) if (p) {
    const d = datePublication(p.html, auj), a = arts.find((y) => cle(y.lien) === cle(x.lien)), t = titrePage(p.html);
    if (a) { if (t.length > 5) a.titre = propre(t); } else if (d) ajoute(t || x.titre, d, x.lien);
  }
  arts.sort((a, b) => b.date.localeCompare(a.date));
  const der = arts[0], pDer = der ? ouverts.find((o) => cle(o.x.lien) === cle(der.lien))?.p : null;

  /* agenda : le titre et la date viennent de la page de l'événement */
  const cG0 = [...cartes(accueil, L, "agenda", uG), ...(pG ? cartes(pG, liens(pG), "agenda", uG, L) : [])], dejaG = new Set<string>();
  const cG = cG0.filter((c) => { const k = cle(c.url); if (dejaG.has(k)) return false; dejaG.add(k); return true; }).map((c) => ({ c, d: dateCarte(c, auj, "avenir") }));
  const avec = cG.filter((x) => x.d && x.d.fin >= auj).sort((a, b) => (a.d!.debut < auj ? 1 : 0) - (b.d!.debut < auj ? 1 : 0) || a.d!.debut.localeCompare(b.d!.debut)).slice(0, 5);
  const sans = cG.filter((x) => !x.d).slice(0, avec.length >= 3 ? 0 : 4);
  const fiches = (await Promise.all([...avec, ...sans].map(async ({ c, d }) => { const p = await va(c.url); return (p && evenement(p, auj, c)) || (!p && d && d.an && c.titre.length > 5 ? { titre: propre(c.titre), lien: c.url, debut: d.debut, fin: d.fin } : null); }))).filter(Boolean) as Fiche[];
  if (pG) for (const s of schema(pG.html)) if (s.titre && !fiches.some((f) => plat(f.titre) === plat(s.titre!))) fiches.push({ titre: s.titre, lien: pG.url, debut: s.debut, fin: s.fin, heure: s.heure, lieu: s.lieu });
  // un même rendez-vous annoncé deux fois n'est compté qu'une
  const mots = (t: string) => new Set(plat(t).split(/\W+/).filter((x) => x.length > 4)), un: Fiche[] = [];
  for (const f of fiches) { const a = mots(f.titre); if (!un.some((g) => { if (g.debut !== f.debut) return plat(g.titre) === plat(f.titre) && g.lien === f.lien; const b = mots(g.titre), n = [...a].filter((x) => b.has(x)).length; return plat(g.titre) === plat(f.titre) || n >= Math.max(2, Math.min(a.size, b.size) * .7); })) un.push(f); }
  const tri = un.sort((a, b) => a.debut!.localeCompare(b.debut!));
  const prochains = tri.filter((f) => f.debut! >= auj).slice(0, 6), enCours = tri.filter((f) => f.debut! < auj && (f.fin ?? f.debut!) >= auj).slice(0, 3);
  const pas = cG.filter((x) => x.d && x.d.an && x.d.fin < auj).sort((a, b) => b.d!.fin.localeCompare(a.d!.fin))[0];

  /* bulletin : la page des publications, puis la page du numéro si besoin */
  const ps = pB.filter(Boolean) as Page[], ns = [accueil, ...ps].flatMap((p) => numeros(p, p === accueil ? L : liens(p), p !== accueil && /(mag|bulletin)/i.test(p.url)));
  const num = dernierNumero(ns) ?? undefined;
  if (num && !num.pub && !(num.an && num.mois) && !/\.pdf/i.test(num.lien)) {
    const p = await va(num.lien);
    if (p) { const pdf = p.html.match(/\/uploads\/(20\d{2})\/(\d{2})\/[^"']+\.pdf/i), d = datePublication(p.html, auj); if (d) num.pub = d; else if (pdf) num.pub = `${pdf[1]}-${pdf[2]}-01`; }
  }

  const pages = [accueil, pA, pG, pL, ...ps].filter(Boolean) as Page[], le = lettre(pL ? [pL, ...pages] : pages);
  if (pL && !le.formulaire && /type=["']?email|e-?mail|courriel/i.test(pL.html)) le.formulaire = pL.url;
  return {
    lues,
    actu: { page: pA?.url, vue: cA.length > 0 || arts.length > 0, derniere: der ? { ...der, resume: (pDer && resume(pDer.html, der.titre)) || undefined } : undefined, suite: arts.slice(1, 6) },
    agenda: { page: pG?.url, vue: Boolean(pG) || cG.length > 0, prochains, enCours, passe: pas ? { titre: pas.c.titre, date: pas.d!.fin } : undefined },
    bulletin: { page: ps[0]?.url, vue: ps.length > 0, numero: num },
    lettre: { formulaire: le.formulaire, mention: le.mention ?? (uL || undefined), vue: Boolean(pL) },
  };
}
void net; void periode;
