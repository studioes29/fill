/* Diagnostic express (page /diagnostic-express/).
   Le navigateur dessiné suit la saisie, puis la lecture (fonction serveur « diagnostic ») se déroule étape par étape :
   repères numérotés posés sur la page, journal de lecture, puis constats, anneau et formule.
   Les prix viennent de window.FILL (assets/offre.js), comme sur le reste du site. */
(function () {
  'use strict';
  var FN = 'https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/diagnostic';
  var z = document.getElementById('dx');
  if (!z) return;
  var $ = function (s, r) { return (r || z).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || z).querySelectorAll(s)); };
  var form = $('form'), log = $('.dx-log'), sum = $('.dx-sum'), res = document.getElementById('dx-r'), err = $('[data-err]');
  var urlV = $('[data-url]'), habIn = $('#dx-hab'), habOut = $('[data-hab-v]');
  var calme = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var O = (window.FILL && window.FILL.offre) || null;
  var REPLI = { essentiel: ['Essentiel', 490, 15], regulier: ['Régulier', 990, 35], soutenu: ['Soutenu', 1890, 75] };
  var nf = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); };
  var esc = function (t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var ico = function (id) { return '<svg class="i" aria-hidden="true"><use href="#' + id + '"/></svg>'; };
  var attendre = function (ms) { return new Promise(function (r) { setTimeout(r, calme ? 0 : ms); }); };

  /* ---------- saisie ---------- */
  function hote(v) { return v.trim().replace(/^https?:\/\//i, '').replace(/^www\./i, '').replace(/[\/?#].*$/, '').toLowerCase(); }
  function majUrl() {
    var h = hote(form.site.value);
    urlV.textContent = h || 'votre-site.fr';
    urlV.classList.toggle('plein', Boolean(h));
    $('[data-q="1"]').classList.toggle('fait', /^[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$/.test(h));
  }
  form.site.addEventListener('input', majUrl);

  function profil() { var r = $('[name=profil]:checked'); return r ? r.value : ''; }
  function majProfil(anime) {
    var p = profil();
    $$('[data-pour]').forEach(function (el) { el.hidden = el.getAttribute('data-pour').split(' ').indexOf(p) < 0; });
    $('.dx-sw').hidden = !p;
    $('[data-q="2"]').classList.toggle('fait', Boolean(p));
    var e = /entreprise|association/.test(p);
    if (p) { if (e) document.documentElement.dataset.cible = 'e'; else delete document.documentElement.dataset.cible; }
    $('[data-vacant]').textContent = e ? 'La personne qui s’occupe de la communication est absente pour un temps, ou vous recrutez à ce poste.' : 'Le poste de communication est vacant, ou la personne est absente pour un temps.';
    if (anime && p) { var q = $('[data-q="3"]:not([hidden])') || $('.dx-sw'); if (q && q.getBoundingClientRect().bottom > innerHeight) q.scrollIntoView({ behavior: calme ? 'auto' : 'smooth', block: 'center' }); }
  }
  form.addEventListener('change', function (e) { if (e.target.name === 'profil') majProfil(true); });

  /* habitants : échelle logarithmique de 100 à 100 000 */
  var habTouche = false;
  function habitants() {
    var h = Math.pow(10, 2 + 3 * habIn.value / 1000);
    return h < 1000 ? Math.round(h / 10) * 10 : h < 10000 ? Math.round(h / 50) * 50 : Math.round(h / 500) * 500;
  }
  function majHab() {
    habIn.style.setProperty('--p', (habIn.value / 10) + '%');
    if (!habTouche) { habOut.textContent = 'Glissez pour l’indiquer'; habOut.classList.add('vide'); return; }
    var h = habitants();
    habOut.classList.remove('vide');
    habOut.innerHTML = nf(h) + ' habitants<small>' + (h < 2000 ? 'Moins de 2 000 habitants' : h <= 8000 ? 'De 2 000 à 8 000 habitants' : 'Plus de 8 000 habitants') + '</small>';
    $('[data-q="3"][data-pour="commune"]').classList.add('fait');
  }
  habIn.addEventListener('input', function () { habTouche = true; majHab(); });

  /* pré-remplissage depuis les encarts du site : ?site=…&profil=… */
  var q = new URLSearchParams(location.search);
  if (q.get('site')) form.site.value = q.get('site').slice(0, 300);
  var pq = $('[name=profil][value="' + (q.get('profil') || '').replace(/[^a-z]/g, '') + '"]');
  if (pq) pq.checked = true;
  majUrl(); majProfil(false); majHab();
  if (q.get('site') && !q.get('d')) setTimeout(function () { (pq ? (($('[data-q="3"]:not([hidden]) input')) || form.querySelector('[type=submit]')) : $('[name=profil]')).focus({ preventScroll: true }); }, 400);

  /* ---------- formules ---------- */
  var ORDRE = ['essentiel', 'regulier', 'soutenu', 'relais'];
  function formule(id) {
    if (id === 'relais') {
      var r = (O && O.relais) || { prix_semaine: 690, prix_mois: 2490, semaines_min: 2 };
      return { nom: 'Relais', prix: r.prix_semaine, par: '€ par semaine', detail: (r.semaines_min || 2) + ' semaines au moins, ou ' + nf(r.prix_mois) + ' € par mois. Sans abonnement.', lien: '../relais/', lienT: 'Simuler un relais' };
    }
    var f = O && O.formules.filter(function (x) { return x.id === id; })[0];
    var n = f ? [f.nom, f.prix, f.unites] : REPLI[id] || REPLI.regulier;
    return { nom: n[0], prix: n[1], par: '€ par mois', detail: n[2] + ' unités par mois. Premier mois sans engagement, puis 6 mois.', lien: '../formules/', lienT: 'Voir le détail des formules' };
  }

  /* ---------- rendu ---------- */
  var ETATS = { ok: 'À jour', moyen: 'À surveiller', alerte: 'À reprendre', neutre: 'Pour information' };
  var COUL = { ok: 'var(--dx-ok)', moyen: 'var(--dx-moyen)', alerte: 'var(--dx-alerte)', neutre: 'var(--dx-neutre)' };
  var ICO = { actu: 'dx-actu', agenda: 'ca', reseaux: 'dx-rs', mobile: 'dx-tel', entretien: 'dx-outil', recrutement: 'dx-recrut' };
  var MOIS = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.'];
  var dcourt = function (iso) { var d = new Date(iso + 'T12:00:00'); return (d.getDate() === 1 ? '1er' : d.getDate()) + ' ' + MOIS[d.getMonth()] + ' ' + d.getFullYear(); };
  function duree(j) {
    if (j <= 0) return ['0', 'jour : publié aujourd’hui'];
    if (j < 14) return [j, j > 1 ? 'jours depuis la dernière publication' : 'jour depuis la dernière publication'];
    if (j < 61) return [Math.round(j / 7), 'semaines depuis la dernière publication'];
    if (j < 730) return [Math.round(j / 30.4), 'mois depuis la dernière publication'];
    return [Math.floor(j / 365), 'ans depuis la dernière publication'];
  }

  function visuel(c) {
    if (c.cle === 'actu' && c.jours != null) {
      var d = duree(c.jours), x = 100 - Math.min(c.jours, 365) / 365 * 100;
      return '<p class="dx-big"><b>' + esc(d[0]) + '</b><span>' + esc(d[1]) + '</span></p>'
        + '<div class="dx-fr" aria-hidden="true"><div class="dx-fr-p' + (c.jours > 330 ? ' bord' : '') + '" style="--x:' + x.toFixed(1) + '%"><em>' + esc(dcourt(c.date)) + '</em><i></i></div>'
        + '<div class="dx-fr-b"><i></i><i></i><i></i></div><div class="dx-fr-t"><span>il y a 12 mois</span><span>il y a 3 mois</span><span>aujourd’hui</span></div></div>';
    }
    if (c.cle === 'agenda' && c.date) {
      var a = new Date(c.date + 'T12:00:00');
      return '<div class="dx-cal"><div class="dx-cal-d" aria-hidden="true"><span>' + esc(MOIS[a.getMonth()].replace('.', '')) + '</span><b>' + a.getDate() + '</b></div><p>' + esc(c.texte) + '</p></div>';
    }
    if (c.cle === 'reseaux' && c.liste) {
      return '<div class="dx-rs" aria-hidden="true">' + ['Facebook', 'Instagram', 'LinkedIn'].map(function (n) {
        return '<span class="' + (c.liste.indexOf(n) >= 0 ? 'on' : '') + '" title="' + n + '"><svg><use href="#dx-' + n.slice(0, 2).toLowerCase() + '"/></svg></span>';
      }).join('') + '</div>';
    }
    if (c.cle === 'mobile' && c.mobile != null) {
      return '<div class="dx-mo"><span class="' + (c.mobile ? 'on' : 'non') + '">' + ico('dx-tel') + (c.mobile ? 'Prévu pour le téléphone' : 'Pas prévu pour le téléphone') + '</span><span class="' + (c.https ? 'on' : 'non') + '">' + ico('dx-cadenas') + (c.https ? 'Connexion sécurisée' : 'Connexion non sécurisée') + '</span></div>';
    }
    if (c.cle === 'entretien' && c.annee) return '<p class="dx-an" aria-hidden="true">© ' + esc(c.annee) + '</p>';
    return '';
  }

  function texte(c) {
    if (c.cle === 'agenda' && c.date) return '';
    return '<p>' + esc(c.texte) + (c.source ? ' <a class="lien" href="' + esc(c.source) + '" target="_blank" rel="noopener nofollow">Voir la page lue</a>' : '') + '</p>';
  }

  function anneau(cs) {
    var n = cs.length, R = 48, C = 2 * Math.PI * R, pas = C / n, seg = Math.max(pas - 13, 4);
    var s = '<svg viewBox="0 0 118 118" aria-hidden="true"><circle class="fond" cx="59" cy="59" r="' + R + '"/>';
    cs.forEach(function (c, i) {
      s += '<circle cx="59" cy="59" r="' + R + '" stroke="' + COUL[c.etat] + '" stroke-dasharray="0 ' + C.toFixed(1) + '" stroke-dashoffset="' + (-(i * pas + 6.5)).toFixed(1) + '" data-seg="' + seg.toFixed(1) + ' ' + (C - seg).toFixed(1) + '" style="transition-delay:' + (0.25 + i * 0.12) + 's"/>';
    });
    return s + '</svg>';
  }

  function compte(el, fin) {
    if (calme) { el.textContent = nf(fin); return; }
    var t0 = 0, dur = 900;
    requestAnimationFrame(function pas(t) {
      if (!t0) t0 = t;
      var k = Math.min((t - t0) / dur, 1);
      el.textContent = nf(Math.round(fin * (1 - Math.pow(1 - k, 3))));
      if (k < 1) requestAnimationFrame(pas);
    });
  }

  function poserPins(cs) {
    $$('.dx-pin').forEach(function (p) {
      var c = cs.filter(function (x) { return x.cle === p.dataset.p; })[0];
      p.className = 'dx-pin on' + (c ? ' ' + c.etat : '');
    });
  }

  function afficher(d) {
    var cs = d.constats || [];
    var f = formule(d.formule.id);
    var le = new Date(d.le).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }).replace(/^1 /, '1er ');
    var h = (d.url || d.site).replace(/^https?:\/\//, '').replace(/\/$/, '');
    var lienD = location.origin + location.pathname + '?d=' + encodeURIComponent(d.id);
    urlV.textContent = h.replace(/^www\./, ''); urlV.classList.add('plein');
    poserPins(cs);
    z.classList.remove('lit'); z.classList.add('fini');
    form.hidden = true; log.hidden = true;

    /* résumé et anneau */
    var nb = { ok: 0, moyen: 0, alerte: 0, neutre: 0 };
    cs.forEach(function (c) { nb[c.etat] = (nb[c.etat] || 0) + 1; });
    sum.innerHTML = '<div><p class="n">Diagnostic du ' + esc(le) + '</p><h2 class="d" tabindex="-1">' + esc(d.nom || d.titre || h) + '</h2>'
      + '<p class="dx-site"><a class="lien" href="' + esc(d.url || d.site) + '" target="_blank" rel="noopener nofollow">' + esc(h) + '</a></p></div>'
      + '<div class="dx-ring"><div class="dx-ring-c">' + anneau(cs) + '<b><span>' + nb.ok + '<small>sur ' + cs.length + ' à jour</small></span></b></div><ul class="dx-leg">'
      + ['ok', 'moyen', 'alerte', 'neutre'].filter(function (k) { return nb[k]; }).map(function (k) { return '<li><i style="background:' + COUL[k] + '"></i><b>' + nb[k] + '</b> ' + ETATS[k].toLowerCase() + '</li>'; }).join('') + '</ul></div>'
      + '<p class="dx-sum-a"><a class="lien" href="#dx-r" data-voir>Voir le détail <svg class="i"><use href="#ar"/></svg></a><button type="button" class="lien" data-copier>Copier le lien <svg class="i"><use href="#li"/></svg></button><button type="button" class="lien" data-autre>Un autre site <svg class="i"><use href="#al"/></svg></button></p>';
    sum.hidden = false;

    /* constats */
    var html = '<h2 class="dx-h d" id="dx-rt">Ce que voient <span class="it">vos visiteurs.</span></h2><ol class="dx-c">';
    cs.forEach(function (c, i) {
      var num = ['actu', 'agenda', 'reseaux', 'mobile', 'entretien'].indexOf(c.cle) + 1;
      html += '<li class="dx-k ' + esc(c.etat) + (c.cle === 'actu' ? ' large' : '') + '" data-k="' + esc(c.cle) + '" style="--k:' + i + '">'
        + '<div class="dx-k-h"><span class="ic">' + ico(ICO[c.cle] || 'ok') + '</span><h3>' + esc(c.titre) + '</h3>' + (num ? '<span class="num" aria-hidden="true">' + num + '</span>' : '') + '</div>'
        + '<span class="dx-e"><i aria-hidden="true"></i>' + esc(ETATS[c.etat] || '') + '</span>' + visuel(c) + texte(c) + '</li>';
    });
    html += '</ol>';

    /* formule */
    var io = ORDRE.indexOf(d.formule.id);
    html += '<div class="dx-f"><div><p class="n">La formule proposée</p><p class="dx-fn d">' + esc(f.nom) + '</p>'
      + '<p class="dx-px"><b data-prix="' + f.prix + '">' + nf(f.prix) + '</b><span>' + esc(f.par) + '</span></p>'
      + '<div class="dx-ech" aria-hidden="true">' + ['Essentiel', 'Régulier', 'Soutenu', 'Relais'].map(function (n, i) { return '<span class="' + (i === io ? 'ici' : i < io && io < 3 ? 'av' : '') + '">' + n + '</span>'; }).join('') + '</div>'
      + '<p>' + esc(d.formule.raison) + '</p>'
      + (d.rattrapage ? '<p>Pour remettre le site à jour, le premier mois peut être consacré au rattrapage : actualités, agenda, page d’accueil.</p>' : '')
      + '<p class="mu">' + esc(f.detail) + ' TVA non applicable, art. 293 B du CGI.</p></div>'
      + '<div class="dx-a"><a class="bt" href="../contact/" data-cal>Prendre rendez-vous <span class="ar"><svg class="i"><use href="#ca"/></svg></span></a>'
      + '<a class="bt cl" href="../diagnostic/">Affiner mon besoin <span class="ar"><svg class="i"><use href="#ar"/></svg></span></a>'
      + '<a class="lien" href="mailto:?subject=' + encodeURIComponent('Diagnostic du site ' + h) + '&body=' + encodeURIComponent('Le diagnostic express de notre site, établi par Fill :\n' + lienD) + '">Envoyer à un collègue ' + ico('dx-mail') + '</a>'
      + '<a class="lien" href="' + f.lien + '">' + esc(f.lienT) + ' <svg class="i"><use href="#ar"/></svg></a></div></div>';
    html += '<p class="note">Lien de ce diagnostic valable 60 jours.</p>';
    res.innerHTML = html;
    res.hidden = false;
    res.classList.remove('vu');
    try { history.replaceState(null, '', '?d=' + encodeURIComponent(d.id)); } catch (e) {}

    requestAnimationFrame(function () { requestAnimationFrame(function () {
      $$('circle[data-seg]', sum).forEach(function (c) { c.setAttribute('stroke-dasharray', c.dataset.seg); });
    }); });
    var montrer = function () { if (res.classList.contains('vu')) return; res.classList.add('vu'); var b = $('[data-prix]', res); if (b) setTimeout(function () { compte(b, +b.dataset.prix); }, calme ? 0 : 700); };
    if ('IntersectionObserver' in window && !calme) { var ob = new IntersectionObserver(function (e) { if (e.some(function (x) { return x.isIntersecting; })) { montrer(); ob.disconnect(); } }, { rootMargin: '0px 0px -12% 0px' }); ob.observe(res); setTimeout(montrer, 2600); } else montrer();

    /* actions */
    $('[data-copier]', sum).addEventListener('click', function () {
      var t = document.getElementById('toast');
      var ok = function () { if (t) { t.textContent = 'Lien du diagnostic copié'; t.classList.add('on'); setTimeout(function () { t.classList.remove('on'); }, 2200); } };
      if (navigator.clipboard) navigator.clipboard.writeText(lienD).then(ok, function () { prompt('Lien du diagnostic', lienD); }); else prompt('Lien du diagnostic', lienD);
    });
    $('[data-autre]', sum).addEventListener('click', recommencer);
    $('[data-voir]', sum).addEventListener('click', function (e) { e.preventDefault(); montrer(); res.scrollIntoView({ behavior: calme ? 'auto' : 'smooth', block: 'start' }); });
    $$('.dx-pin').forEach(function (p) { p.onclick = function () { var k = $('[data-k="' + p.dataset.p + '"]', res); if (!k) return; montrer(); k.scrollIntoView({ behavior: calme ? 'auto' : 'smooth', block: 'center' }); k.classList.add('vise'); setTimeout(function () { k.classList.remove('vise'); }, 1600); }; p.style.cursor = 'pointer'; });
    if (window.goatcounter && window.goatcounter.count) try { window.goatcounter.count({ path: 'diagnostic-express/resultat/' + d.formule.id, title: 'Diagnostic express', event: true }); } catch (e) {}
    var t = $('h2', sum); t.focus({ preventScroll: true });
    if (sum.getBoundingClientRect().top < 60 || sum.getBoundingClientRect().top > innerHeight * .6) z.scrollIntoView({ behavior: calme ? 'auto' : 'smooth', block: 'start' });
  }

  function recommencer() {
    sum.hidden = true; res.hidden = true; res.innerHTML = ''; form.hidden = false; log.hidden = true;
    z.classList.remove('fini', 'lit');
    $$('.dx-pin').forEach(function (p) { p.className = 'dx-pin'; p.onclick = null; p.style.cursor = ''; });
    $$('.sk.lu').forEach(function (s) { s.classList.remove('lu'); });
    try { history.replaceState(null, '', location.pathname); } catch (e) {}
    majUrl();
    form.site.focus();
  }

  /* ---------- lecture ---------- */
  function appeler(corps) {
    return fetch(FN, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corps) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok) throw new Error(j.erreur || 'Le diagnostic n’a pas abouti. Réessayez dans quelques minutes.'); return j; }); });
  }

  /* étapes du journal : [repère à poser, bloc du navigateur à éclairer] */
  var ETAPES = [[null, null], [null, '.sk-hero'], ['actu', '[data-z=actu]'], ['agenda', '[data-z=agenda]'], ['reseaux mobile entretien', '[data-z=entretien]'], [null, null]];
  function etape(i) {
    var li = $$('li', log);
    li.forEach(function (l, k) { l.className = k < i ? 'fait' : k === i ? 'en' : ''; });
    $('.dx-bar i', log).style.setProperty('--v', Math.round(i / li.length * 100) + '%');
    var e = ETAPES[i - 1];
    if (e) {
      if (e[0]) e[0].split(' ').forEach(function (p, k) { setTimeout(function () { $('.dx-pin[data-p=' + p + ']').classList.add('on'); }, k * 140); });
      if (e[1]) { $$('.sk.lu').forEach(function (s) { s.classList.remove('lu'); }); var s = $(e[1]); if (s) s.classList.add('lu'); }
    }
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    err.hidden = true;
    var p = profil();
    if (!hote(form.site.value)) { err.textContent = 'Indiquez l’adresse du site.'; err.hidden = false; form.site.focus(); return; }
    if (!p) { err.textContent = 'Choisissez le type de structure.'; err.hidden = false; $('[name=profil]').focus(); return; }
    var obj = $('[name=objectif]:checked');
    var corps = { action: 'lire', site: form.site.value.trim(), profil: p, habitants: p === 'commune' && habTouche ? habitants() : '', objectif: obj && /entreprise|association/.test(p) ? obj.value : '', vacant: form.vacant.checked, _honey: form._honey.value };
    form.hidden = true; log.hidden = false; z.classList.add('lit');
    if (z.getBoundingClientRect().top < 0) z.scrollIntoView({ behavior: calme ? 'auto' : 'smooth', block: 'start' });
    var i = 0, fini = false;
    etape(0);
    var tm = setInterval(function () { if (i < 4) etape(++i); }, calme ? 300 : 950);
    var t0 = Date.now();
    appeler(corps).then(function (d) {
      return attendre(Math.max(0, 3600 - (Date.now() - t0))).then(function () {
        clearInterval(tm);
        var suite = function () { if (i < 6) { etape(++i); return attendre(260).then(suite); } };
        return suite();
      }).then(function () { return attendre(350); }).then(function () { fini = true; afficher(d); });
    }).catch(function (x) {
      clearInterval(tm);
      if (fini) return;
      z.classList.remove('lit'); log.hidden = true; form.hidden = false;
      $$('.dx-pin').forEach(function (p) { p.className = 'dx-pin'; });
      $$('.sk.lu').forEach(function (s) { s.classList.remove('lu'); });
      err.textContent = x.message || 'Le diagnostic n’a pas abouti. Réessayez dans quelques minutes.'; err.hidden = false;
    });
  });

  /* lien partagé : ?d=identifiant */
  var id = (q.get('d') || '').replace(/[^a-z0-9]/g, '').slice(0, 16);
  if (id) {
    form.hidden = true; log.hidden = false; z.classList.add('lit'); etape(1);
    appeler({ action: 'voir', id: id }).then(function (d) {
      if (/entreprise|association/.test(d.profil)) document.documentElement.dataset.cible = 'e';
      afficher(d);
    }).catch(function (x) { z.classList.remove('lit'); log.hidden = true; form.hidden = false; err.textContent = x.message; err.hidden = false; });
  }
})();
