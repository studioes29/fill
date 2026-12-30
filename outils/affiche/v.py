from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch()
    for w,h in((1440,900),(390,844)):
        pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1);er=[];pg.on('pageerror',lambda e:er.append(str(e)));pg.goto('file:///home/claude/gen/index.html');pg.wait_for_function('window.pret');pg.wait_for_timeout(400);pg.screenshot(path=f'v{w}a.png',full_page=True)
        for k,x in(('ti','Repas couscous de l’école Diwan'),('da','2027-02-06'),('he','19:30'),('li','Salle Kerjean'),('vi','Plougarn'),('de','Sur place ou à emporter. 13 €, enfant 7 €. Réservation avant le 1er février.'),('or','Association Skoazell')):pg.fill('#'+k,x)
        pg.click('#go');pg.wait_for_timeout(700);pg.screenshot(path=f'v{w}b.png',full_page=True);print(w,er,pg.evaluate("document.documentElement.scrollWidth-innerWidth"),pg.inner_text('#dit'))
        if w==1440:
            with pg.expect_download() as d:pg.click('#pdf')
            d.value.save_as('o.pdf');print(d.value.suggested_filename);pg.wait_for_timeout(300)
            with pg.expect_download() as d:pg.click('#pub')
            d.value.save_as('o.jpg')
    b.close()
