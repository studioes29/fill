/* « Votre premier mois » : sous le bilan du diagnostic express, le calendrier du mois suivant et une publication
   mise en page aux couleurs relevées sur le site. Appelé par dx.js (window.FILL_MOIS). Trois provenances, toujours dites :
   « Sur votre site » (événement relevé), « Temps fort » (calendrier type de t.js), « Rythme » (rendez-vous réguliers). */
(function () {
  'use strict';
  var esc = function (t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var RYTHME = { essentiel: 2, regulier: 3, soutenu: 5, relais: 4 };
  var FAIT = { pub: 'Publication', pa: 'Actualité et publication', aff: 'Affiche et publications', news: 'Lettre d’information', cp: 'Communiqué', prog: 'Programme et publication', bul: 'Bulletin', photo: 'Reportage photo', vx: 'Carte de vœux', salon: 'Kakémono et publication', rec: 'Offre d’emploi' };
  function lum(h) { var c = [1, 3, 5].map(function (i) { var v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; }
  function sur(h) { var l = lum(h); return (l + .05) / .0603 > 1.05 / (l + .05) ? '#1A1A1A' : '#FFFFFF'; }
  function contraste(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }

  window.FILL_MOIS = function (d, pub) {
    var auj = new Date(), m = new Date(auj.getFullYear(), auj.getMonth() + 1, 1), an = m.getFullYear(), mo = m.getMonth(), nbj = new Date(an, mo + 1, 0).getDate();
    var jour = function (n) { return new Date(an, mo, n, 12); };
    var nomM = m.toLocaleDateString('fr-FR', { month: 'long' }), pris = {}, l = [];
    var pose = function (j, t, q, src) { if (j < 1 || j > nbj || pris[j]) return; pris[j] = 1; l.push({ j: j, t: t, q: q, src: src }); };
    (d.evenements || []).forEach(function (e) { var x = new Date(e.date + 'T12:00:00'); if (x.getFullYear() === an && x.getMonth() === mo) pose(x.getDate(), e.titre, 'Annonce, rappel et retour', 'site'); });
    var ag = (d.constats || []).filter(function (c) { return c.cle === 'agenda' && c.date; })[0];
    if (ag) { var a = new Date(ag.date + 'T12:00:00'); if (a.getFullYear() === an && a.getMonth() === mo) pose(a.getDate(), 'Prochain rendez-vous de votre agenda', 'Annonce, rappel et retour', 'site'); }
    var T = window.FILL_TF && window.FILL_TF[pub ? 'c' : 'e'];
    if (d.profil === 'association' || (d.profil !== 'commune' && pub)) T = null;
    ((T && T[mo + 1]) || []).forEach(function (e) { pose(e[0], e[1], FAIT[e[2]] || 'Publication', 'tf'); });
    // rendez-vous réguliers, les mardis et jeudis libres, selon le volume de la formule
    var idees = pub ? [['L’agenda de la semaine', 'Publication'], ['Un service, un visage', 'Publication'], ['Infos pratiques', 'Actualité et publication'], ['La vie locale en images', 'Publication'], ['La lettre du mois', 'Lettre d’information']]
      : [['Dans l’atelier', 'Publication'], ['Une question de client', 'Actualité et publication'], ['Un projet terminé', 'Publication'], ['L’équipe au travail', 'Publication'], ['La lettre du mois', 'Lettre d’information']];
    var n = RYTHME[d.formule.id] || 3, k = 0;
    if (n < 5) idees.splice(n - 1, idees.length - n);
    var pas = Math.floor(nbj / idees.length);
    idees.forEach(function (x, i) { for (var j = 3 + i * pas; j < 3 + (i + 1) * pas; j++) { var w = jour(j).getDay(); if ((w === 2 || w === 4) && !pris[j]) { pose(j, x[0], x[1], 'ry'); k++; break; } } });
    l.sort(function (x, y) { return x.j - y.j; });
    if (!l.length) return '';

    var vedette = l.filter(function (e) { return e.src === 'site' && !/^Prochain rendez/.test(e.t); })[0] || l.filter(function (e) { return e.src === 'tf'; })[0] || l[0];
    var cs = (d.couleurs || []).filter(function (c) { return /^#[0-9a-f]{6}$/i.test(c); });
    var c1 = cs[0] || '#1A1A1A', c2 = cs.filter(function (c) { return c !== c1 && contraste(c, c1) >= 2.2; })[0] || (cs.length ? sur(c1) : '#B8A4FF');
    var nom = d.nom || d.titre || '', court = nom.split(/\s[|:·-]\s|,\s/)[0].slice(0, 42);
    var libelle = { site: 'Sur votre site', tf: 'Temps fort', ry: 'Rythme' };
    return '<section class="pmx" id="premier-mois" aria-labelledby="pmx-t"><h2 class="dx-h d" id="pmx-t">Votre premier mois <span class="it">déjà prêt</span></h2>'
      + '<div class="pmx-g"><div><p class="pmx-m">' + esc(nomM.charAt(0).toUpperCase() + nomM.slice(1)) + ' ' + an + '</p><ol class="pmx-l">'
      + l.map(function (e) { return '<li class="' + e.src + '"><span class="pmx-j"><b>' + e.j + '</b>' + esc(jour(e.j).toLocaleDateString('fr-FR', { weekday: 'short' }).replace('.', '')) + '</span><span><b>' + esc(e.t) + '</b><small>' + esc(e.q) + '</small></span><em>' + libelle[e.src] + '</em></li>'; }).join('') + '</ol></div>'
      + '<figure class="pmx-p"><div class="pmx-v" style="--a:' + c1 + ';--b:' + c2 + ';--t:' + sur(c1) + '" role="img" aria-label="Publication d’exemple : ' + esc(vedette.t) + '"><span class="pmx-n">' + vedette.j + '</span><p>' + esc(vedette.t) + '</p><i>' + esc(jour(vedette.j).toLocaleDateString('fr-FR', { weekday: 'long', day: 'numeric', month: 'long' }).replace(/ 1 /, ' 1er ')) + '</i><s></s><strong>' + esc(court) + '</strong></div>'
      + '<figcaption>' + (cs.length ? 'Une publication d’essai, aux couleurs relevées sur votre site.' : 'Une publication d’essai. Vos couleurs n’ont pas pu être lues : elles viendront de votre charte.') + '</figcaption></figure></div>'
      + '<p class="pmx-b"><a class="bt" href="../demande/?besoin=abonnement&amp;bilan=' + encodeURIComponent(d.id) + '">Démarrer avec ce mois <span class="ar"><svg class="i"><use href="#ar"/></svg></span></a></p>'
      + '<p class="note">Les temps forts et le rythme sont des propositions, à remplacer par vos dates. Rien n’est publié sans votre accord.</p></section>';
  };
})();
