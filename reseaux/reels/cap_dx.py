import json
from outil import *
exec(open('exp_dx.py').read().split("s = serveur")[0].split("from outil import *")[1])
s = serveur('/home/claude/fill', 8802)
try:
    with sync_playwright() as p:
        b = navigateur(p); cx = mobile(b); pg = cx.new_page()
        pg.route('**/functions/v1/diagnostic', lambda r: (pg.wait_for_timeout(0), r.fulfill(status=200, content_type='application/json', body=json.dumps(D))))
        pg.route('**/*goatcounter*', lambda r: r.abort()); pg.route('**/gc.zgo.at/**', lambda r: r.abort())
        pg.goto('http://localhost:8802/diagnostic-express/'); pg.wait_for_timeout(1200)
        pg.add_style_tag(content='.hd-prog,.toast,.haut{display:none!important}html,body{overflow-x:hidden!important;max-width:100vw}')
        F = []
        def cap(n, full=False):
            f = 'cap/dx-%s.png' % n; pg.screenshot(path=f, full_page=full); F.append(f)
        pg.evaluate("document.querySelector('input[name=site]').scrollIntoView({block:'center'})"); pg.wait_for_timeout(400); cap('a0')
        for k, t in enumerate(['votre-', 'votre-commu', 'votre-commune.fr']):
            pg.fill('input[name=site]', t); pg.wait_for_timeout(150); cap('a%d' % (k + 1))
        pg.locator('label', has_text='Une commune').first.click(); pg.wait_for_timeout(300)
        pg.wait_for_timeout(500); print('visibles', pg.evaluate("[...document.querySelectorAll('main form label')].filter(e=>e.offsetParent).map(e=>e.innerText.slice(0,22).replace(/\\n/g,' ')).join(' | ')"))
        try: pg.locator('label:visible', has_text='Être à jour').first.click(timeout=1500)
        except Exception as e: print('objectif absent')
        pg.wait_for_timeout(300)
        pg.evaluate("document.querySelector('main form button[type=submit]').scrollIntoView({block:'center'})"); pg.wait_for_timeout(400); cap('b')
        pg.click('main form button[type=submit]'); pg.wait_for_timeout(700)
        print('après envoi', pg.url, pg.evaluate("[...document.querySelectorAll('main button')].filter(e=>e.offsetParent).map(e=>e.innerText.slice(0,28)).join(' | ')")[:600])
        pg.add_style_tag(content='.hd{visibility:hidden!important}')
        pg.evaluate("(()=>{const e=[...document.querySelectorAll('main *')].filter(x=>x.offsetParent&&/^Lecture|Fill lit/.test((x.innerText||'').trim())).pop();if(e)window.scrollTo(0,e.getBoundingClientRect().top+scrollY-150)})()"); pg.wait_for_timeout(1300); cap('c')
        # les trois questions
        for q, rep in enumerate(['Il y a 1 à 3 mois', '1 à 3', 'Non']):
            try:
                pg.locator('main button:visible', has_text=rep).first.click(timeout=1500); pg.wait_for_timeout(500); cap('q%d' % q)
            except Exception as e: print('question', q, str(e)[:80])
        pg.wait_for_timeout(4000); cap('r0')
        print(pg.url)
        pg.wait_for_timeout(1200)
        for n, sel in [('r1', '#dx-rt'), ('r2', '.dx-k:nth-child(3)'), ('r3', '.dx-pri'), ('r4', '.dx-f')]:
            pg.evaluate("(s)=>{const e=document.querySelector(s);if(e){window.scrollTo(0,e.getBoundingClientRect().top+scrollY-110)}}", sel); pg.wait_for_timeout(700); cap(n)
        cap('full', True)
        planche(F[:-1], 'cap/x-dx.jpg', col=6); b.close()
finally: s.terminate()
