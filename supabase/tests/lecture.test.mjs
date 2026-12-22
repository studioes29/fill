// node --test supabase/tests/lecture.test.mjs
import test from 'node:test'; import assert from 'node:assert/strict';
import { periode, liens, cartes, dateCarte, numeros, dernierNumero, propre, evenement } from '../functions/diagnostic/lecture.ts';
const A = '2026-12-22', p = (t, s) => { const d = periode(t, A, s); return d && [d.debut, d.fin]; };
test('dates telles que les sites les écrivent', () => {
  assert.deepEqual(p('Le 23 décembre .26'), ['2026-12-23', '2026-12-23']);
  assert.deepEqual(p('Du 01 décembre .26 au 31 décembre .26'), ['2026-12-01', '2026-12-31']);
  assert.deepEqual(p('18.12.2026', 'passe'), ['2026-12-18', '2026-12-18']);
  assert.deepEqual(p('Du sam. 19 décembre au dim. 03 janvier'), ['2026-12-19', '2027-01-03']);
  assert.deepEqual(p('12 > 14 mars'), ['2027-03-12', '2027-03-14']);
  assert.deepEqual(p('10 Oct 31 Déc Morsure'), ['2026-10-10', '2026-12-31']);
  assert.equal(p('Grève dans les écoles mardi 31 janvier'), null); // le 31 janvier 2027 est un dimanche : année passée
});
test('un formulaire « proposer un article » n’est pas un bulletin', () => {
  const pg = { url: 'https://x.fr/', html: '<a href="/mes-demarches/proposition-dun-article-pour-le-bulletin-municipal/">Proposer un article pour Skaer Mag</a><a href="/uploads/2026/06/Scaer-Mag-N%C2%B067-web.pdf">Télécharger</a><a href="/uploads/2025/03/Scaer-Mag-N%C2%B066-web.pdf">Télécharger</a>' };
  assert.equal(dernierNumero(numeros(pg, liens(pg))).nom, 'Scaer Mag n° 67');
});
test('l’agenda de l’accueil est lu', () => {
  const pg = { url: 'https://x.fr/', html: '<a href="/evenement/ceremonie-des-voeux/"><span>Le</span> <span>08</span> janvier .27 <h3>Cérémonie des vœux à la population</h3></a>' }, c = cartes(pg, liens(pg), 'agenda')[0];
  assert.equal(c.titre, 'Cérémonie des vœux à la population'); assert.equal(dateCarte(c, A, 'avenir').debut, '2027-01-08');
});
test('heure et lieu seulement s’ils suivent la date', () => {
  const e = evenement({ url: 'https://x.fr/e/', html: '<title>Vœux</title><meta property="og:description" content="La cérémonie aura lieu vendredi 8 janvier 2027, à 19h à l’Espace Youenn Gwernig."><h1>Vœux</h1><p>8 janvier 2027</p>' }, A);
  assert.equal(e.heure, '19 h'); assert.equal(e.lieu, 'Espace Youenn Gwernig');
});
test('titres présentables', () => assert.equal(propre('BALADE RAMASSAGE'), 'Balade ramassage'));
