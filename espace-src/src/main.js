// Ouverture de l'Espace : la session, puis les écrans selon le rôle. L'équipe Fill garde l'application de production
// (App.js, styles/espace.css) ; les personnes d'une structure cliente ont l'espace client (client/client.js, styles/client.css).
var feuilleStyle = (e) =>
    new Promise((t) => {
      let n = document.createElement(`link`);
      ((n.rel = `stylesheet`), (n.href = e), (n.onload = n.onerror = t), document.head.append(n));
    });
(async () => {
  await demarrer();
  let e = moi();
  if (!e) return versEntree();
  let t = document.getElementById(`app`), equipe = ROLES_PRODUCTION.includes(e.role);
  document.documentElement.dataset.ecrans = equipe ? `equipe` : `client`;
  await feuilleStyle(equipe ? `./assets/__CSS_EQUIPE__` : `./entrer/__CSS_CLIENT__`);
  (t.replaceChildren(), document.documentElement.classList.remove(`charge`));
  if (!equipe) return monterClient(t);
  Gr(App, { target: t });
  for (let e of [gestesEquipe, famillesEquipe, physiqueEquipe, livraisonEquipe, coordonneesEquipe]) e();
})();
