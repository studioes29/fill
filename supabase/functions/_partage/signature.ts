// Carte de signature des mails de Studio ES et de Fill, faite uniquement d'images (outils/mail/images.py) :
// les messageries en mode sombre (Outlook, Gmail) assombrissent les fonds HTML mais jamais les images, ce qui
// coupait la carte en deux. Cinq morceaux, 500 x 150 en tout : « haut » (nom, métier, logo) puis la bande du bas,
// « tel », « site », « coin » (l'encoche) et « rdv ». Le téléphone, le site et le rendez-vous sont des liens.
export type Marque = "studio" | "fill";
export const MORCEAUX = ["haut", "tel", "site", "coin", "rdv"] as const;
export type Morceau = typeof MORCEAUX[number];

const LARGEURS: Record<Exclude<Morceau, "haut">, number> = { tel: 136, site: 134, coin: 24, rdv: 206 };
export const baseImages = (m: Marque) => m === "fill" ? "https://fill.studioes.fr/assets/mail/sig" : "https://studioes.fr/images/mail/sig";
export const urlImage = (m: Marque, p: Morceau) => `${baseImages(m)}-${p}.png`;
export const cidImage = (p: Morceau) => `signature-${p}@studioes.fr`;

// src : adresse de chaque image (URL publique ou « cid:… » quand les images sont jointes au message)
export const carteSignature = (marque: Marque, src: (p: Morceau) => string = (p) => urlImage(marque, p)) => {
  const fill = marque === "fill";
  const site = fill ? ["fill.studioes.fr", "https://fill.studioes.fr/"] : ["studioes.fr", "https://studioes.fr/"];
  const alt = fill ? "Ewen Soupault, Fill, service de communication externalisé" : "Ewen Soupault, Studio ES, photographie, saisons culturelles, sites et outils";
  const img = (p: Morceau, w: number, h: number, a: string) =>
    `<img src="${src(p)}" width="${w}" height="${h}" alt="${a}" style="display:block;width:${w}px;height:${h}px;border:0;outline:none;font:13px Arial,Helvetica,sans-serif;color:#141414">`;
  const td = 'style="padding:0;line-height:0;font-size:0;vertical-align:top"';
  const lien = (p: Exclude<Morceau, "haut">, href: string, a: string) => `<td ${td}><a href="${href}" style="text-decoration:none">${img(p, LARGEURS[p], 52, a)}</a></td>`;
  return `<table role="presentation" cellpadding="0" cellspacing="0" border="0" width="500" style="margin:26px 0 0;border-collapse:collapse;width:500px">
<tr><td colspan="4" ${td}>${img("haut", 500, 98, alt)}</td></tr>
<tr>${lien("tel", "tel:+33651222107", "06 51 22 21 07")}${lien("site", site[1], site[0])}<td ${td}>${img("coin", LARGEURS.coin, 52, "")}</td>${lien("rdv", "https://cal.com/studioes/30min", "Prendre rendez-vous")}</tr></table>`;
};
