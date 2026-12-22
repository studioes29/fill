// Couleurs de la charte lues dans les feuilles de style : on pèse les couleurs là où une charte s'exprime
// (variables principales, en-tête, menus, boutons, titres, pied), et on écarte tout ce qui vient d'un module extérieur.
const HORS = /(cookie|tarteaucitron|axeptio|didomi|gdpr|consent|swiper|slick|leaflet|mapbox|select2|flatpickr|datepicker|fc-|fullcalendar|wp-block|wp--preset|has-[a-z-]+-(color|background)|gradient|social|share|partage|facebook|twitter|instagram|linkedin|youtube|whatsapp|pinterest|tiktok|alert|error|erreur|success|warning|danger|valid|admin|toolbar|captcha|woocommerce|elementor-(editor|message)|gform|wpcf7|ui-(state|widget)|print|debug|highlight|code|mce)/i;
const FORT = /(^|[\s,>.#:])(header|nav|navbar|menu|btn|button|bouton|cta|footer|h1|h2|h3|titre|title|site-)/i;
const PERSO = /^--[\w-]*(primary|primaire|principal|main|brand|accent|secondary|secondaire|theme|couleur|color-?[12]\b|c1\b|c2\b)[\w-]*$/i;
const rvb = (h: string) => [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
const hex = (v: string): string[] => [
  ...[...v.matchAll(/#([0-9a-f]{6}|[0-9a-f]{3})(?![0-9a-f])/gi)].map((m) => (m[1].length === 3 ? [...m[1]].map((c) => c + c).join("") : m[1]).toLowerCase()),
  ...[...v.matchAll(/rgba?\(\s*(\d{1,3})[\s,]+(\d{1,3})[\s,]+(\d{1,3})(?:[\s,/]+([\d.]+))?/gi)].filter((m) => m[4] === undefined || +m[4] > .8).map((m) => [m[1], m[2], m[3]].map((x) => Math.min(255, +x).toString(16).padStart(2, "0")).join("")),
];
const franche = (h: string) => { const c = rvb(h), mx = Math.max(...c), mi = Math.min(...c), l = (mx + mi) / 510, s = mx === mi ? 0 : (mx - mi) / (mx + mi > 255 ? 510 - mx - mi : mx + mi); return s > .25 && l > .1 && l < .85; };
export function couleurs(css: string, html = ""): string[] {
  const n = new Map<string, number>(), aj = (h: string, p: number) => franche(h) && n.set(h, (n.get(h) ?? 0) + p);
  const th = html.match(/<meta[^>]+name=["'](?:theme-color|msapplication-TileColor)["'][^>]*content=["'](#[0-9a-f]{3,6})/i)?.[1]; if (th) hex(th).forEach((h) => aj(h, 14));
  // découpage simple : une seule passe, quelle que soit la taille de la feuille
  for (const bloc of css.slice(0, 1_200_000).split("}")) {
    const k = bloc.lastIndexOf("{"); if (k < 1 || bloc.length - k > 20000) continue;
    const m = ["", bloc.slice(Math.max(0, bloc.lastIndexOf("{", k - 1) + 1, k - 600), k).replace(/^[\s\S]*\*\//, ""), bloc.slice(k + 1)];
    if (!m[2].includes("#") && !m[2].includes("rgb")) continue;
    const sel = m[1].trim(); if (HORS.test(sel) || sel.startsWith("@font")) continue;
    const base = FORT.test(sel) ? 3 : 1;
    for (const d of m[2].split(";")) {
      const i = d.indexOf(":"); if (i < 1) continue;
      const p = d.slice(0, i).trim().toLowerCase(), v = d.slice(i + 1); if (v.length > 300 || /gradient|url\(/i.test(v)) continue;
      if (p.startsWith("--")) { if (HORS.test(p)) continue; if (PERSO.test(p)) hex(v).forEach((h) => aj(h, 10)); continue; }
      const w = /^background(-color)?$/.test(p) ? 2 : p === "color" ? 1.4 : /^(border|fill|stroke)/.test(p) ? .6 : 0;
      if (w) hex(v).forEach((h) => aj(h, w * base));
    }
  }
  const g: string[] = [];
  for (const [h, p] of [...n].sort((a, b) => b[1] - a[1])) {
    if (g.length && p < Math.max(4, (n.get(g[0]) ?? 0) * .08)) break;
    const c = rvb(h); if (g.some((x) => rvb(x).reduce((t, v, i) => t + Math.abs(v - c[i]), 0) < 80)) continue;
    g.push(h); if (g.length === 4) break;
  }
  return g.map((h) => "#" + h);
}
