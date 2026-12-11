/* Ouverture de l'accueil : une pastille pendue à un fil balance devant le titre.
   À chaque passage la question change ; au dernier le titre se pose, le fil remonte, la description et les boutons arrivent.
   Jouée d'elle-même à la première visite seulement (html.pd-anim, posé dans l'en-tête de la page) ; un clic sur la pastille la rejoue.
   Le premier défilement l'interrompt et affiche tout. */
(() => {
const html = document.documentElement;
const $ = id => document.getElementById(id);
const hero = $('pd'), scene = $('pd-sc'), h1 = $('t-h'), A = $('pd-a'), B = $('pd-b'), rig = $('pd-rig');
if (!hero || !scene || !h1 || !A || !B || !rig) return;
const fil = rig.querySelector('i'), pas = $('pd-pas');
const RM = matchMedia('(prefers-reduced-motion: reduce)').matches, ANIM = html.classList.contains('pd-anim') && !RM;
const vu = () => { try { localStorage.setItem('fil.pendule', '1'); } catch (e) {} };

const TITRE = h1.innerHTML;
const ligne = (a, b) => `<span class="l">${a}</span><span class="l l2">${b}</span>`;
const Q = {
  c: [['Qui publie', 'pendant les congés ?'], ['Le bulletin', 'sort quand ?'], ['Le site', 'est-il à jour ?'], ['L’affiche', 'est-elle prête ?']],
  e: [['Votre dernier post', 'date de quand ?'], ['La newsletter', 'part quand ?'], ['Qui met le site', 'à jour ?'], ['La plaquette', 'est-elle prête ?']],
};
let cible = html.dataset.cible === 'e' ? 'e' : 'c';

/* corps du titre : le plus grand possible sans qu'aucune phrase ne passe à la ligne */
let ratio = 0;   /* mesuré au corps réel : la Bricolage change de chasse selon la taille */
function largeur(corps) {
  const m = document.createElement('div');
  m.className = 'pd-t'; m.style.cssText = `position:absolute;left:0;top:0;visibility:hidden;font-size:${corps}px;width:max-content`;
  scene.appendChild(m); let w = 0;
  [TITRE, ...Q.c.map(q => ligne(...q)), ...Q.e.map(q => ligne(...q))].forEach(t => { m.innerHTML = t; w = Math.max(w, m.getBoundingClientRect().width); });
  m.remove(); return w;
}
function mesure() { ratio = 1; }
const borne = (x, a, b) => Math.min(b, Math.max(a, x));
const eio = p => p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
let G = null;
function place() {
  const W = hero.clientWidth;
  const max = W < 700 ? borne(W * .105, 32, 60) : borne(W * .074, 60, 116);
  const dispo = scene.clientWidth * .985; let corps = max, large = largeur(corps);
  for (let i = 0; i < 3 && large > dispo; i++) { corps *= dispo / large * .995; large = largeur(corps); }
  scene.style.fontSize = corps + 'px';
  const hr = hero.getBoundingClientRect(), sr = scene.getBoundingClientRect();
  const taille = pas.offsetWidth, top = sr.top - hr.top, bas = sr.bottom - hr.top;
  const yBas = bas + taille * .42, yRepos = top - taille * .82;          // centre de la pastille : sous le titre, puis au-dessus
  const Lb = Math.max(W * 1.5, 900), py = yBas - Lb, Lr = yRepos - py;
  const demi = large / 2, x1 = (demi + 14) / (1 - (yBas - top) / Lb) + taille * .5;
  G = { px: W / 2, py, Lb, Lr, Lh: -py - taille, taille, sx: sr.left - hr.left, sy: top, h: sr.height,
        a1: Math.asin(Math.min(.9, x1 / Lb)), a0: Math.asin(Math.min(.95, Math.max(W / 2 + taille * 1.1, x1 + taille) / Lb)) };
  if (!joue && html.classList.contains('pd-pose')) dessine(0, G.Lr, 0);
}

/* le pendule : une vraie simulation. th = angle du fil (positif à droite), L = longueur du fil (élastique), psi = angle de la pastille, qui pend librement au bout */
const T = 1.4, LIRE = .9, FROT_POSE = 1.9;
let th = 0, om = 0, L = 0, vL = 0, Lt = 0, psi = 0, dpsi = 0, frot = 0, grav = 0;
function dessine(a, long, p) {
  rig.style.visibility = 'visible';
  rig.style.transform = `translate(${G.px}px,${G.py}px) rotate(${-a}rad)`;
  fil.style.height = (long - G.taille / 2 + 3) + 'px';
  pas.style.transform = `translateY(${long - G.taille / 2}px) rotate(${a - p}rad)`;
}
function pasDeTemps(h) {
  const aL = -81 * (L - Lt) - 11.2 * vL; vL += aL * h; L += vL * h;                       // le fil se tend comme un élastique
  const aTh = -(grav / L) * Math.sin(th) - frot * om - 2 * vL * om / L; om += aTh * h; th += om * h;
  // la pastille s'aligne sur la pesanteur apparente de son point d'attache, avec son inertie propre
  const c = Math.cos(th), sn = Math.sin(th);
  const ax = L * (aTh * c - om * om * sn) + 2 * vL * om * c + aL * sn, ay = -L * (aTh * sn + om * om * c) - 2 * vL * om * sn + aL * c;
  const gx = -ax, gy = grav - ay, lp = G.taille * .8;
  const aP = -(Math.hypot(gx, gy) / lp) * Math.sin(psi - Math.atan2(gx, gy)) - 2.6 * dpsi; dpsi += aP * h; psi += dpsi * h;
}
function decoupe(phi, neufADroite) {   // la nouvelle phrase apparaît derrière le fil, du côté qu'il vient de quitter
  const y0 = -200, y1 = G.h + 200, c = y => G.px + (G.sy + y - G.py) * Math.tan(phi) - G.sx, x0 = c(y0), x1 = c(y1);
  const g = `polygon(-3000px ${y0}px,${x0}px ${y0}px,${x1}px ${y1}px,-3000px ${y1}px)`, d = `polygon(${x0}px ${y0}px,6000px ${y0}px,6000px ${y1}px,${x1}px ${y1}px)`;
  A.style.clipPath = neufADroite ? g : d; B.style.clipPath = neufADroite ? d : g;
}

/* déroulé : la première question seule, puis la pastille est lâchée ; à chaque demi-balancement la phrase change, au dernier le titre se pose, le fil est tiré vers le haut et la pastille finit de se balancer au-dessus */
let joue = false, phase = '', horloge = 0, passage = 0, sensAvant = -1, dernier = 0;
function calques(a, b) { A.innerHTML = a; B.innerHTML = b || ''; A.style.clipPath = B.style.clipPath = 'none'; }
function poser() {
  A.style.visibility = B.style.visibility = 'hidden';
  h1.classList.remove('cache'); html.classList.add('pd-pose'); vu();
}
function finir() { joue = false; phase = ''; th = om = psi = dpsi = vL = 0; L = G.Lr; dessine(0, G.Lr, 0); }
function passer() { if (!joue) return; poser(); finir(); }
function lacher() {
  const q = Q[cible];
  th = G.a0; om = 0; L = Lt = G.Lb; vL = 0; psi = th + .5; dpsi = 0; grav = G.Lb * Math.pow(Math.PI / T, 2);
  frot = Math.max(.02, 2 * Math.log(G.a0 / (G.a1 * 1.04)) / (q.length * T));   // elle perd juste assez d'élan pour franchir encore tout le titre au dernier passage
  passage = 0; sensAvant = -1; calques(ligne(...q[0]), ligne(...q[1])); A.style.visibility = B.style.visibility = 'visible'; phase = 'passes';
}
function image(ts) {
  if (!joue) return;
  const dt = Math.min(.05, (ts - dernier) / 1000 || 0); dernier = ts; horloge += dt;
  const q = Q[cible];
  if (phase === 'repli') {                       // reprise : le fil est tiré hors champ
    for (let r = dt; r > 0; r -= .004) pasDeTemps(Math.min(.004, r));
    dessine(th, L, psi);
    if (G.py + L < -G.taille || horloge > .7) { phase = 'lire'; horloge = 0; rig.style.visibility = 'hidden'; }
  } else if (phase === 'lire') {                 // la première question, seule
    if (horloge === dt || h1.classList.contains('cache') === false) { calques(ligne(...q[0])); h1.classList.add('cache'); A.style.visibility = 'visible'; B.style.visibility = 'hidden'; rig.style.visibility = 'hidden'; }
    if (horloge >= LIRE) lacher();
  } else {
    for (let r = dt; r > 0; r -= .004) {
      pasDeTemps(Math.min(.004, r));
      const sens = om < 0 ? -1 : 1;
      if (phase === 'passes' && sens !== sensAvant && Math.abs(th) > G.a1 * .5) {   // un sommet : le fil repart dans l'autre sens
        sensAvant = sens; passage++;
        if (passage < q.length) calques(ligne(...q[passage]), passage < q.length - 1 ? ligne(...q[passage + 1]) : TITRE);
        else { poser(); Lt = G.Lr; frot = FROT_POSE; dpsi += sens * 1.4; phase = 'pose'; horloge = 0; }
      }
    }
    dessine(th, L, psi);
    if (phase === 'passes') decoupe(th, om < 0);
    else if ((Math.abs(th) < .003 && Math.abs(om) < .006 && Math.abs(L - G.Lr) < .5 && Math.abs(psi) < .01) || horloge > 7) { finir(); return; }
  }
  requestAnimationFrame(image);
}
function lance(complet) {
  if (RM || !G) return;
  const auRepos = !joue && html.classList.contains('pd-pose');
  if (complet) html.classList.remove('pd-pose');
  horloge = 0; joue = true; dernier = 0;
  if (auRepos) { phase = 'repli'; th = om = psi = dpsi = vL = 0; L = G.Lr; Lt = G.Lh; frot = 0; grav = G.Lb * Math.pow(Math.PI / T, 2); }
  else { phase = 'lire'; h1.classList.remove('cache'); }
  requestAnimationFrame(ts => { dernier = ts; requestAnimationFrame(image); });
}

pas.addEventListener('click', () => lance(true));
addEventListener('scroll', () => { if (scrollY > 60) passer(); }, { passive: true });
// le sélecteur « collectivité / entreprise » du site change les questions : on les rejoue, le reste de l'écran ne bouge pas
new MutationObserver(() => { const v = html.dataset.cible === 'e' ? 'e' : 'c'; if (v !== cible) { cible = v; lance(false); } }).observe(html, { attributes: true, attributeFilter: ['data-cible'] });

let rz;
addEventListener('resize', () => { clearTimeout(rz); rz = setTimeout(() => { if (ratio) place(); }, 120); });
const polices = document.fonts && document.fonts.load ? Promise.all(['650 100px "Bricolage Grotesque"', 'italic 340 84px "Urbanist"', '400 17px "Inter Tight"'].map(f => document.fonts.load(f))) : Promise.resolve();
Promise.race([polices, new Promise(r => setTimeout(r, 1800))]).catch(() => {}).then(() => {
  mesure(); place(); html.classList.add('pd-pret');
  if (ANIM && scrollY <= 60) { h1.classList.add('cache'); A.style.visibility = 'visible'; lance(true); }
  else { html.classList.add('pd-pose'); if (ANIM) vu(); dessine(0, G.Lr, 0); }
});
})();
