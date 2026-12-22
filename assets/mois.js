/* La publication du bilan : un vrai sujet lu sur le site du visiteur, mis en page à ses couleurs, avec son texte et son calendrier.
   Aucune date ni aucun événement inventé : sans sujet daté, la section ne s'affiche pas. Appelé par bilan.js (window.FILL_MOIS). */
(function () {
  'use strict';
  var N = '\u00a0', J = 864e5;
  var esc = function (t) { return String(t == null ? '' : t).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  var plat = function (t) { return String(t).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/œ/g, 'oe'); };
  var d0 = function (s) { return new Date(s.slice(0, 10) + 'T12:00:00'); };
  var fr = function (d, o) { return d.toLocaleDateString('fr-FR', o || { weekday: 'long', day: 'numeric', month: 'long' }).replace(/(^| )1 (?=[a-zéû])/, '$11er '); };

  /* couleurs : contraste garanti entre le fond, le dessin et le texte */
  function lum(h) { var c = [1, 3, 5].map(function (i) { var v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]; }
  function ct(a, b) { var x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); }
  function mele(a, b, t) { return '#' + [1, 3, 5].map(function (i) { var x = parseInt(a.slice(i, i + 2), 16), y = parseInt(b.slice(i, i + 2), 16); return Math.round(x + (y - x) * t).toString(16).padStart(2, '0'); }).join(''); }
  function palette(cs) {
    cs = (cs || []).filter(function (c) { return /^#[0-9a-f]{6}$/i.test(c); });
    var a = cs[0] || '#2B2440', b = [2.7, 1.9].reduce(function (r, m) { return r || cs.filter(function (c) { return c !== a && ct(c, a) >= m; })[0]; }, null), cl = '#FBF7F0', fo = '#17151A';
    var t = ct(cl, a) >= 4.5 ? cl : ct(fo, a) >= 4.5 ? fo : null;
    if (!t) { while (ct(cl, a) < 4.6) a = mele(a, '#000000', .08); t = cl; }
    if (!b || ct(b, a) < 1.9) b = t === cl ? mele(a, '#FFFFFF', .62) : mele(a, '#000000', .5);
    return { a: a, b: b, c: mele(a, t === cl ? '#000000' : '#FFFFFF', .24), t: t, p: cl, lu: cs.length > 0 };
  }

  /* un sujet, une idée graphique : le dessin naît du thème, jamais d'un gabarit commun */
  var arc = function (x, y, r, o) { return '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" ' + o + '/>'; }, bcl = function (n, f) { var s = ''; for (var i = 0; i < n; i++) s += f(i); return s; };
  var TH = [
    { k: 'voeux', re: /voeux|nouvel(le)? an/, a: 'Une nouvelle année, ça se commence ensemble.', haut: 1, d: function (c, j) { // le jour se lève sur l'horizon
      return '<clipPath id="vx"><path d="M0 0H800V560H0z"/></clipPath><circle cx="400" cy="560" r="330" fill="' + c.b + '"/><g clip-path="url(#vx)"><text x="400" y="575" text-anchor="middle" font-size="430" fill="' + c.a + '" class="gd">' + j + '</text></g><path d="M0 560H800V1000H0z" fill="' + c.c + '"/>' + bcl(4, function (i) { var w = 300 - i * 62; return '<rect x="' + (400 - w) + '" y="' + (588 + i * 34) + '" width="' + w * 2 + '" height="' + (15 - i * 2) + '" rx="7" fill="' + c.b + '"/>'; }); } },
    { k: 'don', re: /don (du|de) sang|collecte de sang/, a: 'Il suffit d’un bras tendu.', d: function (c) { return '<path d="M500-110C620 80 760 210 760 390A260 260 0 0 1 240 390C240 210 380 80 500-110z" fill="' + c.b + '"/><path d="M322 392a180 180 0 0 0 128 172" fill="none" stroke="' + c.a + '" stroke-width="30" stroke-linecap="round"/>'; } },
    { k: 'loto', re: /\bloto\b|bingo|tombola/, a: 'Vos jetons sont prêts' + N + '?', d: function (c, j) { var s = '', q = +j; for (var y = 0; y < 4; y++) for (var x = 0; x < 5; x++) { var n = y * 5 + x === 7 ? q : ((y * 23 + x * 17 + 4) % 89) + 1, on = y * 5 + x === 7; s += '<circle cx="' + (80 + x * 160) + '" cy="' + (70 + y * 160) + '" r="70" fill="' + (on ? c.b : c.c) + '"/><text x="' + (80 + x * 160) + '" y="' + (94 + y * 160) + '" text-anchor="middle" font-size="70" class="gd" fill="' + (on ? c.a : c.t) + '" opacity="' + (on ? 1 : .55) + '">' + n + '</text>'; } return s; } },
    { k: 'marche', re: /\bmarche(s)?\b(?!.*(publi|nordique|a pied|aux flambeaux|aux lampions))|braderie|brocante|vide[- ]grenier|foire/, a: 'Cabas sous le bras.', d: function (c) { return bcl(6, function (i) { return '<path d="M' + i * 134 + '-10h134v390a67 67 0 0 1-134 0z" fill="' + (i % 2 ? c.p : c.b) + '"/>'; }) + '<path d="M0-10H800V60H0z" fill="' + c.c + '"/>'; } },
    { k: 'lampions', re: /lampion|flambeaux|lumiere|illumination|feu d.artifice/, a: 'À la tombée du jour.', d: function (c) { return '<path d="M-20 90C200 250 560 250 820 40" fill="none" stroke="' + c.t + '" stroke-width="7"/>' + [[110, 168, 92], [330, 216, 128], [590, 176, 108]].map(function (l) { return '<path d="M' + l[0] + ' ' + (l[1] - 8) + 'v50" stroke="' + c.t + '" stroke-width="7"/><ellipse cx="' + l[0] + '" cy="' + (l[1] + 40 + l[2]) + '" rx="' + l[2] * .92 + '" ry="' + l[2] + '" fill="' + c.b + '"/>' + bcl(3, function (i) { return '<ellipse cx="' + l[0] + '" cy="' + (l[1] + 40 + l[2]) + '" rx="' + l[2] * (.2 + i * .25) + '" ry="' + l[2] + '" fill="none" stroke="' + c.a + '" stroke-width="5"/>'; }); }).join(''); } },
    { k: 'cine', re: /\bcine|projection|\bfilm|court[- ]metrage/, a: 'Une séance à voir ensemble.', d: function (c) { return '<path d="M-10 60L800-120V640L-10 340z" fill="' + c.b + '"/><circle cx="-20" cy="200" r="150" fill="' + c.c + '"/>' + bcl(5, function (i) { return '<rect x="' + (170 + i * 135) + '" y="560" width="106" height="130" rx="42" fill="' + c.c + '"/>'; }); } },
    { k: 'musique', re: /concert|musi|\bjazz|chorale|choeur|fest[- ]noz|bagad|orchestre|chanson|\bdj\b/, a: 'À écouter sur place, évidemment.', d: function (c) { return arc(560, 250, 430, 'fill="' + c.c + '"') + bcl(5, function (i) { return arc(560, 250, 400 - i * 48, 'fill="none" stroke="' + c.a + '" stroke-width="7"'); }) + arc(560, 250, 150, 'fill="' + c.b + '"') + arc(560, 250, 24, 'fill="' + c.a + '"'); } },
    { k: 'spectacle', re: /spectacle|theatre|cirque|danse|humour|marionnette|magie|\bcie\b|compagnie|representation/, a: 'Ce jour-là, on éteint les écrans.', d: function (c) { return bcl(7, function (i) { return '<path d="M' + (i * 120 - 20) + '-10h120v560c0 50-120 50-120 0z" fill="' + (i % 2 ? c.b : mele(c.b, c.a, .28)) + '"/>'; }) + '<path d="M250 900L340-10H470L620 900z" fill="' + c.p + '" opacity=".34"/>'; } },
    { k: 'lecture', re: /lecture|\bconte|\blivre|mediatheque|bibliotheque|auteur|litterair|histoires|bebe[- ]lecteur/, a: 'On s’installe, on écoute.', d: function (c) { var x = -30, l = [[96, 520, c.b], [70, 440, c.p], [120, 560, c.c], [58, 480, c.b], [104, 400, c.p], [84, 540, c.b]], s = ''; l.forEach(function (b, i) { s += '<rect x="' + x + '" y="' + (660 - b[1]) + '" width="' + b[0] + '" height="' + b[1] + '" fill="' + b[2] + '"/><rect x="' + x + '" y="' + (700 - b[1]) + '" width="' + b[0] + '" height="' + (i % 2 ? 14 : 46) + '" fill="' + c.a + '"/>'; x += b[0] + 7; }); return s + '<g transform="rotate(-13 ' + (x + 118) + ' 660)"><rect x="' + (x + 118) + '" y="190" width="92" height="470" fill="' + c.c + '"/><rect x="' + (x + 118) + '" y="236" width="92" height="54" fill="' + c.b + '"/></g>'; } },
    { k: 'expo', re: /exposition|\bexpo\b|patrimoine|musee|visite|chateau|vernissage|archives/, a: 'Prenez le temps de regarder.', d: function (c) { return bcl(5, function (i) { var w = 390 - i * 74; return '<path d="M' + (430 - w) + ' 700V' + (330 - i * 8) + 'a' + w + ' ' + w + ' 0 0 1 ' + w * 2 + ' 0V700z" fill="' + [c.c, c.b, c.a, c.p, c.b][i] + '"/>'; }); } },
    { k: 'atelier', re: /atelier|stage|fabrication|creati|couture|poterie|cuisine|crepes|bricol|decoration/, a: 'À vous de mettre la main à la pâte.', d: function (c) { var dech = function (y, h, f) { var p = 'M-10 ' + y, x = -10, i = 0; while (x < 820) { x += 9 + (i * 37 % 19); p += 'L' + x + ' ' + (y + Math.sin(i * .31 + y) * 16 + ((i * 53) % 17) - 8).toFixed(1); i++; } return '<path d="' + p + 'V' + (y + h) + 'H-10z" fill="' + f + '"/>'; }; return dech(60, 700, c.c) + dech(190, 600, c.b) + dech(330, 500, c.p) + dech(455, 400, c.a); } },
    { k: 'sport', re: /sport|course|\btrail|randonn|marche nordique|running|balade|velo|cyclo|tournoi|match|yoga|gym|foulee/, a: 'Baskets aux pieds.', d: function (c) { return bcl(6, function (i) { return '<path d="M-40 ' + (640 - i * 78) + 'H330A' + (40 + i * 78) + ' ' + (40 + i * 78) + ' 0 0 0 330 ' + (560 - i * 78 - 2 * 0 - (40 + i * 78) * 0) + '" fill="none" stroke="none"/>'; }) + bcl(6, function (i) { return arc(250, 640, 150 + i * 92, 'fill="none" stroke="' + (i === 2 ? c.b : c.c) + '" stroke-width="' + (i === 2 ? 78 : 74) + '"'); }); } },
    { k: 'reunion', re: /reunion|conseil municipal|conseil communautaire|concertation|permanence|conference|debat|rencontre|assemblee/, a: 'Venez avec vos questions.', d: function (c) { var s = ''; for (var r = 0; r < 5; r++) for (var i = 0, n = 6 + r * 3; i <= n; i++) { var g = Math.PI * i / n, R = 112 + r * 66; s += arc((400 - Math.cos(g) * R).toFixed(1), (500 - Math.sin(g) * R).toFixed(1), 23, 'fill="' + (r === 2 && i === 8 ? c.p : (r * 2 + i) % 3 ? mele(c.b, c.a, .55) : c.b) + '"'); } return s; } },
    { k: 'accueil', re: /nouveaux (arrivants|habitants)|forum|portes ouvertes|inauguration/, a: 'La porte est ouverte.', d: function (c) { return '<path d="M130-10H670V640H130z" fill="' + c.c + '"/><path d="M200 60H600V640H200z" fill="' + c.b + '"/><path d="M200 60L470 130V640H200z" fill="' + c.p + '"/>' + arc(425, 390, 17, 'fill="' + c.a + '"'); } },
    { k: 'noel', re: /noel|\bavent\b/, a: 'On y retrouve du monde.', d: function (c) { return [3, 2, 1, 0].map(function (i) { return '<path d="M400 ' + (-90 + i * 125) + 'L' + (590 + i * 72) + ' ' + (195 + i * 138) + 'Q400 ' + (250 + i * 138) + ' ' + (210 - i * 72) + ' ' + (195 + i * 138) + 'z" fill="' + (i % 2 ? c.c : c.b) + '"/>'; }).join('') + [[330, 160], [470, 190], [280, 318], [420, 350], [545, 322], [250, 455], [400, 492], [560, 462]].map(function (p) { return arc(p[0], p[1], 17, 'fill="' + c.p + '"'); }).join(''); } },
    { k: 'nature', re: /jardin|nature|\barbre|plante|fleur|dechet|recycl|environnement|littoral|foret/, a: 'Prenez l’air.', d: function (c) { return '<path d="M60 660C-60 260 260-40 820-60C840 420 520 700 60 660z" fill="' + c.b + '"/><path d="M60 660C260 440 460 240 700 60M250 470C240 340 270 260 320 180M250 470C390 480 480 460 580 400M410 320C410 230 440 160 480 110M410 320C520 320 600 300 680 250" fill="none" stroke="' + c.a + '" stroke-width="13" stroke-linecap="round"/>'; } },
    { k: 'enfants', re: /enfant|\bbebe|jeune|vacances|ecole|petite enfance|0-3 ans|ados/, a: 'Pour les petits, et ceux qui les accompagnent.', d: function (c) { return '<path d="M40 380h250v250H40z" fill="' + c.b + '"/>' + arc(430, 505, 125, 'fill="' + c.c + '"') + '<path d="M690 380L830 630H550z" fill="' + c.p + '"/><path d="M165 130h270v250H165z" fill="' + c.c + '"/><path d="M165 380a135 135 0 0 1 270 0z" fill="' + c.a + '"/>' + arc(560, 250, 128, 'fill="' + c.b + '"'); } },
    { k: 'fete', re: /fete|bal\b|carnaval|kermesse|repas|apero|gouter|festival|banquet/, a: 'Gardez la date.', d: function (c) { return bcl(3, function (r) { var y = 20 + r * 170; return '<path d="M-20 ' + y + 'C200 ' + (y + 130) + ' 600 ' + (y + 130) + ' 820 ' + y + '" fill="none" stroke="' + c.t + '" stroke-width="6"/>' + bcl(7, function (i) { var x = 10 + i * 118, k = (x + 45) / 800, h = y + 390 * k * (1 - k); return '<path d="M' + x + ' ' + (h - 4) + 'h92l-46 118z" fill="' + [c.b, c.p, c.c][(i + r) % 3] + '"/>'; }); }); } }
  ];
  var DEF = { k: 'date', a: 'Notez la date.', d: function (c, j) { return '<text x="' + (j > 9 ? 838 : 790) + '" y="560" text-anchor="end" font-size="' + (j > 9 ? 700 : 820) + '" class="gd" fill="' + c.b + '">' + j + '</text>'; } };
  var INFO = { k: 'info', a: '', d: function (c) { return '<path d="M-20 420L520 90V640L-20 520z" fill="' + c.b + '"/><path d="M520 60h70v610h-70z" fill="' + c.p + '"/>' + bcl(3, function (i) { return '<path d="M' + (650 + i * 62) + ' ' + (250 - i * 44) + 'Q' + (720 + i * 70) + ' 365 ' + (650 + i * 62) + ' ' + (480 + i * 44) + '" fill="none" stroke="' + c.b + '" stroke-width="26" stroke-linecap="round"/>'; }); } };
  var theme = function (t) { t = plat(t); return TH.filter(function (x) { return x.re.test(t); })[0]; };

  /* titre coupé en lignes équilibrées, petits mots jamais seuls en fin de ligne */
  function lignes(t, max) {
    var m = t.replace(/ /g, ' ').replace(/ ([a-zà-ü]{1,3}|[A-ZÀ]) /gi, function (x) { return ' ' + x.trim() + N; }).split(' '), l = [''], i;
    for (i = 0; i < m.length; i++) { var c = l[l.length - 1]; if (c && (c + ' ' + m[i]).length > max) l.push(m[i]); else l[l.length - 1] = c ? c + ' ' + m[i] : m[i]; }
    return l;
  }
  window.FILL_POST = function (s, cs, nom) { // s : {titre, debut, fin, heure, lieu, info}
    var c = palette(cs), d = d0(s.debut), th = s.info ? INFO : theme(s.titre) || DEF, t = s.titre.replace(/[«»“”]/g, '').replace(/\s*…$/, ''), T, L;
    if (t.length > 74) t = t.slice(0, 72).replace(/\s\S*$/, '') + '…';
    for (T = 116; T >= 52; T -= 6) { L = lignes(t, Math.floor(690 / (T * .5))); if (L.length <= (T > 80 ? 2 : 3) && Math.max.apply(0, L.map(function (x) { return x.length; })) * T * .5 <= 712) break; }
    var bas = 868, y0 = bas - (L.length - 1) * T * .94, q = s.info ? '' : s.fin && s.fin !== s.debut ? 'Du ' + fr(d, { day: 'numeric', month: 'long' }) + ' au ' + fr(d0(s.fin), { day: 'numeric', month: 'long' }) : fr(d) + (s.heure ? ', ' + s.heure : '');
    q = q.charAt(0).toUpperCase() + q.slice(1);
    return { th: th, pal: c, svg: '<svg class="po-v" viewBox="0 0 800 1000" role="img" aria-label="Publication : ' + esc(s.titre) + (q ? ', ' + esc(q) : '') + '"><rect width="800" height="1000" fill="' + c.a + '"/>' + '<g transform="translate(0 ' + Math.min(0, Math.round(y0 - T * 1.12 - 690)) + ')">' + th.d(c, d.getDate()) + '</g><path d="M0 ' + (y0 - T * 1.12) + 'H800V1000H0z" fill="' + c.a + '"/><g class="gd" font-size="' + T + '" fill="' + c.t + '">' + L.map(function (x, i) { return '<text x="44" y="' + (y0 + i * T * .94).toFixed(0) + '">' + esc(x) + '</text>'; }).join('') + '</g><g class="gt" font-size="31" fill="' + c.t + '"><text x="46" y="944">' + esc(q || nom) + '</text></g>' + (q && nom.length < 24 ? '<text class="gt" x="754" y="944" text-anchor="end" font-size="31" fill="' + c.t + '">' + esc(nom) + '</text>' : '') + '</svg>' };
  };

  window.FILL_MOIS = function (d) {
    var auj = new Date(); auj.setHours(12, 0, 0, 0);
    var dans = function (e) { return Math.round((d0(e.debut) - auj) / J); };
    var ev = (d.evenements || []).filter(function (e) { return e && e.debut && e.titre && dans(e) >= 1 && dans(e) <= 120; }), ac = (d.actus || []).filter(function (a) { return a && a.titre && a.date; });
    var note = function (e) { var n = dans(e); return (theme(e.titre) ? 3 : 0) + (n >= 6 ? 3 : 0) + (n <= 45 ? 1 : 0) + (e.heure ? 1 : 0) + (e.lieu ? 1 : 0) - (/#|\(H\/F\)/.test(e.titre) ? 2 : 0) - n / 200; };
    var pe = ((d.priorites || []).filter(function (p) { return p.cle === 'evenement'; })[0] || {}).lien;
    var v = (pe && ev.filter(function (e) { return e.lien === pe; })[0]) || ev.slice().sort(function (a, b) { return note(b) - note(a); })[0], a0 = ac.filter(function (a) { return !/H\/F|recrut|offre d.emploi/i.test(a.titre); })[0] || ac[0];
    if (!v && !a0) return '';
    var hote = (d.url || d.site || '').replace(/^https?:\/\/(www\.)?/, '').replace(/\/.*$/, ''), nom = (d.nom || '').replace(/^(commune|ville|mairie) (de |d’|d')/i, '') || (d.titre || '').split(/\s[|:·–-]\s|,\s/).filter(function (x) { return x.length > 2 && x.length < 24 && !/accueil|site officiel|bienvenue/i.test(x); })[0] || hote;
    var s = v || { titre: a0.titre, debut: a0.date, info: true }, P = window.FILL_POST(s, d.couleurs, nom), txt = [];
    if (v) {
      txt.push(P.th.k === 'expo' && v.fin && v.fin !== v.debut ? 'À voir jusqu’au ' + fr(d0(v.fin), { day: 'numeric', month: 'long' }) + '.' : P.th.a);
      var q = v.fin && v.fin !== v.debut ? 'Du ' + fr(d0(v.debut), { day: 'numeric', month: 'long' }) + ' au ' + fr(d0(v.fin), { day: 'numeric', month: 'long' }) : 'Rendez-vous ' + fr(d0(v.debut)) + (v.heure ? ' à' + N + v.heure.replace(/ /g, N) : '') + (v.lieu ? ', ' + v.lieu : '');
      txt.push(v.titre.replace(/\s*…$/, '') + '.', q + '.', 'Tous les détails sur ' + hote);
    } else txt.push(a0.titre.replace(/\s*…$/, '').replace(/([^.!?])$/, '$1.'), 'L’essentiel en une minute, à lire sur ' + hote);
    // le calendrier part de la vraie date
    var pas = [], jr = function (n) { var x = d0(v.debut); x.setDate(x.getDate() + n); return x; }, f2 = function (x) { return fr(x, { day: 'numeric', month: 'long' }); };
    if (v) {
      var n = dans(v); if (n >= 12) pas.push([f2(jr(-10)), 'L’annonce', 'Affiche, publication et actualité du site']); else pas.push([n > 2 ? 'Demain' : 'Aujourd’hui', 'L’annonce', 'Publication et actualité du site']);
      if (n > 3) pas.push([f2(jr(-1)), 'Le rappel', 'Publication courte, avec l’heure et le lieu']);
      pas.push([f2(jr(v.fin && v.fin !== v.debut ? Math.round((d0(v.fin) - d0(v.debut)) / J) + 1 : 1)), 'Le retour', 'Les photos, et la suite du programme']);
    }
    var autres = ev.filter(function (e) { return e !== v; }).slice(0, 3).map(function (e) { return [f2(d0(e.debut)), e.titre, e.lien]; }).concat(ac.filter(function (a) { return a !== a0 || v; }).slice(0, v ? 2 : 3).map(function (a) { return ['En ligne', a.titre, a.lien]; })).slice(0, 4);
    return '<section class="po" aria-labelledby="po-t"><h2 id="po-t">Votre prochaine publication<span class="re">' + (v ? 'un vrai rendez-vous de votre agenda' : 'une vraie actualité de votre site') + '</span></h2>'
      + '<div class="po-g"><figure>' + P.svg + '<figcaption>' + (P.pal.lu ? 'Composée pendant votre bilan, aux couleurs lues sur votre site. Une création Fill part de votre charte et de vos photos.' : 'Composée pendant votre bilan. Vos couleurs n’ont pas pu être lues' + N + ': une création Fill part de votre charte et de vos photos.') + '</figcaption></figure>'
      + '<div><div class="po-x"><b>' + esc(nom) + '</b>' + txt.map(function (t) { return '<p>' + esc(t) + '</p>'; }).join('') + '</div>'
      + (pas.length ? '<ol class="po-c">' + pas.map(function (p) { return '<li><span>' + esc(p[0]) + '</span><b>' + p[1] + '</b><small>' + p[2] + '</small></li>'; }).join('') + '</ol>' : '')
      + (autres.length ? '<div class="po-a"><h3>À relayer aussi</h3><ul>' + autres.map(function (x) { return '<li><span>' + esc(x[0]) + '</span><a href="' + esc(x[2]) + '" target="_blank" rel="noopener nofollow">' + esc(x[1]) + '</a></li>'; }).join('') + '</ul></div>' : '') + '</div></div>'
      + '<p class="po-b"><a class="bt" href="../demande/?besoin=abonnement&amp;bilan=' + encodeURIComponent(d.id) + '">Confier ce mois à Fill <span class="ar"><svg class="i"><use href="#ar"/></svg></span></a></p></section>';
  };
})();
