/* Diagnostic express (page /diagnostic-express/) : lecture d'un site par la fonction serveur « diagnostic »,
   cinq constats et une formule. Les prix viennent de window.FILL (assets/offre.js), comme sur le reste du site. */
(function () {
  'use strict';
  var FN = 'https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/diagnostic';
  var z = document.getElementById('dx');
  if (!z) return;
  var form = z.querySelector('form'), res = document.getElementById('dx-r'), err = z.querySelector('[data-err]');
  var bt = form.querySelector('[type=submit]'), btTxt = bt.querySelector('span');
  var nf = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); };
  var esc = function (t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var O = (window.FILL && window.FILL.offre) || null;
  var REPLI = { essentiel: ['Essentiel', 490, 15], regulier: ['Régulier', 990, 35], soutenu: ['Soutenu', 1890, 75] };

  /* profil : champs qui dépendent du type de structure */
  function profil() { var r = form.querySelector('[name=profil]:checked'); return r ? r.value : ''; }
  function majProfil() {
    var p = profil();
    z.querySelectorAll('[data-pour]').forEach(function (el) { el.hidden = el.getAttribute('data-pour').split(' ').indexOf(p) < 0; });
    var v = z.querySelector('[data-vacant]');
    if (v) v.textContent = /commune|collectivite|structure/.test(p) || !p ? 'Le poste de communication est vacant, ou la personne chargée de la communication est absente pour un temps.' : 'La personne qui s’occupe de la communication est absente pour un temps, ou vous recrutez à ce poste.';
  }
  form.addEventListener('change', function (e) { if (e.target.name === 'profil') majProfil(); });

  /* pré-remplissage depuis les encarts du site : ?site=…&profil=… */
  var q = new URLSearchParams(location.search);
  if (q.get('site')) form.site.value = q.get('site').slice(0, 300);
  var pq = form.querySelector('[name=profil][value="' + (q.get('profil') || '').replace(/[^a-z]/g, '') + '"]');
  if (pq) pq.checked = true;
  majProfil();

  function formule(id) {
    if (id === 'relais') {
      var r = (O && O.relais) || { prix_semaine: 690, prix_mois: 2490, semaines_min: 2 };
      return { nom: 'Relais', prix: nf(r.prix_semaine) + ' € par semaine', detail: (r.semaines_min || 2) + ' semaines au moins, ou ' + nf(r.prix_mois) + ' € par mois. Sans abonnement.', lien: '../relais/', lienT: 'Simuler un relais' };
    }
    var f = O && O.formules.filter(function (x) { return x.id === id; })[0];
    var n = f ? [f.nom, f.prix, f.unites] : REPLI[id] || REPLI.regulier;
    return { nom: n[0], prix: nf(n[1]) + ' € par mois', detail: n[2] + ' unités par mois. Premier mois sans engagement, puis 6 mois.', lien: '../formules/', lienT: 'Voir le détail des formules' };
  }

  var ETATS = { ok: 'À jour', moyen: 'À surveiller', alerte: 'À reprendre', neutre: 'Pour information' };
  function afficher(d, partage) {
    var f = formule(d.formule.id);
    var le = new Date(d.le).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }).replace(/^1 /, '1er ');
    var hote = (d.url || d.site).replace(/^https?:\/\//, '').replace(/\/$/, '');
    var h = '<div class="dx-t"><p class="n">Diagnostic du ' + esc(le) + '</p><h2 class="d" id="dx-rt" tabindex="-1">' + esc(d.nom || d.titre || hote) + '</h2>'
      + '<p class="mu"><a class="lien" href="' + esc(d.url || d.site) + '" target="_blank" rel="noopener nofollow">' + esc(hote) + '</a></p></div>';
    h += '<ol class="dx-c">';
    d.constats.forEach(function (c) {
      h += '<li class="dx-k ' + esc(c.etat) + '"><span class="dx-e"><i aria-hidden="true"></i>' + esc(ETATS[c.etat] || '') + '</span><div><h3>' + esc(c.titre) + '</h3><p>' + esc(c.texte)
        + (c.source ? ' <a class="lien" href="' + esc(c.source) + '" target="_blank" rel="noopener nofollow">Page lue</a>' : '') + '</p></div></li>';
    });
    h += '</ol>';
    h += '<div class="dx-f"><div><p class="n">Formule proposée</p><p class="dx-fn d">' + esc(f.nom) + ' <span>' + esc(f.prix) + '</span></p>'
      + '<p>' + esc(d.formule.raison) + '</p>'
      + (d.rattrapage ? '<p>Pour remettre le site à jour, le premier mois peut être consacré au rattrapage : actualités, agenda, page d’accueil.</p>' : '')
      + '<p class="mu">' + esc(f.detail) + ' TVA non applicable, art. 293 B du CGI.</p></div>'
      + '<div class="dx-a"><a class="bt" href="../contact/" data-cal>Prendre rendez-vous <span class="ar"><svg class="i"><use href="#ca"/></svg></span></a>'
      + '<a class="bt cl" href="../diagnostic/">Affiner mon besoin <span class="ar"><svg class="i"><use href="#ar"/></svg></span></a>'
      + '<a class="lien" href="' + f.lien + '">' + esc(f.lienT) + ' <svg class="i"><use href="#ar"/></svg></a>'
      + '<button type="button" class="lien" data-copier>Copier le lien de ce diagnostic <svg class="i"><use href="#li"/></svg></button></div></div>';
    h += '<p class="note">Lien de ce diagnostic valable 60 jours.'
      + (partage ? '' : ' <button type="button" class="lien" data-autre>Lancer un autre diagnostic</button>') + '</p>';
    res.innerHTML = h;
    res.hidden = false;
    var lien = location.origin + location.pathname + '?d=' + encodeURIComponent(d.id);
    try { history.replaceState(null, '', '?d=' + encodeURIComponent(d.id)); } catch (e) {}
    res.querySelector('[data-copier]').addEventListener('click', function () {
      var ok = function () { var t = document.getElementById('toast'); if (t) { t.textContent = 'Lien copié'; t.classList.add('on'); setTimeout(function () { t.classList.remove('on'); }, 2200); } };
      if (navigator.clipboard) navigator.clipboard.writeText(lien).then(ok, function () { prompt('Lien du diagnostic', lien); }); else prompt('Lien du diagnostic', lien);
    });
    var autre = res.querySelector('[data-autre]');
    if (autre) autre.addEventListener('click', function () { res.hidden = true; form.hidden = false; try { history.replaceState(null, '', location.pathname); } catch (e) {} form.site.focus(); });
    if (window.goatcounter && window.goatcounter.count) try { window.goatcounter.count({ path: 'diagnostic-express/resultat/' + d.formule.id, title: 'Diagnostic express', event: true }); } catch (e) {}
    var t = document.getElementById('dx-rt'); if (t) { t.focus({ preventScroll: true }); res.scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  }

  function appeler(corps) {
    return fetch(FN, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corps) })
      .then(function (r) { return r.json().then(function (j) { if (!r.ok) throw new Error(j.erreur || 'Le diagnostic n’a pas abouti.'); return j; }); });
  }

  var etapes = ['Lecture de la page d’accueil…', 'Recherche de la page des actualités…', 'Relevé des dates et de l’agenda…', 'Préparation de la proposition…'];
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    err.hidden = true;
    var p = profil();
    if (!form.site.value.trim()) { err.textContent = 'Indiquez l’adresse du site.'; err.hidden = false; form.site.focus(); return; }
    if (!p) { err.textContent = 'Choisissez le type de structure.'; err.hidden = false; form.querySelector('[name=profil]').focus(); return; }
    var obj = form.querySelector('[name=objectif]:checked');
    var corps = { action: 'lire', site: form.site.value.trim(), profil: p, habitants: p === 'commune' ? form.habitants.value : '', objectif: obj && /entreprise|association/.test(p) ? obj.value : '', vacant: form.vacant.checked, _honey: form._honey.value };
    bt.disabled = true; z.classList.add('lit');
    var i = 0; btTxt.textContent = etapes[0];
    var tm = setInterval(function () { i = Math.min(i + 1, etapes.length - 1); btTxt.textContent = etapes[i]; }, 3500);
    appeler(corps).then(function (d) { form.hidden = true; afficher(d, false); })
      .catch(function (x) { err.textContent = x.message || 'Le diagnostic n’a pas abouti. Réessayez dans quelques minutes.'; err.hidden = false; })
      .then(function () { clearInterval(tm); bt.disabled = false; z.classList.remove('lit'); btTxt.textContent = 'Lancer le diagnostic'; });
  });

  /* lien partagé : ?d=identifiant */
  var id = (q.get('d') || '').replace(/[^a-z0-9]/g, '').slice(0, 16);
  if (id) {
    form.hidden = true;
    res.hidden = false; res.innerHTML = '<p class="mu">Chargement du diagnostic…</p>';
    appeler({ action: 'voir', id: id }).then(function (d) { afficher(d, false); })
      .catch(function (x) { res.hidden = true; form.hidden = false; err.textContent = x.message; err.hidden = false; });
  }
})();
