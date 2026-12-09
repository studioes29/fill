import json, sys
from outil import *
D = {"id": "exemple2027", "le": "2027-01-12T09:00:00+01:00", "site": "https://www.votre-commune.fr/", "url": "https://www.votre-commune.fr/", "nom": "Votre commune", "titre": "Votre commune", "profil": "commune", "habitants": 3200,
 "constats": [
  {"cle": "actu", "date": "2026-09-18", "etat": "alerte", "jours": 116, "texte": "Publication la plus récente datée du 18 septembre 2026, il y a près de 4 mois. Un visiteur peut croire le site à l’arrêt.", "titre": "Actualités du site"},
  {"cle": "agenda", "etat": "alerte", "texte": "Aucun rendez-vous à venir dans l’agenda : le dernier événement annoncé est passé.", "titre": "Agenda"},
  {"cle": "reseaux", "etat": "moyen", "liste": [], "declare": True, "texte": "Dernière publication il y a 1 à 3 mois, 1 à 3 publications par mois.", "titre": "Réseaux sociaux"},
  {"cle": "lettre", "etat": "neutre", "texte": "Le site ne mentionne pas de lettre d’information.", "titre": "Lettre d’information"},
  {"cle": "bulletin", "etat": "ok", "texte": "Le dernier bulletin municipal en ligne date de décembre 2026.", "titre": "Bulletin ou magazine"}],
 "priorites": [{"cle": "actu", "titre": "Remettre le site à jour", "texte": "Actualités et agenda repris chaque semaine à partir de vos informations."}, {"cle": "reseaux", "titre": "Publier chaque semaine sur vos réseaux", "texte": "Texte et visuel adaptés à chaque compte, programmés après votre validation."}],
 "formule": {"id": "essentiel", "raison": "Pour une commune de cette taille, 15 unités par mois couvrent le site, l’agenda et une publication par semaine."}, "rattrapage": True}
s = serveur('/home/claude/fill', 8801)
try:
    with sync_playwright() as p:
        b = navigateur(p); cx = mobile(b); pg = cx.new_page(); errs = []
        pg.on('pageerror', lambda e: errs.append(str(e)[:200]))
        pg.route('**/functions/v1/diagnostic', lambda r: r.fulfill(status=200, content_type='application/json', body=json.dumps(D)))
        pg.route('**/*goatcounter*', lambda r: r.abort()); pg.route('**/gc.zgo.at/**', lambda r: r.abort())
        pg.goto('http://localhost:8801/diagnostic-express/'); pg.wait_for_timeout(1200)
        print(pg.evaluate("[...document.querySelectorAll('main form input, main form button, main form label')].map(e=>e.tagName+':'+(e.name||'')+':'+(e.type||'')+':'+(e.innerText||e.placeholder||'').slice(0,40)).join(' | ')")[:1500])
        F = []
        def cap(n): f = 'cap/x-dx-%s.png' % n; pg.screenshot(path=f); F.append(f)
        cap('0')
        pg.fill('input[name=site]', 'votre-commune.fr'); cap('1')
        if 'run' in sys.argv:
            pg.click('main form button[type=submit]'); pg.wait_for_timeout(800); cap('2')
            pg.wait_for_timeout(2500); cap('3')
            print(pg.evaluate("[...document.querySelectorAll('main button')].filter(e=>e.offsetParent).map(e=>e.innerText.slice(0,30)).join(' | ')")[:800])
        planche(F, 'cap/x-dx.jpg'); print(errs[:3]); b.close()
finally: s.terminate()
