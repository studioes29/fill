// Module vues : pendant que le client regarde une demande, l'Espace demande toutes les 20 secondes si elle a changé.
// Un message ou une version de Fill arrive ainsi sous ses yeux, sans recharger la page, et Fill sait qu'il l'a ouverte.
// Mode réel seulement, onglet visible seulement ; en cas d'erreur, l'Espace se comporte comme avant.
(() => {
  if (typeof document > `u` || !MODE_REEL) return;
  let suivie = null, marque = null, occupe = false;
  const ouverte = () => (etat.pret && etat.moiId ? /^demande-(.+)$/.exec(routeDepuisHash())?.[1] : null);
  const saisie = () => { const a = document.activeElement; return a && /^(TEXTAREA|INPUT|SELECT)$/.test(a.tagName) && a.value; };
  const passer = async () => {
    const id = ouverte();
    if (!id || document.hidden || occupe) return;
    if (id !== suivie) { suivie = id; marque = null; }
    occupe = true;
    try {
      const { data, error } = await clientSupabase.rpc(`demande_suivre`, { p_demande: id });
      if (error || !data || id !== ouverte()) return;
      if (marque && data !== marque) { if (saisie()) return; await recharger(); }
      marque = data;
    } catch {
      // la page garde ce qu'elle a déjà
    } finally {
      occupe = false;
    }
  };
  setInterval(passer, 20000);
  addEventListener(`hashchange`, () => setTimeout(passer, 600));
  document.addEventListener(`visibilitychange`, passer);
  setTimeout(passer, 4000);
})();
