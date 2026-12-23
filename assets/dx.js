/* Diagnostic express (page /diagnostic-express/).
   1. Saisie : le navigateur dessiné suit l'adresse, trois étapes courtes.
   2. Lecture : pendant que la fonction serveur « diagnostic » lit le site, trois questions sur les réseaux et la lettre.
   3. Bilan : anneau par canal, constats, priorités, formule ; le bilan complet et la proposition partent par mail.
   Les prix viennent de window.FILL (assets/offre.js), comme sur le reste du site. */
(function () {
  'use strict';
  var FN = 'https://nfnbseonwgmtouxsaajd.supabase.co/functions/v1/diagnostic';
  var z = document.getElementById('dx');
  if (!z) return;
  var $ = function (s, r) { return (r || z).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || z).querySelectorAll(s)); };
  var form = $('form'), quiz = $('.dx-quiz'), log = $('.dx-log'), sum = $('.dx-sum'), res = document.getElementById('dx-r'), err = $('[data-err]');
  var urlV = $('[data-url]'), habIn = $('#dx-hab'), habOut = $('[data-hab-v]');
  var calme = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  var O = (window.FILL && window.FILL.offre) || null;
  var REPLI = { essentiel: ['Essentiel', 490, 15], regulier: ['Régulier', 990, 35], soutenu: ['Soutenu', 1890, 75] };
  var nf = function (n) { return String(n).replace(/\B(?=(\d{3})+(?!\d))/g, ' '); };
  var esc = function (t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var ico = function (id) { return '<svg class="i" aria-hidden="true"><use href="#' + id + '"/></svg>'; };
  var attendre = function (ms) { return new Promise(function (r) { setTimeout(r, calme ? 0 : ms); }); };
  var defile = function (el, bloc) { if (el) el.scrollIntoView({ behavior: calme ? 'auto' : 'smooth', block: bloc || 'start' }); };
  var compter = function (ev) { if (window.goatcounter && window.goatcounter.count) try { window.goatcounter.count({ path: 'diagnostic-express/' + ev, title: 'Diagnostic express', event: true }); } catch (e) {} };

  /* ---------- 1. saisie ---------- */
  function hote(v) { return v.trim().replace(/^https?:\/\//i, '').replace(/^www\./i, '').replace(/[\/?#].*$/, '').toLowerCase(); }
  function majUrl() {
    var h = hote(form.site.value);
    urlV.textContent = h || 'votre-site.fr';
    urlV.classList.toggle('plein', Boolean(h));
    $('[data-q="1"]').classList.toggle('fait', /^[a-z0-9-]+(\.[a-z0-9-]+)*\.[a-z]{2,}$/.test(h));
  }
  form.site.addEventListener('input', majUrl);

  function profil() { var r = $('[name=profil]:checked'); return r ? r.value : ''; }
  var estPublic = function (p) { return /commune|collectivite|structure/.test(p); };
  function majProfil(anime) {
    var p = profil();
    $$('[data-pour]').forEach(function (el) { el.hidden = el.getAttribute('data-pour').split(' ').indexOf(p) < 0; });
    $('.dx-sw').hidden = !p;
    $('[data-q="2"]').classList.toggle('fait', Boolean(p));
    if (p) { if (!estPublic(p)) document.documentElement.dataset.cible = 'e'; else delete document.documentElement.dataset.cible; }
    $('[data-vacant]').textContent = !p || estPublic(p) ? 'Le poste de communication est vacant, ou la personne est absente pour un temps.' : 'La personne qui s’occupe de la communication est absente pour un temps, ou vous recrutez à ce poste.';
    $('[data-z-l]').textContent = !p || estPublic(p) ? (p === 'structure' ? 'Magazine' : 'Bulletin') : 'Carrières';
    if (anime && p) { var q = $('[data-q="3"]:not([hidden])') || $('.dx-sw'); if (q && q.getBoundingClientRect().bottom > innerHeight) defile(q, 'center'); }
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
  if (q.get('site') && !q.get('d')) setTimeout(function () { var c = pq ? ($('[data-q="3"]:not([hidden]) input') || form.querySelector('[type=submit]')) : $('[name=profil]'); if (c) c.focus({ preventScroll: true }); }, 400);

  /* ---------- formules ---------- */
  var ORDRE = ['essentiel', 'regulier', 'soutenu', 'relais'];
  var MOIS_TYPE = { essentiel: '9 publications, 3 actualités et 1 lettre d’information', regulier: '14 publications, 8 actualités ou événements, 2 lettres d’information, 1 affiche et 3 déclinaisons', soutenu: '20 publications, 16 actualités ou événements, 2 lettres d’information, 2 affiches, 1 reportage photo et 6 pages de bulletin' };
  function formule(id) {
    if (id === 'relais') {
      var r = (O && O.relais) || { prix_semaine: 690, prix_mois: 2490, semaines_min: 2 };
      return { nom: 'Relais', prix: r.prix_semaine, par: '€ par semaine', detail: (r.semaines_min || 2) + ' semaines au moins, ou ' + nf(r.prix_mois) + ' € par mois. Sans abonnement, démarrage sous 24 h après l’accord.', lien: '../relais/', lienT: 'Simuler un relais' };
    }
    var f = O && O.formules.filter(function (x) { return x.id === id; })[0];
    var n = f ? [f.nom, f.prix, f.unites] : REPLI[id] || REPLI.regulier;
    return { nom: n[0], prix: n[1], par: '€ par mois', detail: n[2] + ' unités par mois. Premier mois sans engagement, puis 6 mois.', mois: MOIS_TYPE[id], lien: '../formules/', lienT: 'Voir le détail des formules' };
  }

  /* ---------- 2. lecture et questions ---------- */
  var ETAPES = [
    ['Connexion au site…', null, null],
    ['Lecture de la page d’accueil…', null, '.sk-hero'],
    ['Recherche des actualités…', 'actu', '[data-z=actu]'],
    ['Relevé de l’agenda…', 'agenda', '[data-z=agenda]'],
    ['Lettre d’information, bulletin, réseaux…', 'lettre bulletin reseaux', '[data-z=lettre]']
  ];
  function etape(i) {
    var e = ETAPES[Math.min(i, ETAPES.length - 1)];
    $('[data-etat]', quiz).textContent = e[0];
    $('.dx-quiz-p i', quiz).style.setProperty('--v', Math.round((i + 1) / (ETAPES.length + 1) * 100) + '%');
    if (e[1]) e[1].split(' ').forEach(function (p, k) { setTimeout(function () { var pin = $('.dx-pin[data-p=' + p + ']'); if (pin) pin.classList.add('on'); }, k * 140); });
    $$('.sk.lu').forEach(function (s) { s.classList.remove('lu'); });
    if (e[2]) { var s = $(e[2]); if (s) s.classList.add('lu'); }
  }

  var reponses = {}, lecture = null, quizFini = false, tm = null, enCours = false;
  function questionSuivante(cle) {
    var ordre = ['rs_derniere', 'rs_rythme', 'lettre', 'fin'];
    var i = ordre.indexOf(cle) + 1;
    if (ordre[i] === 'rs_rythme' && reponses.rs_derniere === 'aucun') i++;
    $$('.dx-qz', quiz).forEach(function (el) { el.hidden = el.dataset.qz !== ordre[i]; });
    if (ordre[i] === 'fin') { quizFini = true; $('.dx-quiz-b', quiz).hidden = true; finir(); }
    else { var b = $('.dx-qz:not([hidden]) button', quiz); if (b) b.focus({ preventScroll: true }); }
  }
  $$('.dx-qz button', quiz).forEach(function (b) {
    b.addEventListener('click', function () {
      var qz = b.closest('.dx-qz');
      if (qz.dataset.fait) return;
      qz.dataset.fait = '1';
      reponses[qz.dataset.qz] = b.dataset.v;
      b.classList.add('choisi');
      setTimeout(function () { questionSuivante(qz.dataset.qz); }, calme ? 0 : 380);
    });
  });
  $('[data-passer]', quiz).addEventListener('click', function () { questionSuivante('lettre'); });

  function finir() {
    if (!lecture || !quizFini || !enCours) return;
    enCours = false;
    var d = lecture;
    var suite = Object.keys(reponses).length ? appeler({ action: 'completer', id: d.id, reponses: reponses }).catch(function () { return d; }) : Promise.resolve(d);
    suite.then(function (d2) { return attendre(500).then(function () { afficher(d2); }); });
  }

  function remettre(message) {
    clearInterval(tm); enCours = false;
    z.classList.remove('lit'); quiz.hidden = true; log.hidden = true; form.hidden = false;
    $$('.dx-pin').forEach(function (p) { p.className = 'dx-pin'; });
    $$('.sk.lu').forEach(function (s) { s.classList.remove('lu'); });
    if (message) { err.textContent = message; err.hidden = false; }
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    err.hidden = true;
    var p = profil();
    if (!hote(form.site.value)) { err.textContent = 'Indiquez l’adresse du site.'; err.hidden = false; form.site.focus(); return; }
    if (!p) { err.textContent = 'Choisissez le type de structure.'; err.hidden = false; $('[name=profil]').focus(); return; }
    var obj = $('[name=objectif]:checked');
    var corps = { action: 'lire', site: form.site.value.trim(), profil: p, habitants: p === 'commune' && habTouche ? habitants() : '', objectif: obj && !estPublic(p) ? obj.value : '', vacant: form.vacant.checked, _honey: form._honey.value };
    reponses = {}; lecture = null; quizFini = false; enCours = true;
    $$('.dx-qz', quiz).forEach(function (el) { el.hidden = el.dataset.qz !== 'rs_derniere'; delete el.dataset.fait; });
    $$('.dx-qz button.choisi', quiz).forEach(function (b) { b.classList.remove('choisi'); });
    $('.dx-quiz-b', quiz).hidden = false; quiz.classList.remove('fini');
    form.hidden = true; quiz.hidden = false; z.classList.add('lit');
    if (z.getBoundingClientRect().top < 0) defile(z);
    compter('lancement');
    var i = 0; etape(0);
    tm = setInterval(function () { if (i < ETAPES.length - 1) etape(++i); }, calme ? 300 : 1100);
    var t0 = Date.now();
    appeler(corps).then(function (d) {
      return attendre(Math.max(0, 2800 - (Date.now() - t0))).then(function () {
        clearInterval(tm);
        etape(ETAPES.length - 1);
        $$('.dx-pin').forEach(function (pin) { pin.classList.add('on'); });
        $('[data-etat]', quiz).textContent = quizFini ? 'Lecture terminée, bilan en préparation…' : 'Lecture terminée : vos réponses complètent le bilan';
        $('.dx-quiz-p i', quiz).style.setProperty('--v', '100%');
        quiz.classList.add('fini');
        lecture = d; finir();
      });
    }).catch(function (x) { remettre(x.message || 'Le diagnostic n’a pas abouti. Réessayez dans quelques minutes.'); });
  });

  /* ---------- 3. bilan ---------- */
  var ETATS = { ok: 'À jour', moyen: 'À surveiller', alerte: 'À reprendre', neutre: 'Pour information' };
  var COUL = { ok: 'var(--dx-ok)', moyen: 'var(--dx-moyen)', alerte: 'var(--dx-alerte)', neutre: 'var(--dx-neutre)' };
  var ICO = { actu: 'dx-actu', agenda: 'ca', reseaux: 'dx-rs', lettre: 'dx-mail', bulletin: 'dx-actu', recrutement: 'dx-recrut' };
  var ORDRE_K = ['actu', 'agenda', 'reseaux', 'lettre', 'bulletin', 'recrutement'];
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
    if (c.cle === 'lettre') return '<p class="dx-nl" aria-hidden="true"><span>' + ico('dx-mail') + '</span></p>';
    if (c.cle === 'bulletin' && c.annee) return '<p class="dx-doc" aria-hidden="true"><s><i></i><i></i><i></i><i></i></s><b>' + esc(c.annee) + '</b></p>';
    return '';
  }
  function texte(c) {
    if (c.cle === 'agenda' && c.date) return '';
    return '<p>' + esc(c.texte) + (c.source ? ' <a class="lien" href="' + esc(c.source) + '" target="_blank" rel="noopener nofollow">Voir la page</a>' : '') + '</p>';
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
    requestAnimationFrame(function pas(t) { if (!t0) t0 = t; var k = Math.min((t - t0) / dur, 1); el.textContent = nf(Math.round(fin * (1 - Math.pow(1 - k, 3)))); if (k < 1) requestAnimationFrame(pas); });
  }
  function mailForm(d, court) {
    var pub = estPublic(d.profil);
    if (d.envoye) return '<div class="dx-mailf envoye"><div class="dx-merci"><div><p><b>Le bilan vous a été envoyé par mail.</b></p><p class="mu">Avec notre proposition pour démarrer.</p></div></div></div>';
    return '<div class="dx-mailf">' + (court ? '<h3>Recevez ce bilan et notre proposition</h3>' : '<h3>Recevez le bilan complet par mail</h3><p>Le détail par canal, vos priorités et une proposition pour démarrer avec Fill, à transmettre ' + (pub ? 'aux élus ou à la direction' : 'à votre équipe') + '.</p>')
      + '<form novalidate data-mail><label class="sr" for="dx-m' + (court ? 1 : 2) + '">Adresse e-mail</label><input id="dx-m' + (court ? 1 : 2) + '" type="email" name="email" autocomplete="email" placeholder="votre@adresse.fr" required><button class="bt" type="submit"><span>Recevoir le bilan</span> <span class="ar"><svg class="i"><use href="#ar"/></svg></span></button></form>'
      + '<p class="mu">Un seul mail, aucun autre envoi automatique.</p></div>';
  }
  function confettis(el) {
    if (calme) return;
    var c = document.createElement('div'); c.className = 'dx-conf'; c.setAttribute('aria-hidden', 'true');
    var cols = ['#B8A4FF', '#FF8A6B', '#2F8F5B', '#D99A12', '#F8F5F2'];
    for (var i = 0; i < 26; i++) {
      var a = Math.random() * Math.PI * 2, r = 80 + Math.random() * 160;
      var p = document.createElement('i');
      p.style.cssText = '--c:' + cols[i % cols.length] + ';--x:' + Math.round(Math.cos(a) * r) + 'px;--y:' + Math.round(Math.sin(a) * r - 40) + 'px;--r:' + Math.round(Math.random() * 540) + 'deg;--d:' + (Math.random() * 0.15).toFixed(2) + 's';
      c.appendChild(p);
    }
    el.appendChild(c); setTimeout(function () { c.remove(); }, 1600);
  }
  function brancherMail(d) {
    $$('form[data-mail]').forEach(function (f) {
      f.addEventListener('submit', function (e) {
        e.preventDefault();
        var m = f.email.value.trim(), carte = f.closest('.dx-mailf'), bt = f.querySelector('button'), sp = bt.querySelector('span');
        $$('.dx-err', carte).forEach(function (x) { x.remove(); });
        if (!/^[^@\s]+@[^@\s]+\.[^@\s]{2,}$/.test(m)) { f.insertAdjacentHTML('afterend', '<p class="dx-err" role="alert">Cette adresse e-mail ne semble pas valide.</p>'); f.email.focus(); return; }
        bt.disabled = true; sp.textContent = 'Envoi…';
        appeler({ action: 'envoyer', id: d.id, email: m }).then(function () {
          d.envoye = true; compter('mail');
          $$('.dx-mailf').forEach(function (k) {
            k.classList.add('envoye');
            k.innerHTML = '<div class="dx-merci"><div><p><b>C’est envoyé à ' + esc(m) + '.</b></p><p class="mu">Le bilan complet et notre proposition arrivent dans quelques instants. Pensez à regarder les indésirables.</p></div></div>';
          });
          confettis(carte);
        }).catch(function (x) { bt.disabled = false; sp.textContent = 'Recevoir le bilan'; f.insertAdjacentHTML('afterend', '<p class="dx-err" role="alert">' + esc(x.message) + '</p>'); });
      });
    });
  }

  function afficher(d) {
    clearInterval(tm);
    var cs = (d.constats || []).slice().sort(function (a, b) { return ORDRE_K.indexOf(a.cle) - ORDRE_K.indexOf(b.cle); });
    var f = formule(d.formule.id);
    var le = new Date(d.le).toLocaleDateString('fr-FR', { day: 'numeric', month: 'long', year: 'numeric' }).replace(/^1 /, '1er ');
    var h = (d.url || d.site).replace(/^https?:\/\//, '').replace(/\/$/, '');
    var lienD = location.origin + location.pathname + '?d=' + encodeURIComponent(d.id);
    urlV.textContent = h.replace(/^www\./, ''); urlV.classList.add('plein');
    $('[data-z-l]').textContent = estPublic(d.profil) ? (d.profil === 'structure' ? 'Magazine' : 'Bulletin') : 'Carrières';
    var num = {};
    cs.forEach(function (c, i) { num[c.cle === 'recrutement' ? 'bulletin' : c.cle] = { n: i + 1, etat: c.etat }; });
    $$('.dx-pin').forEach(function (p) { var k = num[p.dataset.p]; p.className = 'dx-pin' + (k ? ' on ' + k.etat : ''); if (k) p.textContent = k.n; });
    $$('.sk.lu').forEach(function (s) { s.classList.remove('lu'); });
    z.classList.remove('lit'); z.classList.add('fini');
    form.hidden = true; quiz.hidden = true; log.hidden = true;

    /* résumé */
    var nb = { ok: 0, moyen: 0, alerte: 0, neutre: 0 };
    cs.forEach(function (c) { nb[c.etat] = (nb[c.etat] || 0) + 1; });
    sum.innerHTML = '<div><p class="n">Bilan du ' + esc(le) + '</p><h2 class="d" tabindex="-1">' + esc(d.nom || d.titre || h) + '</h2>'
      + '<p class="dx-site"><a class="lien" href="' + esc(d.url || d.site) + '" target="_blank" rel="noopener nofollow">' + esc(h) + '</a></p></div>'
      + '<div class="dx-ring"><div class="dx-ring-c">' + anneau(cs) + '<b><span>' + nb.ok + '<small>sur ' + cs.length + ' à jour</small></span></b></div><ul class="dx-leg">'
      + ['ok', 'moyen', 'alerte', 'neutre'].filter(function (k) { return nb[k]; }).map(function (k) { return '<li><i style="background:' + COUL[k] + '"></i><b>' + nb[k] + '</b> ' + ETATS[k].toLowerCase() + '</li>'; }).join('') + '</ul></div>'
      + mailForm(d, true)
      + '<p class="dx-sum-a"><a class="lien" href="#dx-r" data-voir>Voir le détail <svg class="i"><use href="#ar"/></svg></a><button type="button" class="lien" data-copier>Copier le lien <svg class="i"><use href="#li"/></svg></button><button type="button" class="lien" data-autre>Un autre site <svg class="i"><use href="#al"/></svg></button></p>';
    sum.hidden = false;

    /* canaux */
    var html = '<h2 class="dx-h d" id="dx-rt">Canal par <span class="it">canal</span></h2><ol class="dx-c">';
    cs.forEach(function (c, i) {
      html += '<li class="dx-k ' + esc(c.etat) + (c.cle === 'actu' ? ' large' : '') + '" data-k="' + esc(c.cle === 'recrutement' ? 'bulletin' : c.cle) + '" style="--k:' + i + '">'
        + '<div class="dx-k-h"><span class="ic">' + ico(ICO[c.cle] || 'ok') + '</span><h3>' + esc(c.titre) + '</h3><span class="num" aria-hidden="true">' + (i + 1) + '</span></div>'
        + '<div class="dx-tags"><span class="dx-e"><i aria-hidden="true"></i>' + esc(ETATS[c.etat] || '') + '</span>' + (c.declare ? '<span class="dx-decl">Selon vos réponses</span>' : '') + '</div>'
        + visuel(c) + texte(c) + '</li>';
    });
    html += '</ol>';

    /* priorités */
    var pr = d.priorites || [];
    if (pr.length) html += '<h2 class="dx-h d">' + (pr.length > 1 ? 'Vos ' + pr.length + ' priorités' : 'Votre priorité') + ' <span class="it">prises en charge par Fill</span></h2><ol class="dx-pri">'
      + pr.map(function (p, i) { return '<li style="--k:' + i + '"><h3>' + esc(p.titre) + '</h3><p>' + esc(p.texte) + '</p></li>'; }).join('') + '</ol>';

    /* formule */
    var io = ORDRE.indexOf(d.formule.id);
    html += '<div class="dx-f"><div><p class="n">La formule proposée</p><p class="dx-fn d">' + esc(f.nom) + '</p>'
      + '<p class="dx-px"><b data-prix="' + f.prix + '">' + nf(f.prix) + '</b><span>' + esc(f.par) + '</span></p>'
      + '<div class="dx-ech" aria-hidden="true">' + ['Essentiel', 'Régulier', 'Soutenu', 'Relais'].map(function (n, i) { return '<span class="' + (i === io ? 'ici' : i < io && io < 3 ? 'av' : '') + '">' + n + '</span>'; }).join('') + '</div>'
      + '<p>' + esc(d.formule.raison) + '</p>'
      + (f.mois ? '<p>Par exemple, un mois avec Fill : ' + esc(f.mois) + '.</p>' : '')
      + (d.rattrapage ? '<p>Le premier mois peut être consacré au rattrapage du site : actualités, agenda, page d’accueil.</p>' : '')
      + '<p class="mu">' + esc(f.detail) + ' TVA non applicable, franchise en base.</p></div>'
      + '<div class="dx-a"><a class="bt" href="../contact/" data-cal>Prendre rendez-vous <span class="ar"><svg class="i"><use href="#ca"/></svg></span></a>'
      + '<a class="bt cl" href="../diagnostic/">Affiner mon besoin <span class="ar"><svg class="i"><use href="#ar"/></svg></span></a>'
      + '<a class="lien" href="' + f.lien + '">' + esc(f.lienT) + ' <svg class="i"><use href="#ar"/></svg></a></div></div>';
    if (window.FILL_MOIS) html += window.FILL_MOIS(d, estPublic(d.profil));
    html += mailForm(d, false);
    html += '<p class="note">Lien de ce bilan valable 60 jours.</p>';
    res.innerHTML = html;
    res.hidden = false;
    res.classList.remove('vu');
    try { history.replaceState(null, '', '?d=' + encodeURIComponent(d.id)); } catch (e) {}

    requestAnimationFrame(function () { requestAnimationFrame(function () {
      $$('circle[data-seg]', sum).forEach(function (c) { c.setAttribute('stroke-dasharray', c.dataset.seg); });
    }); });
    var montrer = function () { if (res.classList.contains('vu')) return; res.classList.add('vu'); var b = $('[data-prix]', res); if (b) setTimeout(function () { compte(b, +b.dataset.prix); }, calme ? 0 : 900); };
    if ('IntersectionObserver' in window && !calme) { var ob = new IntersectionObserver(function (e) { if (e.some(function (x) { return x.isIntersecting; })) { montrer(); ob.disconnect(); } }, { rootMargin: '0px 0px -12% 0px' }); ob.observe(res); setTimeout(montrer, 3000); } else montrer();

    brancherMail(d);
    $('[data-copier]', sum).addEventListener('click', function () {
      var t = document.getElementById('toast');
      var ok = function () { if (t) { t.textContent = 'Lien du bilan copié'; t.classList.add('on'); setTimeout(function () { t.classList.remove('on'); }, 2200); } };
      if (navigator.clipboard) navigator.clipboard.writeText(lienD).then(ok, function () { prompt('Lien du bilan', lienD); }); else prompt('Lien du bilan', lienD);
    });
    $('[data-autre]', sum).addEventListener('click', recommencer);
    $('[data-voir]', sum).addEventListener('click', function (e) { e.preventDefault(); montrer(); defile(res); });
    $$('.dx-pin').forEach(function (p) { p.onclick = function () { var k = $('[data-k="' + p.dataset.p + '"]', res); if (!k) return; montrer(); defile(k, 'center'); k.classList.add('vise'); setTimeout(function () { k.classList.remove('vise'); }, 1600); }; p.style.cursor = 'pointer'; });
    compter('resultat/' + d.formule.id);
    $('h2', sum).focus({ preventScroll: true });
    var r = sum.getBoundingClientRect();
    if (r.top < 60 || r.top > innerHeight * .6) defile(innerWidth < 900 ? sum : z);
  }

  function recommencer() {
    sum.hidden = true; res.hidden = true; res.innerHTML = ''; form.hidden = false; quiz.hidden = true; log.hidden = true;
    z.classList.remove('fini', 'lit');
    $$('.dx-pin').forEach(function (p) { p.className = 'dx-pin'; p.onclick = null; p.style.cursor = ''; });
    try { history.replaceState(null, '', location.pathname); } catch (e) {}
    majUrl(); majProfil(false);
    form.site.focus();
  }

  function appeler(corps) {
    return fetch(FN, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(corps) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { if (!r.ok) throw new Error(j.erreur || 'Le diagnostic n’a pas abouti. Réessayez dans quelques minutes.'); return j; }); });
  }

  /* lien partagé : ?d=identifiant */
  var id = (q.get('d') || '').replace(/[^a-z0-9]/g, '').slice(0, 16);
  if (id) {
    form.hidden = true; log.hidden = false; z.classList.add('lit');
    $$('li', log).forEach(function (l, k) { l.className = k < 2 ? 'fait' : k === 2 ? 'en' : ''; });
    appeler({ action: 'voir', id: id }).then(function (d) {
      if (!estPublic(d.profil)) document.documentElement.dataset.cible = 'e';
      afficher(d);
    }).catch(function (x) { remettre(x.message); });
  }
})();
