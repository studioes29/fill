// Module coordonnees : fiche « Coordonnées de règlement » en bas du Pilotage (administrateur seulement).
// Ce qu'elle contient s'imprime sur les factures des collectivités (ui/bon-de-commande.js). Table coordonnees_reglement ;
// aucune coordonnée bancaire ne figure dans le code, qui est public.

var ibanLisible = (e) => (e ?? ``).replace(/\s/g, ``).toUpperCase().replace(/(.{4})(?=.)/g, `$1 `);
// clé de contrôle d'un IBAN (modulo 97) : une faute de frappe est refusée avant l'enregistrement
var ibanValide = (e) => {
    let t = (e ?? ``).replace(/\s/g, ``).toUpperCase();
    if (!/^[A-Z]{2}\d{2}[A-Z0-9]{11,30}$/.test(t) || (t.startsWith(`FR`) && t.length !== 27)) return !1;
    let n = 0;
    for (let e of (t.slice(4) + t.slice(0, 4)).replace(/[A-Z]/g, (e) => e.charCodeAt(0) - 55)) n = (n * 10 + +e) % 97;
    return n === 1;
  };
var coordonneesEquipe = () => {
    let e = null;
    let t = () => {
      let t = location.hash.slice(1) === `pilotage` && moi()?.role === `admin` ? document.querySelector(`#contenu .feuille > .w`) : null;
      if (!t || t.querySelector(`#fill-rib`)) return;
      let n = etat.d.coordonnees ?? {},
        r = (e, t, n, r, i) => `<label class="champ" for="rib-${e}"><span>${t}</span><input id="rib-${e}" class="saisie" value="${echapperHtml(n ?? ``)}" maxlength="${r}" autocomplete="off" ${i} required></label>`;
      ((e = document.createElement(`section`)), (e.id = `fill-rib`), (e.className = `carte pad bloc`));
      e.innerHTML = `<h2 class="t3">Coordonnées de règlement</h2><p style="margin:6px 0 0;max-width:44em">Imprimées sur les factures des collectivités. Vous seul pouvez les modifier ; les référents les lisent sur leurs factures.</p><form style="display:grid;gap:14px;margin-top:16px;max-width:640px">${r(`t`, `Titulaire du compte`, n.titulaire, 120, ``)}${r(`a`, `Adresse du siège`, n.adresse, 200, `placeholder="Rue, code postal, ville"`)}${r(`i`, `IBAN`, ibanLisible(n.iban), 42, `spellcheck="false"`)}${r(`b`, `BIC`, n.bic, 11, `spellcheck="false"`)}<p class="rib-e" role="status" style="margin:0;font-weight:600"></p><div><button class="bt" type="submit">Enregistrer</button></div></form>`;
      t.append(e);
      let i = (t) => e.querySelector(`#rib-${t}`),
        a = (t) => (e.querySelector(`.rib-e`).textContent = t);
      i(`i`).addEventListener(`change`, () => (i(`i`).value = ibanLisible(i(`i`).value)));
      e.querySelector(`form`).addEventListener(`submit`, async (t) => {
        t.preventDefault();
        let n = { titulaire: i(`t`).value.trim(), adresse: i(`a`).value.trim(), iban: i(`i`).value.replace(/\s/g, ``).toUpperCase(), bic: i(`b`).value.replace(/\s/g, ``).toUpperCase() };
        if (!ibanValide(n.iban)) return (a(`Cet IBAN ne passe pas le contrôle : vérifiez chaque chiffre.`), i(`i`).focus());
        if (!/^[A-Z0-9]{8}([A-Z0-9]{3})?$/.test(n.bic)) return (a(`Le BIC compte 8 ou 11 caractères.`), i(`b`).focus());
        let r = e.querySelector(`button`);
        r.disabled = !0;
        try {
          (await enregistrerCoordonnees(n), (i(`i`).value = ibanLisible(n.iban)), (i(`b`).value = n.bic), a(`Enregistré. Les factures portent ces coordonnées.`));
        } catch (e) {
          a(e.message);
        } finally {
          r.disabled = !1;
        }
      });
    };
    (new MutationObserver(t).observe(document.getElementById(`app`), { childList: !0, subtree: !0 }), addEventListener(`hashchange`, () => setTimeout(t)), t());
  };
